#!/usr/bin/env python3
"""Two-pass assembler for the Nand2Tetris Hack computer."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEST = {"": "000", "M": "001", "D": "010", "MD": "011", "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011", "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010", "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001", "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111", "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011", "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111", "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111", "D&M": "1000000", "D|M": "1010101",
}
PREDEFINED = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4, **{f"R{i}": i for i in range(16)}, "SCREEN": 16384, "KBD": 24576}
SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][\w.$:]*$")

class AssemblyError(ValueError):
    pass

def clean_source(text: str):
    """Yield (source line number, comment-free instruction) pairs."""
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = raw.split("//", 1)[0]
        line = re.sub(r"\s+", "", line)
        if line:
            yield line_no, line

def assemble(text: str, *, warn=print) -> list[str]:
    lines = list(clean_source(text))
    symbols = dict(PREDEFINED)
    rom = 0
    duplicates: set[str] = set()
    # Pass 1: assign ROM addresses to labels. Keep the first definition on duplicates.
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            name = line[1:-1]
            if not SYMBOL_RE.fullmatch(name):
                raise AssemblyError(f"line {line_no}: invalid label {name!r}")
            if name in symbols or name in duplicates:
                warn(f"Warning: duplicate label '{name}' at source line {line_no}; keeping its first definition.")
                duplicates.add(name)
            else:
                symbols[name] = rom
        else:
            rom += 1
    # Pass 2: encode instructions and allocate variables in first-use order.
    result: list[str] = []
    next_var = 16
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue
        if line.startswith("@"):
            symbol = line[1:]
            if not symbol:
                raise AssemblyError(f"line {line_no}: empty A-instruction")
            if symbol.isdecimal():
                value = int(symbol)
            else:
                if not SYMBOL_RE.fullmatch(symbol):
                    raise AssemblyError(f"line {line_no}: invalid symbol {symbol!r}")
                if symbol not in symbols:
                    symbols[symbol] = next_var
                    next_var += 1
                value = symbols[symbol]
            if not 0 <= value <= 32767:
                raise AssemblyError(f"line {line_no}: A-instruction value {value} is outside 0..32767")
            result.append(f"{value:016b}")
            continue
        if line.count(";") > 1 or line.count("=") > 1:
            raise AssemblyError(f"line {line_no}: malformed C-instruction {line!r}")
        before_jump, sep, jump = line.partition(";")
        if sep and jump not in JUMP:
            raise AssemblyError(f"line {line_no}: unknown jump mnemonic {jump!r}")
        dest, eq, comp = before_jump.partition("=")
        if eq and (not dest or not comp):
            raise AssemblyError(f"line {line_no}: malformed destination/computation in {line!r}")
        if not eq:
            comp, dest = before_jump, ""
        if comp not in COMP:
            raise AssemblyError(f"line {line_no}: unknown computation mnemonic {comp!r}")
        if any(reg not in "ADM" for reg in dest) or len(set(dest)) != len(dest):
            raise AssemblyError(f"line {line_no}: unknown destination mnemonic {dest!r}")
        canonical_dest = "".join(reg for reg in "AMD" if reg in dest)
        result.append("111" + COMP[comp] + DEST[canonical_dest] + JUMP[jump if sep else ""])
    return result

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Hack assembly source (.asm)")
    parser.add_argument("-o", "--output", type=Path, help="output path (default: source with .hack extension)")
    args = parser.parse_args(argv)
    output = args.output or args.source.with_suffix(".hack")
    try:
        machine_code = assemble(args.source.read_text(encoding="utf-8-sig"))
        output.write_text("\n".join(machine_code) + "\n", encoding="ascii", newline="\n")
    except (OSError, AssemblyError) as exc:
        print(f"Assembly failed: {exc}", file=sys.stderr)
        return 1
    print(f"Assembled {args.source} -> {output} ({len(machine_code)} instructions)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

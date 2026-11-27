# Nand2Tetris Capstone Viva Preparation

**Student:** Ravi | **Roll:** 2501010129 | **University:** K.R. Mangalam University
**Course:** Nand to Tetris I (ETCCNT301) | **K:** 29
**Project:** Make the Computer Draw a Box

> Verification status for rehearsal: CPU.tst, ComputerAdd.tst, ComputerMax.tst, and ComputerRect.tst have successful simulator logs. Memory.tst has simulator output matching all 68 comparison rows through the Y value, but the official completion log and exit code are missing; final verification remains pending. Box.hack has been assembled by assembler.py but has not yet been visually verified in the CPU Emulator. State this honestly in a presentation until those checks finish.

## 2-minute project introduction

Good morning. I am Ravi, roll number 2501010129, and my project is “Make the Computer Draw a Box.” It uses the Hack computer from Nand to Tetris. The project has three parts: the CPU, Memory, and Computer HDL; a two-pass Python assembler; and a Hack assembly program that draws and erases a rectangle based on keyboard input.

My personal value is K = 29. The screen has 32 words per row and each word stores 16 pixels. The box starts at row 29, so its first screen word is SCREEN + 32 × 29 = 16384 + 928 = 17312. The assignment width formula gives 16 × ((29 mod 4) + 1) = 32 pixels. That means two consecutive 16-bit words are written for each of the 20 rows.

The assembler first records label addresses, then translates A- and C-instructions. It allocates new variables starting at RAM address 16. Because 29 mod 3 = 2, I added a duplicate-label warning that reports the label and source line. Add, Max, and Rect match the official assembler. Pong’s supplied source contains one DM= spelling that the official assembler rejects; I compared against an isolated equivalent MD= copy and documented that normalization.

The four non-interactive Project 5 tests have successful logs. Memory.tst output matches all 68 reference rows through Y=89. Since no official success message or exit status was saved, final verification remains pending. I will show the actual CPU Emulator states after its box run is verified.

## 5-minute presentation script

### 1. Project goal

The Hack platform combines a 16-bit CPU, ROM for instructions, RAM for data, and memory-mapped screen and keyboard devices. My goal is to connect the required chips, translate assembly into machine code, then use that machine code to draw a box while a key is held and clear it after release.

### 2. Architecture

Computer.hdl is the top-level chip. ROM32K uses the CPU program counter to provide the current instruction. CPU.hdl decodes that instruction, reads the selected memory value, computes with the ALU, writes destinations, and updates the PC. Memory.hdl routes addresses to RAM, Screen, or Keyboard. The design reuses the course-provided ARegister, DRegister, ALU, PC, RAM16K, ROM32K, Screen, and Keyboard chips.

### 3. CPU

For an A-instruction, the low 15 bits are loaded into A. For a C-instruction, the ALU control bits select the operation. The destination bits decide whether the ALU result is written to A, D, or M. The jump bits and ALU zero/negative flags decide whether PC loads the A value or increments. Reset has priority in the PC.

### 4. Memory map

Addresses 0 through 16383 select RAM. Addresses 16384 through 24575 select the screen map. Address 24576 is the keyboard register. The two high address bits select the device range. Writes are enabled for RAM and Screen; Keyboard is read-only. The Project 5 tests are designed to catch writes leaking between these regions and incorrect low address bits.

### 5. Assembler

Pass one strips comments and blank lines and records labels at the current ROM address. Pass two translates instructions and assigns a new RAM address to each first-used variable, beginning at 16. A-instructions use a 15-bit value. C-instructions combine the `111` prefix with the computation, destination, and jump fields. The duplicate-label feature prints a warning with the repeated label and source line while preserving the first definition.

### 6. Box dimensions

K is 29. The start address is 16384 + 32 × 29 = 17312. The required width is 16 × ((29 mod 4) + 1) = 32 pixels, or two words. For each of 20 rows, the program writes two words and advances 32 words to the next row. The draw and erase loops touch the same two words in each row, so they target only the rectangle.

### 7. Verification and close

The CPU and three Computer tests have successful logs. Memory.tst is interactive; I will not call it passed until the simulator reports a successful comparison after K and Y. The assembler comparison results and the Pong normalization are recorded in the test notes. I will show a pressed-key and released-key CPU Emulator screenshot only after those states have been observed. Thank you.

## 45 viva questions with simple answers

### Architecture and HDL

1. **What is Nand2Tetris?** It is a course that builds a computer system from logic gates up to software tools.
2. **What is the Hack computer?** A simple 16-bit educational computer with an A register, D register, ALU, PC, ROM, RAM, screen, and keyboard.
3. **Why is Hack a 16-bit computer?** Its data words and ALU values are 16 bits wide.
4. **What is HDL?** Hardware Description Language describes how chip parts connect and what signals they carry.
5. **What is a chip interface?** It lists the chip’s input pins, output pins, and internal parts.
6. **What does a multiplexer do?** It selects one of several inputs and passes the selected value to its output.
7. **What does a demultiplexer do?** It routes one input to one selected output.
8. **Why are muxes used in the CPU?** They select instruction data, ALU inputs, and destinations based on control bits.
9. **What is ROM?** Read-only memory stores instructions that the CPU fetches by program counter address.
10. **What is RAM?** Random-access memory stores data that programs can read and write.
11. **What is a memory-mapped device?** A device controlled through ordinary memory addresses.
12. **What are SCREEN and KBD?** SCREEN begins at address 16384; KBD is the keyboard register at 24576.
13. **Why is the keyboard read-only in Memory.hdl?** The computer reads the keyboard state; it does not write a key value to the keyboard device.
14. **Why reuse built-in chips?** They are course components with known behavior, so the HDL can focus on connecting the required architecture.
15. **What does Computer.hdl connect?** ROM32K, CPU, and Memory, with the CPU PC selecting ROM instructions and CPU memory signals connected to Memory.

### CPU and ALU

16. **What is the A register used for?** It holds an address or a constant and supplies jump targets.
17. **What is the D register used for?** It holds a 16-bit data value for ALU operations.
18. **What does the ALU do?** It performs arithmetic and bitwise operations selected by control bits.
19. **What are the ALU zero and negative flags?** They indicate whether the result is zero or has its sign bit set.
20. **What is the program counter?** The PC stores the address of the next instruction.
21. **What does reset do to the PC?** It sets the PC to zero, with priority over normal loading or incrementing.
22. **What is an A-instruction?** An instruction beginning with 0; it loads a 15-bit value or address into A.
23. **What is a C-instruction?** An instruction beginning with 111; it selects an ALU computation, optional destinations, and an optional jump.
24. **What does `writeM` mean?** The CPU should write the ALU output to the memory address in A.
25. **How are jumps decided?** The jump field is decoded and combined with the ALU zero/sign flags; a taken jump loads the A value into PC.

### Assembler

26. **Why use two passes?** Labels may be referenced before their definitions, so the first pass records addresses and the second can translate every reference correctly.
27. **What happens in pass one?** Comments and blanks are removed, labels are recorded at the current ROM instruction address, and ROM positions are counted.
28. **What happens in pass two?** A- and C-instructions are converted to 16-bit binary; variables receive RAM addresses from 16.
29. **What is a label?** A name in parentheses that marks a ROM instruction address.
30. **What is a symbol?** A name that resolves to a predefined address, label address, or variable address.
31. **What is the first variable address?** RAM address 16.
32. **How are predefined symbols handled?** The assembler starts with standard mappings such as SP, R0–R15, SCREEN, and KBD.
33. **How is an A-instruction encoded?** A leading 0 followed by the 15-bit numeric or resolved symbol address.
34. **How is a C-instruction encoded?** Three leading 1 bits, then the 7-bit comp field, 3-bit dest field, and 3-bit jump field.
35. **What is the duplicate-label feature?** If a label appears again, the assembler warns with its name and source line; it keeps the first address.
36. **Why is K mod 3 relevant?** 29 mod 3 = 2, and the assignment maps remainder 2 to duplicate-label warnings.
37. **What Pong comparison limitation is documented?** The supplied Pong.asm uses DM= once, which the official assembler rejects. The comparison copy uses equivalent MD=; the original file is unchanged.
38. **How do you know assembler output is correct?** It is compared line by line with official assembler output; the documented Pong spelling normalization is disclosed.

### Box program and testing

39. **How wide is the box?** For K=29, 16 × ((29 mod 4)+1) = 32 pixels.
40. **How is the first screen address calculated?** SCREEN + 32 × row = 16384 + 32 × 29 = 17312.
41. **Why two words per row?** One screen word stores 16 horizontal pixels, so 32 pixels require two words.
42. **How many screen words does the box update?** 20 rows × 2 words = 40 words, with a 32-word stride between rows.
43. **How does Box.asm react to the keyboard?** It reads KBD; a nonzero value selects the draw loop, and zero selects the erase loop.
44. **How does the program avoid changing pixels outside the box?** It writes only the two intended words for each of the 20 rows and increments the pointer by 32 between rows.
45. **What is the rule for reporting a test?** Report PASS only after the official tool shows successful comparison; otherwise report pending or failed with the observed evidence.

## Source-file explanations

- **CPU.hdl:** Selects A-instruction data or ALU output for A; loads D when requested; uses ALU control bits; writes M only for a C-instruction with M destination; decodes jumps and connects PC.
- **Memory.hdl:** Uses address bits 13–14 to select RAM, Screen, or Keyboard; combines the two RAM16K address regions; gates writes away from Keyboard; muxes the read result.
- **Computer.hdl:** Feeds PC to ROM32K, instruction and memory data to CPU, and CPU address/write/data signals to Memory.
- **assembler.py:** Reads source twice, resolves symbols, encodes instructions as 16-bit binary, and warns about duplicate labels with source line numbers.
- **Box.asm:** Polls KBD, runs 20-row draw/erase loops, writes two words at row 29’s start address, and advances one screen row per loop.
- **Box.hack:** The machine-code output from running assembler.py on Box.asm; it is what the CPU Emulator loads.

## One genuine programming mistake and correction

During assembler development, destination letters were normalized in `ADM` order while the destination table used the Hack key `AMD`. Rect.asm exposed the mismatch with a `KeyError` for a combined destination. I changed normalization to the table’s canonical `AMD` order, then reran Add, Max, Rect, and Pong comparisons. Add, Max, and Rect match official outputs; Pong requires the documented equivalent `DM=` to `MD=` normalization for the official tool.

## Live demonstration instructions

1. Open Hardware Simulator 2.5 and load `tests/official/Memory.tst` with the run copy of Memory.hdl in that folder.
2. Set View to **Screen** before running. Click the keyboard icon beneath the Screen pane; hold uppercase K until the screen-check prompt, then hold uppercase Y until successful comparison.
3. Open the official CPU Emulator and load `Box.hack`. Use one key continuously held for the visible state, then release it for the erased state. Capture both actual screens.
4. Run `python assembler.py Box.asm` to demonstrate that Box.hack is generated by the project assembler.
5. Open the official logs and assembler comparison notes. State the Pong normalization clearly.
6. If a verification is incomplete, say “pending”; do not describe it as a pass.

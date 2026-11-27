# Part A verification results

Run date: 2026-11-25 (local system date)
Simulator: Nand2Tetris Hardware Simulator 2.5
Test inputs and compare files: official `nand2tetris/projects/projects/05` files, copied into this folder.

## Completed runs

| Test | Outcome | Evidence |
|---|---|---|
| `CPU.tst` | PASS — simulator printed `End of script - Comparison ended successfully`; process exit code 0. | `CPU.final.log`, `CPU.out` |
| `ComputerAdd.tst` | PASS — simulator printed `End of script - Comparison ended successfully`; process exit code 0. | `ComputerAdd.final.log`, `ComputerAdd.out` |
| `ComputerMax.tst` | PASS — simulator printed `End of script - Comparison ended successfully`; process exit code 0. | `ComputerMax.final.log`, `ComputerMax.out` |
| `ComputerRect.tst` | PASS — simulator printed `End of script - Comparison ended successfully`; process exit code 0. | `ComputerRect.final.log`, `ComputerRect.out` |
| `Memory.tst` | PENDING final confirmation — simulator-generated `Memory.out` matches all 68 lines of `Memory.cmp`, including final keyboard value 89. No official success marker or exit code was saved. | `Memory.output-compare.log` records the independent file comparison; `Memory.final.log` remains empty. |

No HDL fixes were made during these runs. The four saved final logs contain successful-comparison messages. Memory.out matches Memory.cmp line-by-line and ends with Y=89, but Memory.final.log and an exit-code record are missing. Keep Memory.tst pending until the official completion message is captured.

Screenshot: ../screenshots/Memory_keyboard_wait.png is a genuine Hardware Simulator screen capture taken while the official Memory test was waiting for keyboard input; it does not represent a completed test.

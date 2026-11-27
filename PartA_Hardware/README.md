# Part A - Hardware

Yash Dagar | 2501730474 | K = 74

Files: `CPU.hdl`, `Memory.hdl`, `Computer.hdl`

- **CPU.hdl** - A register, D register, ALU and PC. Bit 15 of the instruction says A-instruction or C-instruction. The jump bits are checked against the ALU flags (zr, ng).
- **Memory.hdl** - address 0-16383 is RAM, 16384-24575 is the screen, 24576 is the keyboard.
- **Computer.hdl** - ROM32K + CPU + Memory joined together.

## How to test
Load each chip in the Hardware Simulator with its official test file:
CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst, ComputerRect.tst.

## Notes
- Built-in chips used instead of my own: TODO - none


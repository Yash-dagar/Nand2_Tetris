# Capstone - Make the Computer Draw a Box

Nand to Tetris - I (ETCCNT301), K.R. Mangalam University

Name: Yash Dagar | Roll No: 2501730474 | K = 74

## My box
Starts at row 74, 20 rows tall, 16 x ((74 mod 4) + 1) = 48 pixels wide (3 words).
It is black while a key is pressed and white when released.

## Folders
- PartA_Hardware/  - CPU.hdl, Memory.hdl, Computer.hdl (own README)
- PartB_Assembler/ - assembler.py + tests (own README)
- PartC_Box/       - Box.asm, Box.hack (own README)

## Extra feature (74 mod 3 = 2)
The assembler prints a warning if the same label is written twice.

## How to run
    python PartB_Assembler/assembler.py PartC_Box/Box.asm
This makes Box.hack. Load it in the CPU Emulator, turn the keyboard on, hold a key.

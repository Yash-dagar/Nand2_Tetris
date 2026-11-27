# Part C - Box

Yash Dagar | 2501730474 | K = 74

K = 74 -> the box starts at row 74, is 20 rows tall, and is 16 x ((74 mod 4) + 1) = 48 pixels wide (3 words).
First word of the box = 16384 + 32 x 74 = 18752.

## What to change
- `@2368` (32 x start row) moves the box up or down
- `@20` is the height in rows
- `@3` is the width in words (pixels / 16)

## Make Box.hack with my own assembler
    python ../PartB_Assembler/assembler.py Box.asm

## Run
CPU Emulator -> load Box.hack -> Animate "No animation" -> Run.
Press a key on the emulator keyboard: the black box appears. Release it: the box disappears.

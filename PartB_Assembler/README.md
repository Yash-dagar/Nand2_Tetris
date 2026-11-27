# Part B - Assembler

Yash Dagar | 2501730474 | K = 74

File: `assembler.py` (plain Python, no extra libraries)

## How it works
1. First reading: remove comments and blank lines, and note the instruction number of every label like (LOOP).
2. Second reading: turn each line into 16 bits. New variables get addresses 16, 17, 18 and so on.

## Extra feature (74 mod 3 = 2)
If the same label is written twice, it prints a warning with both line numbers.

## Run
    python assembler.py Prog.asm
This writes Prog.hack next to the .asm file.

## tests/
Small programs I used to check it. Run them all with `python run_tests.py` from inside tests/ - it prints the binary for each one.
Programs: Add.asm (R2 = R0 + R1, any numbers), Max.asm, Mult.asm (R2 = R0*R1, also negatives), Sum.asm (1+..+R0), Rect.asm (draws R0 rows), General.asm (every kind of instruction), Dup.asm (duplicate label), Bad.asm (wrong instruction). sim.py is a tiny Hack simulator and `python check.py` runs the programs and compares each answer with the correct one.
Testing: my assembler's output for Pong.asm is identical to the reference Pong.hack. My own test programs (Add, Max, Mult, Sum, Rect) all pass with check.py.

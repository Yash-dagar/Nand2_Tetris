# run_tests.py - runs my assembler on every test file and shows the result
# usage (from inside PartB_Assembler/tests):  python run_tests.py

import subprocess
import os

files = ["Add.asm", "Max.asm", "General.asm", "Dup.asm", "Bad.asm"]

for name in files:
    print("=" * 40)
    print("Testing " + name)
    result = subprocess.run(["python3", "../assembler.py", name],
                            capture_output=True, text=True)
    print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip())

    hack = name.replace(".asm", ".hack")
    if os.path.exists(hack):
        lines = open(hack).read().split()
        print("Output: " + str(len(lines)) + " instructions")
        for i in range(len(lines)):
            print("  " + str(i).rjust(2) + "  " + lines[i])
        os.remove(hack)
    else:
        print("Output: no .hack file made (this is expected for Bad.asm)")

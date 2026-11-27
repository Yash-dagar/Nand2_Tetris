# check.py - assemble each program, run it in sim.py, compare with the right answer
import subprocess, os
from sim import run

def build(name):
    subprocess.run(["python3", "../assembler.py", name + ".asm"], capture_output=True)
    return name + ".hack"

def test(label, got, want):
    print(("PASS  " if got == want else "FAIL  ") + label + "  got " + str(got) + ", want " + str(want))

h = build("Add")
def signed(x): return x - 65536 if x > 32767 else x
def neg(x): return x & 0xFFFF
test("Add 2+3", run(h, {0: 2, 1: 3}, 50)[2], 5)
test("Add 100+250", run(h, {0: 100, 1: 250}, 50)[2], 350)
test("Add 0+0", run(h, {0: 0, 1: 0}, 50)[2], 0)
test("Add 7+(-10)", signed(run(h, {0: 7, 1: neg(-10)}, 50)[2]), -3)
test("Add -5+(-6)", signed(run(h, {0: neg(-5), 1: neg(-6)}, 50)[2]), -11)

h = build("Max")
test("Max(5,9)", run(h, {0: 5, 1: 9}, 200)[2], 9)
test("Max(12,-3)", run(h, {0: 12, 1: (-3) & 0xFFFF}, 200)[2] , 12)
test("Max(7,7)", run(h, {0: 7, 1: 7}, 200)[2], 7)

h = build("Mult")
for x, y in [(6, 7), (0, 9), (13, 1), (5, 0), (6, -7), (-6, 7), (-6, -7), (-3, 1)]:
    test("Mult " + str(x) + "*" + str(y), signed(run(h, {0: neg(x), 1: neg(y)}, 3000)[2]), x * y)

h = build("Sum")
test("Sum 1..10", run(h, {0: 10}, 2000)[1], 55)
test("Sum 1..1", run(h, {0: 1}, 2000)[1], 1)

h = build("Rect")
r = run(h, {0: 5}, 2000)
rows = [i for i in range(256) if r[16384 + 32 * i] == 0xFFFF]
test("Rect 5 rows", rows, [0, 1, 2, 3, 4])
test("Rect only 5 words used", sum(1 for x in r[16384:24576] if x), 5)

for f in os.listdir("."):
    if f.endswith(".hack"):
        os.remove(f)

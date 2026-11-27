# assembler.py - Hack assembler
# K = 74, so my extra feature is: warn if a label is written twice
# usage: python assembler.py Box.asm   (makes Box.hack)

import sys

comp_table = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101",
    "!A": "0110001", "-D": "0001111", "-A": "0110011",
    "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011",
    "M+1": "1110111", "M-1": "1110010", "D+M": "1000010",
    "D-M": "1010011", "M-D": "1000111", "D&M": "1000000",
    "D|M": "1010101",
}

dest_table = {"": "000", "M": "001", "D": "010", "MD": "011",
              "A": "100", "AM": "101", "AD": "110", "AMD": "111"}

jump_table = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
              "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}

# built in symbols
symbols = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
           "SCREEN": 16384, "KBD": 24576}
for i in range(16):
    symbols["R" + str(i)] = i


def remove_junk(line):
    # take out comments and spaces
    line = line.split("//")[0]
    return line.replace(" ", "").replace("\t", "").strip()


def main():
    if len(sys.argv) != 2:
        print("usage: python assembler.py file.asm")
        return

    filename = sys.argv[1]
    f = open(filename)
    raw_lines = f.readlines()
    f.close()

    # ---- first reading: find labels ----
    lines = []          # (line number, cleaned line)
    seen_labels = {}    # label -> line number where it was first written
    count = 0           # instruction number

    for num, raw in enumerate(raw_lines, 1):
        line = remove_junk(raw)
        if line == "":
            continue
        if line[0] == "(":
            if line[-1] != ")" or len(line) < 3:
                print("Line " + str(num) + ": bad label " + line)
                return
            name = line[1:-1]
            if name in seen_labels:
                print("Warning: label " + name + " on line " + str(num) +
                      " was already written on line " + str(seen_labels[name]))
            else:
                seen_labels[name] = num
            symbols[name] = count
        else:
            lines.append((num, line))
            count += 1

    # ---- second reading: make the binary ----
    output = []
    next_var = 16

    for num, line in lines:
        if line[0] == "@":
            value = line[1:]
            if value == "":
                print("Line " + str(num) + ": nothing after @")
                return
            if value.isdigit():
                number = int(value)
            else:
                if value not in symbols:
                    symbols[value] = next_var
                    next_var += 1
                number = symbols[value]
            if number > 32767:
                print("Line " + str(num) + ": address " + str(number) + " is too big")
                return
            output.append(format(number, "016b"))
        else:
            dest = ""
            jump = ""
            comp = line
            if "=" in comp:
                dest, comp = comp.split("=")
            if ";" in comp:
                comp, jump = comp.split(";")
            if comp not in comp_table or dest not in dest_table or jump not in jump_table:
                print("Line " + str(num) + ": invalid instruction " + line)
                return
            output.append("111" + comp_table[comp] + dest_table[dest] + jump_table[jump])

    out_name = filename.replace(".asm", ".hack")
    f = open(out_name, "w")
    for b in output:
        f.write(b + "\n")
    f.close()
    print("done, wrote " + out_name)


main()

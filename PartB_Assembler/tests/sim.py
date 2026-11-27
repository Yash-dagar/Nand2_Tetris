# sim.py - tiny Hack computer simulator used by check.py
# run(hack_file, {address: value}, number_of_steps) returns the RAM list
def run(hack, ram_init, steps, keys=None):
    rom=[int(l,2) for l in open(hack).read().split()]
    ram=[0]*24577
    for k,v in ram_init.items(): ram[k]=v
    A=D=pc=0
    for _ in range(steps):
        if pc>=len(rom): break
        i=rom[pc]
        if not i>>15&1:
            A=i; pc+=1; continue
        y=ram[A] if i>>12&1 else A
        c=i>>6&63
        tbl={0b101010:0,0b111111:1,0b111010:-1,0b001100:D,0b110000:y,0b001101:~D,0b110001:~y,
             0b001111:-D,0b110011:-y,0b011111:D+1,0b110111:y+1,0b001110:D-1,0b110010:y-1,
             0b000010:D+y,0b010011:D-y,0b000111:y-D,0b000000:D&y,0b010101:D|y}
        o=tbl[c]; o=((o+32768)&0xFFFF)-32768
        j=i&7
        jmp=(j&4 and o<0) or (j&2 and o==0) or (j&1 and o>0)
        a_old=A
        if i>>3&1: ram[a_old]=o&0xFFFF
        if i>>4&1: D=o
        if i>>5&1: A=o&0xFFFF
        pc = a_old if jmp else pc+1
    return ram

// Sum.asm: R1 = 1 + 2 + ... + R0
    @R1
    M=0
    @R0
    D=M
    @n
    M=D
(LOOP)
    @n
    D=M
    @END
    D;JLE
    @R1
    M=D+M       // R1 = R1 + n
    @n
    M=M-1
    @LOOP
    0;JMP
(END)
    @END
    0;JMP

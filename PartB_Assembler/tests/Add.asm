// Add.asm: R2 = R0 + R1  (any two numbers, also negative)
    @R0
    D=M
    @R1
    D=D+M
    @R2
    M=D
(END)
    @END
    0;JMP

// Mult.asm: R2 = R0 * R1  (any numbers, also negative)
// adds R0 to R2, |R1| times. If R1 was negative, flip the sign at the end.
    @R2
    M=0
    @sign
    M=0
    @R1
    D=M
    @POS
    D;JGE
    @sign
    M=1         // remember R1 was negative
    @count
    M=-D        // count = -R1
    @LOOP
    0;JMP
(POS)
    @count
    M=D
(LOOP)
    @count
    D=M
    @DONE
    D;JLE
    @R0
    D=M
    @R2
    M=D+M
    @count
    M=M-1
    @LOOP
    0;JMP
(DONE)
    @sign
    D=M
    @END
    D;JEQ
    @R2
    M=-M        // R1 was negative so flip the answer
(END)
    @END
    0;JMP

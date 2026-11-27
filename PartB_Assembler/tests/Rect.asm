// Rect.asm: draw a black rectangle, 16 pixels wide and R0 rows tall,
// at the top-left of the screen
    @R0
    D=M
    @n
    M=D
    @SCREEN
    D=A
    @addr
    M=D
(LOOP)
    @n
    D=M
    @END
    D;JLE
    @addr
    A=M
    M=-1        // one row of 16 black pixels
    @32
    D=A
    @addr
    M=D+M       // next row is 32 words down
    @n
    M=M-1
    @LOOP
    0;JMP
(END)
    @END
    0;JMP

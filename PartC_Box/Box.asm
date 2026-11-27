// Box.asm
// K = 74
// box starts at row 74, 20 rows tall
// width = 16 * ((74 mod 4) + 1) = 48 pixels = 3 words
// first word of box = 16384 + 32*74

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE        // key is pressed
    @color
    M=0          // no key so white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1         // all 1s = black
(DRAW)
    @SCREEN
    D=A
    @2368        // 32*74
    D=D+A
    @addr
    M=D          // addr = start of box
    @20
    D=A
    @rows
    M=D          // 20 rows to draw
(ROWLOOP)
    @3
    D=A
    @cols
    M=D          // 3 words in each row
    @addr
    D=M
    @ptr
    M=D
(COLLOOP)
    @color
    D=M
    @ptr
    A=M
    M=D          // fill one word
    @ptr
    M=M+1
    @cols
    M=M-1
    D=M
    @COLLOOP
    D;JGT
    @32
    D=A
    @addr
    M=D+M        // go to next row
    @rows
    M=M-1
    D=M
    @ROWLOOP
    D;JGT
    @LOOP
    0;JMP

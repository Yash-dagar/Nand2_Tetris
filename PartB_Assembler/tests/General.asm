// General.asm - uses every kind of line the assembler must handle
// numbers, predefined symbols, variables, labels, all dest/jump types

@5          // plain number
D=A
@R3         // predefined symbol (3)
M=D
@SCREEN     // 16384
D=A
@KBD        // 24576
D=D+A
@count      // variable -> gets address 16
M=D
@total      // variable -> gets address 17
M=0
(LOOP)
    @count
    D=M
    @END
    D;JEQ   // jump if zero
    @total
    M=D+M   // M compute
    @count
    M=M-1
    @LOOP
    0;JMP
(END)
    @END
    0;JMP

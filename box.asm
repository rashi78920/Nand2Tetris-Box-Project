
// Make the Computer Draw a Box
// Roll Number: 2501010009
// K = 09
// Starting row = 9
// Height = 20 rows
// Width = 32 pixels

(START)
    @KBD
    D=M
    @PAINT
    D;JGT

// If no key is pressed, clear the box
(CLEAR)
    @16672
    D=A
    @PTR
    M=D
    @20
    D=A
    @ROWS
    M=D

(CLEAR_ROW)
    @2
    D=A
    @COLS
    M=D

(CLEAR_COL)
    @PTR
    A=M
    M=0
    @PTR
    M=M+1
    @COLS
    M=M-1
    D=M
    @CLEAR_COL
    D;JGT

    @30
    D=A
    @PTR
    M=D+M

    @ROWS
    M=M-1
    D=M
    @CLEAR_ROW
    D;JGT

    @START
    0;JMP

// If key is pressed, paint the box black
(PAINT)
    @16672
    D=A
    @PTR
    M=D
    @20
    D=A
    @ROWS
    M=D

(PAINT_ROW)
    @2
    D=A
    @COLS
    M=D

(PAINT_COL)
    @PTR
    A=M
    M=-1
    @PTR
    M=M+1
    @COLS
    M=M-1
    D=M
    @PAINT_COL
    D;JGT

    @30
    D=A
    @PTR
    M=D+M

    @ROWS
    M=M-1
    D=M
    @PAINT_ROW
    D;JGT

    @START
    0;JMP

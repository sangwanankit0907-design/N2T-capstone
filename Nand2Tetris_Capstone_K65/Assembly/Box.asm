// Nand to Tetris Capstone - K = 65
// K mod 4 = 1, so width = 16 * (1 + 1) = 32 pixels.
// 32 pixels = 2 screen words per row. Height = 20 rows.
// First row address = SCREEN + (65 * 32) = 16384 + 2080 = 18464.
// A key held down draws solid black; no key clears the rectangle.

(START)
@KBD
D=M
@DRAW_INIT
D;JGT
@CLEAR_INIT
0;JMP

(DRAW_INIT)
@18464
D=A
@R13
M=D
@20
D=A
@R14
M=D

(DRAW_ROW)
@R13
A=M
M=-1
@R13
M=M+1
@R13
A=M
M=-1
@R13
M=M+1
@30
D=A
@R13
M=D+M
@R14
M=M-1
D=M
@DRAW_ROW
D;JGT
@START
0;JMP

(CLEAR_INIT)
@18464
D=A
@R13
M=D
@20
D=A
@R14
M=D

(CLEAR_ROW)
@R13
A=M
M=0
@R13
M=M+1
@R13
A=M
M=0
@R13
M=M+1
@30
D=A
@R13
M=D+M
@R14
M=M-1
D=M
@CLEAR_ROW
D;JGT
@START
0;JMP

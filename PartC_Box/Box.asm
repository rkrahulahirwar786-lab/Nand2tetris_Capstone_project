// Box.asm  -- Rahul Ahirwar , roll 2501730266, K = 68
// Box: starts row 68, 20 rows tall, 16 pixels wide (K mod 4 = 0 -> 1 word)
// First word address = SCREEN + 32*68 = 16384 + 2176 = 18560
// Key pressed -> black box, key released -> white (box disappears)

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE           // key pressed?
    @color
    M=0             // no key -> white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1            // key -> black (all 16 bits = 1)
(DRAW)
    @18560          // address of row 68, column 0
    D=A
    @addr
    M=D
    @20             // 20 rows
    D=A
    @count
    M=D
(FILL)
    @color
    D=M
    @addr
    A=M
    M=D             // write 16 pixels of this row
    @32
    D=A
    @addr
    M=M+D           // next row = +32 words
    @count
    MD=M-1
    @FILL
    D;JGT
    @LOOP
    0;JMP

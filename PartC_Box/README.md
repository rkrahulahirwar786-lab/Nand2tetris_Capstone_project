# Part C - Box.asm
K = 68 -> starts at row 68, 20 rows tall, 16 pixels wide (K mod 4 = 0 -> 1 word).
First word address = 16384 + 32*68 = 18560.

Box.hack was made with OUR assembler:
    python ../PartB_Assembler/assembler.py Box.asm

Run: CPU Emulator -> load Box.hack -> Animate "No animation" -> Run.
Press a key on the emulator keyboard: black box appears; release: it disappears.

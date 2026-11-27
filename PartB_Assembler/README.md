# Part B - Assembler (Python)
Name: Rahul Ahirwar| Roll: 2501730266 | K = 68 | K mod 3 = 2
Extra feature: warning when the same label is defined twice.

## Run
    python assembler.py File.asm      (creates File.hack)

## Test on official programs (Add, Max, Rect, Pong)
    python assembler.py Add.asm
Compare with the official assembler's output:
    Windows: fc Add.hack OfficialAdd.hack
    Linux/Mac: diff Add.hack OfficialAdd.hack

## Extra-feature demo
    python assembler.py tests/Dup.asm
  -> Warning: Line 3: label (LOOP) already defined, ignoring duplicate
tests/Bad.asm shows the error message for an invalid line (does not crash).


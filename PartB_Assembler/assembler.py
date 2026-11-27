"""Hack Assembler - Nand2Tetris Capstone
Name: Rahul Ahirwar | Roll: 2501730266 | K = 68 | K mod 3 = 2
Extra feature: warning if the same label is written twice.
Usage: python assembler.py Prog.asm   -> creates Prog.hack
"""
import sys

COMP = {
    '0': '101010', '1': '111111', '-1': '111010', 'D': '001100',
    'A': '110000', '!D': '001101', '!A': '110001', '-D': '001111',
    '-A': '110011', 'D+1': '011111', 'A+1': '110111', 'D-1': '001110',
    'A-1': '110010', 'D+A': '000010', 'D-A': '010011', 'A-D': '000111',
    'D&A': '000000', 'D|A': '010101',
}
DEST = {'': '000', 'M': '001', 'D': '010', 'MD': '011',
        'A': '100', 'AM': '101', 'AD': '110', 'AMD': '111'}
JUMP = {'': '000', 'JGT': '001', 'JEQ': '010', 'JGE': '011',
        'JLT': '100', 'JNE': '101', 'JLE': '110', 'JMP': '111'}

def predefined():
    t = {'SP': 0, 'LCL': 1, 'ARG': 2, 'THIS': 3, 'THAT': 4,
         'SCREEN': 16384, 'KBD': 24576}
    for i in range(16):
        t['R%d' % i] = i
    return t

def clean(line):
    """Remove comment and all whitespace."""
    return line.split('//')[0].replace(' ', '').replace('\t', '').strip()

def comp_bits(c):
    """Return 7 bits: a + cccccc. Returns None if invalid."""
    if 'M' in c:
        c2 = c.replace('M', 'A')
        a = '1'
    else:
        c2, a = c, '0'
    if c2 in COMP:
        return a + COMP[c2]
    # allow commutative forms like A+D, A|D, A&D, 1+D etc.
    for alt in (c2[::-1],):
        if alt in COMP and c2 in ('A+D', 'A&D', 'A|D'):
            return a + COMP[alt]
    return None

def assemble(path):
    symbols = predefined()
    errors = []
    instrs = []          # (line_number, text)

    # ---------- FIRST PASS: labels ----------
    pc = 0
    with open(path) as f:
        for n, raw in enumerate(f, 1):
            line = clean(raw)
            if not line:
                continue
            if line.startswith('('):
                if not line.endswith(')') or len(line) < 3:
                    errors.append('Line %d: invalid label %s' % (n, line))
                    continue
                name = line[1:-1]
                if name in symbols and name not in predefined():
                    # EXTRA FEATURE (K mod 3 == 2): duplicate label warning
                    print('Warning: Line %d: label (%s) already defined, '
                          'ignoring duplicate' % (n, name))
                else:
                    symbols[name] = pc
            else:
                instrs.append((n, line))
                pc += 1

    # ---------- SECOND PASS: translate ----------
    next_var = 16
    out = []
    for n, line in instrs:
        if line[0] == '@':
            sym = line[1:]
            if sym.isdigit():
                val = int(sym)
            else:
                if sym not in symbols:
                    symbols[sym] = next_var
                    next_var += 1
                val = symbols[sym]
            out.append(format(val, '016b'))
        else:
            dest, jump = '', ''
            body = line
            if '=' in body:
                dest, body = body.split('=', 1)
            if ';' in body:
                body, jump = body.split(';', 1)
            cb = comp_bits(body)
            if cb is None or dest not in DEST or jump not in JUMP:
                errors.append('Line %d: invalid instruction %s' % (n, line))
                continue
            out.append('111' + cb + DEST[dest] + JUMP[jump])

    if errors:
        for e in errors:
            print(e)
        sys.exit(1)

    hack = path.rsplit('.', 1)[0] + '.hack'
    with open(hack, 'w') as f:
        f.write('\n'.join(out) + '\n')
    print('Done: %s (%d instructions)' % (hack, len(out)))

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python assembler.py File.asm')
        sys.exit(1)
    assemble(sys.argv[1])

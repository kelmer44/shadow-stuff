#!/usr/bin/env python3
"""Side-by-side instruction diff of a demo 1 function and its floppy counterpart. Data offsets, call and jump targets are masked, immediates are not.
Usage: re/.venv/bin/python re/tools/demo1_diff.py DEMO_SEG:OFF FLOPPY_SEG:OFF DEMO_LEN [FLOPPY_LEN]"""
import difflib, re, struct, sys, capstone
from pathlib import Path
RE = Path(__file__).resolve().parents[1]
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)

def load(p, addr, n):
    d = p.read_bytes(); img = d[struct.unpack_from('<14H', d)[4] * 16:]
    s, o = (int(x, 16) for x in addr.split(':')); b = (s - 0x1000) * 16 + o
    out = []
    for i in md.disasm(img[b:b + n], o):
        t = f'{i.mnemonic} {i.op_str}'
        m = re.sub(r'\[(?!bp)[^\]]*0x[0-9a-f]+\]', '[M]', t)
        if m.startswith(('call', 'lcall', 'j', 'loop')): m = m.split()[0]
        out.append((m, f'{i.address:04x} {t}'))
    return out

a = load(RE / 'demo' / 'DEMO1.EXE', sys.argv[1], int(sys.argv[3], 0))
b = load(RE / 'floppy' / 'SHADOW.EXE', sys.argv[2], int(sys.argv[4] if len(sys.argv) > 4 else sys.argv[3], 0))
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in b], autojunk=False).get_opcodes():
    if tag != 'equal':
        print(f'-- {tag}')
        for x in a[i1:i2]: print('  demo   ', x[1])
        for x in b[j1:j2]: print('  floppy ', x[1])

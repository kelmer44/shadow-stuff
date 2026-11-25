#!/usr/bin/env python3
"""Disassemble straight from SHADOW.EXE with Capstone (16-bit), for code Ghidra has not turned into functions.
Addresses are Ghidra's (load base 1000). Far-call/jump segment operands in the file are unrelocated: 0x1000 is added, and targets are
labelled with ledger names. A relocated far pointer (seg word that has a relocation) is shown adjusted.
Usage: re/.venv/bin/python re/tools/disasm.py 1fc3:000a [length_bytes=0x120]"""
import json, re, struct, sys
from pathlib import Path
import capstone
R = Path(__file__).resolve().parents[1]
rows = {r['addr']: r for r in json.loads((R / 'ledger.json').read_text())}
lin = {int(a[:4], 16) * 16 + int(a[5:], 16): (r['name'] or a) for a, r in rows.items()}
d = open('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE', 'rb').read()
img = d[0x1c0 * 16:]
seg, off = (int(x, 16) for x in sys.argv[1].split(':'))
n = int(sys.argv[2], 0) if len(sys.argv) > 2 else 0x120
base = (seg - 0x1000) * 16 + off
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
for i in md.disasm(img[base:base + n], off):
    ops = i.op_str
    m = re.match(r'(0x[0-9a-f]+), (0x[0-9a-f]+)$', ops)
    note = ''
    if i.mnemonic in ('lcall', 'ljmp') and m:
        s, o = int(m.group(1), 16) + 0x1000, int(m.group(2), 16)
        t = lin.get(s * 16 + o, ''); ops = f'{s:04x}:{o:04x}'; note = f'   ; {t}' if t else '   ; (not a known function)'
    if i.mnemonic in ('call', 'jmp') and re.match(r'0x[0-9a-f]+$', ops) and i.mnemonic == 'call':
        o = int(ops, 16); t = lin.get(seg * 16 + o, ''); ops = f'{seg:04x}:{o:04x}'; note = f'   ; {t}' if t else '   ; (near, not a known function)'
    m = re.match(r'(?:mov ax|push), (0x[0-9a-f]{3,4})$', i.mnemonic + (' ax' if i.mnemonic == 'mov' and ops.startswith('ax,') else '') + ', ' + ops.split(', ')[-1]) if False else None
    if i.mnemonic in ('mov', 'push') and not note:
        mm = re.search(r'(?:^ax, )?(0x[0-9a-f]{3,4})$', ops)
        if mm and (i.mnemonic == 'push' or ops.startswith('ax,')):
            b = img[0x17c4 * 16 + int(mm.group(1), 16):][:40].split(b'\0')[0]
            if len(b) >= 3 and all(32 <= c < 127 for c in b): note = f'   ; ds string "{b.decode()}"'
    print(f'{seg:04x}:{i.address:04x}  {i.bytes.hex():16s} {i.mnemonic:6s} {ops}{note}')

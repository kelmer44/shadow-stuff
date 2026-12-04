#!/usr/bin/env python3
"""Disassemble demo 2 (BA2.EXE) by symbol or SEG:OFF (segments relative to the load image), naming calls from its debug table.
Usage: re/.venv/bin/python re/tools/dis_demo2.py _name|SEG:OFF [LENGTH]   (no length: up to the next symbol)"""
import struct, sys, capstone
from pathlib import Path
RE = Path(__file__).resolve().parents[1]
d = (RE / 'demo' / 'DEMO2_BA2.EXE').read_bytes(); img = d[struct.unpack_from('<14H', d)[4] * 16:]
names = {}
for line in (RE / 'demo' / 'BA2_symbols.txt').read_text().split('\n'):
    if line:
        a, c, n = line.split(' ', 2); s, o = (int(x, 16) for x in a.split(':'))
        if c != '2' and n not in ('_AffLoupe2', 'LMOD@') or s: names.setdefault(s * 16 + o, (n, s))
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
for arg in sys.argv[1:2]:
    if ':' in arg:
        seg, off = (int(x, 16) for x in arg.split(':')); start = seg * 16 + off
    else:
        start = next(k for k, v in names.items() if v[0] == arg); seg = names[start][1]
    later = [k for k in names if k > start]
    length = int(sys.argv[2], 0) if len(sys.argv) > 2 else min(later) - start
    print(f'== {arg} {seg:04x}:{start - seg * 16:04x} len {length}')
    for i in md.disasm(img[start:start + length], start - seg * 16):
        x = ''
        if i.bytes[0] == 0x9a:
            o, s = struct.unpack_from('<HH', bytes(i.bytes), 1); x = '  ; ' + names.get(s * 16 + o, (f'{s:04x}:{o:04x}',))[0]
        elif i.bytes[0] == 0xe8:
            t = int(i.op_str, 0) & 0xffff; x = '  ; ' + names.get(seg * 16 + t, (f'{seg:04x}:{t:04x}',))[0]
        print(f'{i.address:04x} {i.mnemonic} {i.op_str}{x}')

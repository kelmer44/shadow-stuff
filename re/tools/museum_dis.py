#!/usr/bin/env python3
"""Annotated linear disassembly of MUSEUM.EXE: museum_dis.py SEG:OFF LENGTH. Far / near call targets are named after the CD function they match
(museum/match.json, identical or tweaked skeleton); data references to strings are shown."""
import sys, json, struct
from pathlib import Path
import capstone
RE = Path(__file__).resolve().parents[1]
d = Path('/Users/gabriel/Desktop/ags/SHADOWCD/MUSEUM.EXE').read_bytes(); img = d[struct.unpack_from('<H', d, 8)[0] * 16:]
DS = (0x265c - 0x1000) * 16
names = {}
for x in json.load(open(RE / 'museum' / 'match.json')):
    if x['ratio'] >= .9 and x['museum'] is not None: names.setdefault(x['museum'], '%s %s' % (x['cd'], x['name']))
relocs = set()
n, off = struct.unpack_from('<H', d, 6)[0], struct.unpack_from('<H', d, 24)[0]
for i in range(n):
    o, s = struct.unpack_from('<HH', d, off + 4 * i); relocs.add(s * 16 + o)
seg, o = (int(v, 16) for v in sys.argv[1].split(':')); start = (seg - 0x1000) * 16 + o
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
for i in md.disasm(img[start:start + int(sys.argv[2])], start):
    note = ''
    if i.mnemonic == 'lcall' and img[i.address] == 0x9a:
        a, s = struct.unpack_from('<HH', img, i.address + 1)
        if i.address + 3 in relocs: s += 0x1000
        t = (s - 0x1000) * 16 + a; note = '; %04x:%04x %s' % (s, a, names.get(t, ''))
    elif i.mnemonic == 'call' and i.op_str.startswith('0x'):
        t = int(i.op_str, 16); note = '; %04x:%04x %s' % (0x1000 + (t >> 4), t & 15, names.get(t, ''))
    print('%04x %s %s %s' % (i.address - (seg - 0x1000) * 16, i.mnemonic, i.op_str, note))

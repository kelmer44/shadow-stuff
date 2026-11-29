#!/usr/bin/env python3
"""Makes an original-format save (floppy or CD) from that version's INIT.SAV with some story variables changed (Step 85). Both versions keep the story variables
at the same offset of the saved state: variable n is the word at state offset 0xD3C + 2 n (floppy DS:30EE + 2 n, CD DS:3B2A + 2 n).
Floppy file: 30 name bytes, 30 block bytes, 3,900 state bytes. CD file: 'NED\\0', 30 name bytes, 30 block bytes, 3,902 state bytes (CTU<n>.SAV in
C:\\INFOGRAM\\SHADOW.CD\\). The state bytes are XOR (5 * (i + 1)) & 0xFF.
Usage: python3 -I re/tools/make_save.py floppy|cd <INIT.SAV> <out.SAV> <slot name> <var>=<value> ...   e.g.  ... floppy INIT.SAV CTU1.SAV PUZZLE 9=1"""
import struct, sys

kind, src, out, name = sys.argv[1:5]
assigns = [tuple(int(x, 0) for x in a.split('=')) for a in sys.argv[5:]]
d = open(src, 'rb').read()
head = {'floppy': 0, 'cd': 4}[kind]
size = {'floppy': 3960, 'cd': 3966}[kind]
assert len(d) == size, (len(d), size)
nm = d[head:head + 30]; block = d[head + 30:head + 60]; state = bytes(b ^ ((5 * (i + 1)) & 0xFF) for i, b in enumerate(d[head + 60:]))
if kind == 'cd': assert d[:4] == b'NED\0'
state = bytearray(state)
for n, v in assigns: struct.pack_into('<H', state, 0xD3C + 2 * n, v & 0xFFFF)
data = (b'NED\0' if kind == 'cd' else b'') + name.encode('latin-1')[:29].ljust(30, b'\0') + block + bytes(b ^ ((5 * (i + 1)) & 0xFF) for i, b in enumerate(state))
assert len(data) == size
open(out, 'wb').write(data)
chk = bytes(b ^ ((5 * (i + 1)) & 0xFF) for i, b in enumerate(data[head + 60:]))
print('written', out, 'name', name, 'vars', {n: struct.unpack_from('<H', chk, 0xD3C + 2 * n)[0] for n, v in assigns}, 'chapter', struct.unpack_from('<h', chk, 4)[0], 'scene', struct.unpack_from('<h', chk, 0x0A)[0])

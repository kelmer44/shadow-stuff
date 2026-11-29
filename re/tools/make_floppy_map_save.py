#!/usr/bin/env python3
"""Makes an original-format FLOPPY save from INIT.SAV in which the town map can be opened with all ten places unlocked (Step 84): same game state as INIT.SAV
(chapter 0, scene 0), story variable 2 = 0x3FF (every place unlocked), variable 3 = 0 (no chapter change) and variable 4 = 0 (no scene shift), slot name 'MAPA'.
Format: re/tools/floppy_sav.py (30 name bytes, 30 block bytes, 3,900 state bytes each XOR (5 * (i + 1)) & 0xFF). Story variable n is the word at state offset
(0x30EE - 0x23B2) + 2 n. Usage: python3 -I re/tools/make_floppy_map_save.py <INIT.SAV> <out CTU0.SAV>"""
import struct, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import floppy_sav

src, out = sys.argv[1], sys.argv[2]
name, block, st = floppy_sav.decode(open(src, 'rb').read())
st = bytearray(st); base = 0x30EE - 0x23B2
for n, v in ((2, 0x3FF), (3, 0), (4, 0)): struct.pack_into('<H', st, base + 2 * n, v)
data = b'MAPA'.ljust(30, b'\0') + block + bytes(b ^ ((5 * (i + 1)) & 0xFF) for i, b in enumerate(st))
assert len(data) == 3960
open(out, 'wb').write(data)
n2, b2, s2 = floppy_sav.decode(open(out, 'rb').read())
print('written', out, 'name', n2, 'chapter', struct.unpack_from('<h', s2, 4)[0], 'scene', struct.unpack_from('<h', s2, 0x0A)[0], 'vars 2..4', [struct.unpack_from('<H', s2, base + 2 * n)[0] for n in (2, 3, 4)])

#!/usr/bin/env python3
"""An original CD save in the ladder shop (chapter 1 scene 4) whose state the ORIGINAL builds itself: the real game is run from a cold start in Unicorn (corun rig); at
tick 20 the story variables and item flags of a ScummVM save are written into its data segment and "next chapter 1, scene 4" is set, so the game does its own scene
change. Some ticks later the state block DS:2DEE..3D2B is written in the save-file layout.
Usage: re/.venv/bin/python re/tools/make_shop_save_emu.py <comet-cd-xx.nnn> <out CTUn.SAV> (must not exist) [name=LADDER] [scene=4] [select=<item>] [items=i:v,...] [vars=i:v,...]
(chapter 1; `vars` indices without the 1000; Step 182: any scene of chapter 1, with item flags and variables forced)."""
import gzip, struct, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'corun'))
import corun_orig as O
import corun_rig as C
from unicorn import UC_HOOK_CODE

engine, out = sys.argv[1], sys.argv[2]
opt = dict(a.split('=', 1) for a in sys.argv[3:])
e = bytearray(gzip.open(engine).read())
for key, base_ in (('items', -1024), ('vars', -512)):
    for pair in filter(None, opt.get(key, '').split(',')):
        i, v = (int(x) for x in pair.split(':'))
        struct.pack_into('<h', e, len(e) + base_ + 2 * i, v)
e = bytes(e)
flags, got = {'poked': False, 'frames': 0}, {}

def setup(c, uc, rig, rd):
    base = C.DS * 16
    def present(u, a, s, x):
        if not flags['poked'] and rd(0x2E1A) >= 20:
            flags['poked'] = True
            items = struct.unpack('<256H', e[-1024:-512])
            uc.mem_write(base + 0x392A, e[-1024:-512])
            uc.mem_write(base + 0x3B2A, e[-512:])
            for off, v in ((0x2DFE, sum(1 for i in items if i == 1)), (0x2E28, 0), (0x2DF4, 1), (0x2DFA, int(opt.get('scene', 4)))):
                uc.mem_write(base + off, struct.pack('<H', v))
        elif flags['poked']:
            flags['frames'] += 1
            if flags['frames'] == 40:
                got['state'] = bytes(uc.mem_read(base + 0x2DEE, 3902))
                got['block'] = bytes(uc.mem_read(base + 0x55C, 30))
                uc.emu_stop()
    uc.hook_add(UC_HOOK_CODE, present, begin=0x2546 * 16 + 0x109, end=0x2546 * 16 + 0x109)

O.run(400, setup=setup)
st = bytearray(got['state'])
block = bytearray(got['block'])
if 'select' in opt: struct.pack_into('<h', block, 2, int(opt['select']))		# DS:55E, the selected item
block = bytes(block)
data = b'NED\0' + opt.get('name', 'LADDER').encode().ljust(30, b'\0') + block + bytes(v ^ ((5 * (i + 1)) & 0xFF) for i, v in enumerate(st))
assert len(data) == 3966
open(out, 'xb').write(data)
w = lambda o: struct.unpack_from('<h', st, o)[0]
print('chapter', w(2), w(4), w(6), 'scene', w(8), w(0xA), w(0xC), 'scripts', w(0x14), 'lock', w(0x3A))
a = st[0x66:0x9A]
print('hero x y mode state dir', struct.unpack_from('<5h', a, 0), 'slot', a[0xB], 'life', struct.unpack_from('<h', a, 0x1A)[0], 'box', a[0x15], a[0x16])
for i in range(20):
    r = st[0x498 + 6 * i:0x498 + 6 * i + 6]
    if any(r[2:]): print('res slot', i, 'kind', r[0], 'file', r[1])

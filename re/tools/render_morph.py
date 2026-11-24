#!/usr/bin/env python3
"""Render an interpolation sequence of one real shape (factor values side by side) into <out>/morph_<file>_<frame>.png.
Usage: re/.venv/bin/python re/tools/render_morph.py <SHADOWCD/SHADOW dir> <out dir> [FILE.VA2 frameA frameB]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R, pakdec
from emu_raster import Screen
from PIL import Image

root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); R.EXE_PATH = root.parent / 'SHADOW.EXE'
want, fa, fb = (sys.argv[3], int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else ('SEAGULLS.VA2', 0, 1)
r = (root / 'RES.PAK').read_bytes(); pal = None
for i, off, disc, usize, typ, flags, nm, ds in pakdec.entries(r):
    if i == 5: pal = r[ds:ds + disc]
data = None
for f in sorted(root.glob('*.PAK')):
    d0 = f.read_bytes()
    for i, off, disc, usize, typ, fl, name, ds in pakdec.entries(d0):
        if name[2:].split(b'\0')[0].decode().upper() == want:
            data = d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](fl))[0]; break
    if data: break
spr = R.Sprite(data); factors = (0, 64, 128, 192, 255); tiles = []
for fct in factors:
    s = Screen(); s.px[:] = bytes([1]) * len(s.px); R.draw_interpolated(s, spr, fa, fb, fct, -180, 190)
    rgb = bytearray()
    for v in s.px: rgb += bytes(pal[3 * v:3 * v + 3])
    tiles.append(Image.frombytes('RGB', (320, 200), bytes(rgb)).crop((40, 50, 240, 170)))
sheet = Image.new('RGB', (200 * len(tiles), 120))
for k, t in enumerate(tiles): sheet.paste(t, (200 * k, 0))
p = out / f'morph_{want[:-4]}_{fa}_{fb}.png'; sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(p); print('wrote', p, 'factors', factors)

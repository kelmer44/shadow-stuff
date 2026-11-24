#!/usr/bin/env python3
"""Render a full-screen .RAW background (64,000 bytes of palette indices, 320x200) with one of the four RES.PAK palettes, optionally with a VA2 sprite on top.
Palette path = what the game does: file byte >> 2 into the 6-bit DAC (2546:01ad, verified in tools/emu_palette.py); we show the DAC value on a 24-bit screen
with the usual expansion v6 -> (v6 << 2) | (v6 >> 4).
Usage: re/.venv/bin/python re/tools/render_scene.py <SHADOWCD/SHADOW dir> <out dir> sheet            contact sheet: first RAW of every D0n.PAK under the four palettes
       re/.venv/bin/python re/tools/render_scene.py <SHADOWCD/SHADOW dir> <out dir> composite     F00 beach + walking sprite
       re/.venv/bin/python re/tools/render_scene.py <SHADOWCD/SHADOW dir> <out dir> one <PAK> <index> <PAL name>
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R
from PIL import Image

PALS = {'CTU': 5, 'FLASHBAK': 6, 'CDINTRO': 7, 'PALI0': 8}


def dac(file_pal):
    """file bytes (0..255) -> 6-bit DAC (>> 2, as 2546:01ad does) -> 8-bit display values."""
    v6 = [b >> 2 for b in file_pal]
    return bytes((v << 2) | (v >> 4) for v in v6)


def palettes(root):
    return {n: dac(R.load_entry(root / 'RES.PAK', i)[1]) for n, i in PALS.items()}


def image(px, pal):
    rgb = bytearray()
    for v in px: rgb += pal[3 * v:3 * v + 3]
    return Image.frombytes('RGB', (320, 200), bytes(rgb))


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    R.EXE_PATH = root.parent / 'SHADOW.EXE'; pals = palettes(root)
    if sys.argv[3] == 'sheet':
        names = list(pals); sheet = Image.new('RGB', (len(names) * 322 + 2, 10 * 202 + 2), (40, 40, 40))
        for k in range(10):
            name, data = R.load_entry(root / f'D0{k}.PAK', 0); assert len(data) == 64000
            for j, pn in enumerate(names): sheet.paste(image(data, pals[pn]), (2 + j * 322, 2 + k * 202))
            print(f'D0{k}.PAK #0 {name}')
        sheet.save(out / 'raw_palette_sheet.png'); print('columns:', names)
    else:
        pak, idx, pn = sys.argv[4], int(sys.argv[5]), sys.argv[6]
        name, data = R.load_entry(root / pak, idx); image(data, pals[pn]).resize((960, 600), Image.NEAREST).save(out / f'{name}_{pn}.png'); print('wrote', name, pn)


if __name__ == '__main__' and sys.argv[3:4] != ['composite']:
    main()


def composite(root, out):
    """Background D00.PAK F00.RAW + CTU palette, then frames of the walking sprite RES.PAK #2 (MARCHE0.VA2) drawn with our own renderer on top."""
    from emu_raster import Screen
    R.EXE_PATH = root.parent / 'SHADOW.EXE'; pals = palettes(root)
    _, bg = R.load_entry(root / 'D00.PAK', 0); _, va2 = R.load_entry(root / 'RES.PAK', 2)
    spr = R.Sprite(va2); s = Screen(); s.px[:] = bg
    n = len(spr.elements); xs = [40 + 36 * k for k in range(min(n, 8))]
    for k, x in enumerate(xs): R.draw_element(s, spr, k, x, 150)
    image(bytes(s.px), pals['CTU']).resize((960, 600), Image.NEAREST).save(out / 'composite_F00_marche0_CTU.png')
    print('elements in MARCHE0.VA2:', n, '-> wrote composite_F00_marche0_CTU.png; unsupported features hit:', spr.unsupported or 'none')


if __name__ == '__main__' and sys.argv[3:4] == ['composite']:
    composite(Path(sys.argv[1]), Path(sys.argv[2]))

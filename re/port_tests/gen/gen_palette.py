#!/usr/bin/env python3
"""Case generator for kind=palette (harness H2, rows P018 / P019 of re/PORT_WORKLIST.md, CD and floppy): the palette arithmetic of Screen.
Original: the REAL routines in Unicorn (tools/emu_palette.py rig, SHADOWCD/SHADOW.EXE):
  red    2004:0415 tint, level 0..16, random 256-colour palettes (and edge palettes: all 0, all 255, one channel at 255)
  scale  2073:000e scale_palette, level 0..255 (the brightness and the fades)
  vga    2546:01ad set_dac: the DAC keeps `byte >> 2` (6 bits); the screen shows the standard VGA expansion (v << 2) | (v >> 4) of it, expected from the real
         routine's port writes plus that expansion
Engine: Screen::buildRedPalette, Screen::buildPalette, Screen::vgaPalette.
Run with the project venv:  re/.venv/bin/python gen/gen_palette.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_palette as EP

EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'


def pals(rnd, n):
    edge = [bytes(768), bytes([255]) * 768, bytes([255, 0, 0] * 256), bytes([0, 255, 0] * 256), bytes([0, 0, 255] * 256), bytes([200, 10, 10] * 256), bytes([255, 255, 255] * 255 + [0, 0, 0])]
    for e in edge: yield e
    for _ in range(n): yield bytes(rnd.choice([0, 255, rnd.randrange(256)]) if rnd.random() < .15 else rnd.randrange(256) for _ in range(768))


def main():
    r = EP.Ports(EXE); rnd = random.Random(1993); w = CaseWriter('palette'); n = 0
    for tab in pals(rnd, 150):
        for L in rnd.sample(range(17), 4) + [0, 16]:
            r.put(EP.SRC, tab); r.put(EP.DST, bytes(768)); r.call(0x2004, 0x0415, (0, EP.SRC, 0, EP.DST, L))
            w.add(f'palette:red:{n}', 'palette', None, group='red', sub='red', level=L, pal=tab.hex(), exp=r.get(EP.DST, 768).hex()); n += 1
    for tab in pals(rnd, 60):
        for L in rnd.sample(range(256), 3) + [0, 255]:
            r.put(EP.SRC, tab); r.put(EP.DST, bytes([0xEE]) * 800); r.call(0x2073, 0x000E, (0, EP.SRC, 0, EP.DST, L, 256))
            w.add(f'palette:scale:{n}', 'palette', None, group='scale', sub='scale', level=L, pal=tab.hex(), exp=r.get(EP.DST, 768).hex()); n += 1
    for tab in pals(rnd, 60):
        r.put(EP.SRC, tab); r.reset(); r.call(0x2546, 0x01AD, (0, EP.SRC, 0, 256))
        v6 = [v for (p, v, s) in r.out if p == 0x3C9]; assert len(v6) == 768
        w.add(f'palette:vga:{n}', 'palette', None, group='vga', sub='vga', level=0, pal=tab.hex(), exp=bytes((v << 2) | (v >> 4) for v in v6).hex()); n += 1
    p = w.close(); print(f'{w.n} palette cases written to {p}')


if __name__ == '__main__':
    main()

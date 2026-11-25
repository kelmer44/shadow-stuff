#!/usr/bin/env python3
"""Render real dialogue lines with the game's own font, text layout and speech frame (Python models verified in emu_text.py) on real backgrounds.

Usage: re/.venv/bin/python re/tools/render_text.py <out dir>
Writes (ignored by git, game art): font_sheet.png (every glyph of CTU.PFN), speech_*.png (bubble + text on a D0n background, CTU.PAL),
and prints which strings were used.
Palette: CTU.PAL, file byte >> 2 into the DAC (see contracts/palette.md). Text colour: actor byte +0x1C (script op 0x45), here a few real values from the scripts.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R
import render_scene as RS
import emu_text as T
import text_cc4 as TX
from emu_raster import Screen
from PIL import Image

ROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
ROW = [y * 320 for y in range(200)]


def to_png(px, pal, path, scale=3):
    RS.image(px[:64000], pal).resize((960 if scale == 3 else 320 * scale, 600 if scale == 3 else 200 * scale), Image.NEAREST).save(path)


def bubble(model, spr, s, cx, y, colour, pitch=8, pad=4, speed=1):
    """1b34:0b52 as far as it draws: measure (0483), frame (0563) around the text, then the lines centred on cx + 1 (03c2, mode 0)."""
    m = T.finish_measure(model.measure(s, speed), speed, pitch)
    half, height = m['half'], m['height']
    screen = Screen(); screen.px[:] = model.scr[:64000]
    for e, x, yy in T.model_box(cx - (half + pad), y - pad, cx + half + pad, y + height):
        R.draw_element(screen, spr, e, x, yy)
    model.scr[:64000] = screen.px
    model.block(s, cx + 1, y, colour, 0, ROW, pitch)
    return m


def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    R.EXE_PATH = ROOT.parent / 'SHADOW.EXE'
    pal = RS.palettes(ROOT)['CTU']
    font = T.Font(T.load_font())
    _, bulle = R.load_entry(ROOT / 'RES.PAK', 1); spr = R.Sprite(bulle)
    # 1. font sheet: chars 0x20..0xFE, 32 per row, every glyph in a 10-pixel cell grid
    m = T.Model(font); m.scr[:64000] = bytes([0]) * 64000
    for c in range(0x20, 0xFF):
        k = c - 0x20; x = 4 + (k % 26) * 12; y = 4 + (k // 26) * 21
        m.set_font(29); m.draw(x, y, bytes([c, 0]), ROW)
        m.set_font(47); m.draw(x, y + 10, ('%02X' % c).encode() + b'\0', ROW)
    to_png(m.scr, pal, out / 'font_sheet.png')
    # 2. dialogue
    langs = {n: TX.LangFile((ROOT / f'{n}.CC4').read_bytes()) for n in 'EDIS'}
    jobs = [  # (language, table, id, background pak, entry, cx, y, colour)
        ('E', 3, 0, 'D00.PAK', 0, 160, 40, 29),
        ('E', 3, 5, 'D00.PAK', 0, 90, 60, 202),
        ('E', 5, 0, 'D01.PAK', 0, 170, 36, 28),
        ('S', 3, 0, 'D00.PAK', 0, 160, 40, 29),
        ('S', 5, 10, 'D02.PAK', 0, 120, 70, 170),
        ('D', 3, 3, 'D00.PAK', 0, 170, 30, 21),
        ('D', 4, 1, 'D01.PAK', 0, 150, 50, 195),
        ('I', 3, 3, 'D00.PAK', 0, 150, 40, 202),
    ]
    for lang, tab, i, pak, ent, cx, y, col in jobs:
        s = langs[lang].tables[tab][i]
        name, bg = R.load_entry(ROOT / pak, ent)
        m = T.Model(font); m.scr[:64000] = bg
        text = s[1:]                                            # the game passes a pointer just after the leading '*' (18dd:1d03)
        info = bubble(m, spr, text, cx, y, col)
        fn = out / f'speech_{lang}_{tab}_{i}_{name}.png'
        to_png(m.scr, pal, fn)
        print(f'{fn.name}: {lang} table {tab} id {i}: {s[1:-2].replace(chr(0).encode(), b" / ").decode("cp437")}   (frame half-width {info["half"]}, height {info["height"]}, duration {info["dur"]})')


if __name__ == '__main__':
    main()

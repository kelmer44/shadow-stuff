#!/usr/bin/env python3
"""Scene assembly as the game does it (1b34:159a): background RAW (entry 2n of D0x.PAK) + element 0 of the paired VA2 (entry 2n+1) drawn at (0,0) with the
vector renderer, then (optional) sprites. Usage: re/.venv/bin/python re/tools/render_layers.py <SHADOW dir> <out dir> <D0x.PAK> <pair n>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R, render_scene as S
from emu_raster import Screen
from PIL import Image


def build(root, pak, n, pals=None, overlay=True):
    R.EXE_PATH = root.parent / 'SHADOW.EXE'
    nm, bg = R.load_entry(root / pak, 2 * n); nm2, va = R.load_entry(root / pak, 2 * n + 1)
    s = Screen(); s.px[:] = bg; before = bytes(s.px)
    spr = R.Sprite(va); drawn = False
    if overlay and spr.elements and spr.elements[0] is not None:
        try:
            R.draw_element(s, spr, 0, 0, 0); drawn = True
        except Exception as e: print('overlay failed', e)
    return nm, nm2, before, bytes(s.px), spr, drawn


if __name__ == '__main__':
    root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    pals = S.palettes(root)
    nm, nm2, before, after, spr, drawn = build(root, sys.argv[3], int(sys.argv[4]))
    print(nm, nm2, 'elements', len(spr.elements), 'drawn', drawn, 'pixels changed', sum(a != b for a, b in zip(before, after)), 'zero-pixels before/after', before.count(0), after.count(0))
    w = Image.new('RGB', (640, 200))
    w.paste(S.image(before, pals['CTU']), (0, 0)); w.paste(S.image(after, pals['CTU']), (320, 0))
    w.resize((1280, 400), Image.NEAREST).save(out / f'layers_{nm[:-4]}.png')


def scene(root, out, pak='D00.PAK', n=0, actors=(), name=None):
    """Whole scene the way the game does it each frame: bg+baked overlay, then the depth-ordered list (actors = [(x, y, element)] of MARCHE0.VA2)."""
    import emu_scene as E
    R.EXE_PATH = root.parent / 'SHADOW.EXE'
    nm, _, before, baked, spr, _ = build(root, pak, n)
    _, va = R.load_entry(root / pak, 2 * n + 1); _, ad = R.load_entry(root / 'RES.PAK', 2)
    cmds = E.overlay_cmds(va); lst = E.model_seed(cmds)
    for a, (x, y, el) in enumerate(actors): lst = E.model_insert(lst, y, a)
    # actor elements are drawn by index directly: put them into a fake 'anim' by using R.draw_element (same as the real 0f9c does after the anim lookup)
    s = Screen(); s.px[:] = baked; ospr = R.Sprite(va); aspr = R.Sprite(ad); k = 0
    for key, val in lst:
        if val & 0xF0 == 0: x, y, el = actors[val & 15]; R.draw_element(s, aspr, el, x, y)
        else:
            t, idx, x, y = cmds[k]; k += 1
            (R.draw_bitmap(s, ospr, idx, x, y) if t == 1 else R.draw_element(s, ospr, idx, x, y))
    pals = S.palettes(root)
    w = Image.new('RGB', (640, 200)); w.paste(S.image(before, pals['CTU']), (0, 0)); w.paste(S.image(bytes(s.px), pals['CTU']), (320, 0))
    w.resize((1280, 400), Image.NEAREST).save(out / (name or f'scene_{nm[:-4]}.png')); print('list', lst, 'cmds', cmds)

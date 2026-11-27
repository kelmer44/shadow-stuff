#!/usr/bin/env python3
"""A picture of what the fill-rectangle fix changes on real data: frames 42 and 43 of the journal book's page-turn animation (ICONE.VA2, RES.PAK entry 3), the two
elements that contain rectangle commands of zero width. Drawn with our renderer tools/render_va2.py (identical to the original's draw code on all 615 CD files,
contracts/207c_drawing.md): ORIGINAL = the original's strict fill rule (nothing for a rectangle of zero width or height); OLD ENGINE = the same drawing with the old
engine's fill rule (a rectangle of zero width or height is filled as a line / point); the third panel marks the pixels that differ (red). Needs the project venv with Pillow.
  re/.venv/bin/python gen/gen_rectpic.py <SHADOWCD/SHADOW dir>   -> re/renders/rect_fix.png"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import pakdec, render_va2 as R
from PIL import Image


class OldFillScreen(R.Screen):
    def fill_rect(self, xa, ya, xb, yb, c):                    # the committed engine: sort, then fill inclusive, whatever the size
        x1, y1, x2, y2 = self.clip
        xa = max(xa, x1); xb = min(xb, x2); ya = max(ya, y1); yb = min(yb, y2)
        if xb >= xa and yb >= ya:
            for y in range(ya, yb + 1):
                for x in range(xa, xb + 1): self.px[y * R.W + x] = c & 255


def main(root):
    root = Path(root); R.EXE_PATH = root.parent / 'SHADOW.EXE'
    BG, RED, S, gap = (22, 24, 34), (255, 60, 60), 14, 16
    # the real elements that hold rectangle commands of zero width or height and show the most pixels: (pak, entry, element, crop around the pixels, label)
    cases = [('A04.PAK', 20, 13, (28, 112, 64, 132)), ('A00.PAK', 56, 13, (255, 168, 291, 188))]
    def pal_of(root):
        r = (root / 'RES.PAK').read_bytes()
        for i, off, disc, usize, typ, flags, nm, ds in pakdec.entries(r):
            if i == 5: return r[ds:ds + disc]
    pal = pal_of(root); rows = []; info = []
    for pak, idx, el, crop in cases:
        name, data = R.load_entry(root / pak, idx); spr = R.Sprite(data)
        orig = R.Screen(); R.draw_element(orig, spr, el, 0, 0); old = OldFillScreen(); R.draw_element(old, spr, el, 0, 0)
        diff = [1 if orig.px[i] != old.px[i] else 0 for i in range(R.W * R.H)]
        info.append((name, el, sum(diff)))
        def image(px, mark=False):
            im = Image.new('RGB', (crop[2] - crop[0], crop[3] - crop[1]), BG)
            for y in range(crop[1], crop[3]):
                for x in range(crop[0], crop[2]):
                    v = px[y * R.W + x]
                    if v: im.putpixel((x - crop[0], y - crop[1]), tuple(pal[3 * v:3 * v + 3]))
                    if mark and diff[y * R.W + x]: im.putpixel((x - crop[0], y - crop[1]), RED)
            return im.resize((im.width * S, im.height * S), Image.NEAREST)
        rows.append((image(orig.px), image(old.px), image(old.px, True)))
    w, h = rows[0][0].size
    out = Image.new('RGB', (3 * w + 4 * gap, 2 * h + gap), (0, 0, 0))
    for ri, row in enumerate(rows):
        for ci, im in enumerate(row): out.paste(im, (ci * (w + gap) + gap, ri * (h + gap)))
    dest = Path(__file__).resolve().parents[2] / 'renders'; dest.mkdir(exist_ok=True); out.save(dest / 'rect_fix.png')
    print('pixels that differ:', info)

if __name__ == '__main__':
    main(sys.argv[1])

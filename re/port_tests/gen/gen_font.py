#!/usr/bin/env python3
"""Case generator for kind=font (row P004, harness H1): the engine's FontResource::drawText on real game strings at positions inside the
320x200 screen and across each edge.
Font = RES.PAK entry 0 of the CD (CTU.PFN, 1,120 bytes). Strings = lines of the real language files (E, D, I, S, T .CC4 of the CD) that the
font can draw. Positions: `inside` (whole text on the screen), `left`, `right`, `top`, `bottom` (the text crosses that edge), `corner`
(two edges) and `outside` (nothing visible, extreme positions).
Expected screen:
  inside     what the ORIGINAL routine 2529:0014 draws, run in Unicorn (tools/emu_text.py RealText, SS == DS, 64 KB screen segment); the same
             cases also check that the ideal model below equals the original, so the model can serve the edge groups (the original has no
             clipping: past an edge it writes into the neighbouring row or outside the 64,000 bytes, which is not behaviour to copy).
  other      the ideal drawing (every set bit of every glyph at (x+col, y+row)) clipped to the screen rectangle.
Stored sparse like kind=draw (u32 = offset << 8 | value).
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_font.py <SHADOW.EXE> [cases]
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, BUILD
import emu_text as T
import text_cc4

W, H = 320, 200


def ideal(font, s, x, y, col):
    """{offset: colour} of every pixel the text sets, clipped to the screen; no wrap, no clipping window."""
    out = {}
    for c in s:
        if c == 0: break
        e = font.entry(c); w = e >> 12; off = e & 0xFFF
        if w == 0: x += 3; continue
        for r in range(font.height):
            for k in range(w):
                bit = off + k
                if font.d[font.base + (bit >> 3) + r * font.stride] & (0x80 >> (bit & 7)):
                    px, py = x + k, y + r
                    if 0 <= px < W and 0 <= py < H: out[py * W + px] = col
        x += w + 1
    return out


def sparse(d):
    return b''.join(struct.pack('<I', (o << 8) | v) for o, v in sorted(d.items()))


def strings(font):
    cd = text_cc4.CD; out = []
    for name in ('E', 'D', 'I', 'S', 'T'):
        lf = text_cc4.LangFile((cd / f'{name}.CC4').read_bytes())
        for t in lf.tables:
            for s in t:
                if not text_cc4.clean(s): continue
                for line in text_cc4.lines_of(s):
                    if 2 <= len(line) <= 70 and all(font.entry(c) is not None and font.entry(c) >> 12 or c == 0x20 for c in line) \
                            and all(font.entry(c) is not None for c in line):
                        out.append(line)
    return out


def main(exe, ncases):
    rnd = random.Random(2026); fd = T.load_font(); font = T.Font(fd)
    (BUILD / 'cases').mkdir(parents=True, exist_ok=True); (BUILD / 'cases' / 'font.pfn').write_bytes(fd)
    lines = strings(font); rnd.shuffle(lines)
    real = T.RealText(exe); real.load(fd)
    model = T.Model(font); h = font.height
    w = CaseWriter('font'); groups = ('inside', 'left', 'right', 'top', 'bottom', 'corner', 'outside')
    bad_model = 0; n = 0; li = 0
    while n < ncases and li < len(lines):
        s = lines[li]; li += 1
        width = model.width(s)
        if width > 300: continue
        g = groups[n % len(groups)]; col = rnd.randrange(1, 256)
        if g == 'inside': x = rnd.randrange(0, W - width + 1); y = rnd.randrange(0, H - h + 1)
        elif g == 'left': x = rnd.randrange(-width + 2, 0); y = rnd.randrange(0, H - h + 1)
        elif g == 'right': x = rnd.randrange(W - width + 1, W - 1); y = rnd.randrange(0, H - h + 1)
        elif g == 'top': x = rnd.randrange(0, W - width + 1); y = rnd.randrange(-h + 2, 0)
        elif g == 'bottom': x = rnd.randrange(0, W - width + 1); y = rnd.randrange(H - h + 1, H - 1)
        elif g == 'corner':
            x = rnd.choice((rnd.randrange(-width + 2, 0), rnd.randrange(W - width + 1, W - 1)))
            y = rnd.choice((rnd.randrange(-h + 2, 0), rnd.randrange(H - h + 1, H - 1)))
        else: x, y = rnd.choice((-150, 330, 500, -width - 40)), rnd.choice((-30, 210, 260, 40))
        exp = ideal(font, s, x, y, col)
        if g == 'inside':
            real.clear(); real.put(s + b'\0'); real.call(0x2529, 0x011F, (0, T.FONT_SEG, col))
            real.call(0x2529, 0x0014, (x, y, 0, T.SCR_SEG, 0, T.STR_SEG))
            scr = real.screen64()
            orig = {i: v for i, v in enumerate(scr[:W * H]) if v}
            if orig != exp or any(scr[W * H:]): bad_model += 1; print('ideal model != original for', s, x, y)
            exp = orig
        w.add(f'font:{g}:{n}', 'font', sparse(exp), group=g, x=x, y=y, colour=col, text=s.hex(), font=str(BUILD / 'cases' / 'font.pfn'), pix=len(exp))
        n += 1
    p = w.close()
    if bad_model: sys.exit(f'{bad_model} cases where the ideal model differs from the original routine: the edge expectations cannot be trusted')
    print(f'{w.n} font cases written to {p} (ideal model == original routine on all `inside` cases)')


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3000)

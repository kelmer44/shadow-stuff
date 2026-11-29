#!/usr/bin/env python3
"""Case generator for kind=draw (rows P012-P014 and the primitives behind P005, harness H1).
Each case is one call of a rasteriser primitive on an empty 320x200 screen. Expected screen = the ORIGINAL routine of SHADOW.EXE run in
Unicorn (tools/emu_raster.py `Real`, same set-up as the video init leaves: SS == DS, clip window in DS:0192..0198), stored sparse
(only the non-zero pixels: u32 = offset << 8 | value, little endian). Cases where the Python model of the polygon routine sees rows the
original leaves stale are dropped, as emu_raster.py does.
Plus an `edge` group (pixel, horizontal line, fill rectangle exactly at and one pixel outside the window edges). Two groups per primitive: `full` = clip window is the whole screen, `win` = a random smaller window (the engine's primitives other than the
polygon ignore a window, so `win` shows where it matters).
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_draw.py <SHADOW.EXE> [rounds]
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from emu_raster import Real, Screen, convex, W, H

def ideal_poly(P, colour):
    """The polygon fill with NO clipping stage: edge tables (same walk as tools/emu_raster.py Screen.poly and the engine) then one scanline per row,
    pixels outside the 320x200 screen dropped. Rows that only one edge reaches draw nothing. Used for polygons given to the engine with a clip
    window larger than the screen, where the original and the engine both index their 200-entry tables with the raw y."""
    ys = [p[1] for p in P]; miny, maxy = min(ys), max(ys)
    out = {}
    if maxy == miny: return out
    Pc = list(P) + [P[0]]; A, B = {}, {}; cur, oth = A, B
    for i in range(len(P)):
        (xa, ya), (xb, yb) = Pc[i], Pc[i + 1]
        if yb == ya: continue
        if ya == miny or ya == maxy: cur, oth = oth, cur
        if xa < xb: (xl, yl), (xr, yr) = (xa, ya), (xb, yb)
        else: (xl, yl), (xr, yr) = (xb, yb), (xa, ya)
        dy = abs(yr - yl); dxa = xr - xl; step = 1 if yl < yr else -1
        cur[yl] = xl; err = dy >> 1; x = xl; y = yl
        for _ in range(dy):
            err += dxa
            while err >= dy: err -= dy; x += 1
            y += step; cur[y] = x
    for y in range(miny, maxy + 1):
        a, b = cur.get(y), oth.get(y)
        if a is None or b is None or not (0 <= y < H): continue
        for x in range(max(min(a, b), 0), min(max(a, b), W - 1) + 1): out[y * W + x] = colour
    return out


def sparse(px):
    return b''.join(struct.pack('<I', (i << 8) | v) for i, v in enumerate(px) if v)

def main(exe, rounds):
    rnd = random.Random(1993); real = Real(exe); w = CaseWriter('draw')
    counts = {}
    for n in range(rounds):
        group = 'full' if n % 3 == 0 else 'win'
        if group == 'full': clip = (0, 0, 319, 199)
        else:
            a, b = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); c, d = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200))); clip = (a, c, b, d)
        co = lambda: (rnd.randrange(-40, 360), rnd.randrange(-40, 240))
        colour = rnd.randrange(1, 256)
        for prim in ('plot', 'hline', 'line', 'fillrect', 'outline', 'poly_convex', 'poly_any'):
            real.setup(clip); m = Screen(); m.clip = clip
            (x1, y1), (x2, y2) = co(), co(); pts = ''
            if prim == 'plot':
                real.run(0x250A, 0x00C2, (colour,)); real.run(0x250A, 0x000D, (x1, y1))
            elif prim == 'hline':
                x1, x2 = sorted((x1, x2)); real.run(0x24D5, 0x023E, (x1, y1, x2, colour))
            elif prim == 'line':
                real.run(0x24D5, 0x000A, (x1, y1, x2, y2, colour))
            elif prim == 'fillrect':
                x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2))      # the rectangle command (207c:0780) sorts the corners before it calls the primitive
                real.run(0x24FF, 0x002A, (x1, y1, x2, y2, colour))
            elif prim == 'outline':
                x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2)); real.run(0x2524, 0x000E, (x1, y1, x2, y2, colour))
            else:
                P = convex(rnd) if prim == 'poly_convex' else [(rnd.randrange(-40, 360), rnd.randrange(-40, 240)) for _ in range(rnd.randrange(3, 8))]
                real.uc.mem_write(0x7000 * 16, b''.join(struct.pack('<hh', *p) for p in P))
                real.run(0x1FC3, 0x000A, (0, 0, 0, 0x7000, len(P), colour))
                try: m.poly(P, 0, 0, colour)
                except KeyError: counts['dropped'] = counts.get('dropped', 0) + 1; continue
                pts = ';'.join(f'{x}:{y}' for x, y in P)
            exp = sparse(real.screen())
            w.add(f'{prim}:{group}:{n}', 'draw', exp, prim=prim, group=group, cx1=clip[0], cy1=clip[1], cx2=clip[2], cy2=clip[3],
                  x1=x1, y1=y1, x2=x2, y2=y2, colour=colour, pts=pts or '-')
    # boundary cases: points, horizontal lines and rectangles exactly at and one pixel outside the edges of a random window (random positions almost never hit these)
    for n in range(150):
        a, b = sorted((rnd.randrange(2, 318), rnd.randrange(2, 318))); c, d = sorted((rnd.randrange(2, 198), rnd.randrange(2, 198)))
        if b - a < 3 or d - c < 3: continue
        clip = (a, c, b, d); colour = rnd.randrange(1, 256)
        mx, my = rnd.randrange(a, b + 1), rnd.randrange(c, d + 1)
        jobs = [('plot', rnd.choice((a - 1, a, b, b + 1)), my, 0, 0), ('plot', mx, rnd.choice((c - 1, c, d, d + 1)), 0, 0),
                ('hline', rnd.choice((a - 3, a - 1, a, a + 1)), rnd.choice((c - 1, c, d, d + 1, my)), rnd.choice((b - 1, b, b + 1, b + 3)), 0),
                ('fillrect', rnd.choice((a - 2, a - 1, a, b - 1, b)), rnd.choice((c - 2, c - 1, c, d - 1, d)), rnd.choice((a, a + 1, b, b + 1, b + 2)), rnd.choice((c, c + 1, d, d + 1, d + 2)))]
        for k, (prim, x1, y1, x2, y2) in enumerate(jobs):
            real.setup(clip)
            if prim == 'plot': real.run(0x250A, 0x00C2, (colour,)); real.run(0x250A, 0x000D, (x1, y1))
            elif prim == 'hline': real.run(0x24D5, 0x023E, (x1, y1, x2, colour))
            else:
                x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2)); real.run(0x24FF, 0x002A, (x1, y1, x2, y2, colour))
            w.add(f'{prim}:edge:{n}:{k}', 'draw', sparse(real.screen()), prim=prim, group='edge', cx1=clip[0], cy1=clip[1], cx2=clip[2], cy2=clip[3],
                  x1=x1, y1=y1, x2=x2, y2=y2, colour=colour, pts='-')
    # small polygons (2 to 4 points) with vertices on and just outside the edges of a small window (P093, Step 101): clipping can leave a polygon that is flat
    # on one row, which the original does not draw. A generator of its own, so the groups above and below keep their cases.
    srnd = random.Random(93); sn = 0
    while sn < 1500:
        clip = (srnd.randrange(0, 40), srnd.randrange(0, 40), srnd.randrange(60, 120), srnd.randrange(60, 120))
        P = [(srnd.choice((clip[0], clip[2], clip[0] - 3, clip[2] + 3, srnd.randrange(-15, 130))), srnd.choice((clip[1], clip[3], clip[1] - 3, clip[3] + 3, srnd.randrange(-15, 130))))
             for _ in range(srnd.choice((2, 3, 3, 4)))]
        colour = srnd.randrange(1, 256)
        real.setup(clip); real.uc.mem_write(0x7000 * 16, b''.join(struct.pack('<hh', *p) for p in P))
        real.run(0x1FC3, 0x000A, (0, 0, 0, 0x7000, len(P), colour))
        m = Screen(); m.clip = clip
        try: m.poly(P, 0, 0, colour)
        except KeyError: counts['dropped'] = counts.get('dropped', 0) + 1; continue
        w.add(f'poly_small:small:{sn}', 'draw', sparse(real.screen()), prim='poly_any', group='small', cx1=clip[0], cy1=clip[1], cx2=clip[2], cy2=clip[3],
              x1=0, y1=0, x2=0, y2=0, colour=colour, pts=';'.join(f'{x}:{y}' for x, y in P)); sn += 1
    # polygons handed to the engine with a clip window much larger than the screen (-200..519 x -200..399): vertices off the screen are not
    # clipped away, so the edge tables are indexed with raw y values. No original run (it overflows its own table the same way); expected = ideal_poly.
    for n in range(150):
        P = [(rnd.randrange(-150, 470), rnd.randrange(-150, 350)) for _ in range(rnd.randrange(3, 8))]; colour = rnd.randrange(1, 256)
        exp = ideal_poly(P, colour)
        w.add(f'poly_big:big:{n}', 'draw', b''.join(struct.pack('<I', (o << 8) | v) for o, v in sorted(exp.items())),
              prim='poly_big', group='big', cx1=-200, cy1=-200, cx2=519, cy2=399, x1=0, y1=0, x2=0, y2=0, colour=colour,
              pts=';'.join(f'{x}:{y}' for x, y in P))
    p = w.close()
    print(f'{w.n} draw cases written to {p} ({counts.get("dropped", 0)} polygon cases dropped: stale rows in the original)')

if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 300)

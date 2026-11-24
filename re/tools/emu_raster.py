#!/usr/bin/env python3
"""Run the game's rasteriser primitives in Unicorn on a 320x200 work screen and compare with Python models written from the assembly.

Usage: re/.venv/bin/python re/tools/emu_raster.py <SHADOW.EXE> [rounds]

Primitives (real code, far cdecl, args pushed right to left):
  250a:00c2 set_colour(c)               250a:000d plot(x, y)  (uses the colour above)
  24d5:023e hline(x1, y, x2, c)         24ff:002a fill_rect(x1, y1, x2, y2, c)
  24d5:000a line(x1, y1, x2, y2, c)     2524:000e rect_outline(x1, y1, x2, y2, c)
Environment the real code expects (set here exactly as video init 2546:0006 leaves it): DS:59F0 far pointer to the work screen, DS:0000 table of y*320,
clip window DS:0192 y1, 0194 y2, 0196 x1, 0198 x2.
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_puzzle import Puzzle, DS, STK_SEG, STUB_SEG
from unicorn.x86_const import *

SCR_SEG = 0x6000
W, H = 320, 200


class Screen:
    def __init__(self):
        self.px = bytearray(W * H); self.clip = (0, 0, W - 1, H - 1)   # x1, y1, x2, y2

    def plot(self, x, y, c):
        x1, y1, x2, y2 = self.clip
        if x1 <= x <= x2 and y1 <= y <= y2: self.px[y * W + x] = c & 255

    def hline(self, xa, y, xb, c):                                   # 24d5:023e / the y1==y2 path of 24d5:000a
        x1, y1, x2, y2 = self.clip
        if xa > x2 or xb < x1: return
        xa = max(xa, x1); xb = min(xb, x2)
        if not (y1 <= y <= y2) or xb < xa: return
        for x in range(xa, xb + 1): self.px[y * W + x] = c & 255

    def fill_rect(self, xa, ya, xb, yb, c):                          # 24ff:002a
        x1, y1, x2, y2 = self.clip
        xa = max(xa, x1); xb = min(xb, x2); ya = max(ya, y1); yb = min(yb, y2)
        if xb > xa and yb > ya:                                      # strict: one-pixel-wide or -tall rectangles draw nothing
            for y in range(ya, yb + 1):
                for x in range(xa, xb + 1): self.px[y * W + x] = c & 255

    def outline(self, xa, ya, xb, yb, c):                            # 2524:000e
        self.hline(xa, ya, xb, c); self.hline(xa, yb, xb, c)
        self.line(xa, ya, xa, yb, c); self.line(xb, ya, xb, yb, c)

    def code(self, x, y):
        x1, y1, x2, y2 = self.clip
        return (1 if x < x1 else 0) | (2 if x > x2 else 0) | (4 if y < y1 else 0) | (8 if y > y2 else 0)

    def line(self, ax, bx, cx, dx, c):                               # 24d5:000a; (ax,bx)=(x1,y1) (cx,dx)=(x2,y2)
        if ax > cx: ax, cx = cx, ax; bx, dx = dx, bx                 # only x is compared: equal x keeps the order
        if dx == bx:
            return self.hline(ax, bx, cx, c)                         # same fast path as 24d5:01f0 (checked against the emulation)
        x1, y1, x2, y2 = self.clip
        si, di = self.code(ax, bx), self.code(cx, dx)
        while True:
            if (si | di) == 0: break
            if si & di: return
            bp = si if si else di
            mask, edge = (8, y2) if bp & 8 else (4, y1) if bp & 4 else (2, x2) if bp & 2 else (1, x1)
            ddx, ddy = cx - ax, dx - bx
            if mask & 0xC:
                ny = edge; nx = _idiv((edge - bx) * ddx, ddy) + ax
            else:
                nx = edge; ny = _idiv((edge - ax) * ddy, ddx) + bx
            if si == bp: ax, bx = nx, ny; si = self.code(ax, bx)
            else: cx, dx = nx, ny; di = self.code(cx, dx)
        ddx, ddy = cx - ax, dx - bx
        if ddy == 0 and ddx == 0: return
        pos = bx * W + ax; self.px[pos % (W * H)] = c & 255
        step = W
        if ddy < 0: ddy = -ddy; step = -W
        if ddx > ddy:
            err = ddx >> 1
            for _ in range(ddx):
                pos += 1; err += ddy
                if err >= ddx: err -= ddx; pos += step
                self.px[pos % (W * H)] = c & 255
        else:
            err = ddy >> 1
            for _ in range(ddy):
                pos += step; err += ddx
                if err >= ddy: err -= ddy; pos += 1
                self.px[pos % (W * H)] = c & 255

    # ---- polygon fill, 1fc3:000a (model written from the assembly: copy, 4 Sutherland-Hodgman clips, edge tables, scanline fill)
    def poly(self, pts, xo, yo, c):
        P = [(x + xo, y + yo) for x, y in pts]
        xs = [p[0] for p in P]; ys = [p[1] for p in P]
        minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
        P.append(P[0])
        if maxy == miny: return
        x1, y1, x2, y2 = self.clip
        count = len(pts); clipped = False
        def sh(P, count, axis, clip, keep):                          # one clipper; axis 0 = x (left/right), 1 = y (top/bottom)
            out = []
            inside = (lambda v: v >= clip) if keep == 'ge' else (lambda v: v <= clip)
            prev = P[0]
            for i in range(count):
                nxt = P[i + 1]
                pin, nin = inside(prev[axis]), inside(nxt[axis])
                if pin: out.append(prev)
                if pin != nin:
                    if axis == 0:                                    # sorted by x: intersect from the left point
                        (xl, yl), (xr, yr) = (prev, nxt) if nxt[0] > prev[0] else (nxt, prev)
                        out.append((clip, yl + _idiv((clip - xl) * (yr - yl), xr - xl)))
                    else:                                            # from the previous vertex, no sorting
                        out.append((prev[0] + _idiv((clip - prev[1]) * (nxt[0] - prev[0]), nxt[1] - prev[1]), clip))
                prev = nxt
            out.append(out[0]) if out else None
            return out
        for need, axis, clip, keep in ((minx < x1, 0, x1, 'ge'), (maxx > x2, 0, x2, 'le'), (miny < y1, 1, y1, 'ge'), (maxy > y2, 1, y2, 'le')):
            if need:
                clipped = True
                P = sh(P, count, axis, clip, keep); count = len(P) - 1 if P else 0
                if count <= 2: return                                # unsigned compare: 0, 1 and 2 all stop
        if clipped:
            ys = [P[i][1] for i in range(count)]; miny, maxy = min(ys), max(ys)
            if miny == maxy: return
        A, B = {}, {}
        cur, oth = A, B
        for i in range(count):
            (xa, ya), (xb, yb) = P[i], P[i + 1]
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
            if a is None or b is None: raise KeyError('row not covered by both edge tables (stale data in the original)')
            for x in range(min(a, b), max(a, b) + 1): self.px[y * W + x] = c & 255


def _idiv(a, b):                                                     # x86 idiv: truncates toward zero
    q = abs(a) // abs(b); return q if (a < 0) == (b < 0) else -q


class Real(Puzzle):
    def __init__(self, exe):
        super().__init__(exe)
        self.ss = DS               # SS == DS in the real program
        self.uc.mem_write(DS * 16 + 0, struct.pack('<200H', *[y * 320 for y in range(200)]))
        self.uc.mem_write(DS * 16 + 0x59F0, struct.pack('<HH', 0, SCR_SEG))

    def setup(self, clip):
        x1, y1, x2, y2 = clip
        self.uc.mem_write(DS * 16 + 0x192, struct.pack('<4h', y1, y2, x1, x2))
        self.uc.mem_write(SCR_SEG * 16, bytes(W * H))

    def screen(self): return bytes(self.uc.mem_read(SCR_SEG * 16, W * H))

    def run(self, seg, off, args):
        self.call(seg, off, args)


def convex(rnd):
    import math
    n = rnd.randrange(3, 9); cx, cy = rnd.randrange(-20, 340), rnd.randrange(-20, 220); r = rnd.randrange(8, 120)
    angs = sorted(rnd.random() * 2 * math.pi for _ in range(n))
    return [(int(cx + r * math.cos(a) * rnd.uniform(0.6, 1)), int(cy + r * math.sin(a) * rnd.uniform(0.6, 1))) for a in angs]


def poly_test(real, rnd, rounds, shape):
    good = bad = skipped = 0; drew = 0; samples = []
    for n in range(rounds):
        if n % 3 == 0: clip = (0, 0, 319, 199)
        else:
            a, b = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); c, d = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200))); clip = (a, c, b, d)
        pts = convex(rnd) if shape == 'convex' else [(rnd.randrange(-40, 360), rnd.randrange(-40, 240)) for _ in range(rnd.randrange(3, 8))]
        xo, yo = rnd.randrange(-10, 10), rnd.randrange(-10, 10); colour = rnd.randrange(1, 256)
        m = Screen(); m.clip = clip; real.setup(clip)
        real.uc.mem_write(0x7000 * 16, b''.join(struct.pack('<hh', *p) for p in pts))
        real.run(0x1FC3, 0x000A, (xo, yo, 0, 0x7000, len(pts), colour))
        try: m.poly(pts, xo, yo, colour)
        except KeyError: skipped += 1; continue
        ok = real.screen() == bytes(m.px)
        drew += any(m.px)
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((clip, pts, xo, yo))
    print(f'  polygon ({shape}) identical {good}/{good + bad}  (drew something in {drew}; skipped {skipped} where the model sees uncovered rows)')
    for x in samples: print('  MISMATCH', x)


def main():
    exe = sys.argv[1]; rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    rnd = random.Random(1993); real = Real(exe)
    res = {k: [0, 0] for k in ('plot', 'hline', 'fill_rect', 'line', 'outline')}; bad = []; drew = {k: 0 for k in res}; npix = {k: 0 for k in res}
    for n in range(rounds):
        clip = (0, 0, 319, 199) if n % 3 == 0 else tuple(sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))))[0:1] + (0,) + (0, 0)
        if n % 3:
            a, b = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); c, d = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200)))
            clip = (a, c, b, d)
        co = lambda: (rnd.randrange(-40, 360), rnd.randrange(-40, 240))
        colour = rnd.randrange(1, 256)
        for kind in res:
            m = Screen(); m.clip = clip; real.setup(clip)
            (x1, y1), (x2, y2) = co(), co()
            if kind == 'plot':
                real.run(0x250A, 0x00C2, (colour,)); real.run(0x250A, 0x000D, (x1, y1)); m.plot(x1, y1, colour)
            elif kind == 'hline':
                x1, x2 = sorted((x1, x2)); real.run(0x24D5, 0x023E, (x1, y1, x2, colour)); m.hline(x1, y1, x2, colour)
            elif kind == 'fill_rect':
                real.run(0x24FF, 0x002A, (x1, y1, x2, y2, colour)); m.fill_rect(x1, y1, x2, y2, colour)
            elif kind == 'line':
                real.run(0x24D5, 0x000A, (x1, y1, x2, y2, colour)); m.line(x1, y1, x2, y2, colour)
            else:
                x1, x2 = sorted((x1, x2)); y1, y2 = sorted((y1, y2))
                real.run(0x2524, 0x000E, (x1, y1, x2, y2, colour)); m.outline(x1, y1, x2, y2, colour)
            ok = real.screen() == bytes(m.px)
            res[kind][0 if ok else 1] += 1
            drew[kind] += any(m.px); npix[kind] += sum(1 for v in m.px if v)
            if not ok and len(bad) < 4: bad.append((kind, clip, (x1, y1, x2, y2)))
    for k, (g, b) in res.items(): print(f'  {k:10s} identical {g}/{g + b}   (cases that drew something: {drew[k]}, pixels compared in total: {npix[k]})')
    for x in bad: print('  MISMATCH', x)
    poly_test(real, rnd, rounds, 'convex'); poly_test(real, rnd, rounds, 'arbitrary')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Step 35 part 3: Python models, written from the assembly of the per-frame effects that nobody had read:
  238d:0004 rng()                 the lightning random generator: 32-bit shift register (DS:59B0 low, 59B2 high), 16 steps per call
  1d54:0243 spark_respawn(row)    new position / speed of one spark
  1d54:02f1 sparks_tick()         moves, redraws and respawns DS:5E68 sparks (rows of 8 bytes at DS:5EF2)
  1d54:03ee lightning(x1,y1,x2,y2) ten jagged segments in colours 0x90..0x96
  1d54:04a4 lightning_tick()      one lightning per row (DS:3D42 rows at DS:5EF2), then the flash colour ramp DS:3D3A/3D3C
  1d54:050d noise_rect(x1,y1,x2,y2), 1d54:05e6 noise_rect_from_vars()
  1d54:0614 energy_tick()         DS:2E6E counter
  1d54:0645 sub_clamped(rec, n)   word at +0x1A minus n, floor 0
  112a:005a hint_text()           centred hint at y=180
Outside calls are logged as tuples; random numbers come from rand_fn(n, i), shared with the stand-in in the harness (so both consume them in the same order).
MUT=n: deliberate faults (the test must fail); see the comments at each fault."""
import os, struct

MUT = int(os.environ.get('MUT', '0'))
s16 = lambda v: ((v & 0xFFFF) ^ 0x8000) - 0x8000
u16 = lambda v: v & 0xFFFF


def tdiv(a, b):
    q = abs(a) // abs(b)
    return -q if (a < 0) != (b < 0) else q


class DS:
    def __init__(self, b): self.b = b
    def w(self, o): return struct.unpack_from('<H', self.b, u16(o))[0]
    def sw(self, o, v): struct.pack_into('<H', self.b, u16(o), u16(v))


class Ctx:
    def __init__(self, ds, rand_fn, width_fn=None):
        self.ds = ds; self.log = []; self.rand_fn = rand_fn; self.nrand = 0; self.width_fn = width_fn; self.nwidth = 0
    def random(self, n):
        v = self.rand_fn(u16(n), self.nrand); self.nrand += 1
        self.log.append(('random', u16(n))); return v
    def call(self, name, *args): self.log.append((name,) + tuple(u16(a) for a in args))
    def ret(self, name, *args):
        self.call(name, *args); v = self.width_fn(self.nwidth); self.nwidth += 1; return v
    def ret_ptr(self, name, *args):
        self.call(name, *args); v = SEC_FN(self.nsec); self.nsec += 1; return v
    nsec = 0


def rng(c):
    ds = c.ds; lo, hi = ds.w(0x59B0), ds.w(0x59B2)
    for _ in range(16):
        dx = hi
        v = u16((dx << 1)) ^ dx
        cf = (v >> 14) & 1                              # carry of the second 'shl ax,1'
        if MUT == 1: cf = (v >> 15) & 1                  # wrong bit
        nlo = u16((lo << 1) | cf); cf2 = lo >> 15
        nhi = u16((hi << 1) | cf2)
        lo, hi = nlo, nhi
    ds.sw(0x59B0, lo); ds.sw(0x59B2, hi)
    return lo


def spark_respawn(c, row):
    ds = c.ds
    ds.sw(row + 0, c.random(11) + ds.w(0x5E62) - 5)
    ds.sw(row + 2, c.random(6) + ds.w(0x5E64) - 3)
    ds.sw(row + 6, c.random(3) - 1)
    ds.sw(row + 4, -(c.random(7) + 1) if MUT != 2 else (c.random(7) + 1))


def sparks_tick(c):
    ds = c.ds
    c.call('colour', 0x37)
    row = 0x5EF2; i = 0
    while s16(i) < s16(ds.w(0x5E68)):
        ox, oy = ds.w(row), ds.w(row + 2)
        ds.sw(row, ds.w(row) + ds.w(row + 6))
        ds.sw(row + 2, ds.w(row + 2) + ds.w(row + 4))
        if MUT != 3: ds.sw(row + 4, ds.w(row + 4) + 1)
        r = c.random(10) + (0x8C if MUT != 4 else 0x8B)
        if s16(r) < s16(ds.w(row + 2)):
            saved = (ds.w(0x59F0), ds.w(0x59F2))
            ds.sw(0x59F0, ds.w(0x5E82)); ds.sw(0x59F2, ds.w(0x5E84))
            c.call('plot', ds.w(row), ds.w(row + 2))
            ds.sw(0x59F0, saved[0]); ds.sw(0x59F2, saved[1])
            spark_respawn(c, row)
            ox, oy = ds.w(0x5E62), ds.w(0x5E64)
        if (c.random(2) == 0) != (MUT == 5):
            c.call('line', ds.w(row), ds.w(row + 2), ox, oy, 0x37)
        else:
            c.call('plot', ds.w(row), ds.w(row + 2))
        row += 8; i += 1


def lightning(c, x1, y1, x2, y2):
    px, py = x1, y1
    k = 1
    while s16(k) <= (10 if MUT != 7 else 9):
        rng(c)                                              # the first random number is computed (% 10 + 1) and never used
        colour = rng(c) % 7 + (0x90 if MUT != 6 else 0x91)
        ox = rng(c) & (3 if MUT != 8 else 1)
        t = (u16(x2 - x1) * k) & 0xFFFF
        x = u16(ox + tdiv(s16(t), 10) + x1 - 2)
        oy = rng(c) & 3
        t = (u16(y2 - y1) * k) & 0xFFFF
        y = u16(oy + tdiv(s16(t), 10) + y1 - 2)
        c.call('line', px, py, x, y, colour)
        px, py = x, y
        k += 1


def lightning_tick(c):
    ds = c.ds
    row = 0x5EF2; i = 0
    while s16(i) < s16(ds.w(0x3D42)):
        lightning(c, ds.w(row), ds.w(row + 2), ds.w(row + 6), ds.w(row + 4))
        row += 8; i += 1
    if MUT != 9: ds.sw(0x3D42, 0)
    ds.sw(0x3D3A, ds.w(0x3D3A) + ds.w(0x3D3C))
    if s16(ds.w(0x3D3A)) > (0x77 if MUT != 10 else 0x78): ds.sw(0x3D3C, 0xFFFF)
    if s16(ds.w(0x3D3A)) < 0x70: ds.sw(0x3D3C, 1)


def noise_rect(c, x1, y1, x2, y2):
    if not (s16(x1) < s16(x2) and s16(y1) < s16(y2)): return
    w = u16(x2 - x1); h = u16(y2 - y1)
    n = s16(u16((s16(w) >> 1) + h)) if MUT != 11 else s16(w)
    c.call('colour', 1)
    i = 0
    while i < n:
        x = u16(c.random(w) + x1); y = u16(c.random(h) + y1)
        c.call('plot', x, y)
        if (c.random(2) != 0) != (MUT == 12):
            c.call('plot', x, y - 1); c.call('plot', x, y + 1); c.call('plot', x - 1, y); c.call('plot', x + 1, y)
        i += 1


def noise_rect_vars(c):
    ds = c.ds
    if MUT != 13: ds.sw(0x60D8, 0)
    noise_rect(c, ds.w(0x5E4C), ds.w(0x5E4E), ds.w(0x5E50), ds.w(0x5E52))


def energy_tick(c):
    ds = c.ds
    if s16(ds.w(0x2E6E)) <= 0: c.call('empty', 0); return
    if ((ds.w(0x2E1A) & 0x1FF) | (ds.w(0x2E1C) if MUT == 15 else 0)) == 0 and s16(ds.w(0x2E6E)) < (0x63 if MUT != 14 else 0x64): ds.sw(0x2E6E, ds.w(0x2E6E) + 1)


def sub_clamped(c, off, seg, n):
    ds = c.ds
    v = s16(ds.w(off + 0x1A) - n)
    if v < 0 and MUT != 16: v = 0
    ds.sw(off + 0x1A, v)


def hint_text(c):
    ds = c.ds
    cell = 0x3B2A + u16(ds.w(0x4278) << 1)
    if (ds.w(cell) == 0) != (MUT == 18): c.call('load_text', 2, 0x24, 0x5DB8, 0x27C4)
    wd = c.ret('width', 0x5DB8, 0x27C4)
    x = u16(0x140 - wd) >> (1 if MUT != 17 else 0)
    c.call('shadow_text', x, 0xB4, 0x5DB9, 0x27C4, 7, 0)
    if MUT != 19: ds.sw(cell, ds.w(cell) + 1)


SEC_FN = lambda i: 0x7000 + 8 * ((i * 37) % 64)


def sparks_start(c, x, y, n, countdown):
    """1d54:02a1(x, y, n, countdown): the spark origin DS:5E62/5E64, the count DS:5E68, every row respawned, the countdown DS:60AC"""
    ds = c.ds
    ds.sw(0x5E62, x); ds.sw(0x5E64, y); ds.sw(0x5E68, n)
    row = 0x5EF2; i = 0
    while s16(i) < s16(ds.w(0x5E68)):
        spark_respawn(c, row); row += 8; i += 1
    ds.sw(0x60AC, countdown if MUT != 20 else x)


def anim_frame(c, anim, x, y, frame, off, seg):
    """112a:03a1(anim, x, y, frame, file far pointer): section 2 of a vector file holds the animation table (entry: byte +1 = number of records, then 8-byte records: element word, ..., dx +4, dy +6);
    draws the element of record (frame mod n) shifted by the sum of dx, dy of records 0..frame mod n"""
    ds = c.ds
    p = c.ret_ptr('section', 2, anim, off, seg)
    n = ds.b[u16(p + 1)]
    p = u16(p + 2); px, py = x, y
    if n > 1:
        f = frame & 0xFF
        while f > n - 1: f = (f - n) & 0xFF
        elem = ds.w(p + (f << 3) if MUT != 21 else p + f * 4)
        q = u16(p + 4); i = 0
        while f >= i:
            if MUT == 22 and i == f: break
            px = u16(px + ds.w(q)); q = u16(q + 2); py = u16(py + ds.w(q)); q = u16(q + 6); i += 1
    else:
        elem = ds.w(p)
    c.call('draw_element', elem, px, py, off, seg)


def puzzle_draw_tile(c, x, y, xo, yo):
    """14ce:0005(x, y, xoff, yoff): draws the element stored in the board cell DS:0A34 + 12 x + 2 y at ((x-1)*24 + xoff + 0x77, (y-1)*24 + yoff + 0x3C) with the picture far pointer DS:5DF2/5DF4"""
    ds = c.ds
    cell = u16(0xA34 + u16(x * 12) + u16(y << 1))
    X = u16(u16(u16(x - 1) * 24) + xo + 0x77) if MUT != 23 else u16(u16(u16(x - 1) * 24) + yo + 0x77)
    Y = u16(u16(u16(y - 1) * 24) + yo + 0x3C)
    c.call('draw_element', ds.w(cell), X, Y, ds.w(0x5DF2), ds.w(0x5DF4))


def puzzle_draw_finger(c):
    ds = c.ds
    c.call('draw_element', 0x12 if MUT != 24 else 0x13, ds.w(0x5DEE), ds.w(0x5DF0), ds.w(0x5DF2), ds.w(0x5DF4))


def puzzle_draw_field(c):
    """14ce:04b5: copy the stored picture over the work screen, draw frame element 0x11 at (0, 0), the 4 x 4 tiles (x outer, y inner), then the finger"""
    ds = c.ds
    c.call('copy_screen', ds.w(0x5E82), ds.w(0x5E84), ds.w(0x59F0), ds.w(0x59F2))
    c.call('draw_element', 0x11, 0, 0, ds.w(0x5DF2), ds.w(0x5DF4))
    for x in range(1, 5):
        for y in range(1, 5 if MUT != 25 else 4): puzzle_draw_tile(c, x, y, 0, 0)
    puzzle_draw_finger(c)

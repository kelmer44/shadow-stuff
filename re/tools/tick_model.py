#!/usr/bin/env python3
"""Python model of the end-of-tick routine `1b34:0003` (frame flip), Step 31, written from the assembly. Outside calls are logged as (name, args...) like the rig's stubs.
Order: sample fade counter / music / sample housekeeping, special palettes of chapters 9 / 5 / 0, dissolve, frame pacing, then fade in / fade out / zoom / plain present."""
import struct


def s16(v): v &= 0xFFFF; return v - 0x10000 if v & 0x8000 else v


class Tick:
    def __init__(self, ds, mut=0):
        self.m = bytearray(ds); self.log = []; self.mut = mut
    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]
    def sw(self, a, v): struct.pack_into('<H', self.m, a, v & 0xFFFF)
    def c(self, *a): self.log.append(a)

    def mm(self, d, s):                      # 2699:000f(dst far, src far, 0x300): the 0x300-byte palette copies
        self.c('memmove', self.w(d), self.w(d + 2), self.w(s), self.w(s + 2), 0x300)

    def pal(self, chap_scene, steps):        # shared tail of the four palette blocks
        for d, s in steps: self.mm(d, s)

    def run(self):
        w, sw, c, mm = self.w, self.sw, self.c, self.mm
        if w(0x3D58) == 1:
            sw(0x60AC, w(0x60AC) - 1)
            if s16(w(0x60AC)) > (-1 if self.mut == 3 else 0): c('f1d54_02f1')
            else: sw(0x3D58, 0)
        if w(0x3D42): c('f1d54_04a4')
        if w(0x60D8): c('f1d54_05e6')
        if w(0x3D3E): sw(0x3D3E, 0); c('f1b34_10b9')
        ch, sc = w(0x2DF2), w(0x2DF8)
        def tail(): c('clear_work'); c('present'); c('set_palette', w(0x5E76), w(0x5E78))
        if ch == 9 and sc == 0 and w(0x566) == 0:
            mm(0x5E76, 0x5D96); mm(0x5D92, 0x5E76); mm(0x5D92, 0x5E5E); tail(); sw(0x566, 3)
        if ch == 9 and sc == 1 and w(0x566) == 3:
            mm(0x5D9E, 0x5E76); mm(0x5D9E, 0x5E5E); tail(); sw(0x566, 2)
        if ch == (9 if self.mut == 2 else 5) and sc == 0 and w(0x566) in (2, 3):
            mm(0x5D96, 0x5E76); mm(0x5D96, 0x5E5E); tail(); sw(0x566, 0)
        if ch == 0 and sc == 0 and w(0x566) != 0:
            mm(0x5E76 if self.mut == 4 else 0x5D96, 0x5D96 if self.mut == 4 else 0x5E76); mm(0x5D96, 0x5E5E); c('set_palette', w(0x5E76), w(0x5E78)); sw(0x566, 0)
        if w(0x3D5C) == 1 and w(0x3D46) == 0 and w(0x6084) == 0:
            c('cursor', 0, 0x40); c('dissolve'); c('cursor', 0, 0)
        c('pacing')
        f, z = w(0x6084), w(0x3D46)
        if f == 1: c('cursor', 0, 0x40); c('fade_in'); c('cursor', 0, 0); return
        if f == 2: c('cursor', 0, 0x40); c('fade_in' if self.mut == 1 else 'fade_out'); c('cursor', 0, 0); return
        if z == 0: c('present'); return
        if z in (1, 2, 3):
            c('cursor', 0, 0x40); c({1: 'zoom2', 2: 'zoom3', 3: 'zoom4'}[z], w(0x2E1E), w(0x2E20) if not (self.mut == 5 and z == 2) else w(0x2E1E)); c('cursor', 0, 0)

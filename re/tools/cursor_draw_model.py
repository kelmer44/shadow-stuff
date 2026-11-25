#!/usr/bin/env python3
"""Python model of the software mouse pointer DRAWING of module 2282 (Step 31), written from the assembly.
  2282:0530  hook BEFORE the frame copy: if visible, busy := FFFF and draw the pointer into the WORK screen (05b4)
  2282:0543  hook AFTER the frame copy: if visible, put the saved pixels back into the work screen, aim the save-under at the DISPLAY
             segment, and if the mouse moved since the pointer was drawn, put the saved pixels back there too and draw at the new place (057f); busy := 0
  2282:06e7  timer hook: if visible and not busy: draw on the display screen (DS:59F4/59F6) when the mouse moved (or the screen changed)
  2282:0650  restore   2282:0689  save the pixels under the pointer   2282:0796  draw the shape (full 16 wide) / 07e0 clipped (width < 16, goes through a buffer cs:011B)
Shape = rows of (triple count, triples (skip, words, bytes), final skip); colour 0 never drawn on the clipped path, skipped bytes untouched on the full path.
State in the code segment (cs): 00 busy, 02/04 x,y, 06/08 rows/width, 0A/0C far pointer of the save-under origin, 0E/10 last x,y, 12/14 far pointer of the screen drawn on,
16/18 far pointer of the shape, 1A visible, 1B.. saved pixels, 11B buffer for the clipped path."""
import struct


def u16(v): return v & 0xFFFF
def s16(v): v &= 0xFFFF; return v - 0x10000 if v & 0x8000 else v


def jle_after_sub(a, b):
    """flags of 16-bit `a - b` then `jle` (ZF or SF != OF)"""
    r = (a - b) & 0xFFFF; zf = r == 0; sf = r >> 15; of = (((a ^ b) & (a ^ r)) >> 15) & 1
    return zf or sf != of


class Pointer:
    def __init__(self, ds, cs, segs, ds_seg, cs_seg, mut=0):
        self.m = bytearray(ds); self.cs = bytearray(cs); self.segs = segs; self.ds_seg = ds_seg; self.cs_seg = cs_seg; self.mut = mut

    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]
    def cw(self, a): return struct.unpack_from('<H', self.cs, a)[0]
    def scw(self, a, v): struct.pack_into('<H', self.cs, a, v & 0xFFFF)

    def mem(self, seg):
        if seg == self.cs_seg: return self.cs
        if seg == self.ds_seg: return self.m
        return self.segs[seg]

    # ---- 0650
    def restore(self):
        rows = self.cw(6)
        if rows == 0 or s16(self.cw(8)) <= 0: return
        width = self.cw(8); di = self.cw(0x0A); si = 0x1B; ax = (0x140 - width) & 0xFFFF; dst = self.mem(self.cw(0x0C))
        n = rows
        while True:
            for k in range(width): dst[(di + k) & 0xFFFF] = self.cs[(si + k) & 0xFFFF]
            si = (si + width) & 0xFFFF; di = (di + width + ax) & 0xFFFF; n = (n - 1) & 0xFFFF
            if n == 0: break

    # ---- 0689(ax = screen offset, bx = screen segment)
    def save_under(self, ax, bx):
        dx = (ax + self.cw(2)) & 0xFFFF; y = self.cw(4); di = (y << 6) & 0xFFFF; ax2 = ((y & 0xFF) << 8) if self.mut != 4 else ((y << 8) & 0xFFFF)
        dx = (dx + ((ax2 + di) & 0xFFFF)) & 0xFFFF
        self.scw(0x0A, dx); self.scw(0x0C, bx)
        si = dx; rows = self.cw(6)
        if rows == 0 or self.cw(8) == 0: return
        width = self.cw(8); src = self.mem(bx); step = (0x140 - width) & 0xFFFF; di = 0x1B
        while True:
            for k in range(width): self.cs[(di + k) & 0xFFFF] = src[(si + k) & 0xFFFF]
            di += width; si = (si + width + step) & 0xFFFF; rows = (rows - 1) & 0xFFFF
            if rows == 0: break

    # ---- 0796
    def draw(self):
        dx = self.cw(6)
        if dx == 0 or s16(dx) <= 0 or s16(self.cw(8)) <= 0: return
        shape = self.mem(self.cw(0x18)); si = self.cw(0x16); dst = self.mem(self.cw(0x0C)); di = self.cw(0x0A)
        def lb():
            nonlocal si
            v = shape[si & 0xFFFF]; si = (si + 1) & 0xFFFF; return v
        def lw(): return lb() | (lb() << 8)
        width = self.cw(8); dl = dx & 0xFF
        if s16(width) < 0x10:
            return self.draw_clipped(shape, si, dst, di, dl)
        while True:
            dh = lb()
            while True:
                skip = lb(); di = (di + skip) & 0xFFFF; v = lw(); words = v & 0xFF; nb = v >> 8
                for _ in range(words * 2):
                    dst[di & 0xFFFF] = lb(); dst[(di + 1) & 0xFFFF] = lb(); di = (di + 2) & 0xFFFF
                for _ in range(nb): dst[di & 0xFFFF] = lb(); di = (di + 1) & 0xFFFF
                dh = (dh - 1) & 0xFF
                if dh == 0: break
            di = (di + lb() + 0x130) & 0xFFFF; dl = (dl - 1) & 0xFF
            if dl == 0: break

    def draw_clipped(self, shape, si, dst, di, dl):
        buf = 0x11B; cs = self.cs
        def lb():
            nonlocal si
            v = shape[si & 0xFFFF]; si = (si + 1) & 0xFFFF; return v
        def stos(n):
            nonlocal buf
            for _ in range(n): cs[buf & 0xFFFF] = 0; buf += 1
        def movs(n):
            nonlocal buf
            for _ in range(n): cs[buf & 0xFFFF] = lb(); buf += 1
        d = dl
        while True:
            dh = lb()
            while True:
                stos(lb()); v = lb() | (lb() << 8); movs((v & 0xFF) * 4); movs(v >> 8)
                dh = (dh - 1) & 0xFF
                if dh == 0: break
            stos(lb()); d = (d - 1) & 0xFF
            if d == 0: break
        width = self.cw(8); si = 0x11B; bp = (0x140 - width) & 0xFFFF; bx = (0x10 - width) & 0xFFFF; dl = self.cw(6) & 0xFF
        while True:
            for _ in range(width & 0xFF):
                v = cs[si & 0xFFFF]; si += 1
                if v or self.mut == 2: dst[di & 0xFFFF] = v
                di = (di + 1) & 0xFFFF
            di = (di + bp) & 0xFFFF; si = (si + bx) & 0xFFFF; dl = (dl - 1) & 0xFF
            if dl == 0: break

    def clip(self):                                       # shared by 06e7, 05cb
        self.scw(6, 0x10); self.scw(8, 0x10)
        if not jle_after_sub(self.cw(2), 0x130 if self.mut != 1 else 0x131): self.scw(8, self.cw(8) - (self.cw(2) - 0x130))
        self.scw(6, 0x10)
        if not jle_after_sub(self.cw(4), 0xB8): self.scw(6, self.cw(6) - (self.cw(4) - 0xB8))

    def record(self):                                     # 0606 / 0770: remember what was drawn
        self.scw(0x12, self.w(0x59F4)); self.scw(0x14, self.w(0x59F6)); self.scw(0x0E, self.cw(2)); self.scw(0x10, self.cw(4))

    # ---- hooks
    def hook_before(self):                                # 0530 -> 05b4
        if self.cs[0x1A] == 0: return
        self.scw(0, 0xFFFF)
        cx, dx, ax, bx = self.cw(2), self.cw(4), self.w(0x59F0), self.w(0x59F2)
        self.clip(); self.save_under(ax, bx); self.draw(); self.record()

    def hook_after(self):                                 # 0543
        if self.cs[0x1A] != 0:
            self.restore(); self.scw(0x0C, self.w(0x59F6))
            if not (self.w(0x5A14) == self.cw(2) and self.w(0x5A16) == self.cw(4)):
                self.restore()
                x, y = self.w(0x5A14), self.w(0x5A16)                  # 057f
                self.scw(2, x); self.scw(4, y); self.scw(0x0E, x); self.scw(0x10, y); self.scw(0x12, self.w(0x59F4)); self.scw(0x14, self.w(0x59F6))
                self.clip(); self.save_under(self.w(0x59F4), self.w(0x59F6)); self.draw(); self.record()
        self.scw(0, 0)

    def timer(self):                                      # 06e7
        if self.cs[0x1A] == 0 or self.cw(0) != 0: return
        cx, dx = self.w(0x5A14), self.w(0x5A16); self.scw(2, cx); self.scw(4, dx)
        ax, bx = self.w(0x59F4), self.w(0x59F6)
        if ax == self.cw(0x12) and bx == self.cw(0x14):
            if cx == self.cw(0x0E) and (dx == self.cw(0x10) or self.mut == 5): return
            self.restore()
        self.clip(); self.save_under(ax, bx); self.draw(); self.record()

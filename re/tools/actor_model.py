#!/usr/bin/env python3
"""Python model of the ACTOR layer, written from the assembly (contracts/actors.md). Everything works on a bytearray image of the data segment
(DS), exactly as the original does, so a test can compare the WHOLE segment with the real code run in Unicorn (tools/emu_actor.py).

Function map (original address -> model method):
  168f:0f53 abs   168f:0f68 set_anim   168f:108c set_dir   168f:10b7 set_mode   168f:11f2 stop   168f:113b face_target   168f:10dc dir_toward
  168f:120d step_anim   168f:16ed exit_rect   168f:001d swap   168f:1953 step_adjust   168f:186c clip_to_target   168f:19d5 try_move
  168f:1b29 / 1b87 wall_vertex_fwd / back   168f:1bf0 bump_wall   168f:1cbf bump_rect   168f:1d68 bump   168f:1de3 after_move   168f:1e9e move_all
  168f:1480 leave_scene   168f:2031 mouse_dir   1cc6:0008 equal_flags   1cc6:0034 clamp   1cc6:0222 save_target   1cc6:0250 walk_to
  1cc6:033e edge_hit   1cc6:03f4 actor_hit   1cc6:04b7 block_hit   1cc6:0572 hotspot_hit   1cc6:05eb exit_hit   1cc6:06d0 collide   1cc6:0766 collide_react
  234a:000e boxes_overlap   2004:047e floor_line   27b5:0011 rand
Records: actor n at DS:2E54 + 0x34*n; see contracts/actors.md for the fields."""
import struct

ACT = 0x2E54
FLOOR = 0x339E          # 320-byte table y = floor[x] built by 2004:047e from the walk-area polyline at DS:41A8
EXITS = 0x3090          # 8-byte exit rows, count DS:2DFC
BLOCKS = 0x3544         # 4-byte blocking rectangles, count byte DS:3542
HOT = 0x32FE            # 20 hot-spot rows of 8 bytes
TMP = 0x5E42            # scratch rectangle (4 words) written by 04b7 / 03f4


def s16(v): v &= 0xFFFF; return v - 0x10000 if v & 0x8000 else v
def u16(v): return v & 0xFFFF
def s8(v): v &= 0xFF; return v - 0x100 if v & 0x80 else v


class Anim:
    """animation tables (VA2 section 2) of the sprite kinds, as the original reads them through 1b34:0d5c"""
    def __init__(self, data):
        self.d = data
        self.s2 = struct.unpack_from('<I', data, 8)[0]
    def entry(self, anim):
        return self.s2 + struct.unpack_from('<I', self.d, self.s2 + 4 * anim)[0]
    def count(self, anim): return self.d[self.entry(anim) + 1]
    def word(self, anim, frame, k):          # k = 0..3: frame, mode|param, dx, dy of record `frame`
        a = self.entry(anim) + 2 + 8 * frame + 2 * k
        return struct.unpack_from('<H', self.d, a)[0] if a + 2 <= len(self.d) else 0


class World:
    def __init__(self, ds, sprites):
        self.m = bytearray(ds); self.sprites = sprites     # sprites: kind -> Anim
        self.sounds = 0; self.cov = {}
    # --- memory helpers
    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]
    def sw(self, a, v): struct.pack_into('<H', self.m, a, u16(v))
    def b(self, a): return self.m[a]
    def sb(self, a, v): self.m[a] = v & 0xFF
    def ws(self, a): return s16(self.w(a))

    # --- 27b5:0011 / 168f:0762
    def rand(self, n):
        if n < 2: return 0
        seed = (self.w(0x5D6A) | self.w(0x5D6C) << 16)
        seed = (seed * 0x015A4E35 + 1) & 0xFFFFFFFF
        self.sw(0x5D6A, seed & 0xFFFF); self.sw(0x5D6C, seed >> 16)
        return ((seed >> 16) & 0x7FFF) % n

    def hit(self, k): self.cov[k] = self.cov.get(k, 0) + 1

    def anim_of(self, rec):
        k = s8(self.b(rec + 0xB)); return self.sprites[k]

    # --- small actor helpers
    def set_anim(self, rec, anim):                                       # 168f:0f68
        if self.b(rec + 0xB) != 0xFF: self.sw(rec + 0x12, self.anim_of(rec).count(anim))
        else: self.sw(rec + 0x12, 0)
        self.sw(rec + 0xE, 0); self.sw(rec + 0xC, anim); self.sb(rec + 0x14, 0xFF)
    def set_dir(self, rec, d):                                           # 168f:108c
        if self.w(rec + 8) != u16(d) and d != 0 and self.w(rec + 6) != 2:
            self.sw(rec + 8, d); self.sw(rec + 6, 1)
    def set_mode(self, rec, mode):                                       # 168f:10b7
        if self.w(rec + 4) != u16(mode) and self.w(rec + 6) != 2:
            self.sw(rec + 4, mode); self.sw(rec + 6, 1)
    def stop(self, rec):                                                 # 168f:11f2
        self.sw(rec + 0x22, 0); self.set_mode(rec, 0)
    @staticmethod
    def iabs(v): v = s16(v); return u16(-v) if v < 0 else u16(v)         # 168f:0f53 (signed 16-bit)

    def dir_toward(self, ox, oy, px, py):                                # 168f:10dc (owner x,y; player x,y) -> 1..4
        dx = s16(px - ox); dy = s16(py - oy)
        if (s16(self.iabs(dx)) >> 1) > s16(self.iabs(dy)):
            return 2 if dx > 0 else 4
        return 3 if dy > 0 else 1

    def face_target(self, rec):                                          # 168f:113b
        m = self.w(rec + 0x22) & 3
        dx = s16(self.w(rec + 0x24) - self.w(rec)); dy = s16(self.w(rec + 0x26) - self.w(rec + 2)); d = self.w(rec + 8)
        ax, ay = s16(self.iabs(dx)), s16(self.iabs(dy))
        if m == 1 or (m == 0 and ax > ay):
            if dx > 0: d = 2
            if dx < 0: d = 4
        if m == 2 or (m == 0 and ay > ax):
            if dy > 0: d = 3
            if dy < 0: d = 1
        self.set_dir(rec, d)

    # --- animation stepping 168f:120d
    def step_anim(self, rec, idx):
        if self.w(rec + 6) == 1:
            self.sw(rec + 6, 0); self.set_anim(rec, s16(self.w(rec + 8) + self.w(rec + 4) - 1))
        elif self.b(rec + 0x14) == 0xFF:
            a = self.anim_of(rec); wv = a.word(self.w(rec + 0xC), self.w(rec + 0xE), 1)
            mode = s16(wv) >> 14; param = wv & 0x3FFF
            if mode == 1:
                if param < 1: param = 1
                if s16(self.w(rec + 0x10)) >= param - 1:
                    self.sw(rec + 0x10, 0); self.sw(rec + 0xE, self.w(rec + 0xE) + 1)
            else:
                self.sw(rec + 0xE, self.w(rec + 0xE) + 1)
            if s16(self.w(rec + 0xE)) >= s16(self.w(rec + 0x12)): self.sw(rec + 0xE, 0)
        else:
            self.sw(rec + 0x10, 0)

    # --- geometry tests
    @staticmethod
    def boxes_overlap(a, b):                                             # 234a:000e  a, b = (x1, y1, x2, y2), signed
        return int(not (s16(a[0]) > s16(b[2]) or s16(a[1]) > s16(b[3]) or s16(a[2]) < s16(b[0]) or s16(a[3]) < s16(b[1])))
    @staticmethod
    def equal_flags(x, y, tx, ty): return int(u16(x) == u16(tx)) | int(u16(y) == u16(ty)) << 1       # 1cc6:0008

    def floor(self, x): return self.b(FLOOR + (x & 0xFFFF)) if (x & 0xFFFF) < 0x10000 - FLOOR else 0

    def floor_line(self, src_n_off=0x41A8):                              # 2004:047e: polyline at DS:41A8 (count, then (x,y) words) -> table at DS:339E
        n = self.w(src_n_off); pts = [(self.w(src_n_off + 2 + 4 * i), self.w(src_n_off + 4 + 4 * i)) for i in range(n)]
        out = bytearray(); al = 0
        for i in range(n - 1):
            (x1, y1), (x2, y2) = pts[i], pts[i + 1]
            bp = u16(x2 - x1)
            al = x1 & 0xFF               # AX = x1 is still in AX at a vertical segment: its low byte is what the final STOSB writes (original quirk)
            if bp == 0: continue
            dx_ = s16(y2 - y1); al = y1 & 0xFF
            if dx_ >= 0: bl = 1; dyy = dx_
            else: bl = -1; dyy = -dx_
            if s16(bp) > dyy:
                si = bp >> 1
                for _ in range(bp):
                    out.append(al); si += dyy
                    if si >= bp: si -= bp; al = (al + bl) & 0xFF
            else:
                si = dyy >> 1
                for _ in range(dyy):
                    al = (al + bl) & 0xFF; si += bp
                    if si >= dyy: si -= dyy; out.append(al)
        # final STOSB writes AL after the last segment
        out.append(al)
        for i, v in enumerate(out): self.sb(FLOOR + i, v)
        return len(out)

    # --- exit rows
    def exit_rect(self, idx):                                            # 168f:16ed -> (x1, y1, x2, y2)
        row = EXITS + 8 * idx
        x1 = self.w(row + 4); x2 = self.w(row + 6)
        y1 = self.b(FLOOR + x1)
        if x1 == x2: y2 = 0xC7
        elif self.b(row) == 3: y2 = 0xC7; y1 = 0xC7
        else: y2 = self.b(FLOOR + x2)
        if s16(y1) > s16(y2): y1, y2 = y2, y1
        return x1, y1, x2, y2

    def exit_hit(self, R, mode):                                         # 1cc6:05eb  R = (x1, y1, x2, y2) -> 0x400|row or 0
        n = s16(self.w(0x2DFC)); i = 0
        while i < n:
            if s8(self.b(EXITS + 8 * i)) == mode:
                ex1, ey1, ex2, ey2 = self.exit_rect(i)
                hit = 0
                if mode in (1, 3):
                    if not (s16(R[0]) < s16(ex1) or s16(R[2]) > s16(ex2)): hit = 1
                elif mode == 2:
                    if not (s16(R[1]) < s16(ey1) or s16(R[1]) > s16(ey2) or s16(R[2]) < s16(ex1)): hit = 1
                elif mode == 4:
                    if not (s16(R[1]) < s16(ey1) or s16(R[1]) > s16(ey2) or s16(R[0]) > s16(ex2)): hit = 1
                if hit: return 0x400 | i
            i += 1
        return 0

    def edge_hit(self, R, mode):                                         # 1cc6:033e -> 0x100 / 0x200 / 0
        x1, y1, x2, y2 = (s16(v) for v in R); res = 0
        if x1 < 0: x1 = 0
        if x2 > 0x13F: x2 = 0x13F
        f1 = self.b(FLOOR + x1); f2 = self.b(FLOOR + x2)
        if mode == 1:
            if y1 <= f1 or y1 <= f2: res = 1
        elif mode == 2:
            if f2 >= y1 or x2 == 0x13F: res = 1
        elif mode == 4:
            if f1 >= y1 or x1 == 0: res = 1
        if y2 > 0xC7: res = 2
        return res << 8

    def block_hit(self, R):                                              # 1cc6:04b7 -> 0x300|row or 0 ; leaves the row's rectangle in DS:5E42
        n = self.b(0x3542)
        for i in range(n):
            a = BLOCKS + 4 * i
            x1 = self.b(a) * 2; y1 = self.b(a + 1); x2 = self.b(a + 2) * 2; y2 = self.b(a + 3)
            for k, v in enumerate((x1, y1, x2, y2)): self.sw(TMP + 2 * k, v)
            if x1 != x2 and self.boxes_overlap(R, (x1, y1, x2, y2)): return 0x300 | i
        return 0

    def actor_hit(self, idx, R):                                         # 1cc6:03f4 -> 0x600|actor or 0 ; clobbers DS:5E42
        for j in range(11):
            if j == idx: continue
            rec = ACT + 0x34 * j
            if self.w(rec + 0x1A) == 0: continue
            if self.b(rec + 0x17) == 8: continue
            hw = self.b(rec + 0x15); hh = self.b(rec + 0x16); x = self.w(rec); y = self.w(rec + 2)
            T = (u16(x - hw), u16(y - hh), u16(hw + x), y)
            for k, v in enumerate(T): self.sw(TMP + 2 * k, v)
            if self.boxes_overlap(R, T): return 0x600 | j
        return 0

    def hotspot_hit(self, R):                                            # 1cc6:0572 -> 0x500|row or 0   (type byte +2 == 1: active)
        for i in range(20):
            a = HOT + 8 * i
            if self.b(a + 2) == 1:
                x = self.w(a + 4); y = self.w(a + 6)
                if self.boxes_overlap(R, (x - 8, y - 8, x + 8, y + 8)): return 0x500 | i
        return 0

    def collide(self, idx, x, y, hw, hh, mode):                          # 1cc6:06d0
        R = (u16(x - hw), u16(y - hh), u16(x + hw), u16(y))
        res = self.edge_hit(R, mode)
        if res:
            r2 = self.exit_hit(R, mode)
            self.hit('collide:exit' if r2 else 'collide:edge%d' % (res >> 8))
            return r2 if r2 else res
        res = self.block_hit(R)
        if res: self.hit('collide:block'); return res
        res = self.actor_hit(idx, R)
        self.hit('collide:actor' if res else 'collide:none')
        return res

    def clamp(self, x, y, hw, hh):                                       # 1cc6:0034 -> (x, y)
        x = s16(x); y = s16(y)
        if x - hw < 0: x = hw + 1
        if x + hw > 0x13F: x = 0x13F - hw - 1
        R = (x - hw, y - hh, x + hw, y)
        for mode in (1, 2, 3, 4):
            if self.exit_hit(R, mode): return u16(x), u16(y)
        if y - hh <= self.b(FLOOR + x - hw): y = self.b(FLOOR + x - hw) + hh + 2
        if y - hh <= self.b(FLOOR + x + hw): y = self.b(FLOOR + x + hw) + hh + 2
        if y > 0xC7: y = 0xC7
        return u16(x), u16(y)

    # --- walking
    def save_target(self, rec):                                          # 1cc6:0222
        f = self.w(rec + 0x22)
        if (f & 3) and not (f & 4):
            self.sw(rec + 0x28, self.w(rec + 0x24)); self.sw(rec + 0x2A, self.w(rec + 0x26)); self.sw(rec + 0x22, f | 4)

    def walk_to(self, idx, tx, ty):                                      # 1cc6:0250 -> 1 started / 0 already there
        rec = ACT + 0x34 * idx
        tx, ty = u16(tx), u16(ty)
        if self.b(rec + 0x17) != 8: tx, ty = self.clamp(tx, ty, self.b(rec + 0x15), self.b(rec + 0x16))
        r = self.equal_flags(self.w(rec), self.w(rec + 2), tx, ty)
        if r == 3: return 0
        self.save_target(rec)
        self.sw(rec + 0x24, tx); self.sw(rec + 0x26, ty)
        if r == 0:
            if (self.w(rec + 0x22) & 3) == 0: self.sw(rec + 0x22, self.w(rec + 0x22) | (self.rand(2) + 1))
            else: self.sw(rec + 0x22, self.w(rec + 0x22) ^ 3)
        else:
            self.sw(rec + 0x22, (self.w(rec + 0x22) & 0xFFFC) | (r ^ 3))
        self.set_mode(rec, 4); self.face_target(rec)
        return 1

    def step_adjust(self, d, dx, dy):                                    # 168f:1953 -> (dx, dy)
        sp = s8(self.b(0x2E2A)); dx = s16(dx); dy = s16(dy)
        if dy >= 1:
            dy += sp
            if dy < 1: dy = 1
        elif dy <= -1:
            dy -= sp
            if dy > -1: dy = -1
        if self.w(0x2DF8) == self.w(0x2DFA):
            if d == 1: dx += s16(self.w(0x2E24))
            if d == 2: dy += s16(self.w(0x2E26))
            if d == 3: dx -= s16(self.w(0x2E24))
            if d == 4: dy -= s16(self.w(0x2E26))
        return u16(dx), u16(dy)

    def clip_to_target(self, rec, x, y):                                 # 168f:186c -> (x, y)
        d = self.w(rec + 8); tx = self.ws(rec + 0x24); ty = self.ws(rec + 0x26); x = s16(x); y = s16(y)
        if d == 1:
            if ty > y: y = ty
        elif d == 2:
            if tx < x: x = tx
        elif d == 3:
            if ty < y: y = ty
        elif d == 4:
            if tx > x: x = tx
        return u16(x), u16(y)

    def leave_scene(self, a, b):                                         # 168f:1480 (a = row+1 = chapter, b = row+2 = scene, both sign-extended bytes)
        if b == -1: self.sw(0x2DF4, 0xFFFF); return 0
        self.sw(0x2DFA, b); self.sw(0x2DF4, a)
        rec = ACT; d = self.w(rec + 8)
        if d in (1, 3): return 1
        self.sb(rec + 0x19, 4)
        x1, y1, x2, y2 = self.exit_rect(self.b(rec + 0x18))
        if x2 == 0x13E: x2 = 0x13F
        self.sb(rec + 0x17, 8)
        if d == 2:
            self.sw(rec + 0x2C, 0); self.sw(rec + 0x2E, x2); self.walk_to(0, 0x13F, self.w(rec + 2))
        else:
            self.sw(rec + 0x2C, x1); self.sw(rec + 0x2E, 0x13F); self.walk_to(0, 0, self.w(rec + 2))
        self.sw(rec + 0x22, self.w(rec + 0x22) & 0xFFFB)
        return 1

    def collide_react(self, rec, idx, cls):                              # 1cc6:0766
        self.sb(rec + 0x17, cls >> 8); self.sb(rec + 0x18, cls & 0xFF)
        r = 0
        if idx == 0 and self.b(rec + 0x17) == 4:
            self.hit('exit:player')
            row = EXITS + 8 * self.b(rec + 0x18)
            r = self.leave_scene(s8(self.b(row + 1)), s8(self.b(row + 2)))
        if r == 0:
            self.set_mode(rec, 0); self.step_anim(rec, idx)
        return r

    def try_move(self, idx):                                             # 168f:19d5 -> 1 moved / 0 not
        rec = ACT + 0x34 * idx
        if self.w(rec + 4) != 4: return 0
        x = self.w(rec); y = self.w(rec + 2)
        a = self.anim_of(rec); anim = self.w(rec + 0xC); fr = self.w(rec + 0xE)
        dx, dy = self.step_adjust(self.w(rec + 8), a.word(anim, fr, 2), a.word(anim, fr, 3))
        x = u16(x + dx); y = u16(y + dy)
        if self.w(rec + 0x22) & 3: x, y = self.clip_to_target(rec, x, y)
        self.hit('move:attempt')
        if self.b(rec + 0x17) != 8:
            c = self.collide(idx, s16(x), s16(y), self.b(rec + 0x15), self.b(rec + 0x16), self.w(rec + 8))
            if c:
                if not self.collide_react(rec, idx, c): return 0
            else: self.sb(rec + 0x17, 0)
        self.sw(rec, x); self.sw(rec + 2, y); self.hit('move:committed')
        return 1

    def wall_vertex_fwd(self, a, b):                                     # 168f:1b29
        n = self.w(0x2E04); a = s16(a); b = s16(b); py = 0
        for i in range(n):
            px = self.ws(0x41AA + 4 * i); py = self.ws(0x41AC + 4 * i)
            if px <= a: continue
            if py >= b: break
        return 0xBE if py >= 0xC7 else py
    def wall_vertex_back(self, a, b):                                    # 168f:1b87
        n = self.w(0x2E04); a = s16(a); b = s16(b); py = 0
        p = 0x41A8 + 4 * n
        for i in range(n):
            py = self.ws(p); p -= 2; px = self.ws(p); p -= 2
            if px >= a: continue
            if py >= b: break
        return 0xBE if py >= 0xC7 else py

    def bump_wall(self, idx, rec):                                       # 168f:1bf0
        x = self.ws(rec); y = self.ws(rec + 0x26); d = self.w(rec + 8)
        hw = self.b(rec + 0x15); hh = self.b(rec + 0x16)
        if 1 <= d <= 4:
            if d in (1, 3): x = self.ws(rec + 0x24)
            elif d == 2:
                if not (self.ws(rec + 0x26) > self.ws(rec + 2)):
                    y = s16(self.wall_vertex_fwd(hw + x, self.ws(rec + 2) - hh) + hh + 2)
            else:
                if not (self.ws(rec + 0x26) > self.ws(rec + 2)):
                    y = s16(self.wall_vertex_back(x - hw, self.ws(rec + 2) - hh) + hh + 1)
        self.walk_to(idx, x, y)

    def bump_rect(self, idx, rec):                                       # 168f:1cbf
        x = self.w(rec); y = self.w(rec + 2); d = self.w(rec + 8)
        hw = self.b(rec + 0x15); hh = self.b(rec + 0x16)
        if 1 <= d <= 4:
            if d in (1, 3):
                x = u16(self.w(TMP) - (hw + 2)) if self.rand(2) == 0 else u16(hw + self.w(TMP + 4) + 2)
            else:
                y = u16(self.w(TMP + 2) - 2) if self.rand(2) == 0 else u16(hh + self.w(TMP + 6) + 2)
        self.walk_to(idx, x, y)

    def bump(self, idx, rec):                                            # 168f:1d68
        c = self.b(rec + 0x17); self.hit('bump:%d' % c)
        if c in (1, 2): self.bump_wall(idx, rec)
        elif c == 6 and self.b(rec + 0x19) == 6 and self.b(rec + 0x18) == 0:
            self.sb(rec + 0x19, 0); self.stop(rec)
            if self.b(rec + 0xA) == 1: self.sounds += 1
        else: self.bump_rect(idx, rec)

    def after_move(self, rec, idx, r):                                   # 168f:1de3
        if r == 0: self.bump(idx, rec)
        rr = self.equal_flags(self.w(rec), self.w(rec + 2), self.w(rec + 0x24), self.w(rec + 0x26))
        f = self.w(rec + 0x22)
        arrived = rr == 3 or ((f & 8) and rr == 1) or ((f & 0x10) and rr == 2)
        self.hit('after:arrived' if arrived else ('after:axis_switch' if (f & 3) == rr else 'after:walking'))
        if arrived:
            if f & 4:
                self.walk_to(idx, self.w(rec + 0x28), self.w(rec + 0x2A)); self.sw(rec + 0x22, self.w(rec + 0x22) & 0xFFFB)
            else: self.stop(rec)
        elif (f & 3) == rr:
            self.sw(rec + 0x22, f ^ 3); self.face_target(rec)

    def move_all(self):                                                  # 168f:1e9e
        for idx in range(11):
            rec = ACT + 0x34 * idx
            if self.w(rec + 0x1A) == 0: continue
            r = self.try_move(idx)
            if self.w(rec + 0x22) & 3: self.after_move(rec, idx, r)

    def anim_all(self):                                                  # 168f:1438 without the final 168f:12f1 (actor 10): for n in 0..9 with +0x1a != 0
        for idx in range(10):
            rec = ACT + 0x34 * idx
            if self.w(rec + 0x1A) != 0: self.step_anim(rec, idx)

    @staticmethod
    def mouse_dir(px, py, mx, my):                                       # 168f:2031 (player x, y; mouse x, y) -> 0..4
        py = s16(py - 0xE)
        dx = s16(mx - px); dy = s16(my - py)
        ax = abs(u16(px) - u16(mx)) & 0xFFFF; ay = abs(u16(py) - u16(my)) & 0xFFFF
        if dx == 0 and dy == 0: return 0
        if dy > 0 and dy > ax and ay > 2: return 3
        if dy < 0 and -dy > ax and ay > 2: return 1
        if dx > 0 and dx > ay and ax > 2: return 2
        if dx < 0 and -dx > ay and ax > 2: return 4
        return 0

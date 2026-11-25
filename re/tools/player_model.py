#!/usr/bin/env python3
"""Python model of the PLAYER CONTROLLER 168f:2100 (contracts/168f_2100.md), written from the assembly. Works on a bytearray image of the data segment like
actor_model.World; the two outside calls (cursor shape 2282:041b, cursor show/hide 1062:01a1) are recorded in self.log instead of run.

DS variables used by 168f:2100 (names are mine, from the code):
  5A04 b keyboard direction bits (1 up, 2 down, 4 left, 8 right, 0x80 modifier)   60BC w copy of it (the controller rewrites it for mouse steering)
  4188 w[16] key bits & 0xF -> direction 0..4 (0 none, 1 N, 2 E, 3 S, 4 W)          6098 w the direction asked for this tick
  5DA8 b 1 = game is running (cursor and steering active)       3D54 w 1 = choice menu / talk lock    3D50 w 1 = text shown    2E28 w input lock mask (0xF = all locked)
  4336 b left mouse button was down last tick     4338 w last mouse/key steering direction     5A0C w mouse buttons (bit1 = left)    5A14/5A16 mouse x, y
  5E5C w 0x80 flag out, 5E40 w 'any action' flag out      60BE b last scan code (0x1C = Enter)
  416E b[5][5]  [facing][wanted direction] -> direction to turn to      cursor shape far pointers at DS:94 (N) 9C (E) 98 (S) A0 (W) A4 (text) A8 (locked) AC (menu)"""
import struct
from actor_model import World, ACT, u16, s16


class Player(World):
    def __init__(self, ds, sprites=None):
        super().__init__(ds, sprites or {})
        self.log = []; self.mut = 0                 # mut != 0: deliberately wrong variants, used by emu_player.py to show the test can fail

    @staticmethod
    def mouse_dir(px, py, mx, my):                 # 168f:2031 with the exact signed / unsigned compares of the assembly (jle/jge/jl signed, jbe unsigned)
        py = u16(py - 0xE)
        dx = s16(mx - px); dy = s16(my - py)
        ax = abs(u16(px) - u16(mx)) & 0xFFFF; ay = abs(u16(py) - u16(my)) & 0xFFFF
        if dx == 0 and dy == 0: return 0
        if dy > 0 and u16(dy) > ax and ay > 2: return 3
        if dy < 0 and s16(-dy) > s16(ax) and ay > 2: return 1
        if dx > 0 and u16(dx) > ay and ax > 2: return 2
        if dx < 0 and s16(-dx) > s16(ay) and ax > 2: return 4
        return 0

    def cursor(self, idx, ptr):                    # 2282:041b(idx, far ptr read from DS:ptr / DS:ptr+2)
        self.log.append(('cursor', idx, self.w(ptr) if ptr is not None else 0, self.w(ptr + 2) if ptr is not None else 0))

    def controller(self):                          # 168f:2100
        rec = ACT
        w, b, sw, sb = self.w, self.b, self.sw, self.sb
        sw(0x60BC, b(0x5A04))
        sw(0x6098, w(0x4188 + 2 * (b(0x5A04) & 0xF)))
        if b(0x5DA8) == 1:
            if w(0x3D54) == 0 and w(0x3D50) == 0 and w(0x2E28) != 0xF:
                if b(0x4336) == 0 and w(0x6098) == 0:
                    sw(0x4338, self.mouse_dir(w(rec), w(rec + 2), w(0x5A14), w(0x5A16)))
                elif w(0x6098) != 0:
                    sw(0x4338, w(0x6098))
                sb(0x4336, 1 if (w(0x5A0C) & (1 if self.mut == 1 else 2)) else 0)
                d = u16(w(0x4338) - 1)
                if d <= 3:
                    bit = (1, 8, 2, 4)[d]            # jump table 168f:21af: dir 1 -> 21b7, 2 -> 2215, 3 -> 21e6, 4 -> 2244
                    if b(0x4336) == 1 and self.mut != 2:
                        sw(0x60BC, (w(0x60BC) & 0x80) | bit); sw(0x6098, w(0x4338))
                    self.cursor(0, (0x94, 0x9C, 0x98, 0xA0)[d])
                    self.log.append(('show', 0, 0))
                # else: jump straight to the common tail (no cursor call)
            else:
                if w(0x3D50) == 1: self.cursor(0, 0xA4)
                elif w(0x3D54) == 1: self.cursor(0, 0xAC)
                elif w(0x2E28) == 0xF: self.cursor(0, 0xA8)
                else: self.log.append(('cursor', 1, 0, 0))
                self.log.append(('show', 0, 0))
        # common tail
        if (w(0x2E28) & w(0x60BC)) != 0 or w(0x3D54) != 0:
            sw(0x6098, 0); sw(0x5E5C, 0)
        else:
            sw(0x5E5C, w(0x60BC) & 0x80)
        sw(0x5E40, 1 if (b(0x60BE) == (0x1D if self.mut == 3 else 0x1C) or (w(0x5E5C) & 0x80) or w(0x5A0C) != 0) else 0)
        mode = w(rec + 4)
        if w(rec + 0x22) & 3: return
        if w(0x3D54) != 0 and w(rec + 4) != 0 and self.mut != 4:
            self.stop(rec); return
        sw(rec + 0x24, w(rec)); sw(rec + 0x26, w(rec + 2))
        if mode == 4 and self.mut != 5: mode = 0
        if w(rec + 8) == w(0x6098) and (w(0x2E28) & w(0x60BC)) == 0: mode = 4
        self.set_dir(rec, b((0x416E + u16(w(rec + 8) * 5) + w(0x6098)) & 0xFFFF))
        self.set_mode(rec, mode)


# ---------------------------------------------------------------- more routines of the player/scene-entry/hot-spot group (same style)
from actor_model import s8, EXITS, HOT
SUB = {}                                    # outside calls that are hooked in the test: name -> return value function (args -> (ax, dx))
def ret_1d03(a): return ((a[0] * 7 + a[1] + 1) & 0xFFFF, (a[2] ^ 0x1234) & 0xFFFF)


def _init_actor(self, idx, kind):          # 168f:0fd9 (record n: zero fill by 2695:000a, mode/dir/anim defaults, collision box 4x2, clip right 319 bottom 199)
    rec = ACT + 0x34 * idx
    self.m[rec:rec + 0x34] = bytes(0x34)
    self.sw(rec + 4, 4); self.sw(rec + 8, 1)
    self.set_mode(rec, 0)
    self.set_anim(rec, 0)                   # runs BEFORE the kind byte is stored: the sprite table row of kind 0 is used
    self.sb(rec + 0xB, kind); self.sb(rec + 0x15, 4); self.sb(rec + 0x16, 2); self.sb(rec + 0xA, 0)
    self.sw(rec + 0x2E, 0x13F); self.sb(rec + 0x31, 0xC7); self.sb(rec + 0x32, 1)
    self.sw(rec + 0x1E, 0xFFFF); self.sw(rec + 0x20, 0xFFFF); self.sb(rec + 0x14, 0xFF)
    if idx == 0: self.sb(rec + 0x1C, 0x15)
    else: self.sw(rec + 0x1A, 0xA)


def _rand_wrap(self, n):                    # 168f:0762
    return 0 if s16(n) < 2 else self.rand(n)


def _portrait(self, rec):                   # 168f:12f1 (record 10 in the game tick; the tail 168f:0000 is the frame pacing wait)
    w, b, sw, sb = self.w, self.b, self.sw, self.sb
    if b(rec + 0x14) == 0xFF:
        wv = self.anim_of(rec).word(w(rec + 0xC), w(rec + 0xE), 1)
        mode = s16(wv) >> 14; param = wv & 0x3FFF
        if mode == 1:
            if s16(param) < 1: param = 1
            if s16(w(rec + 0x10)) >= param - 1:
                sw(rec + 0x10, 0); sw(rec + 0xE, w(rec + 0xE) + 1)
        else:
            sw(rec + 0xE, w(rec + 0xE) + 1)
        if s16(w(rec + 0xE)) >= s16(w(rec + 0x12)):
            sw(rec + 0xE, 0)
            if s16(w(rec + 0xC)) < 4:
                if w(0x431E) == 0:
                    if b(0x568) == 0:
                        sw(0x431C, self.rand_wrap(4))
                        if w(0x431C) == 0: sw(0x431E, 1)
                    else:
                        sw(0x431C, self.rand_wrap(3) + 1)
                        if b(0x4626) == 0: sw(0x431C, 0)
                else:
                    sw(0x431E, w(0x431E) + 1)
                    if b(0x568) in ((1,) if self.mut == 1 else (1, 2)):
                        if w(0x431E) == 1: sw(0x431E, 0)
                    elif w(0x431E) == 0xA: sw(0x431E, 0)
                self.set_anim(rec, w(0x431C))
    else:
        sw(rec + 0x10, 0)
    self.pace()


def _pace(self):                            # 168f:0000: waits until the timer counter DS:0190 >= 35 / (speed + 8), then clears it
    need = 0x23 // ((self.w(0x2E12) + 8) & 0xFFFF)
    if self.w(0x190) < need: raise RuntimeError('the real code would wait for the timer here')
    self.sw(0x190, 0)


def _place_player(self, prev_scene, prev_chapter):    # 168f:1559
    w, b, sw, sb = self.w, self.b, self.sw, self.sb
    dirv = 1; x1 = x2 = 0xA0; y1 = y2 = 0xBE
    i = 0
    while i < s16(w(0x2DFC)):
        row = EXITS + 8 * i
        if u16(b(row + 2) if self.mut == 3 else s8(b(row + 2))) == u16(prev_scene) and u16(s8(b(row + 1))) == u16(prev_chapter):
            dirv = w((0x4164 + 2 * s8(b(row))) & 0xFFFF)
            if dirv == w(0x2E5C):
                x1, y1, x2, y2 = self.exit_rect(i); break
        i += 1
    sw(ACT, ((s16(x2 - x1) >> 1) + x1)); sw(ACT + 2, ((s16(y2 - y1) >> 1) + y1)); sw(0x2E5C, dirv)
    self.set_anim(ACT, dirv - 1)
    if w(0x3D46) == 0:
        if dirv in (1, 3): sw(0x3D5C, 1)
        else:
            self.log.append(('copy_screen', w(0x5E82), w(0x5E84), w(0x59F0), w(0x59F2)))
            self.log.append(('0939',)); self.log.append(('1f2e',)); self.log.append(('13e5',))
            self.log.append(('copy_screen', w(0x59F0), w(0x59F2), w(0x5E82), w(0x5E84)))
            if dirv == 2: self.log.append(('0d47',))
            if dirv == 4: self.log.append(('0d52',))
            self.log.append(('1547',))
    if w(0x6084) == 0:
        self.log.append(('scale_palette', w(0x5E76), w(0x5E78), w(0x5E5E), w(0x5E60), b(0x2E06), 0x100))
        self.log.append(('set_palette', w(0x5E5E), w(0x5E60)))


def _reach(self, a, bb):                    # 1c9c:004b -> (x1, y1, x2, y2): the box in front of the player (a = side reach for north, b = reach distance)
    w, b = self.w, self.b
    hw, hh = b(0x2E69), b(0x2E6A); x, y = w(ACT), w(ACT + 2); d = w(0x2E5C)
    x1 = u16(x - hw - 8); y1 = u16(y - hh - 8); x2 = u16(x + hw + 8); y2 = u16(y + 8)
    if d == 1: y1 = u16(y1 - bb); y2 = u16(y2 - 0x14); x1 = u16(x1 - a); x2 = u16(x2 + a)
    if d == 2: x2 = u16(x2 + bb); x1 = u16(x1 + (0x18 if self.mut == 2 else 0x19)); y1 = u16(y1 - 0x20)
    if d == 3: y2 = u16(y2 + bb); y1 = u16(y1 + 0x14)
    if d == 4: x1 = u16(x1 - bb); x2 = u16(x2 - 0x19); y1 = u16(y1 - 0x20)
    if s16(x1) < 0: x1 = 0
    if s16(x2) > 0x13F: x2 = 0x13F
    if s16(y1) < 0: y1 = 0
    if s16(y2) > 0xC7: y2 = 0xC7
    return (s16(x1), s16(y1), s16(x2), s16(y2))


def _show_timed(self, tid, v8, off, seg):  # 1c9c:000c
    self.sw(0x60D4, 0); self.sw(0x60A6, 0x15); self.sw(0x60B2, tid)
    a = (tid & 0xFFFF, off & 0xFFFF, seg & 0xFFFF)
    self.log.append(('1d03',) + a); r = ret_1d03(a)
    self.log.append(('0483', r[0], r[1]))
    self.sw(0x60E8, v8); self.sw(0x3D50, 1); self.sb(0x3D62, 1)


def _hover(self, show):                     # 1c9c:0130 (029b = hover(1))
    w, b = self.w, self.b
    self.sw(0x3D40, 0)
    if w(0x2E28) == 0xF: return
    h = self.hotspot_hit(_reach(self, 0, 0x32))
    if h == 0: return
    self.sw(0x3D40, 1); hs = HOT + 8 * (h & 0xFF)
    self.sw(0x5E90, w(0x2E5C)); self.sw(0x5EEC, w(hs + 4)); self.sw(0x6082, w(hs + 6) - 6)
    buf = (w(0x60C8), w(0x60CA)) if b(hs + 3) == 0 else (w(0x60A2), w(0x60A4))
    if show == 0: return
    if (w(0x3D54) == 0 or w(0x3D50) == 0) != (self.mut == 5): _show_timed(self, w(hs), 0x14, *buf)


def _take(self):                            # 1c9c:01f5
    w, b = self.w, self.b
    h = self.hotspot_hit(_reach(self, 0, 0x32))
    if h == 0: return
    hs = HOT + 8 * (h & 0xFF)
    if (b(hs + 3) == 0) != (self.mut == 4):
        self.sw((2 * w(hs) + 0x392A) & 0xFFFF, 1); self.sw(0x4210, w(hs)); self.sb(hs + 2, 0)
        _show_timed(self, w(hs), 0xA, w(0x60C8), w(0x60CA)); self.sw(0x2DFE, w(0x2DFE) + 1)
    else:
        _show_timed(self, 4, 0xA, w(0x60D0), w(0x60D2))


Player.init_actor = _init_actor; Player.rand_wrap = _rand_wrap; Player.portrait = _portrait; Player.pace = _pace; Player.place_player = _place_player
Player.reach = _reach; Player.show_timed = _show_timed; Player.hover = _hover; Player.take = _take

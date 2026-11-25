#!/usr/bin/env python3
"""Python models of the input layer, written from the assembly (Step 30; contracts/input_layer.md).
Models work on a bytearray image of the data segment (m) and, for module 223E, on a bytearray of its code segment (cs: the key table lives there).

Module 223E (keyboard, mouse):
  223e:01d4  keyboard ISR (INT 09h)         223e:02d3 install key table from far pointer       223e:0427 clear key table (cs:000E, 256 bytes)
  223e:0374  timer hook: keys move the cursor   223e:03e7  timer hook: INT 33h mouse        223e:03ac  clamp the cursor
  cs:000E  word[128] key table indexed by scan code (bits 15-13 handler type, bit 12 = do not store in 5A06, bits 11-0 value)
  cs:0112  int8[17] cursor step x   cs:0123 int8[17] step y   (index = 5A02 & 0xF)   cs:0134 word[4], cs:013C word[4] mouse button translation
  cs:0144  byte[128] scan-code translation (used when DS:5A20 != 0: the French keyboard swaps A/Q, W/Z, M/;)
DS: 5A02 w cursor keys + bit 7 right button   5A04 w game direction keys   5A06 b last scan code (0 = released)   5A0A b chain to the old INT 9   5A0C w buttons
    5A0E w step shift   5A10 w clamp on   5A14/5A16 w cursor x, y   5A18 w modifier flags   5A20 w translate   5338 w last mouse button state"""
import struct


def u16(v): return v & 0xFFFF
def s16(v): v &= 0xFFFF; return v - 0x10000 if v & 0x8000 else v
def s8(v): v &= 0xFF; return v - 0x100 if v & 0x80 else v


class Mem:
    def __init__(self, ds, cs):
        self.m = bytearray(ds); self.cs = bytearray(cs); self.log = []
    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]
    def sw(self, a, v): struct.pack_into('<H', self.m, a, u16(v))
    def b(self, a): return self.m[a]
    def sb(self, a, v): self.m[a] = v & 0xFF
    def cw(self, a): return struct.unpack_from('<H', self.cs, a)[0]
    def cb(self, a): return self.cs[a]


class Input(Mem):
    # ---- 223e:01d4 keyboard interrupt. returns 'iret' | 'chain' | 'reset'. in-port values: scan (60h), p61 (61h)
    def isr(self, scan, p61, mut=0):
        w, sw = self.w, self.sw
        self.log.append(('in', 0x60))
        al = scan; ah = al
        if w(0x5A20) != 0:
            ah &= 0x80; al &= 0x7F; al = self.cb(0x144 + al); al |= ah
        bx = ((al & 0x7F) << 1); entry = self.cw(0x0E + bx)
        typ = entry >> 13
        make = (ah & 0x80) == 0
        v = entry & 0xFFF
        if typ == 1:
            if make: sw(0x5A18, w(0x5A18) | v)
            else: sw(0x5A18, w(0x5A18) & ~v)
        elif typ == 4:
            v &= 3
            if make: sw(0x5A0C, w(0x5A0C) | v)
            else: sw(0x5A0C, w(0x5A0C) & ~v)
        elif typ in (2, 3):
            di = (0x5A04 if mut == 1 else 0x5A02) if typ == 2 else (0x5A02 if mut == 1 else 0x5A04)
            cx = (v & 0xFF) >> 4 & 3; v &= 0x8F
            if make:
                sw(di, w(di) | v); sw(0x5A0C, w(0x5A0C) | cx)
            else:
                sw(di, w(di) & ~v); sw(0x5A0C, w(0x5A0C) & ~cx)
        if mut == 3 or not (entry & 0x1000):
            if not make:
                if mut != 2: self.sb(0x5A06, 0)
            else:
                self.sb(0x5A06, al)
                if al == 0x53 and (w(0x5A18) & (4 if mut == 4 else 5)) == (4 if mut == 4 else 5): return 'reset'
        if self.b(0x5A0A) != 0: return 'chain'
        self.log += [('in', 0x61), ('out', 0x61, p61 | 0x80), ('out', 0x61, p61), ('out', 0x20, 0x20)]
        return 'iret'

    # ---- 223e:02d3 / 0427
    def install(self, table):                      # table: list of (scan byte, word) up to a scan byte 0
        for s, wd in table:
            if s == 0: break
            self.cs[0x0E + ((s << 1) & 0xFF): 0x0E + ((s << 1) & 0xFF) + 2] = struct.pack('<H', wd)

    def clear_table(self): self.cs[0x0E:0x10E] = bytes(256)

    # ---- 223e:03ac clamp, 223e:0381 key cursor, 223e:03e7 mouse
    def clamp(self, mut=0):
        if self.w(0x5A10) == 0: return
        cx = s16(self.w(0x5A14)); ax = s16(self.w(0x5A16))
        if ax < 0: self.sw(0x5A16, 0)
        if ax > 0xC7: self.sw(0x5A16, 0xC7)
        if cx < 0: self.sw(0x5A14, 0)
        if cx > 0x13F: self.sw(0x5A14, 0x13F)
        if mut == 7 and cx == 0x13F: self.sw(0x5A14, 0x13E)

    def key_cursor(self, mut=0):                   # 223e:0374 -> 0381
        cl = self.w(0x5A0E) & 0xFF; dl = self.b(0x5A02) & 0xF
        sh = cl & 31
        self.sw(0x5A14, self.w(0x5A14) + ((s8(self.cb((0x123 if mut == 5 else 0x112) + dl)) << sh) & 0xFFFF))
        self.sw(0x5A16, self.w(0x5A16) + ((s8(self.cb((0x112 if mut == 5 else 0x123) + dl)) << sh) & 0xFFFF))
        self.clamp(mut)

    def mouse(self, bx, cx, dx, mut=0):            # 223e:03e7; bx = INT 33h fn 3 buttons, cx/dx = fn 0Bh motion
        bx &= 3
        if bx != self.w(0x5338):
            self.sw(0x5338, bx)
            self.sw(0x5A0C, self.cw(0x134 + 2 * bx))
            self.sw(0x5A02, (self.w(0x5A02) & (0xFF if mut == 6 else 0x7F)) | self.cw(0x13C + 2 * bx))
        self.sw(0x5A14, self.w(0x5A14) + cx); self.sw(0x5A16, self.w(0x5A16) + dx)
        self.clamp(mut)


# ======================================================================= module 112A: key dispatcher, verb popup (Step 30)
class Hang(Exception):
    """the original would loop forever (112a:04c7 when the verb-enabled table entry 0 is not positive)"""


class Keys(Mem):
    """112a:38f4 in-game key dispatcher, 112a:04c7 verb bar redraw, 112a:2e01 verb popup, 112a:0006 wait-until-released.
    Outside calls are recorded in self.log as (name, args...) exactly as the stubs of the Unicorn rig record them.
    script(t) -> dict(addr -> word/byte value) is applied at the t-th call of the frame presenter 2546:0109 (it stands for the interrupts that move the mouse and press keys);
    rets: dict name -> list of AX values the stubbed routines return."""
    def __init__(self, ds, script=None, rets=None, mut=0):
        super().__init__(ds, b''); self.script = script; self.rets = rets or {}; self.tick = 0; self.mut = mut; self.cov = {}
    def call(self, name, *a): self.log.append((name,) + a)
    def hitc(self, k): self.cov[k] = self.cov.get(k, 0) + 1
    def ret(self, name, *a):
        self.call(name, *a); return self.rets[name].pop(0) if self.rets.get(name) else 0

    def release(self):                           # stub of 112a:0006 (the real one is tested separately): inputs are released when it returns
        self.call('wait'); self.sw(0x5A0C, 0); self.sb(0x5A06, 0); self.sb(0x5A04, 0)

    def present(self):
        self.call('present')
        if self.script:
            for a, (v, n) in self.script(self.tick).items():
                (self.sw if n == 2 else self.sb)(a, v)
        self.tick += 1

    # ---- 112a:0006: three spin loops. hook(count) is called before each evaluation of a loop head (count starts at 1) and may change memory
    def wait_released(self, hook, limit=400):
        n = 0
        for addr, size in (((0x5A0C, 2), (0x5A06, 1)) if self.mut == 7 else ((0x5A0C, 2), (0x5A06, 1), (0x5A04, 1))):
            while True:
                n += 1
                if n > limit: raise Hang()
                hook(n)
                if (self.w(addr) if size == 2 else self.b(addr)) == 0: break

    # ---- small verb routines
    def use_item(self):                                       # 112a:2788: items flagged 2 (in use) go back to 1; the selected item (55e) becomes 2
        for i in range(256):
            if self.w(0x392A + 2 * i) == 2: self.sw(0x392A + 2 * i, 1)
        sel = self.w(0x55E)
        if sel != 0xFFFF and self.w((0x392A + 2 * sel) & 0xFFFF) == (0 if self.mut == 8 else 1): self.sw((0x392A + 2 * sel) & 0xFFFF, 2)

    def verbs_enable_all(self):                               # 112a:38ce: all 256 flags := 1
        for i in range(256): self.sw(0x392A + 2 * i, 1)

    def fix_selection(self):                                  # 112a:3873: if the selected flag is < 1 step down to the previous flag >= 1 (or -1); item 0 flagged 2 opens 24bd and becomes 1
        w, sw = self.w, self.sw
        if s16(w((0x392A + 2 * w(0x55E)) & 0xFFFF)) < 1:
            if s16(w(0x55E)) > 1:
                i = s16(w(0x55E)) - 1
                while True:
                    if s16(w((0x392A + 2 * i) & 0xFFFF)) >= 1: break
                    if i == -1: break
                    i -= 1
                sw(0x55E, i)
            else: sw(0x55E, 0xFFFF)
        if w(0x392A) == 2: self.call('f24bd'); sw(0x392A, 1)

    def map_gate(self):                                       # 112a:37bf: open the map screen (32e2) when nothing blocks and the scene is inside the chapter's map ranges
        w, sw = self.w, self.sw
        self.call('sound_stop')
        if w(0x3D50) != 0 or w(0x2E28) != 0 or w(0x3D54) != 0 or self.b(0x4626) != 0: return
        if w((0x3B2A + 2 * w(0x4270)) & 0xFFFF) == 1: return
        if w((0x3B2A + 2 * w(0x4272)) & 0xFFFF) == 1: return
        if w((0x3B2A + 2 * w(0x4272)) & 0xFFFF) == 2: return
        ch, sc = w(0x2DF2), s16(w(0x2DF8))
        if ch == 0 and (0 <= sc <= 0x16 or 0x1E <= sc <= 0x34 or 0x3C <= sc <= 0x52):
            self.call('map_screen'); sw(0x392A, 1)
        if ch == 6 and 0 <= sc <= 0x16:
            self.call('map_screen'); sw(0x392A, 1)

    # ---- 112a:38f4
    def key_dispatch(self):
        w, b, sw, sb = self.w, self.b, self.sw, self.sb
        sb(0x60BE, b(0x5A06))
        idx = w(0x55A); cheat = w((0x54C + 2 * idx) & 0xFFFF)
        if cheat == b(0x5A06):
            sw(0x55A, idx + 1); return self._key_end()
        if b(0x5A06) != 0: sw(0x55A, 0)
        if w(0x55A) == (6 if self.mut == 4 else 7):
            self.call('text', 0xA, 0xA, w(0x5E82), w(0x5E84), 0x9E3, 0x27C4); sw(0x55A, 0)
        if w(0x5A0C) & 1: sb(0x60BE, 0x14 if self.mut == 5 else 0x0F)
        k = (b(0x60BE) - 0x0F) & 0xFFFF
        if k > 0x18: return
        if k == 0: self.call('verb_popup')
        elif k == 5: sw(0x60E4, 1)
        elif k == 7: self.call('f2788')
        elif k == 8: self.call('cursor', 1, 0, 0); self.call('show', 0, 0); self.call('f24bd')
        elif k == 9: self.call('cursor', 1, 0, 0); self.call('show', 0, 0); self.call('f2998')
        elif k == 10: self.call('f168f_05d4')
        elif k == 13: self.call('f168f_1f9f')
        elif k == 17: self.call('cursor', 1, 0, 0); self.call('show', 0, 0); self.call('f1e9e')
        elif k == 19: sw(0x60DA, 1)
        elif k == 23: sw(0x60E2, 1)
        elif k == 24: self.call('f37bf')
        else: return
        self._key_end()

    def _key_end(self): self.call('wait')

    # ---- 112a:04c7(verb, byte)
    def verb_bar(self, v, cnt):
        w, sw = self.w, self.sw
        self.call('draw_element', 0, 0, 0, w(0x5DB4), w(0x5DB6))
        self.call('draw_element', (v if self.mut == 6 else v + 1) & 0xFFFF, 0, 0, w(0x5DB4), w(0x5DB6))
        if s16(w((0x392A + 2 * w(0x55E)) & 0xFFFF)) < 1:
            sw(0x55E, 0xFFFF)
            if s16(w(0x392A)) > 0: sw(0x55E, 0)
            else: raise Hang()
        if w(0x55E) != 0xFFFF: self.call('verb_item', w(0x55E), 0xC4, 0x0E, cnt & 0xFF, w(0x5DAA), w(0x5DAC))

    def hit(self, x, y, count=7):
        for i in range(count):
            r = (0x6FE + 10 * i) & 0xFFFF
            if s16(self.w(r)) <= s16(x) and s16(self.w(r + 4)) >= s16(x) and s16(self.w(r + 2)) <= s16(y) and s16(self.w(r + 6)) >= s16(y): return self.w(r + 8)
        return 0xFFFF

    # ---- 112a:2e01
    def popup(self):
        w, b, sw, sb = self.w, self.b, self.sw, self.sb
        A = 6; done = 0; cnt = 0
        self.call('sound_stop'); sw(0x5DAE, w(0x5DAE) + 1); self.release()
        self.call('show', 0, 0x40)
        self.call('copy_screen', w(0x59F4), w(0x59F6), w(0x5E82), w(0x5E84))
        self.call('copy_screen', w(0x59F4), w(0x59F6), w(0x59F0), w(0x59F2))
        self.call('show', 0, 0); self.call('cursor', 1, 0, 0); self.call('show', 0, 0)
        keymap = (0x22, 0x14, 0x16, 0x26, 0x18, 0x27, 0x20) if self.mut == 1 else (0x14, 0x22, 0x16, 0x26, 0x18, 0x27, 0x20)
        rx = lambda i: w((0x6FE + 10 * i) & 0xFFFF)
        while True:
            if done != 0: break
            cnt = (cnt + 1) & 0xFF
            hov = self.hit(w(0x5A14), w(0x5A16))
            if hov != 0xFFFF: sw(0x562, hov)
            self.verb_bar(w(0x562), cnt)
            self.present()
            if w(0x5A0C) == 0 and b(0x5A06) == 0 and b(0x5A04) == 0: continue
            k = 0
            if w(0x5A0C) & 1: k = 1
            elif (w(0x5A0C) & 2) and hov != 0xFFFF:
                if w(0x562) <= 6: k = keymap[w(0x562)]
            if b(0x5A04) & 8:
                if w(0x562) == A:
                    if hov == w(0x562): sw(0x5A14, w(0x5A14) - u16(rx(A) - rx(0)))
                    sw(0x562, 1 if self.mut == 2 else 0); self.hitc('right key wraps')
                else:
                    self.hitc('right key next')
                    if hov == w(0x562): self.hitc('right key moves the mouse'); sw(0x5A14, w(0x5A14) + u16(rx(w(0x562) + 1) - rx(w(0x562))))
                    sw(0x562, w(0x562) + 1)
            if b(0x5A04) & 4:
                if w(0x562) == 0:
                    self.hitc('left key wraps')
                    if hov == w(0x562): sw(0x5A14, w(0x5A14) + u16(rx(A) - rx(0)))
                    sw(0x562, A)
                else:
                    if hov == w(0x562): self.hitc('left key moves the mouse'); sw(0x5A14, w(0x5A14) + u16(rx(w(0x562)) - rx(w(0x562) - 1)) if self.mut == 3 else w(0x5A14) - u16(rx(w(0x562)) - rx(w(0x562) - 1)))
                    sw(0x562, w(0x562) - 1)
            if k == 0: k = b(0x5A06)
            self.hitc('key %02x' % k if k in (1, 0xF, 0x14, 0x16, 0x18, 0x1C, 0x20, 0x22, 0x26, 0x27) else 'other key'); self.hitc('left button on verb' if (w(0x5A0C) & 3) == 2 and hov != 0xFFFF else 'no click')
            done = self._popup_key(k, A, done)
            self.release()
        self.release(); sw(0x5DAE, w(0x5DAE) - 1); self.call('load_bg')

    def _popup_key(self, k, A, done):
        w, sw = self.w, self.sw
        def sel(v):                                   # the one-argument call of 112a:04c7: its byte argument is the stale local [bp-0xA] = 6
            sw(0x562, v); self.verb_bar(v, A)
        if k == 0x1C:
            v = w(0x562)
            if v > 6: return done
            if v == 0: sw(0x60E4, 1); return 1
            if v == 1: sw(0x60DA, 1); return 1
            if v == 2: self.ret('f2788'); return 1
            if v == 3: sw(0x60E2, 1); return 1
            if v == 4: return self.ret('f2998')
            if v == 5: return self.ret('f37bf')
            return self.ret('f1e9e')
        if k == 0x14: sw(0x60E4, 1); sel(0); self.present(); return 1
        if k == 0x22: sw(0x60DA, 1); sel(1); self.present(); return 1
        if k == 0x16: sel(2); self.present(); self.ret('f2788'); return 1
        if k == 0x26: sw(0x60E2, 1); sel(3); self.present(); return 1
        if k == 0x18: sel(4); self.present(); return self.ret('f2998')
        if k == 0x27: sel(5); self.present(); return self.ret('f37bf')
        if k == 0x20: sel(6); self.present(); return self.ret('f1e9e')
        if k in (1, 0x0F): return 2
        return done


# ======================================================================= scene-start helpers and the cursor module (Step 30)
class Screens:
    """Work screen (DS:59F0 far pointer) and background buffer (DS:5E82 far pointer) as two 64 KB segments, exactly as 2004:001b / 0059 / 0096 / 00dd move them."""
    def __init__(self, ds, scr, bg):
        self.m = bytearray(ds); self.scr = bytearray(scr); self.bg = bytearray(bg); self.log = []
    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]

    @staticmethod
    def _movsw(src, si, dst, di, cx, fwd=True):
        if fwd:
            for _ in range(cx):
                dst[di & 0xFFFF] = src[si & 0xFFFF]; dst[(di + 1) & 0xFFFF] = src[(si + 1) & 0xFFFF]; si = (si + 2) & 0xFFFF; di = (di + 2) & 0xFFFF
        else:
            for _ in range(cx):
                dst[di & 0xFFFF] = src[si & 0xFFFF]; dst[(di + 1) & 0xFFFF] = src[(si + 1) & 0xFFFF]; si = (si - 2) & 0xFFFF; di = (di - 2) & 0xFFFF
        return si, di

    def shift_left(self, n, mut=0):                       # 2004:001b(n)
        si = (self.w(0x59F0) + self.w(0)) & 0xFFFF; di = si; si = (si + n + (2 if mut == 5 else 0)) & 0xFFFF
        bx = ((0x140 - n) & 0xFFFF) >> 1
        for _ in range(200):
            si, di = self._movsw(self.scr, si, self.scr, di, bx)
            si = (si + n) & 0xFFFF; di = (di + n) & 0xFFFF

    def shift_right(self, n, mut=0):                      # 2004:0059(n): backward from the last word of the screen
        si = (self.w(0x59F0) + 0xF9FE) & 0xFFFF; di = si; si = (si - n) & 0xFFFF
        bx = ((0x140 - n) & 0xFFFF) >> 1
        for _ in range(200):
            si, di = self._movsw(self.scr, si, self.scr, di, bx, fwd=False)
            si = (si - n) & 0xFFFF; di = (di - n) & 0xFFFF

    def edge_right(self, width, off, mut=0):              # 2004:0096(width, off): background columns off.. -> right edge of the screen
        ax = self.w(0); di = (self.w(0x59F0) + ax) & 0xFFFF; si = (self.w(0x5E82) + ax) & 0xFFFF
        di = (di + 0x140) & 0xFFFF; si = (si + off) & 0xFFFF; di = (di - width) & 0xFFFF
        ax = (0x140 - width) & 0xFFFF; bx = width >> 1
        for _ in range(200):
            si, di = self._movsw(self.bg, si, self.scr, di, bx)
            si = (si + ax) & 0xFFFF; di = (di + ax) & 0xFFFF

    def edge_left(self, width, off, mut=0):               # 2004:00dd(width, off): background columns (320-off-width).. -> left edge
        ax = self.w(0); di = (self.w(0x59F0) + ax) & 0xFFFF; si = (self.w(0x5E82) + ax) & 0xFFFF
        si = (si + 0x140) & 0xFFFF; si = (si - ((off + width) & 0xFFFF)) & 0xFFFF
        ax = (0x140 - width) & 0xFFFF; bx = width >> 1
        for _ in range(200):
            si, di = self._movsw(self.bg, si, self.scr, di, bx)
            si = (si + ax) & 0xFFFF; di = (di + ax) & 0xFFFF

    def slide(self, direction, mut=0):                    # 1b34:0ccd(direction): 0xFFFF = new picture comes in from the right (0d47), 0 = from the left (0d52)
        w = self.w
        self.log.append(('copy_screen', w(0x59F4), w(0x59F6), w(0x59F0), w(0x59F2)))
        i = 0
        while i < 0x140:                                  # `cmp [bp-2], 0x140 / jl` signed
            if (direction == 0xFFFF) != (mut == 4):
                self.shift_left(0x28, mut); self.edge_right(0x28, i)
            else:
                self.shift_right(0x28); self.edge_left(0x28, i)
            self.log += [('present',), ('f168f_05d4',)]
            i += 0x28


def model_depth_insert_actors(m, mut=0):
    """168f:1f2e on a Mem-like object with .m: calls the insert (168f:08c6) for every used, visible actor record, in number order."""
    def w(a): return struct.unpack_from('<H', m, a)[0]
    for n in range(11):
        rec = 0x2E54 + 0x34 * n
        if w(rec + 0x1A) != 0 and m[rec + 0x32] != 0:
            y = w(rec + 2) & 0xFF; cnt = m[0x34DE]; i = 0
            while i < cnt and (m[0x34E0 + 2 * i] < y if mut == 6 else m[0x34E0 + 2 * i] <= y): i += 1
            tail = bytes(m[0x34E0 + 2 * i: 0x34E0 + 2 * i + 2 * (cnt - i)])
            m[0x34E0 + 2 * i + 2: 0x34E0 + 2 * i + 2 + len(tail)] = tail
            m[0x34E0 + 2 * i] = y; m[0x34E0 + 2 * i + 1] = n; m[0x34DE] = (cnt + 1) & 0xFF


class Cursor:
    """module 2282 software cursor: state words in its code segment. cs:00 busy, 02/04 x,y drawn, 06/08 rows/width of the save-under, 0A/0C far pointer of the save-under origin,
    0E/10 last drawn x,y, 12/14 far pointer of the screen drawn on, 16/18 far pointer of the shape, 1A visible flag (0xFF), 1B..11A save-under buffer (16x16), 21B shape copy (256 words)"""
    def __init__(self, ds, cs, scr):
        self.m = bytearray(ds); self.cs = bytearray(cs); self.scr = scr; self.log = []; self.ax = 0; self.dx = 0
    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]
    def sw(self, a, v): struct.pack_into('<H', self.m, a, v & 0xFFFF)
    def cw(self, a): return struct.unpack_from('<H', self.cs, a)[0]
    def scw(self, a, v): struct.pack_into('<H', self.cs, a, v & 0xFFFF)

    def set_shape(self, idx, off, seg, mut=0):            # 2282:041b(idx, far ptr): returns the old shape pointer in DX:AX
        self.ax, self.dx = self.cw(0x16), self.cw(0x18)
        if (idx & 0xFF) == 0xFF: return
        if idx == 0:
            self.cs[0x21B:0x21B + 512] = self.shape_src[:512]
            lo, hi = 0x21B, 0x2282 if mut != 1 else 0
            self.ax = 0x2282                               # `mov ax, cs` on this path clobbers the returned AX
        else:
            t = (0x5978 + 4 * ((idx - 1) & 0x3FFF)) & 0xFFFF
            lo, hi = self.w(t), self.w(t + 2)
        self.scw(0x16, lo); self.scw(0x18, hi)
        if self.cs[0x1A] == 0xFF: self.scw(0x0E, 0xFFFF); self.scw(0x10, 0xFFFF)

    def restore(self):                                     # 2282:0650: put the saved pixels back
        rows = self.cw(6)
        if rows == 0 or s16(self.cw(8)) <= 0: return
        width = self.cw(8); di = self.cw(0x0A); si = 0x1B; ax = (0x140 - width) & 0xFFFF
        for _ in range(rows):
            for k in range(width): self.scr[(di + k) & 0xFFFF] = self.cs[(si + k) & 0xFFFF]
            si = (si + width) & 0xFFFF; di = (di + width + ax) & 0xFFFF

    def show_hide(self, off, seg, mut=0):                 # 2282:0485(far ptr): segment word 0 = show, else hide
        if seg == 0:
            if self.cs[0x1A] != 0xFF:
                self.scw(0x0E, 0); self.scw(2, self.w(0x5A14)); self.scw(0x10, 0); self.scw(4, self.w(0x5A16)); self.scw(0x14, 0); self.cs[0x1A] = 0xFF
            return
        if self.cs[0x1A] != 0:
            self.cs[0x1A] = 0
            if self.w(0x59F6) == self.cw(0x14): self.restore()

    def wrapper(self, a, b):                               # 1062:01a1(a, b)
        if self.m[0x5DA8] == 1 and (self.w(0x5DA6) & 1): self.show_hide(a, b)

    def install(self):                                     # 2282:04ed
        self.cs[0x1A] = 0; self.scw(0x12, 0); self.scw(0x14, 0)
        self.log.append(('timer_hook_add', 0x6E7, 0x2282))
        self.sw(0x5A22, 0x530); self.sw(0x5A24, 0x2282); self.sw(0x5A26, 0x543); self.sw(0x5A28, 0x2282)


class Zoom:
    """The zoom effect (script ops 0x33 / 0x34; DS:3D46 = mode 1/2/3 -> 2004:0322 / 02A9 / 0236, called by the frame flip 1b34:0003 with the centre DS:2E1E, 2E20).
    The source is the work screen (DS:59F0 far pointer), the picture is written sequentially, 200 rows of 320, to the display buffer (DS:59F4 far pointer).
    Row start offsets come from the table at DS:0000 (y*320), column and row are clamped so the window stays on the screen."""
    def __init__(self, ds, src, dst):
        self.m = bytearray(ds); self.src = src; self.dst = bytearray(dst)
    def w(self, a): return struct.unpack_from('<H', self.m, a)[0]
    def put(self, di, v): self.dst[di & 0xFFFF] = v & 0xFF

    @staticmethod
    def clamp(v, lo, hi):
        v = s16(v); v = 0 if v < 0 else v          # `sub / jge`: a negative result becomes 0, then `cmp / jle` against the maximum (signed)
        return hi if v > hi else v

    def _start(self, x, y, dx, dy, mx, my, mut=0):
        ax = self.clamp(x - dx - (1 if mut == 7 else 0), 0, mx); bx = self.clamp(y - dy, 0, my + (1 if mut == 8 else 0))
        si = (self.w(0x59F0) + self.w((2 * bx) & 0xFFFF) + ax) & 0xFFFF
        return si, self.w(0x59F4)

    def zoom2(self, x, y, mut=0):                           # 2004:0322, mode 1: 160 x 100 window, every pixel twice, every row twice
        si, di = self._start(x, y, 0x50, 0x50, 0x9F, 0x63, mut)
        for _ in range(0x64):
            for _p in range(2):
                for _ in range(0xA0):
                    a = self.src[si & 0xFFFF]; si += 1; self.put(di, a); self.put(di + 1, a); di += 2
                if _p == 0: si -= 0xA0
            si += 0xA0

    def zoom3(self, x, y, mut=0):                           # 2004:02A9, mode 2: 106 x 66 window, 3x3 pixels (+2 spare columns), then two black rows
        si, di = self._start(x, y, 0x35, 0x32, 0xD5, 0x85, mut)
        for _ in range(0x42):
            for p in range(3):
                for _ in range(0x6A):
                    a = self.src[si & 0xFFFF]; si += 1
                    self.put(di, a); self.put(di + 1, a); self.put(di + 2, a); di += 3
                self.put(di, a); self.put(di + 1, a); di += 2           # the stosw after each row: two more pixels of the last colour
                si -= 0x6A if p < 2 else 0
            si += 0xD6
        for k in range(0x280): self.put(di + k, 0)

    def zoom4(self, x, y, mut=0):                           # 2004:0236, mode 3: 80 x 50 window, 4x4 pixels
        si, di = self._start(x, y, 0x28, 0x2C, 0xEF, 0x95, mut)
        for _ in range(0x32):
            for _c in range(0x50):
                a = self.src[si & 0xFFFF]; si += 1
                for r in range(4):
                    for k in range(4): self.put(di + r * 320 + k, a)
                di += 4
            di += 0x3C0
            si += 0xF0


class Dissolve:
    """2004:0190 (consumer of DS:3D5C, called by the frame flip 1b34:0003 when 3D5C == 1, no zoom, no fade): clears 3D5C, then 7 phases (start offset 0..6) copy every 7th byte
    (0x23B6 bytes per phase) from the work screen segment (DS:59F2) to the display segment (DS:59F6), waiting two vertical retraces before each phase."""
    def __init__(self, ds, src, dst):
        self.m = bytearray(ds); self.src = src; self.dst = bytearray(dst); self.log = []
    def run(self, mut=0):
        struct.pack_into('<H', self.m, 0x3D5C, 0)
        for phase in range(7):
            self.log += [('wait_vretrace',), ('wait_vretrace',)]
            si = phase
            for _ in range(0x23B6 if mut != 9 else 0x23B5):
                self.dst[si & 0xFFFF] = self.src[si & 0xFFFF]; si += 7 if mut != 10 else 6

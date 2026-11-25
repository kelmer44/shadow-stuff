#!/usr/bin/env python3
"""Step 33 (d): Python model of the script-interpreter commands that call other modules (written from the assembly of 18dd:xxxx, contracts/script_commands.md).
Extends the Step 26 model (tools/emu_script.py: Model, Mem, var_addr, compare).  Every call to another module is appended to `log` as (name, 16-bit argument words as pushed, top of stack first)
and, where the original uses a result, the result comes from the shared Env queue (step33_common.Env) in the same order as the stand-in of the real run.
Real routines that the real run executes inside these commands and that are modelled here (not stand-ins): 234a:000e box overlap, 18dd:162e / 1b35 / 1722 rectangle and proximity tests,
 18dd:1d03 text pointer (with the CRT far-pointer add 1000:0395), 18dd:1d49 show_text, 18dd:1e18 say, 18dd:0a12 palette group fade, 1cc6:0170 clamp, 168f:0762 + 27b5:0011 random,
 1b34:077c, the wait routines 18dd:218b / 21cc / 22f5 / 2261 and the interpreter prelude.
MUT=n (environment) selects deliberately wrong behaviour; the test must fail for each."""
import os, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_script import Mem, Model, var_addr, compare, START, REC, ACT, s16, u16
from emu_puzzle import DS
from step33_common import sx8

MUT = int(os.environ.get('MUT', '0'))
SC = 0x7000


def padd(seg, off, lo, hi):
    """1000:0395, positive offsets only (the tests never generate a negative one): far pointer + 32-bit offset, normalised. Returns (off, seg)."""
    ax = off + lo; carry = ax > 0xFFFF; ax &= 0xFFFF
    dx = (seg + (0x1000 if carry else 0)) & 0xFFFF
    ch = ((hi & 0xFF) << 4) & 0xFF
    dx = ((((dx >> 8) + ch) & 0xFF) << 8) | (dx & 0xFF)
    dx = (dx + (ax >> 4)) & 0xFFFF
    return ax & 0xF, dx


class Cmd(Model):
    def __init__(self, mem, prog, n, rec_far, env, far, poll=None):
        super().__init__(mem, prog, n, rec_far)
        self.env = env; self.far = far; self.poll = poll; self.pollt = 0
    # ---- helpers
    def call(self, name, *args): self.log.append((name,) + tuple(a & 0xFFFF for a in args))
    def ret(self, name): return self.env.pop(name)
    def x2(self): return (self.u8() * 2) & 0xFFFF                          # 18dd:0242
    def aptr(self, idx): return (ACT + 0x34 * (idx & 0xFFFF)) & 0xFFFF       # 18dd:00ac (idx already sign-extended to a word)
    def owner(self): return sx8(self.m.by(self.r + 8)) & 0xFFFF
    def A(self): return self.aptr(self.owner())
    def fw(self, seg, off): return struct.unpack_from('<H', self.far[seg], off & 0xFFFF)[0] if False else (self.far[seg][off] | self.far[seg][off + 1] << 8)
    def fsw(self, seg, off, v): self.far[seg][off] = v & 0xFF; self.far[seg][off + 1] = (v >> 8) & 0xFF
    def skip(self, n): self.ip += n
    def set_pos(self, idx, x, y):                                           # 168f:1ef4 (run for real here): x, y, byte +0x19 := 0, word +0x22 := 0
        m = self.m; a = self.aptr(idx); m.sw(a, x); m.sw(a + 2, y); m.sb(a + 0x19, 0); m.sw(a + 0x22, 0)
    def flag_or(self, v): self.m.sb(self.r + 9, self.m.by(self.r + 9) | v)
    def flag_and(self, v): self.m.sb(self.r + 9, self.m.by(self.r + 9) & v)
    def yld(self): self.m.sw(0x60C6, 1); self.yield_ = True

    # ---- real helpers, modelled
    def overlap(self, a, b):                                               # 234a:000e (inclusive, signed)
        return int(not (s16(a[0]) > s16(b[2]) or s16(a[1]) > s16(b[3]) or s16(a[2]) < s16(b[0]) or s16(a[3]) < s16(b[1])))
    def pbox(self, actor):                                                  # box of an actor: (x - w, y - h, x + w, y)
        m = self.m; w = m.by(actor + 0x15); h = m.by(actor + 0x16); x = m.w(actor); y = m.w(actor + 2)
        return (u16(x - w), u16(y - h), u16(w + x), y)
    def rect_test(self, a):                                                 # 18dd:1b35(x1, y1, x2, y2) vs the player
        return self.overlap(a, self.pbox(ACT))
    def read_rect_store(self):                                              # 18dd:162e: reads x2 b x2 b, stores them in rec +0xE.. and tests
        m = self.m; r = self.r
        x1 = self.x2(); m.sw(r + 0xE, x1)
        y1 = self.u8(); m.sw(r + 0x10, y1)
        x2 = self.x2(); m.sw(r + 0x12, x2)
        y2 = self.u8(); m.sw(r + 0x14, y2)
        return self.overlap((x1, y1, x2, y2), self.pbox(ACT))
    def near(self, a, b, tx, ty):                                           # 18dd:1722
        pa = self.aptr(a); pb = self.aptr(b); m = self.m
        A = self.pbox(pa)
        hx = s16(tx) >> 1; hy = s16(ty) >> 1; bx = m.w(pb); by = m.w(pb + 2)
        B = (u16(bx - hx), u16(by - hy), u16(hx + bx), u16(hy + by))
        return self.overlap(A, B)
    def clamp(self, x, y, hw, hh):                                          # 1cc6:0170
        m = self.m; fl = lambda i: m.by(0x339E + (i & 0xFFFF))
        if s16(x - hw) < 0: x = hw + 1
        if s16(x + hw) > 0x13F: x = 0x13F - hw - 1
        if not (s16(y - hh) > fl(x - hw)): y = fl(x - hw) + hh + 2
        if not (s16(y - hh) > fl(x + hw)): y = fl(x + hw) + hh + 2
        if s16(y) > 0xC7: y = 0xC7
        return u16(x), u16(y)
    def rand(self):                                                         # 27b5:0011
        m = self.m; seed = (m.w(0x5D6C) << 16) | m.w(0x5D6A)
        seed = (seed * 0x015A4E35 + 1) & 0xFFFFFFFF
        m.sw(0x5D6C, seed >> 16); m.sw(0x5D6A, seed & 0xFFFF)
        return (seed >> 16) & 0x7FFF
    def menu_ptr(self, n, off, seg):                                        # 18dd:1d03 -> (ax, dx)
        bx = (off + ((n << 2) & 0xFFFF)) & 0xFFFF
        lo = self.fw(seg, bx); hi = self.fw(seg, bx + 2)
        a, d = padd(seg, off, lo, hi)
        return padd(d, a, 1, 0)
    def show_text(self, a, text, colour):                                   # 18dd:1d49
        m = self.m
        m.sw(0x60D4, a); m.sw(0x60B2, text)
        boff, bseg = m.w(0x60A2), m.w(0x60A4)
        self.fsw(bseg, boff + 2, 0); self.fsw(bseg, boff, 4)
        self.call('load_text', m.w(0x2E16) + 3, m.w(0x60B2), boff + 4, bseg); self.ret('text')
        v = m.by(0x568)
        if v == 0:
            ax, dx = self.menu_ptr(0, boff, bseg); self.call('measure', ax, dx)
        if v == 2: self.call('voice_play', m.w(0x60B2))
        if v == 1:
            ax, dx = self.menu_ptr(0, boff, bseg); self.call('measure', ax, dx)
            self.call('voice_play', m.w(0x60B2))
        m.sw(0x3D50, 1); m.sw(0x60A6, colour)
    def say(self, actor, text, anim):                                       # 18dd:1e18
        m = self.m; A = self.aptr(actor)
        self.show_text(actor, text, m.by(A + 0x1C) if MUT != 61 else 0)
        if anim != 0xFF:
            m.sw(0x3D34, m.w(A + 0xC)); m.sw(0x60E6, sx8(m.by(A + 0x14)) & 0xFFFF); m.sw(0x60D6, m.w(A + 0xE))
            self.call('set_anim', A, DS, anim); m.sw(A + 6, 2)
        else: m.sw(0x3D34, 0xFFFF)
        self.flag_or(0x40); self.yld()
    def fade_group(self, group, level):                                     # 18dd:0a12
        m = self.m; g16 = (group << 4) & 0xFFFF; g48 = (g16 * (3 if MUT != 47 else 2)) & 0xFFFF
        self.call('scale_palette', m.w(0x5E76) + g48, m.w(0x5E78), m.w(0x5E5E) + g48, m.w(0x5E60), level, 0x10)
        self.call('vretrace')
        self.call('dac', m.w(0x5E5E) + g48, m.w(0x5E60), g16, 0x10)

    # ---- prelude and waits (18dd:2489 up to the dispatch loop)
    def run(self):
        m = self.m; r = self.r
        if m.by(r + 9) & 0x20: self.sync(); return
        for bit, fn in ((8, self.w_sync), (2, self.w_sleep), (1, self.w_walk), (4, self.w_anim), (0x10, self.w_menu), (0x40, self.w_speech)):
            if m.by(r + 9) & bit: fn()
        self.sync_ip_before = self.ip
        if m.w(0x60C6): self.sync(); return                                  # a wait has asked to stop: the dispatch loop is not entered
        steps = 0
        while not self.yield_ and not m.w(0x60C6):
            steps += 1
            if steps > 400: raise RuntimeError('model: step limit')
            op = self.u8(); self.exec(op)
        self.sync()
    def w_sync(self):                                                       # 20c8
        m = self.m; r = self.r; o = m.w(r + 0xA); t = (REC + 0x16 * o) & 0xFFFF
        if (m.by(t + 9) & 8) and (m.w(t + 0xA) == m.w(0x5EEA) or MUT == 73):
            m.sb(t + 9, m.by(t + 9) & 0xF7); m.sw(t + 0xA, 0); self.flag_and(0xF7); m.sw(r + 0xA, 0)
        else: m.sw(0x60C6, 1)
    def w_sleep(self):                                                      # 2239
        m = self.m; r = self.r
        if m.w(r + 0xA) > 0: m.sw(r + 0xA, m.w(r + 0xA) - 1)
        if m.w(r + 0xA) == 0: self.flag_and(0xFD)
        else: m.sw(0x60C6, 1)
    def w_walk(self):                                                       # 21cc
        m = self.m; A = self.A()
        if (m.w(A + 0x22) & 3) and m.w(A + 0x1A) != 0: m.sw(0x60C6, 1)
        else:
            self.flag_and(0xFE if MUT != 71 else 0xFD); self.call('set_anim', A, DS, 0)
        if m.w(0x3D44): pass                                                 # var_address(8) result unused (real, no effect)
    def w_anim(self):                                                       # 218b
        m = self.m; A = self.A()
        if m.w(A + 0xE) == u16(m.w(A + 0x12) - (1 if MUT != 72 else 0)): self.flag_and(0xFB)
        else: m.sw(0x60C6, 1)
    def w_menu(self):                                                       # 22f5
        m = self.m; r = self.r
        if m.w(0x3D54) == 0:
            self.flag_and(0xEF)
            e = 0x5E9A + (m.w(0x3D56) * 10 & 0xFFFF)
            self.ip = m.w(e + 6)                                            # IP far := entry (segment word +8 is the program segment in these tests)
            if MUT != 51: self.rel()
        else: m.sw(0x60C6, 1)
    def w_speech(self):                                                     # 2261
        m = self.m; r = self.r
        if m.w(0x3D50) != 0: m.sw(0x60C6, 1); return
        self.flag_and(0xBF)
        if m.w(0x60D4) == 0xA:
            if m.w(0x3D34) != 0xFFFF: m.sb(ACT + 0x34 * m.w(0x3D34) + 0x32, 1)
            m.sw(0x3076, 0); m.sw(0x3D5C, 1)
        elif m.w(0x3D34) != 0xFFFF:
            A = self.aptr(m.w(0x60D4)); self.call('set_anim', A, DS, m.w(0x3D34))
            m.sb(A + 0x14, m.by(0x60E6)); m.sw(A + 0xE, m.w(0x60D6) if MUT != 50 else m.w(0x60D6) + 1); m.sw(0x3D34, 0xFFFF)

    # ---- the commands
    def walk_axis(self, axis, b):                                           # 18dd:1308 (04 / 05): b is the operand byte
        m = self.m; A = self.A(); m.sw(A + 6, 0)
        x, y = m.w(A), m.w(A + 2)
        if axis == 0: x = (b << 1) & 0xFFFF
        else: y = b
        self.walk_call(axis, x, y, A)
    def walk_call(self, axis, x, y, A, mark=True):
        m = self.m; self.call('walk_to', self.owner(), x, y)
        if self.ret('walk')[0]:
            if mark: m.sw(A + 0x22, m.w(A + 0x22) | ((8 if axis == 0 else 0x10) if MUT != 41 else (0x10 if axis == 0 else 8)))
            self.flag_or(1); self.yld()
    def exec(self, op):
        m = self.m; r = self.r; MU = MUT
        if op == 0x01:
            b = self.u8(); A = self.A(); m.sw(A + 6, 0); self.call('set_dir', A, DS, b)
        elif op == 0x04: self.walk_axis(0, self.u8())
        elif op == 0x05: self.walk_axis(1, self.u8())
        elif op in (0x0F, 0x10):                                            # 13c0
            b = self.u8(); A = self.A(); m.sw(A + 6, 0)
            if op == 0x0F: x, y = u16(m.w(ACT) + b), m.w(A + 2); ax = 0
            else: x, y = m.w(A), u16(m.w(ACT + 2) + b); ax = 1
            self.walk_call(ax, x, y, A)
        elif op == 0x11:
            b1 = sx8(self.u8()); b2 = sx8(self.u8()); A = self.A(); m.sw(A + 6, 0)
            x = u16(b1 + m.w(ACT)); y = u16(b2 + m.w(ACT + 2))
            if MU != 42: x, y = self.clamp(x, y, m.by(A + 0x15), m.by(A + 0x16))
            if MUT != 75: m.sw(A + 0x22, 0)
            self.call('walk_to', self.owner(), x, y)
            if self.ret('walk')[0]: self.flag_or(1); self.yld()
        elif op == 0x24:
            x = self.x2(); b = self.u8(); A = self.A(); m.sw(A + 6, 0)
            self.call('walk_to', self.owner(), x, b)
            if self.ret('walk')[0]: self.flag_or(1); self.yld()
        elif op == 0x07:
            x = self.x2(); y = self.u8(); self.set_pos(self.owner(), x, y)
        elif op == 0x30:
            self.set_pos(self.owner(), m.w(ACT), u16(m.w(ACT + 2) + 1))
        elif op == 0x0E:
            if self.read_rect_store() == 0: self.rel()
            else: self.skip(2)
        elif op in (0x3F, 0x42):
            f = 0x60E4 if op == 0x3F else 0x60E2
            if m.w(f) == 0: self.skip(4); self.rel()
            elif self.read_rect_store() == 0: self.rel()
            else: self.skip(2); m.sw(f, 0)
        elif op in (0x3E, 0x41):
            f = 0x60E4 if op == 0x3E else 0x60E2
            if m.w(f) == 0: self.skip(1); self.rel()
            else:
                b = self.u8()
                if self.near(0, b, 0x28 if MU != 43 else 0x20, 0x28) == 0: self.rel()
                else: self.skip(2); m.sw(f, 0)
        elif op == 0x61:
            b1 = self.u8(); b2 = self.u8(); b3 = self.u8()
            if self.near(self.owner(), b1, b2, b3) == 0: self.rel()
            else: self.skip(2)
        elif op == 0x27:
            if bool(self.rect_test((m.w(r + 0xE), m.w(r + 0x10), m.w(r + 0x12), m.w(r + 0x14)))) != (MU == 44): self.ip -= 1; self.yld()
        elif op == 0x28:
            x1 = self.x2(); m.sw(r + 0xE, x1); y1 = self.u8(); m.sw(r + 0x10, y1); x2 = self.x2(); m.sw(r + 0x12, x2); y2 = self.u8(); m.sw(r + 0x14, y2)
            if self.rect_test((x1, y1, x2, y2)) == 0: self.ip -= 5; self.yld()
        elif op == 0x12:
            b = self.u8()
            if b == 0: m.sw(0x6098, 0); m.sw(0x2E28, 0xF); self.call('actor_stop', ACT, DS)
            else: m.sw(0x2E28, (m.w(0x2E28) | m.w(0x4570 + 2 * b)) if MUT != 65 else m.w(0x4570 + 2 * b))
        elif op == 0x14:
            A = self.A()
            px, py = m.w(ACT), m.w(ACT + 2)
            self.call('dir_toward', m.w(A), m.w(A + 2), px, py); d = self.ret('dir')[0]
            m.sw(A + 6, 0); self.call('set_dir', A, DS, d)
        elif op == 0x16:
            n = self.u8(); m.sw(0x41A8, n); a = 0x41AA
            for i in range(n):
                m.sw(a, self.x2()); a += 2; m.sw(a, self.u8()); a += 2
            if MUT != 62: self.call('floor_line')
        elif op == 0x1E:
            b1 = self.u8(); b2 = self.u8(); w = self.u16(); b4 = self.u8(); b5 = self.u8()
            m.sw(0x3D5A, b5); m.sw(0x60DC, self.ip); m.sw(0x60DE, SC)
            self.ip = u16(self.ip + b5 * (3 if MUT != 52 else 2)); self.call('effect', b1, b2, w, b4); self.yld()
        elif op == 0x25: m.sw(0x2E22, 1); m.sb(0x2E06, 0)
        elif op == 0x26:
            b = self.u8(); m.sb(0x2E06, b)
            self.call('scale_palette', m.w(0x5E76), m.w(0x5E78), m.w(0x5E5E), m.w(0x5E60), m.by(0x2E06), 0x100)
            self.call('set_palette', m.w(0x5E5E), m.w(0x5E60))
        elif op == 0x29:
            if m.by(r + 8) != 0:
                A = self.A(); m.sw(A + 0x1A, 0 if MUT != 64 else 1)
                if m.by(A + 0xB) != 0xFF: self.call('free_actor_slot', A, DS)
        elif op == 0x2D:
            b1 = self.u8(); b2 = self.u8(); A = self.A()
            m.sw(A + 0xC, b1); m.sw(A + 0x12, 0 if MUT != 63 else b2); m.sw(A + 6, 2); m.sb(A + 0x14, b2); m.sw(A + 0xE, b2)
        elif op == 0x2E: self.call('jingle', self.u8())
        elif op == 0x32:
            b = self.u8(); m.sw(0x5E62, self.x2()); m.sw(0x5E64, self.u8())
            if b == 0: m.sw(0x3D58, 0)
            elif b == 1:
                m.sw(0x3D58, 1); self.call('f02a1', m.w(0x5E62), m.w(0x5E64), 0x32, 0x1F4)
            elif b == 2: m.sw(0x3D5C, 1 if MUT != 76 else 2)
            elif b == 3:
                self.call('font_colour', 0x49); self.call('font_draw', m.w(0x5E62), m.w(0x5E64), m.w(0x59F0), m.w(0x59F2), 0x457A, DS)
            else: raise RuntimeError('native call index >= 4 is not defined')
        elif op in (0x33, 0x34):
            if op == 0x33: m.sw(0x2E1E, self.x2()); m.sw(0x2E20, self.u8())
            else:
                A = ACT + 0x34 * self.u8(); m.sw(0x2E1E, m.w(A) if MUT != 66 else m.w(A + 2)); m.sw(0x2E20, m.w(A + 2) if MUT != 66 else m.w(A))
            old = m.w(0x3D46); m.sw(0x3D46, self.u8())
            if (old != 0 and m.w(0x3D46) == 0) != (MUT == 53): m.sw(0x3D38, 1)
        elif op == 0x35: self.choice_menu()
        elif op == 0x36:
            w = self.u16(); b = self.u8(); A = self.A()
            self.show_text(self.owner(), w, m.by(A + 0x1C)); m.sw(0x60E8, b)
        elif op == 0x3A:
            m.sw(0x2E14, (self.u8() << 1) & 0xFFFF); self.call('load_bg')
        elif op == 0x49:
            m.sw(0x60D8, 1); m.sw(0x5E4C, self.x2()); m.sw(0x5E4E, self.u8()); m.sw(0x5E50, self.x2()); m.sw(0x5E52, self.u8())
        elif op == 0x4C: self.u8(); m.sw(0x3D3E, 1); self.yld()
        elif op == 0x4D:
            b = self.u8()
            if b == 0xFF: self.call('music_stop')
            else: self.call('music_play', b)
        elif op == 0x4E: self.call('music_vol', self.u8())
        elif op == 0x4F:
            b = self.u8()
            m.sw(0x5E74, 0 if s16(b) < 2 else self.rand() % (b if MUT != 48 else b - 1))
        elif op == 0x51: self.u8(); self.u8(); self.u8(); self.u8()
        elif op == 0x52:
            b1 = self.u8(); w = self.u16(); b3 = self.u8(); m.sw(0x420E, 0); self.say(b1, w, b3)
        elif op == 0x56: self.wait_click()
        elif op == 0x57:
            self.anim(self.u8()); self.flag_or(4); self.yld()
        elif op == 0x58: self.anim(self.u8())
        elif op == 0x59: self.dialogue_line()
        elif op == 0x5A:
            m.sb(r + 8, self.u8())
            if m.by(r + 8) != 0: self.call('actor_init', m.by(r + 8), 0xFFFF if MUT != 68 else 0)
        elif op == 0x5B:
            A = self.A(); b = self.u8(); self.call('free_actor_slot', A, DS)
            self.call('slot_get', m.w(0x3D5E), (sx8(b) & 0xFFFF) if MUT != 54 else b); m.sb(A + 0xB, self.ret('slot')[0]); m.sw(0x3D5E, 0)
        elif op == 0x5D: m.sw(0x6096, self.u8()); m.sw(0x6084, 1 if MUT != 67 else 2)
        elif op == 0x5E: m.sw(0x6096, self.u8()); m.sw(0x6084, 2)
        elif op == 0x5F:
            g = self.u8(); l = self.u8(); self.fade_group(g, l)
        elif op == 0x60: m.sw(0x2E16, self.u8()); self.call('voice_open')
        elif op == 0x63: self.sample(self.u8())
        elif op == 0x64: self.sample_rep(self.u8(), self.u8())
        elif op == 0x65: self.call('red', self.u8())
        elif op == 0x66: self.call('white', self.u8())
        elif op in (0x00, 0x0B, 0x0C, 0x0D, 0x18, 0x31, 0x4B, 0x67):
            raise RuntimeError('hang opcode: the interpreter loops for ever')
        else: super().exec(op)

    def anim(self, b):                                                      # 18dd:0631
        m = self.m; A = self.A(); self.call('set_anim', A, DS, b); m.sw(A + 6, 2)
    def dialogue_line(self):                                                # 18dd:1f34
        m = self.m
        b1 = self.u8(); w = self.u16(); b3 = self.u8(); b4 = self.u8()
        self.call('slot_get', m.w(0x3D5E), b4); slot = self.ret('slot')[0]
        self.call('actor_init', 0xA, sx8(slot & 0xFF) & 0xFFFF)
        if b1 != 0xFFFF:
            m.sw(0x307A, 0); m.sw(0x307C, 0xA0); m.sb(0x3078, m.by(ACT + 0x34 * b1 + 0x1C))
        m.sw(0x3D5E, 0); self.set_pos(0xA, 0, 0xC7 if MUT != 49 else 0xC8); self.say(0xA, w, b3)
        m.sw(0x3D34, b1); m.sw(0x3D5C, 1)
    def sample(self, b):                                                    # 18dd:0737
        m = self.m
        if b == 0xFF:
            self.call('sample_stop'); m.sw(0x420C, 0xFFFF); return
        self.call('is_playing')
        if self.ret('playing')[0]: return
        if m.by(0x4626) != 0 and MUT != 46: return
        if m.w(0x420C) != b:
            self.call('ems', 0, 1, 2, 3); self.call('load_into', 0x4582, DS, b, m.w(0x5E7E), m.w(0x5E80)); m.sw(0x420C, b)
        if m.w(0x2E10) == 0 and MUT != 69: return
        m.sb(0x4366, 1); self.call('play_once', m.w(0x5E7E), m.w(0x5E80))
    def sample_rep(self, b1, b2):                                           # 18dd:07c9
        m = self.m
        self.call('is_playing')
        if self.ret('playing')[0]: return
        if m.w(0x420C) != b1:
            self.call('ems', 0, 1, 2, 3); self.call('load_into', 0x458A, DS, b1, m.w(0x5E7E), m.w(0x5E80)); m.sw(0x420C, b1)
        if m.w(0x2E10) == 0: return
        m.sb(0x4366, 1); self.call('play_rep', m.w(0x5E7E), m.w(0x5E80), b2) if MUT != 70 else self.call('play_rep', m.w(0x5E7E), b2, m.w(0x5E80))
    def choice_menu(self):                                                  # 18dd:0c13
        m = self.m; r = self.r
        m.sw(0x3D54, 0); m.sb(0x3D62, 0); m.sw(0x3D50, 0)                   # 1b34:077c (real)
        w = self.u16(); m.sw(0x60B6, w)
        boff, bseg = m.w(0x60A2), m.w(0x60A4)
        self.fsw(bseg, boff + 2, 0); self.fsw(bseg, boff, 0x1C)
        acc = 0
        if w != 0xFFFF:
            self.call('load_text', m.w(0x2E16) + 3, m.w(0x60B6), boff + 0x1C, bseg); ax, dx = self.ret('text'); acc = (dx << 16) | ax
            ax, dx = self.menu_ptr(0, boff, bseg); m.sw(0x609A, ax); m.sw(0x609C, dx)
        m.sw(0x5E58, self.x2()); m.sw(0x5E5A, self.u8()); m.sw(0x5E66, self.u8())
        e = 0x5E9A
        for i in range(s16(m.w(0x5E66))):
            w2 = self.u16(); m.sw(e, w2)
            val = (acc + 0x1C) & 0xFFFFFFFF
            bx = (boff + ((i + 1) * 4 & 0xFFFF)) & 0xFFFF
            self.fsw(bseg, bx + 2, val >> 16); self.fsw(bseg, bx, val & 0xFFFF)
            self.call('load_text', m.w(0x2E16) + 3, w2, boff + acc + 0x1C, bseg); ax, dx = self.ret('text'); acc = (acc + ((dx << 16) | ax)) & 0xFFFFFFFF
            ax, dx = self.menu_ptr(i + 1, boff, bseg); m.sw(e + 2, ax); m.sw(e + 4, dx)
            if MUT == 45: self.ip += 2
            m.sw(e + 6, self.ip); m.sw(e + 8, SC)
            if MUT != 45: self.ip += 2
            e += 10
        if m.w(0x60B6) == m.w(0x5E9A): m.sw(0x60B6, 0xFFFF)
        m.sw(0x463C, 0xFFFF); m.sw(0x3D56, 0); m.sw(0x3D54, 1)
        self.flag_or(0x10); m.sw(0x60C6, 1); self.yield_ = True
        self.call('wait'); self.call('draw_menu')
    def wait_click(self):                                                   # 18dd:0688
        m = self.m
        def poll(pt):
            a, b, c = self.poll(self.pollt, pt); self.pollt += 1
            m.sw(0x5A0C, a); m.sb(0x5A04, b); m.sb(0x5A06, c)
        poll(1)
        while m.w(0x5A0C) != 0: poll(1)
        poll(2)
        while m.by(0x5A04) != 0: poll(2)
        poll(3)
        while m.by(0x5A06) != 0: poll(3)
        while True:
            poll(4)
            if m.by(0x5A06) != 0 or m.by(0x5A04) != 0 or m.w(0x5A0C) != 0: break
            if MUT != 74: self.rand()

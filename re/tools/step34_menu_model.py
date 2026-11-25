#!/usr/bin/env python3
"""Step 34 (b)(c): Python models written from the assembly of the menu / speech-text routines (contracts/menu_speech.md):
 1b34:0caf frame housekeeping, 1b34:0b52 speech-text tick, 1b34:078e menu text drawing, 1b34:0966 menu update (keys / mouse / selection), 168f:1fc8 menu accept,
 1f04:0579 voice-only menu drawing, 1b34:0f1e pointer line, 1b34:10b9 clear screen, 1b34:15f4 exit-box outlines.
Calls to other modules go to `log` as (name, words as pushed, FIRST PARAMETER FIRST); results come from the shared Env queue in the same order as the stand-ins of the real run.
MUT=n selects one deliberately wrong behaviour; the tests must fail for each."""
import os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_script import s16, u16
from emu_puzzle import DS

MUT = int(os.environ.get('MUT', '0'))
ACT = 0x2E54


class MM:
    def __init__(self, mem, env):
        self.m = mem; self.env = env; self.log = []
    def W(self, a): return self.m.w(a)
    def call(self, name, *a): self.log.append((name,) + tuple(x & 0xFFFF for x in a))
    def reset077c(self): self.m.sw(0x3D54, 0); self.m.sb(0x3D62, 0); self.m.sw(0x3D50, 0)
    def measure(self, a, b):                                    # stand-in of 1b34:0483: arguments logged, side effects scripted
        self.call('measure', a, b); v = self.env.pop('measure'); m = self.m
        for adr, val in zip((0x5EEE, 0x5EF0, 0x60C4, 0x3D52, 0x5E54, 0x5E56, 0x60E8), v): m.sw(adr, val)

    # ---- 1b34:0caf
    def housekeeping(self):
        m = self.m
        if m.w(0x3D50) != 0 or m.by(0x3D62) != 0: self.call('speech_tick')
        if m.w(0x3D54) != 0 and MUT != 1: self.call('menu_update')

    # ---- 1b34:0b52
    def speech_tick(self):
        m = self.m; W = m.w
        rec = u16(ACT + 0x34 * W(0x60D4))
        if W(rec + 0x1E) != 0xFFFF: x = W(rec + 0x1E); y = W(rec + 0x20)
        else: x = W(rec); y = u16(W(rec + 2) - (W(0x5EF0) + (0x32 if MUT != 4 else 0x30)))
        if (W(0x420E) == 0) != (MUT == 14):
            pad = W(0x5EEE) + W(0x4600)
            self.call('frame', x - pad, y - W(0x4600), x + pad, y + W(0x5EF0))
        self.call('text_block', W(0x6086), W(0x6088), x + 1, y, W(0x60A6), 0)
        m.sw(0x60C4, W(0x60C4) - 1); mode = m.by(0x568)
        done = s16(W(0x60C4)) <= 0
        if mode == 0 and done:
            m.sw(0x3D50, W(0x3D52))
            if W(0x3D52): self.measure(W(0x5E54), W(0x5E56))
            else: self.reset077c()
        if mode == 1 and done:
            m.sw(0x3D50, W(0x3D52))
            if W(0x3D52): self.measure(W(0x5E54), W(0x5E56))
            elif W(0x427E) == 0 and (m.by(0x4626) == 0 or MUT == 5): self.reset077c()
            else: m.sw(0x60C4, 2); m.sw(0x3D50, 1)
        if mode == 2 and done and MUT != 17:
            m.sw(0x3D50, W(0x3D52))
            if W(0x3D52): self.measure(W(0x5E54), W(0x5E56))
            elif W(0x427E) == 0 and m.by(0x4626) == 0: self.reset077c()

    # ---- 1b34:078e
    def draw_menu(self):
        m = self.m; W = m.w
        if m.by(0x568) in (0, 1):
            x = W(0x5E58); y = W(0x5E5A); b4 = m.by(0x2E70); b2 = 0x16 if b4 == 0x19 else b4; ptr = 0x5E9A; i = 0
            while s16(i) < s16(W(0x5E66)):
                col = b2
                if i == W(0x3D56):
                    if b4 == 0x19:
                        col = W(0x3D4C); m.sw(0x3D4C, W(0x3D4C) + W(0x3D4E))
                        if s16(W(0x3D4C)) > 0x19 and MUT != 7: m.sw(0x3D4C, 0x19); m.sw(0x3D4E, 0xFFFF)
                        if s16(W(0x3D4C)) < 0x16: m.sw(0x3D4C, 0x16); m.sw(0x3D4E, 1)
                    elif W(0x3D48) & 1: col = b4
                    else: col = 0x9F if MUT != 6 else 0x9E
                self.measure(W(ptr + 2), W(ptr + 4))
                self.call('frame', x - W(0x4600), y - W(0x4600), x + 2 * W(0x5EEE) + W(0x4600), y + W(0x5EF0))
                self.call('text_block', W(ptr + 2), W(ptr + 4), x, y, col, 1); y = u16(self.env.pop('ty'))
                r = 0x4368 + 10 * i
                m.sw(r, x - W(0x4600)); m.sw(r + 2, y - W(0x5EF0) - W(0x4600)); m.sw(r + 4, x + 2 * W(0x5EEE) + W(0x4600))
                m.sw(r + 6, y + W(0x4600) - 1 if MUT != 2 else y + W(0x4600)); m.sw(r + 8, i)
                y = u16(y + W(0x45FE)); ptr += 10; i += 1
        if m.by(0x568) == 2 and MUT != 16: self.call('voice_menu')

    # ---- 1b34:0966
    def menu_update(self):
        m = self.m; W = m.w; prev = W(0x3D56); keys = W(0x60BC)
        def centre():
            r = u16(0x4368 + 10 * W(0x3D56))
            q = lambda a, b: int(s16(u16(a - b)) / 2) if MUT != 3 else (s16(u16(a - b)) >> 1)
            m.sw(0x5A14, q(W(r + 4), W(r)) + W(r)); m.sw(0x5A16, q(W(r + 6), W(r + 2)) + W(r + 2))
        if keys & 1 and s16(prev) > 0:
            m.sw(0x3D56, W(0x3D56) - 1); self.call('wait'); centre()
        if keys & 2 and s16(u16(W(0x5E66) - 1)) > s16(W(0x3D56)):
            m.sw(0x3D56, W(0x3D56) + 1); self.call('wait'); centre()
        if keys & 4: m.sw(0x463C, 0xFFFF); self.call('wait')
        if (m.by(0x5DA8) == 1 or (MUT == 15 and m.by(0x5DA8) != 0)) and W(0x3D56) == prev:
            self.call('hit', W(0x5A14), W(0x5A16), 0x4368, DS, W(0x5E66), 0xFFFF); ax = self.env.pop('hit') & 0xFFFF
            if ax != 0xFFFF: m.sw(0x3D56, ax)
        if prev != W(0x3D56): m.sw(0x3D4C, 0x4F); m.sw(0x4282, 0x14)
        self.call('draw_menu'); self.call('menu_accept')

    # ---- 168f:1fc8
    def accept(self):
        m = self.m; W = m.w
        if m.by(0x5A06) == 0x1C or (W(0x5A0C) & 2 and MUT != 8):
            if W(0x3D56) != 0xFFFF:
                if m.by(0x568) == 1:
                    i = W(u16(0x5E9A + 10 * W(0x3D56)))
                    self.call('say', 0, i, 0xFFFF if i & 0x8000 else 0, 0xFFFF)
                    while True:
                        self.call('playing')
                        if not self.env.pop('playing'): break
                        self.call('voice_tick')
                if MUT != 9: m.sw(0x3D54, 0)
                while True:
                    v = self.env.pop('p06'); m.sb(0x5A06, v)
                    if v == 0: break
                while True:
                    v = self.env.pop('p0c'); m.sw(0x5A0C, v)
                    if v == 0: break

    # ---- 1f04:0579
    def voice_menu(self):
        m = self.m; W = m.w
        m.sw(0x463E, W(0x463E) + W(0x4640))
        if W(0x463E) == 0x5E: m.sw(0x4640, 0xFFFF)
        if W(0x463E) == 0x52: m.sw(0x4640, 1)
        if s16(W(0x60B6)) >= 0: self.call('voice_play', W(0x60B6))
        if MUT != 10: m.sw(0x60B6, 0xFFFF)
        m.sb(0x4639, 0x41); m.sw(0x5E58, 8); m.sw(0x5E5A, 0x10)
        i = 0
        while s16(i) < s16(W(0x5E66)):
            x = W(0x5E58); y = (i << 4) + W(0x5E5A)
            self.call('fill_rect', x - 2, y - 10, x + 10, y + 2, 0x54)
            r = 0x4368 + 10 * i
            m.sw(r, x - 2); m.sw(r + 2, y - 10); m.sw(r + 4, x + 10); m.sw(r + 6, y + 2); m.sw(r + 8, i)
            self.call('outline', x - 3, y - 11, x + 11, y + 3, W(0x463E) if (i == W(0x3D56) and MUT != 11) else 0x58)
            self.call('font_colour', 0x5E)
            self.call('font_draw', x, y - 8, W(0x59F0), W(0x59F2), 0x4639, DS)
            m.sb(0x4639, m.by(0x4639) + 1); i += 1
        sel = W(0x3D56)
        if sel != W(0x463C):
            if sel != 0xFFFF:
                self.call('voice_play', W(u16(0x5E9A + 10 * sel)))
            m.sw(0x463C, sel)

    # ---- 1b34:0f1e
    def pointer_line(self):
        m = self.m; W = m.w
        if W(0x3D40) != 0:
            x = W(0x2E54); y = u16(W(0x2E56) - 0x23); d = W(0x5E90)
            if d == 1: y = u16(y - 1)
            if d == 2: x = u16(x + 4)
            if d == 3: y = u16(y + 1)
            if d == 4: x = u16(x - (5 if MUT != 12 else 4))
            self.call('random', 3); y2 = u16(self.env.pop('rand') + W(0x6082) - 1)
            self.call('random', 3); x2 = u16(self.env.pop('rand') + W(0x5EEC) - 1)
            self.call('line', x, y, x2, y2, 7)

    # ---- 1b34:10b9
    def clear_screen(self): self.call('fill_rect', 0, 0, 0x140, 0xC7, 0)

    # ---- 1b34:15f4
    def exit_boxes(self):
        m = self.m; W = m.w; r = 0x3090; i = 0
        while s16(i) < s16(W(0x2DFC)):
            x1 = W(r + 4); x2 = W(r + 6)
            if m.by(r) == 3:
                self.call('outline', x1, 0xC6, x2, 0xC7, 0x78)
                self.call('line', x1 + 1, 0xC7, x2 - 1, 0xC7, 0x7F if MUT != 13 else 0x7E)
            r += 8; i += 1

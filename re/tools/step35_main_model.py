#!/usr/bin/env python3
"""Step 35 part 3: Python model, written from the assembly (tools/disasm.py), of the main routine 1062:09d4 after start-up: the intro loop (until DS:3D60), the palette swaps for chapter 7 / 2,
the puzzle hook (story variable DS:4274), key dispatch or text dismissal, the tick, the menu-screen wait and the item fix, forever.  Every callee is a stand-in that logs its arguments;
what a stand-in changes in the data segment and returns is scripted by effect_fn / ret_fn (shared with the real run).  The real routine never returns: the run ends when the tick stand-in is
called LIMIT times.   MUT=n: deliberate faults (the test must fail)."""
import os
from step35_fx_model import DS, u16, s16

MUT = int(os.environ.get('MUT', '0'))
SS_OFF = 0xFF9A                     # lea ax,[bp-0x50] in the harness's stack frame (SP = 0xFFEC at entry, push bp, bp = SP)


class Exited(Exception):
    pass


class Sim:
    def __init__(self, ds, effect_fn, ret_fn, limit):
        self.ds = ds; self.log = []; self.effect_fn = effect_fn; self.ret_fn = ret_fn; self.limit = limit; self.n = {}; self.ticks = 0
    def call(self, name, *args):
        i = self.n.get(name, 0); self.n[name] = i + 1
        self.log.append((name,) + tuple(u16(a) for a in args))
        v = self.ret_fn(name, i, args)
        self.effect_fn(name, i, self.ds)
        if name == 'tick':
            self.ticks += 1
            if self.ticks >= self.limit: raise Exited()
        return v


def main_model(s):
    ds = s.ds; b = ds.b; w = ds.w; sw = ds.sw
    sw(0x4284, 1); b[0x568] = 1
    ax = s.call('mscdex'); sw(0x42A6, ax)
    r = s.call('select_drive', ax)
    if u16(r) == 0xFFFF:
        s.call('message', 0x520, 0x27C4); s.call('exit', 0xFFFF)
    s.call('strcpy', SS_OFF, 0x27C4, 0x535, 0x27C4)
    s.call('shell', 0x53D, 0x27C4)
    s.call('startup_checks')
    sw(0x5DA4, 9); sw(0x5DA2, 0)
    s.call('init_resources')
    s.call('cursor', 0, 0)
    sw(0x5D90, b[0x5DA8]); b[0x5DA8] = 0 if MUT != 5 else b[0x5DA8]
    s.call('cursor_show_hide', 0, 0x40)
    while w(0x3D60) == 0:
        if b[0x5A06] == 1: sw(0x3D60, 1)
        if b[0x5A06] == 0x1C: s.call('dismiss_text')
        if b[0x5A06] == (0x19 if MUT != 9 else 0x18): s.call('pause')
        if w(0x2DF8) == 0 and w(0x2DF2) == 0 and MUT != 1: sw(0x3D60, 1)
        s.call('tick')
    s.call('wait_released')
    if w(0x2DF2) == 5: sw(0x2DFA, 2)
    if w(0x2DF2) == 9: sw(0x2DFA, 9 if MUT != 2 else 8)
    s.call('clear_screen'); s.call('present')
    b[0x5DA8] = b[0x5D90] & 0xFF
    s.call('cursor', 0, 0)
    while True:
        if w(0x2DF2) == 7 and w(0x2DF8) == (1 if MUT != 6 else 2) and w(0x566) == 0:
            s.call('memmove', *((w(0x5E76), w(0x5E78), w(0x5D96), w(0x5D98)) if MUT != 4 else (w(0x5D96), w(0x5D98), w(0x5E76), w(0x5E78))), 0x300)
            s.call('memmove', w(0x5D9A), w(0x5D9C), w(0x5E76), w(0x5E78), 0x300)
            s.call('memmove', w(0x5D9A), w(0x5D9C), w(0x5E5E), w(0x5E60), 0x300)
            s.call('clear_screen'); s.call('present')
            s.call('set_palette', w(0x5E76), w(0x5E78))
            sw(0x566, 1)
        if w(0x2DF2) == 2 and w(0x2DF8) == 0x16 and w(0x566) == 1:
            s.call('memmove', w(0x5D96), w(0x5D98), w(0x5E76), w(0x5E78), 0x300)
            s.call('memmove', w(0x5D96), w(0x5D98), w(0x5E5E), w(0x5E60), 0x300)
            s.call('set_palette', w(0x5E76), w(0x5E78))
            sw(0x566, 0)
        if w(0x3B2A + u16(w(0x4274) << 1)) == 1:
            s.call('copy_screen', w(0x59F4), w(0x59F6), w(0x5E82), w(0x5E84))
            v = s.call('puzzle')
            if MUT != 7: sw(0x3B2A + u16(w(0x4274) << 1), v)
            s.call('load_background')
        if w(0x3D54) == 0 and w(0x2DF2) != 3 and b[0x2E6D] != 4 and w(0x3D2E) == 0 and (w(0x3D50) == 0 or MUT == 8):
            s.call('key_dispatch')
        elif b[0x5A06] == 0x1C or ((w(0x5A0C) & 1) != 0 and w(0x3D50) != 0 and MUT != 3):
            s.call('dismiss_text')
        s.call('tick')
        if w(0x3D4A) != 0:
            while True:
                if u16(s.call('menu_screen')) != 0: break
            s.call('music_stop'); sw(0x3D4A, 0)
        s.call('fix_item')

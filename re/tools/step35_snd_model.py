#!/usr/bin/env python3
"""Step 35 part 3: Python models, written from the assembly, of the music wrappers that script commands 0x4D (play) and 0x2E (jingle) use:
  1d54:006e music_play(song)      1d54:0103 music_jingle(sfx)      234f:0061 sfx_start(index, ?, value)  (the INT F0h loop over a song's effect bitmasks)
Outside calls are logged: music command 234f:0005 (returns DX:AX scripted), music stop, pak load 2436:000c (returns AL scripted), load song 234f:019a, exit 168f:0263, and every INT F0h with all registers.
MUT=n deliberate faults (the test must fail)."""
import os
from step35_fx_model import u16, s16

MUT = int(os.environ.get('MUT', '0'))


class SC:
    def __init__(self, ds, cs, ret_fn):
        self.ds = ds; self.cs = cs; self.log = []; self.ret_fn = ret_fn; self.n = {}
    def call(self, name, *args):
        i = self.n.get(name, 0); self.n[name] = i + 1
        self.log.append((name,) + tuple(u16(a) for a in args))
        return self.ret_fn(name, i)


def music_play(c, song):
    ds = c.ds; w = ds.w
    ax, dx = c.call('command', 0, 0, 0x10)
    if (dx == 0xFFFF and ax == 0xFFFF) != (MUT == 1):
        c.call('music_stop')
        ok = c.call('pak_load', w(0x423E), w(0x4240), song, w(0x421E), w(0x4220))[0] & 0xFF
        if ok != 0:
            ds.sw(0x2E0C, song)
            c.call('load_song', 0, w(0x421E), w(0x4220))
            c.call('command', 0, 0, 0x80 if MUT != 2 else 0x40)
            c.call('command', w(0x2E0E), 0, 0x2000)
        else:
            c.call('exit', 9)


def music_jingle(c, sfx):
    ds = c.ds
    if s16(ds.w(0x2E0E)) > 0x32:
        c.call('command', 0x32, 0, 0x2000)
        c.call('command', ds.w(0x2E0E), 0, 0x8000)
    c.call('sfx_start', 0, 0, 0x40)
    c.call('sfx_start', sfx, 0, 0x80 if MUT != 3 else 0x40)


def sfx_start(c, a, b, v):
    """cs:[0] driver present flag, cs:[1..4] far pointer to the song header, cs:[0xA4] word := v  (SELF-MODIFYING: cs:00A4 is the immediate of the later `mov dx, 4D2h`, so INT F0h gets DX = v)"""
    cs, ds = c.cs, c.ds
    if cs[0] == 0: return
    cs[0xA4] = v & 0xFF; cs[0xA5] = (v >> 8) & 0xFF
    off, seg = cs[1] | cs[2] << 8, cs[3] | cs[4] << 8
    mem = c.mem
    rd = lambda o: mem[seg * 16 + u16(o)] | mem[seg * 16 + u16(o + 1)] << 8
    si = u16(off + rd(off + 0xE))
    bx = u16(rd(u16((a << 1) + si)) + si)
    mask = 1; di = 11 if MUT != 4 else 10
    bp = rd(bx); bx = u16(bx + 2)                    # read ONCE: the loop jumps back to the bit test, not to the load
    while True:
        if bp & mask:
            cl = mem[seg * 16 + bx]; bx = u16(bx + 1)
            c.log.append(('int', 0xF0, 0x0C00 | (v & 0xFF), bx, cl, u16(v) if MUT != 5 else 0x4D2, mask, di, bp))     # DX = the patched immediate of 'mov dx,4D2h' (the routine stores its third argument into its own code at cs:00A4)
        mask = u16(mask << 1)
        di -= 1
        if di == 0: break

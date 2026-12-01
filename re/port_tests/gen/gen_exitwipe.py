#!/usr/bin/env python3
"""Case generator for kind=exitwipe (P067, Step 153): the REAL original exit wipe 1dbc:06e0 (colour 0, modulus 0) with the real line routine in Unicorn, its random numbers
(168f:0762) replaced by the numbers the engine's random source produces for the case's seed (xorshift as in common/random.cpp), vs the real engine's CometEngine::exitGame.
Observed: the whole screen after the wipe (hash). Run:  re/.venv/bin/python gen/gen_exitwipe.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, fnv1a64
from emu_raster import Real, DS, SCR_SEG
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *

EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'


class Rnd:                                  # common/random.cpp
    def __init__(s, seed): s.s = seed or 1
    def get(s, mx):
        x = s.s
        x ^= x >> 13; x &= 0xFFFFFFFF
        x ^= (x << 21) & 0xFFFFFFFF
        x ^= x >> 11
        s.s = x
        return ((x * 0xDEADBF03) & 0xFFFFFFFF) % (mx + 1)


def fill(seed):
    px = bytearray(64000); s = seed
    for i in range(64000):
        s = (s * 1103515245 + 12345) & 0xFFFFFFFF; px[i] = (s >> 16) & 255
    return bytes(px)


def original(real, seed, fseed):
    r = Rnd(seed)
    # engine draw order: randomValue(180) twice, then randomValue(20) for each row of each pass; the original asks rnd(180), rnd(180), rnd(20) ...
    draws = [r.get(179), r.get(179)] + [r.get(19) for _ in range(6000)]
    real.setup((0, 0, 319, 199))
    real.uc.mem_write(SCR_SEG * 16, fill(fseed))
    real.uc.mem_write(DS * 16 + 0x59F4, struct.pack('<HH', 0, SCR_SEG))
    used = [0]; uc = real.uc; snaps = []
    def hook(u, a, sz, ud):
        if used[0] in (2 + 1000 * k for k in range(1, 6)): snaps.append(real.screen())
        v = draws[used[0]] if used[0] < len(draws) else 0
        used[0] += 1
        sp = u.reg_read(UC_X86_REG_SP); ss = u.reg_read(UC_X86_REG_SS)
        ip, cs = struct.unpack('<HH', bytes(u.mem_read(ss * 16 + sp, 4)))
        # the original asks for rnd(180) + 70 : the stand-in returns the engine's value, which is already in 0..179 / 0..19
        u.reg_write(UC_X86_REG_AX, v); u.reg_write(UC_X86_REG_SP, sp + 4); u.reg_write(UC_X86_REG_CS, cs); u.reg_write(UC_X86_REG_IP, ip)
    h = uc.hook_add(UC_HOOK_CODE, hook, begin=0x168F * 16 + 0x0762, end=0x168F * 16 + 0x0762)
    real.run(0x1DBC, 0x06E0, (0, 0))
    uc.hook_del(h)
    snaps.append(real.screen())
    return real.screen(), used[0], snaps


def main():
    real = Real(EXE); w = CaseWriter('exitwipe'); rnd = random.Random(153); n = 0
    for i in range(12):
        seed = rnd.randrange(1, 1 << 32); fseed = rnd.randrange(1 << 32)
        scr, used, snaps = original(real, seed, fseed)
        assert used == 6002 and len(snaps) == 6, (used, len(snaps))
        w.add(f'exitwipe:{n}', 'exitwipe', None, group='scenario', label=f'seed_{i}', dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', seed=seed, fill=fseed,
              exp_out='%016x' % fnv1a64(scr), exp_frames=','.join('%016x' % fnv1a64(x) for x in snaps))
        print(n, seed, 'used', used, 'black px', sum(1 for b in scr if b == 0), 'frames', len(snaps), 'distinct', len(set(snaps))); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

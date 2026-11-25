#!/usr/bin/env python3
"""Player controller 168f:2100: the REAL routine in Unicorn against tools/player_model.py, WHOLE data segment compared after every call, plus the log of the two outside
calls (cursor shape 2282:041b with its three arguments, cursor show/hide 1062:01a1) which are hooked and recorded in both.
Inputs are fuzzed: keyboard bits, buttons, mouse position, lock mask, menu/text flags, the cursor pointer words, the direction tables and the player's record.
Usage: re/.venv/bin/python re/tools/emu_player.py [rounds] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_puzzle
from emu_raster import Real
from emu_puzzle import DS
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
import player_model as PM
from actor_model import ACT

emu_puzzle.STUBS.clear()
import os
MUT = int(os.environ.get('MUT', '0'))      # MUT=1..5: deliberately wrong model variants (must be detected)
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
W16 = lambda m, a, v: struct.pack_into('<H', m, a, v & 0xFFFF)


class Rig:
    def __init__(self):
        self.real = Real(EXE); self.uc = self.real.uc
        self.dseg0 = bytes(self.uc.mem_read(DS * 16, 0x10000)); self.img = bytes(self.uc.mem_read(0x10000, 0x60000))
        self.log = []
        for seg, off, nm, n in ((0x2282, 0x041B, 'cursor', 3), (0x1062, 0x01A1, 'show', 2)):
            a = seg * 16 + off
            self.uc.hook_add(UC_HOOK_CODE, self._stub, begin=a, end=a, user_data=(nm, n))
    def _stub(self, uc, addr, size, ud):
        nm, n = ud
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        raw = bytes(uc.mem_read(ss * 16 + sp, 4 + 2 * n)); ip, cs = struct.unpack_from('<HH', raw)
        a = struct.unpack_from(f'<{n}H', raw, 4)
        self.log.append(('cursor', a[0], a[1], a[2]) if nm == 'cursor' else ('show', a[0], a[1]))
        uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)
    def reset(self, ds):
        self.uc.mem_write(0x10000, self.img); self.uc.ctl_flush_tb(); self.uc.mem_write(DS * 16, bytes(ds)); self.log = []
    def ds(self): return bytearray(self.uc.mem_read(DS * 16, 0x10000))


def fuzz(rnd, rig):
    d = bytearray(rig.dseg0)
    pick = rnd.choice
    d[0x5A04] = pick([0, 1, 2, 4, 8, 3, 5, 6, 9, 10, 12, 15, 0x80, 0x81, 0x88, rnd.randrange(256), rnd.randrange(256)])
    d[0x5DA8] = pick([1, 1, 1, 1, 0, 2])
    W16(d, 0x3D54, pick([0, 0, 0, 0, 1, 2])); W16(d, 0x3D50, pick([0, 0, 0, 0, 1, 2]))
    W16(d, 0x2E28, pick([0, 0, 0, 1, 2, 4, 8, 0xF, 0xF, rnd.randrange(32)]))
    d[0x4336] = pick([0, 1, 1, 0, 2]); W16(d, 0x4338, pick([0, 1, 2, 3, 4, 5, 0xFFFF, rnd.randrange(65536)]))
    W16(d, 0x5A0C, pick([0, 0, 1, 2, 3, 2, rnd.randrange(65536)]))
    d[0x60BE] = pick([0x1C, 0x1C, 0, rnd.randrange(256)])
    W16(d, 0x5E5C, rnd.randrange(65536)); W16(d, 0x5E40, rnd.randrange(65536)); W16(d, 0x6098, rnd.randrange(65536)); W16(d, 0x60BC, rnd.randrange(65536))
    for a in range(0x94, 0xB0, 2): W16(d, a, rnd.randrange(65536))
    rec = ACT
    px, py = pick([rnd.randrange(0, 320), rnd.randrange(0, 320), rnd.randrange(65536)]), pick([rnd.randrange(0, 200), rnd.randrange(0, 200), rnd.randrange(65536)])
    W16(d, rec, px); W16(d, rec + 2, py)
    if rnd.random() < .6: mx, my = px + rnd.randrange(-12, 13), py - 14 + rnd.randrange(-12, 13)       # mouse near the player: the 'no direction' cases
    else: mx, my = pick([rnd.randrange(320), rnd.randrange(65536)]), pick([rnd.randrange(200), rnd.randrange(65536)])
    W16(d, 0x5A14, mx); W16(d, 0x5A16, my)
    W16(d, rec + 4, pick([0, 4, 4, 1, rnd.randrange(8)])); W16(d, rec + 6, pick([0, 0, 1, 2]))
    W16(d, rec + 8, pick([0, 1, 2, 3, 4, 1, 2, 3, 4, rnd.randrange(6)]))
    W16(d, rec + 0x22, pick([0, 0, 0, 0, 1, 2, 3, 4, 8, 0x10, 0x1C]))
    for i in range(0x24, 0x2C, 2): W16(d, rec + i, rnd.randrange(65536))
    if rnd.random() < .1:                                                             # perturbed tables: the model must read them, not assume the CD values
        for i in range(32): d[0x4188 + i] = rnd.randrange(256) if i % 2 == 0 else 0
        for i in range(25): d[0x416E + i] = rnd.randrange(6)
    return d


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig()
    good = bad = 0; samples = []; cov = {}
    for n in range(rounds):
        d = fuzz(rnd, rig)
        rig.reset(d)
        try:
            rig.real.call(0x168F, 0x2100, ())
        except Exception as e:
            print('REAL CODE RAISED', type(e).__name__, e); bad += 1; continue
        got = rig.ds()
        m = PM.Player(d); m.mut = MUT; m.controller()
        ok = got[:0xF000] == bytes(m.m[:0xF000]) and rig.log == m.log
        for k in {x[0] if x[0] != 'cursor' else ('cursor', x[1] == 1) for x in m.log}: cov[k] = cov.get(k, 0) + 1
        if m.b(0x5DA8) != 1: cov['inactive'] = cov.get('inactive', 0) + 1
        if m.w(ACT + 0x22) & 3 == 0 and m.w(0x3D54) == 0: cov['actor updated'] = cov.get('actor updated', 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 4: samples.append((n, [(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:8], rig.log, m.log))
    print(f'168f:2100 player controller: {good}/{rounds} identical (whole data segment + outside call log), {bad} different, seed {seed}')
    print('coverage:', cov)
    for s in samples: print('DIFF', s)
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)

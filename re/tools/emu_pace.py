#!/usr/bin/env python3
"""Step 32 (c): the frame pacing routine 168f:0000 and the timer interrupt that feeds it, REAL code in Unicorn vs Python models.
 168f:0000  pace wait:  q = 35 / (DS:2E12 + 8) (unsigned integer division); wait while q > *DS:4320 (the counter DS:0190); then *DS:4320 := 0.
 236a:00DE  the INT 08h handler the game installs (236a:004b): counts DS:0190, calls hook list A (6 far pointers at cs:0016..002A) unless DS:5A1C != 0, calls the far pointer DS:59AC (list B: the 60 Hz music tick),
            then chains to the old BIOS INT 8 every fourth interrupt (cs:002E counts 3, 2, 1, 0, -1) and otherwise acknowledges the PIC itself (OUT 20h).
 236a:0031  programs the PIT: OUT 43h = 36h, OUT 40h low and high byte of the divisor DS:59AA.
Compared: the whole data segment, the code-segment state 0..0x160, the log of outside calls and port writes, the number of loop-head polls.
Usage: re/.venv/bin/python re/tools/emu_pace.py [rounds] [seed]     MUT=1..n wrong models"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16, CS_KEY
from input_model import Mem, s16, u16
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *

MUT = int(os.environ.get('MUT', '0'))
TIMER = 0x236A
STATE = {}


class Hang(Exception): pass


class PaceModel(Mem):
    def __init__(self, ds, cs, script, limit=4000):
        super().__init__(ds, cs); self.script = script; self.t = 0; self.limit = limit

    def poll(self):
        t = self.t; self.t += 1
        if self.t > self.limit: raise Hang()
        for a, (v, n) in self.script(t).items(): (self.sw if n == 2 else self.sb)(a, v)

    def pace(self):                                          # 168f:0000
        while True:
            self.poll()                                      # the hook sits on the loop head (168f:0000)
            speed = self.w(0x2E12); bx = (speed + 8) & 0xFFFF
            q = (35 if MUT != 2 else 36) // bx if self.mut_div(bx) else 0
            ptr = self.w(0x4320)
            if not (q > self.w(ptr) if MUT != 1 else q >= self.w(ptr)): break
        self.sw(self.w(0x4320), 0)

    def mut_div(self, bx):
        if bx == 0: raise ZeroDivisionError('divide error (INT 0) on the PC')
        return True

    def timer_isr(self, mut=0):                              # 236a:00de, returns 'iret' | 'chain'
        cs, w = self.cb, self.w
        if self.cb(0xDD) != 0:
            return self._tail()
        self.cs[0xDD] = 0xFF
        self.sw(0x190, w(0x190) + 1)
        if w(0x5A1C) == 0 or MUT == 4:
            for i in range(6):
                off = 0x16 + 4 * i
                if self.cw(off) | self.cw(off + 2): self.log.append(('hookA', i, self.cw(off), self.cw(off + 2)))
        self.log.append(('hookB', w(0x59AC), w(0x59AE)))
        self.cs[0xDD] = 0
        return self._tail()

    def _tail(self):
        c = (self.cw(0x2E) - 1) & 0xFFFF
        struct.pack_into('<H', self.cs, 0x2E, c)
        if c & 0x8000:
            struct.pack_into('<H', self.cs, 0x2E, 3 if MUT != 3 else 2); return 'chain'
        self.log.append(('out', 0x20, 0x20)); return 'iret'

    def set_divisor(self):                                   # 236a:0031
        d = self.w(0x59AA)
        self.log.append(('out', 0x43, 0x36)); self.log.append(('out', 0x40, d & 0xFF)); self.log.append(('out', 0x40, d >> 8))


def poll_hook(r):
    t = STATE['t']; STATE['t'] += 1
    for ad, (v, n) in STATE['script'](t).items(): r.uc.mem_write(DS * 16 + ad, struct.pack('<H', v & 0xFFFF)[:n])


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig()
    rig.unstub_all()
    fails = 0

    # ---------------- 168f:0000
    res = {'ok': 0, 'diff': 0, 'hang': 0}; samples = []; waits = {}
    for n in range(rounds):
        d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
        speed = rnd.choice([8, 8, 0, 15, rnd.randrange(0, 16), rnd.randrange(16, 40), 0xFFF0, 0xFFFF, 0xFF00])
        ptr = rnd.choice([0x190, 0x190, 0x190, 0x1234, 0x6000, 0x5A1C]); W16(d, 0x4320, ptr); W16(d, 0x2E12, speed); W16(d, ptr, rnd.choice([0, 0, 1, 2, 3, 5, 0xFFFF]))
        T = rnd.randrange(0, 14); bump = [rnd.choice([0, 0, 1, 1, 2]) for _ in range(T)]
        # model view of the counter (the script writes the absolute value so both sides see the same number)
        val = [U16(d, ptr)]
        for b in bump: val.append((val[-1] + b) & 0xFFFF)
        script = lambda t, ptr=ptr, val=val, T=T: ({ptr: (val[t + 1], 2)} if t < T and val[t + 1] != val[t] else {})
        STATE.update(t=0, script=script)
        for hk in STATE.get('hooks', []): rig.uc.hook_del(hk)
        STATE['hooks'] = [rig.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, u: poll_hook(rig), begin=0x168F * 16, end=0x168F * 16)]
        rig.reset(d)
        rhang = mhang = False; zero = (speed + 8) & 0xFFFF == 0
        try: rig.call(0x168F, 0x0000, (), max_ins=200_000)
        except TimeoutError: rhang = True
        except Exception as e: rhang = 'exc'
        m = PaceModel(d, b'', script, limit=T + 40)
        try: m.pace()
        except Hang: mhang = True
        except ZeroDivisionError: mhang = 'zero'
        if zero:                                                   # the PC raises INT 0 (divide error): Unicorn raises an exception, the model says so
            ok = rhang in ('exc', True) and mhang == 'zero'; res['ok' if ok else 'diff'] += 1; waits['divide error'] = waits.get('divide error', 0) + 1; continue
        if rhang or mhang:
            ok = bool(rhang) == bool(mhang); res['hang' if ok else 'diff'] += 1; continue
        got = rig.ds(); okk = got == bytearray(m.m[:0xF000]) and STATE['t'] == m.t
        res['ok' if okk else 'diff'] += 1; waits[STATE['t']] = waits.get(STATE['t'], 0) + 1
        if not okk and len(samples) < 3: samples.append((n, speed, ptr, STATE['t'], m.t))
    fails += res['diff']
    print(f'pace wait 168f:0000: {res["ok"]}/{rounds} identical, {res["diff"]} different, {res["hang"]} both did not finish (counter never reaches the quotient), seed {seed}\n  loop-head polls seen: {dict(sorted(waits.items(), key=str))}')
    for s in samples: print('  DIFF', s)

    # ---------------- 236a:0031 and 236a:00de
    ok = diff = 0; seen = {}; samples = []
    for n in range(rounds):
        d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000); W16(d, 0x59AA, rnd.choice([0x4DAE, rnd.randrange(65536)]))
        rig.stubs.clear() if False else None
        rig.reset(d); rig.uc.mem_write(CS_KEY * 0 + TIMER * 16, bytes(rig.img[(TIMER - 0x1000) * 16:(TIMER - 0x1000) * 16 + 0x200]))
        rig.ports = {}; rig.int_cb = None
        STATE.update(t=0, script=lambda t: {}); rig.log = []
        rig.call(TIMER, 0x0031, ())
        m = PaceModel(d, b'', lambda t: {}); m.set_divisor()
        good = rig.log == m.log; ok += good; diff += not good
        if not good and len(samples) < 3: samples.append((rig.log, m.log))
    fails += diff
    print(f'PIT divisor 236a:0031: {ok}/{rounds} identical, {diff} different')
    for s in samples: print('  DIFF', s)

    ok = diff = 0; seen = {'iret': 0, 'chain': 0, 'busy': 0, 'pause hooks off': 0, 'hooks on': 0}; samples = []
    for n in range(rounds * 3):
        d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
        W16(d, 0x190, rnd.choice([0, 1, 0xFFFF, rnd.randrange(65536)])); W16(d, 0x5A1C, rnd.choice([0, 0, 0, 1, 7]))
        W16(d, 0x59AC, 0x0111); W16(d, 0x59AE, 0x4800)
        rig.reset(d); csbase = TIMER * 16
        cs = bytearray(rig.uc.mem_read(csbase, 0x200))
        busy = rnd.choice([0, 0, 0, 0xFF]); cnt = rnd.choice([0, 1, 2, 3, 0xFFFF, rnd.randrange(65536)])
        cs[0xDD] = busy; struct.pack_into('<H', cs, 0x0E, DS); struct.pack_into('<H', cs, 0x2E, cnt)
        struct.pack_into('<HH', cs, 0x10, 0, 0x9F80)                 # the old INT 8 vector: the stop address
        for i in range(6):
            hv = rnd.choice([0, 0, 1]); struct.pack_into('<HH', cs, 0x16 + 4 * i, 0x0100 + i if hv else 0, 0x4000 + i if hv else 0)
        rig.uc.mem_write(csbase, bytes(cs))
        for i in range(6):                                          # list A and B hooks: far-call stubs, logged
            rig.stub(0x4000 + i, 0x0100 + i, f'hookA{i}', 0)
        rig.stub(0x4800, 0x0111, 'hookB', 0)
        rig.ports = {}; rig.int_cb = None
        before = bytearray(rig.uc.mem_read(csbase, 0x200))
        try: rig.call(TIMER, 0x00DE, (), iret=True, max_ins=10000)
        except TimeoutError: pass
        cs_after = bytearray(rig.uc.mem_read(csbase, 0x200)); chained = rig.uc.reg_read(UC_X86_REG_SP) == 0xFFF0 - 6      # iret pops the 6-byte frame, the chain (jump to the old vector) leaves it for the old handler's iret
        # translate the rig log: hook stubs -> model naming
        rlog = []
        for e in rig.log:
            if e[0].startswith('hookA'): i = int(e[0][5:]); rlog.append(('hookA', i, 0x0100 + i, 0x4000 + i))
            elif e[0] == 'hookB': rlog.append(('hookB', 0x0111, 0x4800))
            else: rlog.append(e)
        m = PaceModel(d, cs, lambda t: {})
        r = m.timer_isr()
        good = rlog == m.log and bytearray(m.m[:0xF000]) == rig.ds() and bytes(m.cs[:0x60]) == bytes(cs_after[:0x60]) and ((r == 'chain') == chained)
        ok += good; diff += not good; seen[r] += 1; seen['busy'] += busy != 0; seen['pause hooks off'] += U16(d, 0x5A1C) != 0
        if not good and len(samples) < 3: samples.append((rlog, m.log, r, chained, [(hex(i), cs_after[i], m.cs[i]) for i in range(0x60) if cs_after[i] != m.cs[i]]))
    fails += diff
    print(f'timer interrupt 236a:00de: {ok}/{rounds * 3} identical, {diff} different; branches seen {seen}')
    for s in samples: print('  DIFF', s)
    print('\ntick rate: 1,193,182 Hz / 0x4DAE (19,886) = %.4f Hz; game ticks per second for speed 0..15: %s' % (1193182 / 0x4DAE, [round(1193182 / 0x4DAE / (35 // (s + 8)), 1) for s in range(16)]))
    return fails


if __name__ == '__main__': sys.exit(1 if main() else 0)

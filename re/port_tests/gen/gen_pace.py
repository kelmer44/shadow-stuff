#!/usr/bin/env python3
"""Case generator for kind=pace (rows P007 / P008, harness H1): the engine's timing arithmetic (comet/pacing.h).
  tick     speed 0..40. Expected q = the number of timer interrupts the ORIGINAL wait routine 168f:0000 lets pass before it returns, found by
           running the real routine in Unicorn (tools/input_rig.py, the rig of tools/emu_pace.py) with the tick counter DS:0190 raised by one per
           loop poll, like the timer interrupt does. Expected milliseconds = q * divisor * 1000 / 1,193,182 rounded to the nearest, with the PIT
           divisor read from the game's own data (DS:59AA, programmed by 236a:0031; the rate 60.0011 Hz was also measured from the music tempo).
  retrace  random (now, base) pairs and edges. Expected = the first retrace after `now` of a 70 Hz clock that started at `base`, found by
           stepping through the retraces ceil(k * 1000 / 70) one by one (no formula shared with the engine). 70 Hz = decision D1 (26 Nov 2026).
  music    song ticks: for mixer rates 8,000..96,000 Hz and tick counts 1..3,600,000, the number of output samples that many ticks use. Expected =
           floor(ticks * rate * divisor / 1,193,182) with exact integer arithmetic (the PIT divisor read from the game's own data, as for `tick`);
           the same total whatever the rounding of single ticks, so it also proves nothing is lost to rounding. At 44,100 Hz one tick is 735.0
           samples (the engine before the fix used 375 = 117.6 ticks a second).
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_pace.py
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from input_rig import Rig, W16
import emu_pace as P
from unicorn import UC_HOOK_CODE

PIT_HZ = 1193182
RETRACE_HZ = 70


def original_ticks(rig, speed):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    W16(d, 0x4320, 0x190); W16(d, 0x2E12, speed); W16(d, 0x190, 0)
    script = lambda t: {0x190: (t, 2)}                       # poll t: the counter has reached t (one timer interrupt per poll)
    P.STATE.update(t=0, script=script)
    for hk in P.STATE.get('hooks', []): rig.uc.hook_del(hk)
    P.STATE['hooks'] = [rig.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, u: P.poll_hook(rig), begin=0x168F * 16, end=0x168F * 16)]
    rig.reset(d)
    rig.call(0x168F, 0x0000, (), max_ins=200_000)
    return P.STATE['t'] - 1


def next_retrace(now, base):
    k = max(0, (now - base) * RETRACE_HZ // 1000 - 2)
    while True:
        b = base + (k * 1000 + RETRACE_HZ - 1) // RETRACE_HZ
        if b > now: return b
        k += 1


def main():
    rig = Rig(); rig.unstub_all()
    divisor = struct.unpack_from('<H', bytes(rig.dseg0), 0x59AA)[0]
    w = CaseWriter('pace'); n_tick = 0
    for speed in range(0, 41):
        q = original_ticks(rig, speed)
        ms = (q * divisor * 1000 + PIT_HZ // 2) // PIT_HZ
        w.add(f'pace:tick:{speed}', 'pace', None, sub='tick', speed=speed, exp_q=q, exp_ms=ms); n_tick += 1
    rnd = random.Random(2026); n_ret = 0
    pairs = [(0, 0), (1, 0), (13, 0), (14, 0), (15, 0), (999, 0), (1000, 0), (1001, 0), (70000, 0), (3_600_000, 5), (86_400_000, 12345), (500_000_000, 1)]
    for _ in range(600):
        base = rnd.choice([0, rnd.randrange(0, 5000), rnd.randrange(0, 2_000_000_000)])
        now = base + rnd.choice([rnd.randrange(0, 100), rnd.randrange(0, 5000), rnd.randrange(0, 100_000_000), rnd.randrange(0, 2_000_000_000)])
        pairs.append((now, base))
    for now, base in pairs:
        if now > 0xFFFFFFFF or base > now: continue
        w.add(f'pace:retrace:{n_ret}', 'pace', None, sub='retrace', now=now, base=base, exp_next=next_retrace(now, base)); n_ret += 1
    n_mus = 0
    for rate in (8000, 11025, 22050, 32000, 44100, 48000, 96000):
        for ticks in (1, 2, 60, 61, 600, 3600, 36000, 3_600_000):
            w.add(f'pace:music:{rate}:{ticks}', 'pace', None, sub='music', rate=rate, ticks=ticks,
                  exp_samples=ticks * rate * divisor // PIT_HZ, exp_carry=(ticks * rate * divisor) % PIT_HZ); n_mus += 1
    p = w.close()
    print(f'{w.n} pace cases written to {p}: {n_tick} tick (original routine in Unicorn, PIT divisor {divisor:#x}), {n_ret} retrace, {n_mus} music')
    print('timer interrupts per game tick, speed 0..15:', [original_ticks(rig, s) for s in range(16)])

if __name__ == '__main__':
    main()

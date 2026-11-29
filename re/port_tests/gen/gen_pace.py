#!/usr/bin/env python3
"""Case generator for kind=pace (rows P007 / P008 / P062, F016 / F017, harness H1): the engine's timing arithmetic (comet/pacing.h).
  wait     (version, speed -3..40): one pacing wait in milliseconds. CD: q = the number of timer interrupts the ORIGINAL wait routine 168f:0000
           lets pass before it returns, found by running the real routine in Unicorn (tools/input_rig.py, the rig of tools/emu_pace.py) with the tick
           counter DS:0190 raised by one per loop poll, like the timer interrupt does; ms = q * divisor * 1000 / 1,193,182 rounded, the PIT divisor
           read from the game's own data (DS:59AA). Floppy: the steady state of the real floppy regulator 13f2:1fa3 in a closed loop
           (tools/floppy_pace_table.py), retraces * 1000 / 70.086 rounded. Speeds outside 0..15 clamp (the options screens only give 0..15).
  tick     the same per game tick: the CD tick passes the wait twice (Step 87, tools/pace_call_sites.py: 168f:12f1 and 1b34:0003), so 2q
           interrupts; the floppy tick once (its routine has one caller in the tick).
  default  the original's default speeds (CD 8 from INIT.SAV, floppy 13).
  retrace  random (now, base) pairs and edges. Expected = the first retrace after `now` of a 70.086 Hz clock that started at `base`, found by
           stepping through the retraces ceil(k * 1,000,000 / 70,086) one by one (no formula shared with the engine).
  music    song ticks: for mixer rates 8,000..96,000 Hz and tick counts 1..3,600,000, the number of output samples that many ticks use. Expected =
           floor(ticks * rate * divisor / 1,193,182) with exact integer arithmetic; the same total whatever the rounding of single ticks.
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
RETRACE_MILLI_HZ = 70086        # VGA mode 13h: 25.175 MHz / (800 x 449) = 70.0866 Hz; the DOSBox-X captures run at 70.0863 frames a second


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
    k = max(0, (now - base) * RETRACE_MILLI_HZ // 1_000_000 - 2)
    while True:
        b = base + (k * 1_000_000 + RETRACE_MILLI_HZ - 1) // RETRACE_MILLI_HZ
        if b > now: return b
        k += 1


def main():
    rig = Rig(); rig.unstub_all()
    divisor = struct.unpack_from('<H', bytes(rig.dseg0), 0x59AA)[0]
    w = CaseWriter('pace')
    q = [original_ticks(rig, s) for s in range(16)]
    import emu_floppy_pace as EF, floppy_pace_table as FT
    frig = EF.Rig(); rows = []
    for row in range(16):
        c, mean = FT.run_row(frig, row); rows.append(c.most_common(1)[0][0])
    timer_ms = lambda n: (n * divisor * 1000 + PIT_HZ // 2) // PIT_HZ
    retrace_ms = lambda n: (n * 1_000_000 + RETRACE_MILLI_HZ // 2) // RETRACE_MILLI_HZ
    n_wt = 0
    for speed in list(range(16)) + [-3, -1, 16, 17, 40]:
        s = min(15, max(0, speed))
        for sub, cd_waits in (('wait', 1), ('tick', 2)):
            w.add(f'pace:{sub}:cd:{speed}', 'pace', None, sub=sub, floppy=0, speed=speed, exp_ms=timer_ms(cd_waits * q[s]))
            w.add(f'pace:{sub}:floppy:{speed}', 'pace', None, sub=sub, floppy=1, speed=speed, exp_ms=retrace_ms(rows[s]))
            n_wt += 2
    for fl, sp in ((0, 8), (1, 13)):
        w.add(f'pace:default:{fl}', 'pace', None, sub='default', floppy=fl, exp_speed=sp)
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
    print(f'{w.n} pace cases written to {p}: {n_wt} wait/tick (original routines in Unicorn, PIT divisor {divisor:#x}), {n_ret} retrace, {n_mus} music')
    print('CD timer interrupts per wait, speed 0..15:', q)
    print('floppy retraces per tick, rows 0..15:', rows)

if __name__ == '__main__':
    main()

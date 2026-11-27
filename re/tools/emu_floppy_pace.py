#!/usr/bin/env python3
"""The FLOPPY game's frame pacing (13f2:1fa3): the real routine in Unicorn against a Python model written from the assembly, then a closed-loop simulation of
the whole regulator for every speed setting.
Mechanism (read from the floppy program, run here):
  present 2071:0111  waits for the start of one vertical retrace (2071:00e8), copies the work screen to the display, frame counter DS:41E0 += 1
  timer hook 1dc6:000e(60) (installed with period 60) chains the 60.0011 Hz timer interrupt, and every 60th one copies DS:41E0 to DS:4180 and clears it:
      DS:4180 = frames presented in the last second (the measured frame rate)
  pacing 13f2:1fa3 (once per game tick): fps = DS:4180, target = DS:23D6 (the speed row of the options screen, 0..15, default 13), last = DS:4BC8,
      delay = DS:32F8 (starts at 5).  If |fps - target| > 1 and fps != last: last := fps; if fps < target and delay > 0: delay -= 1; if fps > target: delay += 1.
      Then it waits `delay` retraces.
Usage: re/.venv/bin/python re/tools/emu_floppy_pace.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_CODE
from unicorn.x86_const import *

EXE = Path('/Users/gabriel/Desktop/source/shadow-stuff/re/floppy/SHADOW.EXE')
LOAD = 0x1000; DS = 0x213A
RETRACE = (0x2071, 0x00E8); PACE = (0x13F2, 0x1FA3)
STUB = 0x9000                                   # return address of the called routine


def s16(v): v &= 0xFFFF; return v - 0x10000 if v & 0x8000 else v


def load_exe():
    d = EXE.read_bytes(); h = struct.unpack_from('<14H', d, 0)
    img = bytearray(d[h[4] * 16:]); nrel, roff = h[3], h[12]
    for i in range(nrel):
        o, s = struct.unpack_from('<HH', d, roff + 4 * i); a = s * 16 + o
        struct.pack_into('<H', img, a, (struct.unpack_from('<H', img, a)[0] + LOAD) & 0xFFFF)
    return bytes(img)


class Rig:
    def __init__(self):
        self.img = load_exe(); self.uc = Uc(UC_ARCH_X86, UC_MODE_16); self.uc.mem_map(0, 0x100000)
        self.uc.mem_write(LOAD * 16, self.img); self.calls = 0
        a = RETRACE[0] * 16 + RETRACE[1]; self.uc.hook_add(UC_HOOK_CODE, self._retrace, begin=a, end=a)
        self.snap = bytes(self.uc.mem_read(DS * 16, 0x10000))

    def _retrace(self, uc, addr, size, ud):                    # stand-in for the wait for a vertical retrace: count it and return
        self.calls += 1
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        ip, cs = struct.unpack('<HH', bytes(uc.mem_read(ss * 16 + sp, 4)))
        uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)

    def pace(self, fps, target, last, delay):
        uc = self.uc; uc.mem_write(DS * 16, self.snap); self.calls = 0
        for a, v in ((0x4180, fps), (0x23D6, target), (0x4BC8, last), (0x32F8, delay)): uc.mem_write(DS * 16 + a, struct.pack('<H', v & 0xFFFF))
        for r in (UC_X86_REG_DS, UC_X86_REG_ES): uc.reg_write(r, DS)
        uc.reg_write(UC_X86_REG_SS, 0x5000); uc.reg_write(UC_X86_REG_SP, 0xF000)
        uc.mem_write(0x5000 * 16 + 0xF000, struct.pack('<HH', 0, STUB))     # far return address
        uc.reg_write(UC_X86_REG_CS, PACE[0]); uc.reg_write(UC_X86_REG_IP, PACE[1])
        uc.ctl_flush_tb(); uc.emu_start(PACE[0] * 16 + PACE[1], STUB * 16, count=100000)
        rd = lambda a: struct.unpack('<H', bytes(uc.mem_read(DS * 16 + a, 2)))[0]
        return rd(0x32F8), rd(0x4BC8), self.calls


def model(fps, target, last, delay, mut=0):
    """13f2:1fa3 written from the assembly (signed 16-bit compares)"""
    a = fps
    if abs(s16(a) - s16(target)) > 1:
        if a != last:
            last = a
            if s16(a) < s16(target) and s16(delay) > 0: delay = (delay - 1) & 0xFFFF
            if mut != 1 and s16(a) > s16(target): delay = (delay + 1) & 0xFFFF
    return delay, last, max(0, s16(delay))


def simulate(target, seconds=240, machine_retraces_per_tick_overhead=0):
    """closed loop on a machine fast enough that only the waits matter: a tick waits `delay` retraces (Step 58 wrongly added one for the present).
    Timer 60.0011 Hz, retrace 70.086 Hz (mode 13h). Returns (fps per second, delay per second, game ticks per second)"""
    RET = 1 / 70.086; TICK = 1 / 60.0011
    t = 0.0; frames = 0; fps = 0; last = 0; delay = 5; next_hook = 60 * TICK; out = []; ticks_in_sec = 0; hist = []
    while t < seconds:
        # one game tick: the tick's own present (1bc4:0159) copies the screen and counts a frame WITHOUT waiting for a retrace (Step 61: the flip 1829:0006
        # calls the pacing routine and then 1bc4:0159); the only waiting is the pacing routine's `delay` retraces
        frames += 1; ticks_in_sec += 1
        while t >= next_hook:                                   # every 60th timer interrupt: fps := frames, frames := 0
            fps = frames; frames = 0; next_hook += 60 * TICK; hist.append((fps, delay, ticks_in_sec)); ticks_in_sec = 0
        delay, last, n = model(fps, target, last, delay)
        t += n * RET
        while t >= next_hook:
            fps = frames; frames = 0; next_hook += 60 * TICK; hist.append((fps, delay, ticks_in_sec)); ticks_in_sec = 0
    return hist


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    rnd = random.Random(seed); rig = Rig(); good = bad = 0; samples = []
    for i in range(n):
        fps = rnd.choice([rnd.randrange(0, 40), rnd.randrange(0, 40), rnd.randrange(65536), 0, 13, 14, 12]); target = rnd.choice([rnd.randrange(0, 16), 13, rnd.randrange(65536)])
        last = rnd.choice([fps, rnd.randrange(0, 40), rnd.randrange(65536)]); delay = rnd.choice([rnd.randrange(0, 12), 0, 5, 1, rnd.randrange(0, 40)])
        got = rig.pace(fps, target, last, delay); exp = model(fps, target, last, delay)
        if got == exp: good += 1
        else:
            bad += 1
            if len(samples) < 4: samples.append(((fps, target, last, delay), got, exp))
    print('13f2:1fa3 floppy pacing: %d/%d identical to the model (delay, last measured value, retrace waits), %d different, seed %d' % (good, n, bad, seed))
    for s in samples: print('  DIFF', s)
    print('\nClosed loop (retrace 70.086 Hz, timer 60.0011 Hz, fast machine); steady state over seconds 120..240:')
    print('target  delay(min..max)  frames per second (min..max, mean)  game ticks per second (mean)')
    for tg in range(0, 16):
        h = simulate(tg)[120:240]
        if not h: continue
        fs = [x[0] for x in h]; ds = [x[1] for x in h]; ts = [x[2] for x in h]
        print('%5d   %3d..%-3d        %2d..%-2d  mean %5.2f                 %5.2f' % (tg, min(ds), max(ds), min(fs), max(fs), sum(fs) / len(fs), sum(ts) / len(ts)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

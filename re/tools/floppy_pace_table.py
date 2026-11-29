#!/usr/bin/env python3
"""The floppy game's tick length for every speed row 0..15, from the REAL frame-rate regulator 13f2:1fa3 (Unicorn, tools/emu_floppy_pace.py) in a closed loop (Step 86).
Mechanism (read from the program, see emu_floppy_pace.py): the game presents once per tick (a frame is counted), a timer routine copies the frame count to the
measured frame rate DS:4180 every 60th timer interrupt (60.0011 Hz) and clears it, the regulator 13f2:1fa3 runs once per tick and then waits `delay` retraces
(DS:32F8, 70.086 Hz mode 13h; the real routine runs here, its retrace wait is the stand-in that counts). Here the clocks advance by one retrace per wait; the game's own
work is taken as zero time (a fast machine), which the real game confirms: at the default row 13 the DOSBox-X capture shows ticks of exactly 5 retraces.
For each row the loop runs 600 s; the result is the tick length that occurs most (the steady state), the mean tick rate and the share of ticks of each length over
the last 300 s. Usage: re/.venv/bin/python re/tools/floppy_pace_table.py"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_floppy_pace as E

RET = 1 / 70.086; TIMER = 1 / 60.0011


def run_row(rig, target, seconds=600):
    t = 0.0; fps = 0; last = 0; delay = 5; frames = 0; next_hook = 60 * TIMER; waits = []; stamps = []
    while t < seconds:
        frames += 1
        while t >= next_hook:
            fps = frames; frames = 0; next_hook += 60 * TIMER
        delay, last, n = rig.pace(fps, target, last, delay)
        t += n * RET
        waits.append(n); stamps.append(t)
        while t >= next_hook:
            fps = frames; frames = 0; next_hook += 60 * TIMER
    keep = [n for n, s in zip(waits, stamps) if s >= seconds / 2]
    c = collections.Counter(keep); dur = sum(keep) * RET
    return c, len(keep) / dur


def main():
    rig = E.Rig(); out = []
    out.append('floppy tick length per speed row, from the real regulator 13f2:1fa3 run in a closed loop (last 300 s of 600 s, fast machine)')
    out.append('row  steady tick (retraces)  ticks/s at steady  mean ticks/s  share of tick lengths (retraces: share)')
    table = []
    for row in range(16):
        c, mean = run_row(rig, row); total = sum(c.values()); mode = c.most_common(1)[0][0]
        share = ', '.join('%d: %.0f%%' % (k, 100 * v / total) for k, v in sorted(c.items(), key=lambda kv: -kv[1])[:4])
        out.append('%3d  %10d  %18.2f  %12.2f  %s' % (row, mode, 1 / (mode * RET) if mode else float('inf'), mean, share)); table.append(mode)
    out.append('steady tick lengths by row: %s' % table)
    Path(__file__).resolve().parents[1].joinpath('floppy_pace_table_result.txt').write_text('\n'.join(out) + '\n'); print('\n'.join(out))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Gap analysis of a ScummVM frame-change log written by tools/scummvm_frametap.c (one line per picture change: monotonic ms).
Prints the gap histogram, the common gaps per 3 s window (the same view as video_timeline.py gives for a DOSBox capture: 1 retrace = 14.27 ms,
the CD tick at speed 8 = 4 timer interrupts = 66.7 ms = DOSBox's 5,5,4 retraces) and runs of fast changes (fades, dissolves). Step 89.
Build the tap: cc -dynamiclib -O2 -I/opt/homebrew/include -L/opt/homebrew/lib -lSDL2 -o frametap.dylib re/tools/scummvm_frametap.c
Run:  FRAMETAP_OUT=tap.txt DYLD_INSERT_LIBRARIES=frametap.dylib scummvm --config=<scratch ini> --gfx-mode=surfacesdl <target>
Usage: python3 re/tools/frametap_ticks.py tap.txt"""
import sys, collections
t = [float(l.split()[0]) for l in open(sys.argv[1])]; t0 = t[0]
g = [b - a for a, b in zip(t, t[1:])]
print(sys.argv[1], 'changes', len(t), 'span %.1f s' % ((t[-1] - t0) / 1000))
print('common gaps over 25 ms (fades excluded):', collections.Counter(round(x) for x in g if 25 < x < 400).most_common(8))
for s in range(0, int((t[-1] - t0) / 1000) + 1, 3):
    gs = [b - a for a, b in zip(t, t[1:]) if s <= (a - t0) / 1000 < s + 3]
    print(f'{s:4d}s n={len(gs):3d} common gaps ms', collections.Counter(round(x) for x in gs).most_common(3))

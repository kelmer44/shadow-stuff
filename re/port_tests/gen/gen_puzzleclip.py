#!/usr/bin/env python3
"""Case generator for kind=puzzleclip (harness H2, row P056 of re/PORT_WORKLIST.md, CD): the clip windows of the sliding puzzle's slides.
Original: tools/step36_puzzle_model.py (proven identical to the REAL 14ce:0295 / 14ce:0072 in Unicorn on the whole data segment, emu_step36_puzzle_result.txt, the clip
words DS:0192..0198 included) run on one slide of each kind; every clip-setter call it makes is recorded: (axis, first, last), the limits INCLUSIVE.
Engine: GuiPuzzle::slideClip, the function both slide routines take their windows from; its right / bottom limit is not part of the window, and no limit goes past the
screen (the original's y reset 0x140 is beyond the 200 rows). Expected: (first, min(last + 1, screen size)).
Run:  python3 -I gen/gen_puzzleclip.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import step36_puzzle_model as M


class FakeDS:
    def __init__(self): self.m = {}; self.log = []
    def w(self, o): return self.m.get(o, 0)
    def sw(self, o, v): self.m[o] = v & 0xFFFF
    def __setitem__(self, o, v): self.m[o] = v
    def __getitem__(self, o): return self.m.get(o, 0)


class FakeS:
    def __init__(self): self.ds = FakeDS(); self.calls = []
    def call(self, *a): self.calls.append(a)


def record(fn, *args):
    clips = []
    ox, oy = M.set_clip_x, M.set_clip_y
    M.set_clip_x = lambda ds, a, b: (clips.append(('x', a, b)), ox(ds, a, b))
    M.set_clip_y = lambda ds, a, b: (clips.append(('y', a, b)), oy(ds, a, b))
    try:
        s = FakeS(); fn(s, *args)
    finally:
        M.set_clip_x, M.set_clip_y = ox, oy
    return clips


def main():
    w = CaseWriter('puzzleclip'); n = 0
    for name, fn, args, axis in (('row_left', M.slide_row, (2, 0xFFFF), 'x'), ('row_right', M.slide_row, (2, 1), 'x'),
                                 ('col_up', M.slide_column, (2, 0xFFFF), 'y'), ('col_down', M.slide_column, (2, 1), 'y')):
        clips = record(fn, *args)
        windows = sorted(set(c for c in clips if c[0] == axis))
        assert len(windows) == 2 and all(c[0] == axis for c in clips), (name, clips)
        limit = 320 if axis == 'x' else 200
        for _, a, b in windows:

            w.add(f'puzzleclip:{n}', 'puzzleclip', None, group=name, row=int(axis == 'x'), moving=int(a != 0), exp=f'{a},{min(b + 1, limit)}'); n += 1
    print(w.n, 'cases written to', w.close())


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Can the actor tick test fail? Runs tools/emu_actor.tick_test with one deliberately wrong change in the model and prints how many runs still match
(they must NOT all match). Usage: re/.venv/bin/python re/tools/emu_actor_mutate.py <clip|axis|edge|rand> [rounds]"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_actor as E, actor_model as M, scene_geom

which = sys.argv[1]; rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 300
W = M.World
if which == 'clip':                     # walking east: do not overshoot the target (< x-1 instead of < x)
    orig = W.clip_to_target
    def f(self, rec, x, y):
        if self.w(rec + 8) == 2:
            tx = self.ws(rec + 0x24); x = M.s16(x)
            if tx < x - 1: x = tx
            return M.u16(x), M.u16(y)
        return orig(self, rec, x, y)
    W.clip_to_target = f
elif which == 'axis':                   # axis flags of a walk lost on arrival check
    orig = W.after_move
    def g(self, rec, idx, r):
        fl = self.w(rec + 0x22)
        if fl & 3 == 3: self.sw(rec + 0x22, fl & 0xFFFC)
        return orig(self, rec, idx, r)
    W.after_move = g
elif which == 'edge':                   # edge test sees the rectangle one pixel too low
    orig = W.edge_hit
    W.edge_hit = lambda self, R, mode: orig(self, (R[0], R[1] + 1, R[2], R[3]), mode)
elif which == 'rand':                   # random side of a blocking rectangle swapped
    orig = W.bump_rect
    def r(self, idx, rec):
        x = self.w(rec); y = self.w(rec + 2); d = self.w(rec + 8); hw = self.b(rec + 0x15); hh = self.b(rec + 0x16)
        if d in (1, 3): x = M.u16(hw + self.w(M.TMP + 4) + 2) if self.rand(2) == 0 else M.u16(self.w(M.TMP) - (hw + 2))
        elif d in (2, 4): y = M.u16(self.w(M.TMP + 2) - 2) if self.rand(2) == 0 else M.u16(hh + self.w(M.TMP + 6) + 2)
        self.walk_to(idx, x, y)
    W.bump_rect = r
rnd = random.Random(1993); rig = E.Rig()
scenes = [sc for sc in scene_geom.all_scenes() if sc['walk']]
g, b, s, so, cov = E.tick_test(rig, rnd, rounds, scenes)
print(f'mutation {which}: {g} of {g + b} runs still identical (expected: fewer than all)')

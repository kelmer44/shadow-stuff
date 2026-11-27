#!/usr/bin/env python3
"""Case generator for kind=portrait (harness H2, worklist row P037): the choice of the talk-portrait mouth animation, one decision.
Original: the REAL routine 168f:12f1 (tools/emu_player_more.py rig) on a start state (voice mode DS:568, speech playing DS:4626, current animation DS:431C,
counter DS:431E) with the animation set up so that the decision part always runs (held frame word, frame wraps), repeated with 40 different random-number
seeds (the original's generator is a known 32-bit LCG; the engine uses ScummVM's, so the streams cannot be aligned: the comparison is of the SET of
outcomes (animation, counter) the decision can produce from that state). Engine: TalkText::getPortraitTalkAnimNumber called 400 times from the same state.
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_portrait.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_player_more as PMR
import emu_actor as EA
from actor_model import ACT
from emu_puzzle import DS
w16 = EA.w16


def main():
    rnd = random.Random(37); rig = PMR.Rig(); w = CaseWriter('portrait'); sizes = {}
    rec = ACT + 0x34 * 10
    anims = [a for a in range(4) if rig.anim.count(a) >= 1]       # the four mouth animations of the test sprite have one frame each
    assert anims, 'no suitable sprite animation'
    for mode in (0, 1, 2):
        for speech in (0, 1):
            for prev in range(4):
                for cnt in range(11):
                    outs = set(); runs = 0
                    for seed in range(40):
                        d = EA.base_ds(rig, rnd); EA.random_actor(d, rnd, rig, 10)
                        a = rnd.choice(anims); n = rig.anim.count(a)
                        w16(d, rec + 0xC, a); w16(d, rec + 0x12, n); w16(d, rec + 0xE, n - 1);
                        w16(d, rec + 0x10, 0x3FFF); d[rec + 0x14] = 0xFF      # one-frame animations: the frame counter wraps at once, so the decision always runs
                        d[0x568] = mode; d[0x4626] = speech; w16(d, 0x431C, prev); w16(d, 0x431E, cnt)
                        w16(d, 0x2E12, 8); w16(d, 0x190, 0x23 // 16 + 1)
                        struct.pack_into('<HH', d, 0x5D6A, rnd.randrange(65536), rnd.randrange(65536))
                        rig.start(d)
                        rig.call(0x168F, 0x12F1, (rec, DS))
                        g = rig.ds()
                        if struct.unpack_from('<H', g, rec + 0xE)[0] != 0: sys.exit('frame counter not wrapped: set-up wrong')
                        outs.add((struct.unpack_from('<H', g, 0x431C)[0], struct.unpack_from('<H', g, 0x431E)[0])); runs += 1
                    sizes[len(outs)] = sizes.get(len(outs), 0) + 1
                    w.add(f'm{mode}s{speech}p{prev}c{cnt}', 'portrait', None, group='mode%d' % mode, mode=mode, speech=speech, prev=prev, cnt=cnt,
                          exp=';'.join('%d:%d' % o for o in sorted(outs)), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
    p = w.close(); print(f'{w.n} portrait cases written to {p}; outcome-set sizes {sorted(sizes.items())}')


if __name__ == '__main__':
    main()

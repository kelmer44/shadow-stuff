#!/usr/bin/env python3
"""Case generator for kind=quitcd (harness H2, rows P066 / P053 / P043 of re/PORT_WORKLIST.md, CD): the "RETURN TO DOS ?" question.
Original: the REAL routine 1dbc:0174 in Unicorn (tools/emu_menus.py rig, drawing and exit stubbed), 300 scripted runs: language 0..4, pointer on or off, random
pointer positions around the two buttons, left / right button presses, direction keys, Tab, Enter, Esc, the yes and no keys. Observed: the button outlined in every
frame (from the arguments of the outline call) and how the run ends (the exit call = yes, a return = no). The input script is written out poll by poll
(t, buttons, key, direction bits, pointer x, y; -1 = unchanged); the engine side replays it through GuiQuitQuestion::buttonAt / answer.
Run with the project venv:  re/.venv/bin/python gen/gen_quitcd.py"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_menus as EM
import emu_screens as ES
from input_rig import Rig, W16, U16

ROUNDS = 300
POLLS = 90


def main():
    rig = Rig(); EM.install(rig); rnd = random.Random(2026); w = CaseWriter('quitcd'); ends = {'yes': 0, 'no': 0}
    for n in range(ROUNDS):
        d = EM.base_ds(rnd, rig, 2)
        lang = rnd.randrange(5); ptr = rnd.choice([0, 1, 1]); W16(d, 0x564, lang); d[0x5DA8] = ptr
        spots = EM.spots_for(0x460A, 2, d)
        px, py = (rnd.randrange(0, 320), rnd.randrange(0, 200)) if rnd.random() < .4 else (lambda r: ((r[0] + r[2]) // 2, (r[1] + r[3]) // 2))(rnd.choice(spots))
        W16(d, 0x5A14, px); W16(d, 0x5A16, py); W16(d, 0x5A0C, 0); d[0x5A06] = 0; d[0x5A04] = 0
        script = ES.make_script(rnd, spots, [0x18, 0x15, 0x1F, 0x24, 0x31, 0x1C, 0x01, 0x0F, 0x14])
        ax, ds, rv = EM.real_only(rig, d, {}, EM.far_init(rnd), (EM.K, 0x0174, ()), script, {}, hooks=EM.HOOKS)
        outlines = [l for l in rig.log if l[0] == 'rect_outline']
        seq = ''.join('0' if l[1] == spots[0][0] else '1' for l in outlines)
        end = 'yes' if rig.exit_hit else 'no'
        assert end == 'yes' or ax == 0, (end, ax)
        ends[end] += 1
        ev = []
        for t in range(POLLS):
            e = script(t); g = lambda a: (e[a][0] if a in e else -1)
            ev.append(f'{t},{g(0x5A0C)},{g(0x5A06)},{g(0x5A04)},{g(0x5A14)},{g(0x5A16)}')
        w.add(f'quitcd:{n}', 'quitcd', None, group='lang%d_ptr%d' % (lang, ptr), lang=lang, ptr=ptr, px=px, py=py, events=';'.join(ev), exp_seq=seq, exp_end=end)
    p = w.close(); print(f'{w.n} quitcd cases written to {p}; ends {ends}')


if __name__ == '__main__':
    main()

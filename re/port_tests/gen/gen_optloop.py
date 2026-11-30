#!/usr/bin/env python3
"""Case generator for kind=optloop (loop driver, Step 128): the CD options screen loop, REAL original 112a:17d6 in Unicorn (tools/emu_menus.py rig) vs the real engine's GuiOptionsMenu::run.
Same semantic steps: arrow keys, Return, Esc, click / hover on a control or its default button, right click. Observed: the return value and what is left behind (music / sample steps, game speed,
language, voice mode, row kept); on Esc the original leaves the volumes and speed as they were but the voice mode is live. Run:  re/.venv/bin/python gen/gen_optloop.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_menus as EM
import emu_screens as ES
from input_rig import Rig, W16, U16

SCAN = {'enter': 0x1C, 'esc': 0x01}
EK = {'enter': (13, 13), 'esc': (27, 27), 'down': (274, 0), 'up': (273, 0), 'right': (275, 0), 'left': (276, 0)}
LETTER = 'TESDI'
ROWY = lambda r: 71 + 20 * r if r < 5 else 171
pos = lambda s: (113, ROWY(s[1])) if s[2] == 'def' else (s[2], ROWY(s[1]))


def expand(steps):
    out = [('noop',)]
    for s in steps:
        if s[0] == 'click': out.append(('move',) + s[1:])
        out.append(s)
    return out


def run_original(rig, rnd, v, steps):
    d = EM.base_ds(rnd, rig, 2)
    W16(d, 0x2E0E, v['music'] * 8); W16(d, 0x2E10, v['sample'] * 8); W16(d, 0x2E12, v['speed']); W16(d, 0x2E18, 2 - v['text']); W16(d, 0x564, v['lang']); d[0x568] = v['voice']
    W16(d, 0x6FA, v['sel']); W16(d, 0x5A14, 0); W16(d, 0x5A16, 0); W16(d, 0x5DAE, 0)
    for i in range(5): d[0x6F3 + i] = 1
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    P = 8
    for i, s in enumerate(full):
        for k in range(P):
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            if k == 0 and s[0] in ('click', 'move'): x, y = pos(s); e[0x5A14] = (x, 2); e[0x5A16] = (y, 2)
            if k < (1 if s[0] in ('up', 'down', 'left', 'right') else 4):
                if s[0] == 'click': e[0x5A0C] = (2, 2)
                elif s[0] == 'rclick': e[0x5A0C] = (1, 2)
                elif s[0] in SCAN: e[0x5A06] = (SCAN[s[0]], 1)
                elif s[0] == 'down': e[0x5A04] = (2, 1)
                elif s[0] == 'up': e[0x5A04] = (1, 1)
                elif s[0] == 'right': e[0x5A04] = (8, 1)
                elif s[0] == 'left': e[0x5A04] = (4, 1)
            ev[i * P + k] = e
    script = lambda t: ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    ax, ds, rv = EM.real_only(rig, d, {}, EM.far_init(rnd), (EM.S, 0x17D6, ()), script, {}, playing=[0])
    return dict(ret=(ax & 0xFFFF) if ax is not None else -1, music=U16(ds, 0x2E0E) // 8, sample=U16(ds, 0x2E10) // 8, speed=U16(ds, 0x2E12), lang=U16(ds, 0x564), voice=ds[0x568], sel=U16(ds, 0x6FA))


def engine_steps(steps):
    out = []
    for s in expand(steps) + [('esc',), ('esc',), ('rclick',)]:
        k = s[0]
        if k == 'noop': out.append('M0,0')
        elif k == 'move': out.append('M%d,%d' % pos(s))
        elif k == 'click': out.append('C%d,%d' % pos(s))
        elif k == 'rclick': out.append('R0,0')
        else: out.append('K%d,%d' % EK[k])
    return ';'.join(out)


def scenarios(rnd):
    sc = []
    def add(l, steps, **kw):
        v = dict(music=8, sample=8, speed=8, text=1, lang=1, voice=0, sel=0); v.update(kw); sc.append((l, v, steps))
    add('esc', [('esc',)]); add('right click', [('rclick',)]); add('enter on row 0', [('enter',)])
    add('enter on ok row', [('down',)] * 5 + [('enter',)]); add('click ok button', [('click', 6, 185)])
    add('music right x3 then ok', [('right',)] * 3 + [('down',)] * 5 + [('enter',)]); add('music left to 0', [('left',)] * 10 + [('esc',)])
    add('music right to 15 then ok', [('right',)] * 9 + [('down',)] * 5 + [('enter',)])
    add('sample right then ok', [('down',), ('right',), ('right',), ('down',), ('down',), ('down',), ('down',), ('enter',)])
    add('voice cycle right', [('down',), ('down',), ('right',), ('right',), ('esc',)]); add('voice cycle left', [('down',), ('down',), ('left',), ('esc',)])
    add('speed right then ok', [('down',)] * 3 + [('right',)] * 2 + [('down',)] * 2 + [('enter',)])
    add('language right', [('down',)] * 4 + [('right',), ('down',), ('enter',)]); add('language left', [('down',)] * 4 + [('left',), ('down',), ('enter',)])
    add('language right at last', [('down',)] * 4 + [('right',), ('right',), ('right',), ('right',), ('right',), ('down',), ('enter',)], lang=4)
    add('language left at first', [('down',)] * 4 + [('left',), ('down',), ('enter',)], lang=0)
    add('up wraps to ok row', [('up',), ('enter',)]); add('down 6 wraps', [('down',)] * 6 + [('enter',)])
    for r in (0, 1, 3): add('click slider row %d low' % r, [('click', r, 130), ('click', 6, 185)]); add('click slider row %d high' % r, [('click', r, 189), ('click', 6, 185)])
    for r in (0, 1, 3): add('default button row %d' % r, [('click', r, 'def'), ('click', 6, 185)], music=2, sample=3, speed=14)
    add('click voice', [('click', 2, 140), ('click', 2, 140), ('esc',)]); add('click language', [('click', 4, 135), ('click', 6, 185)])
    add('hover then arrow', [('move', 1, 150), ('down',), ('right',), ('click', 6, 185)])
    add('hover row 3 then up', [('move', 3, 150), ('up',), ('left',), ('click', 6, 185)])
    add('esc after change keeps old', [('right',)] * 4 + [('esc',)])
    for i in range(20):
        steps = []
        for _ in range(rnd.randrange(1, 9)):
            r = rnd.random()
            if r < .6: steps.append(rnd.choice([('down',), ('up',), ('right',), ('left',)]))
            elif r < .85: steps.append((rnd.choice(['click', 'move']), rnd.randrange(5), rnd.choice([130, 150, 189, 'def'])))
            else: steps.append(rnd.choice([('enter',), ('esc',)]))
        steps.append(rnd.choice([('enter',), ('esc',), ('click', 6, 185)]))
        add('random %d' % i, steps, music=rnd.randrange(16), sample=rnd.randrange(16), speed=rnd.randrange(16), voice=rnd.randrange(3), lang=rnd.randrange(5), sel=rnd.randrange(6))
    return sc


def main():
    rig = Rig(); EM.install(rig); rnd = random.Random(132); w = CaseWriter('optloop'); n = 0
    for label, v, steps in scenarios(rnd):
        o = run_original(rig, rnd, v, steps)
        w.add(f'optloop:{n}', 'optloop', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', lang=LETTER[v['lang']], steps=engine_steps(steps), hold=24,
              music=v['music'], sample=v['sample'], speed=v['speed'], text=v['text'], voice=v['voice'], sel=v['sel'], **{'exp_' + k: x for k, x in o.items()})
        print(f'{n:3d} {label:34s} {v} -> {o}'); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Case generator for kind=maploop (loop driver, Step 128): the CD town map loop, REAL original 112a:32e2 in Unicorn (tools/emu_screens.py rig, drawing stubbed) vs the real engine's GuiTownMap::run.
Same semantic steps: arrow keys, Return, Esc, click or hover on a place (rectangle centre) or an empty spot, right click. Observed: place chosen (module / scene written), final pointer.
Run:  re/.venv/bin/python gen/gen_maploop.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_screens as ES
import screens_common as SC
from input_rig import Rig, W16, U16

POLLS = 8
SCAN = {'enter': 0x1C, 'esc': 0x01}
EK = {'enter': (13, 13), 'esc': (27, 27), 'down': (274, 0), 'up': (273, 0), 'right': (275, 0), 'left': (276, 0)}
BITS = {'up': 1, 'down': 2, 'left': 4, 'right': 8}


def centres(dseg):
    out = []
    for i in range(10):
        x1, y1, x2, y2 = (U16(dseg, 0x950 + 8 * i + 2 * k) for k in range(4)); out.append(((x1 + x2) // 2, (y1 + y2) // 2))
    return out


def expand(steps):
    out = [('noop',)]
    for s in steps:
        if s[0] == 'click': out.append(('move',) + s[1:])
        out.append(s)
    return out


def xy(s, C):
    t = s[1]
    return (C[t] if isinstance(t, int) else (70, 190))


def run_original(rig, rnd, C, scene, vars_, steps):
    SC.SHORT = True
    d = ES.fill_common(rnd, bytearray(rig.dseg0))
    for i in range(0, 0x80, 2): W16(d, 0x3B2A + i, 0)
    for i, v in vars_.items(): W16(d, 0x3B2A + 2 * i, v & 0xFFFF)
    for a, v in ((0x4266, 2), (0x4268, 3), (0x426A, 4), (0x426C, 5), (0x426E, 6)): W16(d, a, v)
    W16(d, 0x2DF8, scene); W16(d, 0x2DF4, 0x7777); W16(d, 0x2DFA, 0x6666); W16(d, 0x5DAE, 0)
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, s in enumerate(full):
        for k in range(POLLS):
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            if k == 0 and s[0] in ('click', 'move'): x, y = xy(s, C); e[0x5A14] = (x, 2); e[0x5A16] = (y, 2)
            if k < (1 if s[0] in BITS else 4):
                if s[0] == 'click': e[0x5A0C] = (2, 2)
                elif s[0] == 'rclick': e[0x5A0C] = (1, 2)
                elif s[0] in SCAN: e[0x5A06] = (SCAN[s[0]], 1)
                elif s[0] in BITS: e[0x5A04] = (BITS[s[0]], 1)
            ev[i * POLLS + k] = e
    script = lambda t: ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    ES.STATE.update(t=0, script=script, rets={})
    ES.add_poll_hooks(rig, ES.hooks_for()); rig.reset(d)
    try: ax = rig.call(ES.S, 0x32E2, (), max_ins=30_000_000) & 0xFFFF
    except TimeoutError: ax = -1
    ds = rig.ds()
    return dict(ret=ax, chosen=int(U16(ds, 0x2DF4) != 0x7777 or U16(ds, 0x2DFA) != 0x6666), module=U16(ds, 0x2DF4), scene=U16(ds, 0x2DFA), px=U16(ds, 0x5A14), py=U16(ds, 0x5A16))


def engine_steps(steps, C):
    out = []
    for s in expand(steps) + [('esc',), ('esc',), ('rclick',)]:
        k = s[0]
        if k == 'noop': out.append('K0,0')
        elif k == 'move': out.append('M%d,%d' % xy(s, C))
        elif k == 'click': out.append('C%d,%d' % xy(s, C))
        elif k == 'rclick': out.append('R0,0')
        else: out.append('K%d,%d' % EK[k])
    return ';'.join(out)


def scenarios(rnd):
    sc = []
    def add(l, steps, scene=4, mask=0x3FF, v=None): sc.append((l, scene, {**{2: mask}, **(v or {})}, steps))
    add('esc', [('esc',)]); add('right click', [('rclick',)]); add('return at start', [('enter',)])
    for i in (0, 3, 6, 9): add('click place %d' % i, [('click', i)]); add('hover place %d then return' % i, [('move', i), ('enter',)])
    add('click place locked', [('click', 3)], mask=0x3F7); add('return on locked place', [('move', 2), ('enter',)], mask=0x0)
    add('click empty spot', [('click', 'none')]); add('return on empty spot', [('move', 'none'), ('enter',)])
    add('arrows only', [('left',), ('up',), ('right',), ('down',), ('esc',)]); add('arrows 20 left', [('left',)] * 20 + [('esc',)]); add('arrows 20 down', [('down',)] * 20 + [('esc',)])
    add('arrow then return', [('move', 4), ('left',), ('enter',)])
    add('scene 7 special', [('click', 0)], scene=7, v={5: 2, 6: 0, 2: 0x3FF}); add('scene 8 special', [('click', 5)], scene=8, v={5: 2, 6: 0, 2: 0x3FF})
    add('chapter change', [('click', 2)], v={3: 1}); add('scene shift', [('click', 2)], v={4: 3}); add('scene 37 start', [('esc',)], scene=37)
    for i in range(16):
        steps = []
        for _ in range(rnd.randrange(1, 6)):
            r = rnd.random()
            steps.append(rnd.choice([('left',), ('right',), ('up',), ('down',), ('enter',), ('esc',)]) if r < .5 else (rnd.choice(['click', 'move']), rnd.choice(list(range(10)) + ['none'])) if r < .95 else ('rclick',))
        steps.append(rnd.choice([('enter',), ('esc',), ('click', rnd.randrange(10))]))
        add('random %d' % i, steps, scene=rnd.choice([0, 4, 7, 8, 12, 29, 37]), mask=rnd.choice([0x3FF, 0x2AA, 0x155, 0x0F0, 0]), v=rnd.choice([{}, {3: 1}, {4: 2}, {5: 2, 6: 0}]))
    return sc


def main():
    rig = Rig(); ES.install(rig); rnd = random.Random(134); w = CaseWriter('maploop'); n = 0
    d0 = bytearray(rig.dseg0); C = centres(d0)
    for label, scene, vars_, steps in scenarios(rnd):
        o = run_original(rig, rnd, C, scene, vars_, steps)
        w.add(f'maploop:{n}', 'maploop', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', lang='E', scene=scene,
              vars=','.join('%d=%d' % (i, v if v < 0x8000 else v - 0x10000) for i, v in sorted(vars_.items())), steps=engine_steps(steps, C), **{'exp_' + k: x for k, x in o.items()})
        print(f'{n:3d} {label:30s} scene={scene} {vars_} -> {o}'); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

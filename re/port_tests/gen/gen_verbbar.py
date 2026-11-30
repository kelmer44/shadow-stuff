#!/usr/bin/env python3
"""Case generator for kind=verbbar (loop driver, Step 128): the verb bar popup loop, REAL original 112a:2e01 in Unicorn (tools/emu_verbs.py popup rig; inventory / main menu / use / map
routines stubbed, they log the call and return scripted values) vs the real engine's GuiCommandBar loop with stub pages. Same semantic steps on both sides.
Observed: talk / get / look requests (DS:60E4 / 60DA / 60E2), pages entered in order, whether 'use' was called, the verb kept (DS:562). The map verb and key M are not used (the engine's map is not a page).
Run:  re/.venv/bin/python gen/gen_verbbar.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_verbs as EV
from input_rig import Rig, W16, U16

SCAN = {'t': 0x14, 'g': 0x22, 'u': 0x16, 'l': 0x26, 'o': 0x18, 'd': 0x20, 'enter': 0x1C, 'esc': 0x01, 'tab': 0x0F}
EK = {'t': (116, 116), 'g': (103, 103), 'u': (117, 117), 'l': (108, 108), 'o': (111, 111), 'd': (100, 100), 'enter': (13, 13), 'esc': (27, 27), 'tab': (9, 9), 'right': (275, 0), 'left': (276, 0)}
NAMES = {'f2788': 'U', 'f2998': 'I', 'f1e9e': 'M', 'f37bf': 'P'}
vx = lambda i: 23 + 45 * i


def expand(steps):
    out = [('noop',)]
    for st in steps:
        if st[0] == 'click': out.append(('move', st[1]))
        out.append(st)
    return out


def run_original(rig, rnd, sel0, steps, rets):
    st = {}; EV.setup(rig, 'popup', script_state=st)
    d = EV.base_ds(rnd, rig)
    for a in (0x5DAE, 0x60E4, 0x60DA, 0x60E2, 0x5A0C): W16(d, a, 0)
    W16(d, 0x562, sel0); W16(d, 0x55E, 5); W16(d, 0x5A14, 0); W16(d, 0x5A16, 0); d[0x5A06] = 0; d[0x5A04] = 0
    for i in range(0, 512, 2): W16(d, 0x392A + i, 1)
    for a in (0x59F4, 0x59F6, 0x59F0, 0x59F2, 0x5E82, 0x5E84, 0x5DB4, 0x5DB6, 0x5DAA, 0x5DAC): W16(d, a, rnd.randrange(65536))
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, s in enumerate(full):
        e = {}; k = s[0]
        if k in ('click', 'move'): e[0x5A14] = (vx(s[1]), 2); e[0x5A16] = (19, 2)
        if k == 'click': e[0x5A0C] = (2, 2)
        elif k == 'rclick': e[0x5A0C] = (1, 2)
        elif k in SCAN: e[0x5A06] = (SCAN[k], 1)
        elif k == 'right': e[0x5A04] = (8, 1)
        elif k == 'left': e[0x5A04] = (4, 1)
        ev[3 * i] = e
    st['script'] = lambda t: ev.get(t, {}); st['t'] = 0; st['rets'] = {k: list(v) for k, v in rets.items()}
    for k in ('f2788', 'f2998', 'f37bf', 'f1e9e'): st['rets'].setdefault(k, [])
    rig.reset(d)
    try: rig.call(EV.S, 0x2E01, (), max_ins=3_000_000); hang = 0
    except TimeoutError: hang = 1
    ds = rig.ds()
    order = ''.join(NAMES[l[0]] for l in rig.log if l[0] in NAMES)
    return dict(order=order.replace('U', ''), used=int('U' in order), talk=int(U16(ds, 0x60E4) != 0), get=int(U16(ds, 0x60DA) != 0), look=int(U16(ds, 0x60E2) != 0), sel=U16(ds, 0x562), hang=hang)


def engine_steps(steps):
    out = []
    for s in expand(steps) + [('esc',), ('esc',), ('rclick',)]:
        k = s[0]
        if k == 'noop': out.append('M0,0')
        elif k == 'move': out.append('M%d,19' % vx(s[1]))
        elif k == 'click': out.append('C%d,19' % vx(s[1]))
        elif k == 'rclick': out.append('R0,0')
        else: out.append('K%d,%d' % EK[k])
    return ';'.join(out)


def scenarios(rnd):
    sc = []
    def add(l, sel0, steps, rets=None): sc.append((l, sel0, steps, rets or {}))
    add('esc', 0, [('esc',)]); add('right click', 0, [('rclick',)]); add('tab', 0, [('tab',)])
    for k in 'tglou': add('key ' + k, 0, [(k,)])
    add('key d', 0, [('d',)], {'f1e9e': [1]}); add('key d returns 0 then esc', 0, [('d',), ('esc',)], {'f1e9e': [0]})
    add('key o returns 0 then t', 0, [('o',), ('t',)], {'f2998': [0]}); add('key o returns 1', 0, [('o',)], {'f2998': [1]})
    add('enter on verb 0', 0, [('enter',)]); add('enter on verb 1', 1, [('enter',)]); add('enter on verb 3', 3, [('enter',)])
    add('enter on verb 4', 4, [('enter',)], {'f2998': [1]}); add('enter on verb 6', 6, [('enter',)], {'f1e9e': [1]}); add('enter on verb 2', 2, [('enter',)])
    add('right then enter', 0, [('right',), ('enter',)]); add('left wraps then enter', 0, [('left',), ('enter',)], {'f1e9e': [1]})
    add('right 7 times wraps', 0, [('right',)] * 7 + [('enter',)]); add('left 3 then enter', 6, [('left',)] * 3 + [('enter',)], {'f2998': [1]})
    for i in (0, 1, 3, 4, 6): add('click verb %d' % i, 0, [('click', i)], {'f2998': [1], 'f1e9e': [1]})
    add('move verb 3 then enter', 0, [('move', 3), ('enter',)]); add('move verb 1 then right then enter', 0, [('move', 1), ('right',), ('enter',)])
    add('move verb 6 then right wraps then enter', 0, [('move', 6), ('right',), ('enter',)])
    add('key then selection kept', 0, [('l',)]); add('selection kept after t', 4, [('t',)])
    for i in range(20):
        steps = []
        for _ in range(rnd.randrange(1, 6)):
            r = rnd.random()
            steps.append(rnd.choice([('t',), ('g',), ('l',), ('o',), ('d',), ('u',), ('enter',), ('right',), ('left',), ('esc',), ('tab',)]) if r < .7 else (rnd.choice(['click', 'move']), rnd.choice([0, 1, 3, 4, 6])))
        add('random %d' % i, rnd.choice([0, 1, 2, 3, 4, 6]), steps, {'f2998': [rnd.choice([0, 1]) for _ in range(4)], 'f1e9e': [rnd.choice([0, 1]) for _ in range(4)]})
    return sc


def main():
    rig = Rig(); rnd = random.Random(131); w = CaseWriter('verbbar'); n = 0
    for label, sel0, steps, rets in scenarios(rnd):
        o = run_original(rig, rnd, sel0, steps, rets)
        w.add(f'verbbar:{n}', 'verbbar', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', lang='E', sel=sel0,
              retsI=','.join(map(str, rets.get('f2998', []))), retsM=','.join(map(str, rets.get('f1e9e', []))), steps=engine_steps(steps),
              exp_order=o['order'], exp_used=o['used'], exp_talk=o['talk'], exp_get=o['get'], exp_look=o['look'], exp_sel=o['sel'], exp_hang=o['hang'])
        print(f"{n:3d} {label:42s} {o}")
        n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

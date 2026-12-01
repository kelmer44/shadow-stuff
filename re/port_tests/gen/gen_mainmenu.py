#!/usr/bin/env python3
"""Case generator for kind=mainmenu (loop driver, Step 128): the main menu loop, REAL original 112a:1e9e in Unicorn (sub-screens stubbed: they log the call and return scripted values,
tools/emu_screens.py rig) vs the real engine's GuiMainMenu::run with stub sub-screens. Same semantic steps on both sides (key s / l / t / x, arrows, Enter, Esc, click or move on an entry, right click).
Observed: the order of sub-screens entered, the return value, the selection kept. 'x' = the quit key answered 'no' (the original's quit screen is a stub that returns 0; the engine's real quit question gets Esc).
Run:  re/.venv/bin/python gen/gen_mainmenu.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_screens as ES
from input_rig import Rig, W16

POLLS = 8
SC = {'s': 0x1F, 'l': 0x26, 't': 0x14, 'x': 0x2D, 'enter': 0x1C, 'esc': 0x01}
EK = {'s': (115, 115), 'l': (108, 108), 't': (116, 116), 'enter': (13, 13), 'esc': (27, 27), 'down': (274, 0), 'up': (273, 0)}
RECT = [(136, 64, 184, 80), (136, 87, 184, 103), (136, 110, 184, 126), (136, 133, 184, 149)]
NAMES = {'f0cac': 'S', 'f109f': 'L', 'f17d6': 'T', 'f1dbc_0174': 'Q'}


def centre(i): r = RECT[i]; return ((r[0] + r[2]) // 2, (r[1] + r[3]) // 2)


def expand(steps):
    out = [('noop',)]
    for st in steps:
        if st[0] == 'click': out.append(('move', st[1]))
        out.append(st)
    return out


def run_original(rig, rnd, sel0, steps, rets):
    d = ES.fill_common(rnd, bytearray(rig.dseg0)); W16(d, 0x6FC, sel0); W16(d, 0x5A14, 0); W16(d, 0x5A16, 0); W16(d, 0x5DAE, 0)
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, st in enumerate(full):
        for k in range(POLLS):
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            if k == 0 and st[0] in ('click', 'move'): x, y = centre(st[1]); e[0x5A14] = (x, 2); e[0x5A16] = (y, 2)
            if k < 4:
                s0 = st[0]
                if s0 == 'click': e[0x5A0C] = (2, 2)
                elif s0 == 'rclick': e[0x5A0C] = (1, 2)
                elif s0 in SC: e[0x5A06] = (SC[s0], 1)
                elif s0 == 'down': e[0x5A04] = (2, 1)
                elif s0 == 'up': e[0x5A04] = (1, 1)
            ev[i * POLLS + k] = e
    script = lambda t: ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    ES.STATE.update(t=0, script=script, rets={k: list(v) for k, v in rets.items()})
    ES.add_poll_hooks(rig, ES.hooks_for()); rig.reset(d)
    qsteps = []                                                              # the steps in which the quit question was opened: the engine's real question must be answered 'no' right after them
    qaddr = 0x1DBC * 16 + 0x0174
    name, nargs, ret, fmt = rig.stubs[qaddr]
    def wrapped(r, a):
        qsteps.append(ES.STATE['t'] // POLLS)
        return ret(r, a) if ret else 0
    rig.stubs[qaddr] = (name, nargs, wrapped, fmt)
    try: ax = rig.call(ES.S, 0x1E9E, (), max_ins=30_000_000) & 0xFFFF
    except TimeoutError: ax = -1
    order = ''.join(NAMES[l[0]] for l in rig.log if l[0] in NAMES)
    return ax, order, int.from_bytes(rig.ds()[0x6FC:0x6FE], 'little'), qsteps


def engine_steps(steps, qsteps):
    out = []
    for i, st in enumerate(expand(steps) + [('esc',), ('esc',), ('rclick',)]):
        k = st[0]
        if k == 'noop': out.append('M0,0')
        elif k == 'move': out.append('M%d,%d' % centre(st[1]))
        elif k == 'click': out.append('C%d,%d' % centre(st[1]))
        elif k == 'rclick': out.append('R0,0')
        elif k == 'x': out.append('K120,120')
        else: out.append('K%d,%d' % EK[k])
        if i in qsteps: out.append('K27,27')                                  # the quit entry opens the real quit question on the engine side: answer no
    return ';'.join(out)


def scenarios(rnd):
    sc = []
    def add(label, sel0, steps, rets=None): sc.append((label, sel0, steps, rets or {}))
    add('esc', 0, [('esc',)])
    add('right click', 0, [('rclick',)])
    add('key s then return 1', 0, [('s',)], {'f0cac': [1]})
    add('key s then return 0 then esc', 0, [('s',), ('esc',)], {'f0cac': [0]})
    add('key l', 0, [('l',)], {'f109f': [1]})
    add('key t', 0, [('t',)], {'f17d6': [1]})
    add('key x no then esc', 0, [('x',), ('esc',)])
    add('enter on default entry', 0, [('enter',)], {'f0cac': [1]})
    add('enter on entry 2 kept from before', 2, [('enter',)], {'f17d6': [1]})
    add('down then enter', 0, [('down',), ('enter',)], {'f109f': [1]})
    add('up wraps then enter (quit question: no)', 0, [('up',), ('enter',)], {})
    add('down 4 times wraps', 0, [('down',), ('down',), ('down',), ('down',), ('enter',)], {'f0cac': [1]})
    add('click entry 1', 0, [('click', 1)], {'f109f': [1]})
    add('click entry 2', 0, [('click', 2)], {'f17d6': [1]})
    add('click entry 3 (quit) no', 0, [('click', 3)], {})
    add('click entry then sub-screen returns 0, again', 0, [('click', 0), ('click', 1)], {'f0cac': [0], 'f109f': [1]})
    add('move then enter', 0, [('move', 2), ('enter',)], {'f17d6': [1]})
    add('move then down then enter', 0, [('move', 1), ('down',), ('enter',)], {'f17d6': [1]})
    add('esc after sub-screen', 0, [('s',), ('esc',)], {'f0cac': [0]})
    add('sub-screen returns 2', 0, [('l',)], {'f109f': [2]})
    add('sub-screen returns 3', 0, [('t',)], {'f17d6': [3]})
    for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 20):          # the number of random scenarios can be given on the command line
        steps = []
        for _ in range(rnd.randrange(1, 7)):
            r = rnd.random()
            steps.append(rnd.choice([('s',), ('l',), ('t',), ('x',), ('enter',), ('down',), ('up',), ('esc',)]) if r < .7 else (rnd.choice(['click', 'move']), rnd.randrange(4)) if r < .95 else ('rclick',))
        add('random %d' % i, rnd.randrange(4), steps, {k: [rnd.choice([0, 0, 1, 2]) for _ in range(4)] for k in ('f0cac', 'f109f', 'f17d6')})
    return sc


def main():
    rig = Rig(); ES.install(rig); rnd = random.Random(129); w = CaseWriter('mainmenu'); n = 0
    for label, sel0, steps, rets in scenarios(rnd):
        ax, order, sel, qsteps = run_original(rig, rnd, sel0, steps, rets)
        order_nq = order.replace('Q', '')           # the quit screen is not entered through a stub on the engine side
        w.add(f'mainmenu:{n}', 'mainmenu', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', lang='E', sel=sel0,
              retsS=','.join(map(str, rets.get('f0cac', []))), retsL=','.join(map(str, rets.get('f109f', []))), retsT=','.join(map(str, rets.get('f17d6', []))),
              steps=engine_steps(steps, qsteps), exp_ret=ax, exp_order=order, exp_sel=sel)
        print(f'{n:3d} {label:44s} ret={ax} order={order or "-"} sel={sel}')
        n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

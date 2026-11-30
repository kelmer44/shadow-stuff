#!/usr/bin/env python3
"""Case generator for kind=journal (loop driver, Step 128): the journal page loop, REAL original 112a:24bd in Unicorn (tools/emu_screens.py rig, drawing and voice stubbed) vs the real engine's
GuiJournal::handleReadBook. Same semantic steps: Left / Right / Return / Esc, click or hover on the left / right page, right click. Observed: return value, final pointer, whether the page voice was started
(original: the voice_play call, only when the voice mode DS:568 is 1 or 2). Run:  re/.venv/bin/python gen/gen_journal.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_screens as ES
from input_rig import Rig, W16, U16

POLLS = 64
SCAN = {'enter': 0x1C, 'esc': 0x01}
EK = {'enter': (13, 13), 'esc': (27, 27), 'right': (275, 0), 'left': (276, 0)}
PX = {'prev': (110, 118), 'next': (223, 118), 'none': (30, 20)}


def expand(steps):
    out = [('noop',)]
    for s in steps:
        if s[0] == 'click': out.append(('move', s[1]))
        out.append(s)
    return out


def run_original(rig, rnd, pages, voice, ptr0, steps):
    d = ES.fill_common(rnd, bytearray(rig.dseg0)); idx = rnd.randrange(0, 20)
    W16(d, 0x4264, idx); W16(d, 0x3B2A + 2 * idx, pages); d[0x568] = voice; W16(d, 0x5DAE, 0)
    W16(d, 0x5A14, ptr0[0]); W16(d, 0x5A16, ptr0[1]); W16(d, 0x2E16, rnd.randrange(65536))
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, s in enumerate(full):
        for k in range(POLLS):
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            if k == 0 and s[0] in ('click', 'move'): e[0x5A14] = (PX[s[1]][0], 2); e[0x5A16] = (PX[s[1]][1], 2)
            if k < 4:
                if s[0] == 'click': e[0x5A0C] = (2, 2)
                elif s[0] == 'rclick': e[0x5A0C] = (1, 2)
                elif s[0] in SCAN: e[0x5A06] = (SCAN[s[0]], 1)
                elif s[0] == 'right': e[0x5A04] = (8, 1)
                elif s[0] == 'left': e[0x5A04] = (4, 1)
            ev[i * POLLS + k] = e
    script = lambda t: ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    ES.STATE.update(t=0, script=script, rets={})
    ES.add_poll_hooks(rig, ES.hooks_for(ES.S * 16 + 0x25CB)); rig.reset(d)
    try: ax = rig.call(ES.S, 0x24BD, (), max_ins=30_000_000) & 0xFFFF
    except TimeoutError: ax = -1
    ds = rig.ds()
    return dict(ret=ax, px=U16(ds, 0x5A14), py=U16(ds, 0x5A16), voiced=int(any(l[0] == 'voice_play' for l in rig.log)))


def engine_steps(steps):
    out = []
    for s in expand(steps) + [('esc',), ('esc',), ('rclick',)]:
        k = s[0]
        if k == 'noop': out.append('M%d,%d' % PX['none'])
        elif k == 'move': out.append('M%d,%d' % PX[s[1]])
        elif k == 'click': out.append('C%d,%d' % PX[s[1]])
        elif k == 'rclick': out.append('R%d,%d' % PX['none'])
        else: out.append('K%d,%d' % EK[k])
    return ';'.join(out)


def scenarios(rnd):
    sc = []
    def add(l, steps, pages=3, voice=0, ptr0=(30, 20)): sc.append((l, pages, voice, ptr0, steps))
    add('esc', [('esc',)]); add('right click', [('rclick',)]); add('return', [('enter',)])
    add('esc with voice mode 1', [('esc',)], voice=1); add('esc with voice mode 2', [('esc',)], voice=2, pages=0); add('esc page 0 voice 1', [('esc',)], voice=1, pages=0)
    add('left then return', [('left',), ('enter',)]); add('right at last page', [('right',), ('enter',)])
    add('left 3 right 3', [('left',)] * 3 + [('right',)] * 3 + [('enter',)]); add('left past page 0', [('left',)] * 6 + [('esc',)])
    add('click prev page', [('click', 'prev'), ('esc',)]); add('click next page after prev', [('click', 'prev'), ('click', 'next'), ('esc',)])
    add('hover prev then right arrow', [('move', 'prev'), ('right',), ('esc',)], ptr0=(30, 20)); add('hover next then left arrow', [('left',), ('move', 'next'), ('left',), ('esc',)])
    add('hover prev then left arrow', [('left',), ('move', 'prev'), ('left',), ('esc',)]); add('hover next then right arrow', [('move', 'next'), ('right',), ('esc',)])
    add('voice 1 turn pages', [('left',), ('left',), ('esc',)], voice=1); add('voice 2 one page', [('esc',)], voice=2, pages=1)
    for i in range(14):
        steps = []
        for _ in range(rnd.randrange(1, 6)):
            r = rnd.random()
            steps.append(rnd.choice([('left',), ('right',), ('enter',), ('esc',)]) if r < .6 else (rnd.choice(['click', 'move']), rnd.choice(['prev', 'next', 'none'])) if r < .95 else ('rclick',))
        steps = [s for s in steps if not (s[0] in ('click', 'move') and s[1] == 'none')]
        steps.append(rnd.choice([('enter',), ('esc',)]))
        add('random %d' % i, steps, pages=rnd.randrange(0, 6), voice=rnd.randrange(3))
    return sc


def main():
    rig = Rig(); ES.install(rig); rnd = random.Random(133); w = CaseWriter('journal'); n = 0
    for label, pages, voice, ptr0, steps in scenarios(rnd):
        o = run_original(rig, rnd, pages, voice, ptr0, steps)
        w.add(f'journal:{n}', 'journal', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', lang='E', pages=pages, voice=voice,
              steps=engine_steps(steps), **{'exp_' + k: x for k, x in o.items()})
        print(f'{n:3d} {label:34s} pages={pages} voice={voice} -> {o}'); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

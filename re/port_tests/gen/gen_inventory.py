#!/usr/bin/env python3
"""Case generator for kind=inventory (loop driver, Step 128): the inventory page loop, REAL original 112a:2998 in Unicorn (tools/emu_screens.py rig, drawing stubbed) vs the real engine's
GuiInventory::run. Same semantic steps on both sides: arrow keys, Return (select), U (use), Esc, click or move on a row or on the scroll arrows, right click.
Observed: the return value, the item selected afterwards, the item statuses. Run:  re/.venv/bin/python gen/gen_inventory.py"""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_screens as ES
from input_rig import Rig, W16, U16

POLLS = 40
HOLD = False                 # True: arrows held for 4 polls (the original repeats while the key is held)
SCAN = {'enter': 0x1C, 'u': 0x16, 'esc': 0x01}
EK = {'enter': (13, 13), 'u': (117, 117), 'esc': (27, 27), 'down': (274, 0), 'up': (273, 0)}
FRAME = 14.27           # one screen refresh in ms: a key held n polls is down for n frames minus a little
TAP = 14                # a tap is down for exactly one poll (shorter taps fall between two polls and are lost)
ROWY = lambda i: 68 + 12 * i


def pos(st):
    if st[0] in ('click', 'move'):
        t = st[1]
        return (165, 186) if t == 'down' else (165, 57) if t == 'up' else (160, ROWY(t))
    return None


def expand(steps):
    out = [('noop',)]
    for st in steps:
        if st[0] == 'click': out.append(('move', st[1]))
        out.append(st)
    return out


def run_original(rig, rnd, items, cur, steps):
    d = ES.fill_common(rnd, bytearray(rig.dseg0)); W16(d, 0x5DAE, 0)
    for i in range(0xFF): W16(d, 0x392A + 2 * i, 1 if i in items else 0)
    W16(d, 0x55E, cur if cur is not None else 0); W16(d, 0x4210, 0); W16(d, 0x5A14, 0); W16(d, 0x5A16, 0)
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, st in enumerate(full):
        for k in range(POLLS):
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            p = pos(st)
            if k == 0 and p: e[0x5A14] = (p[0], 2); e[0x5A16] = (p[1], 2)
            held = st[2] if st[0] == 'hold' else (1 if st[0] in ('down', 'up') and not HOLD else 4)
            if k < held:
                s0 = st[1] if st[0] == 'hold' else st[0]
                if s0 == 'click': e[0x5A0C] = (2, 2)
                elif s0 == 'rclick': e[0x5A0C] = (1, 2)
                elif s0 in SCAN: e[0x5A06] = (SCAN[s0], 1)
                elif s0 == 'down': e[0x5A04] = (2, 1)
                elif s0 == 'up': e[0x5A04] = (1, 1)
            ev[i * POLLS + k] = e
    script = lambda t: ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    ES.STATE.update(t=0, script=script, rets={})
    ES.add_poll_hooks(rig, ES.hooks_for(ES.S * 16 + 0x2ACE)); rig.reset(d)
    try: ax = rig.call(ES.S, 0x2998, (), max_ins=30_000_000) & 0xFFFF
    except TimeoutError: ax = -1
    ds = rig.ds()
    st = {i: U16(ds, 0x392A + 2 * i) for i in range(0xFF) if U16(ds, 0x392A + 2 * i) != 0}
    return ax, U16(ds, 0x55E), st


def engine_steps(steps):
    out = []
    for st in expand(steps) + [('esc',), ('esc',), ('rclick',)]:
        k = st[0]
        if k == 'noop': out.append('M0,0')
        elif k == 'move': out.append('M%d,%d' % pos(st))
        elif k == 'click': out.append('C%d,%d' % pos(st))
        elif k == 'rclick': out.append('R0,0')
        elif k == 'hold': out.append('K%d,%d,%d' % (EK[st[1]] + (int(TAP + FRAME * (st[2] - 1)),)))
        else: out.append('K%d,%d,%d' % (EK[k] + (TAP,)))
    return ';'.join(out)


def scenarios(rnd):
    sc = []
    def add(label, items, cur, steps): sc.append((label, items, cur, steps))
    five = [3, 7, 9, 12, 20]; many = list(range(2, 30, 2))
    add('empty list, any key', [], None, [('enter',)])
    add('empty list, click', [], None, [('click', 0)])
    add('empty list, esc', [], None, [('esc',)])
    add('empty list, right click', [], None, [('rclick',)])
    add('return selects first item', five, None, [('enter',)])
    add('use first item', five, None, [('u',)])
    add('esc', five, None, [('esc',)])
    add('right click', five, None, [('rclick',)])
    add('down then return', five, None, [('down',), ('enter',)])
    add('up from top then return', five, None, [('up',), ('enter',)])
    add('down past the end then return', five, None, [('down',)] * 6 + [('enter',)])
    add('click row 2 uses it', five, None, [('click', 2)])
    add('click row beyond list', five, None, [('click', 7)])
    add('move row 3 then return', five, None, [('move', 3), ('enter',)])
    add('current item preselected', five, 12, [('enter',)])
    add('current item preselected far down', many, 24, [('enter',)])
    add('many items scroll down then use', many, None, [('down',)] * 12 + [('u',)])
    add('many items scroll down then up', many, None, [('down',)] * 12 + [('up',)] * 3 + [('enter',)])
    add('click down arrow', many, None, [('click', 'down'), ('click', 'down'), ('enter',)])
    add('click up arrow after scroll', many, None, [('down',)] * 12 + [('click', 'up'), ('enter',)])
    add('exactly ten items down', list(range(1, 11)), None, [('down',)] * 12 + [('enter',)])
    add('eleven items down', list(range(1, 12)), None, [('down',)] * 12 + [('enter',)])
    add('one item', [5], None, [('down',), ('up',), ('u',)])
    add('item index 0 present', [0, 4, 8], None, [('down',), ('enter',)])
    # the first click on a scroll arrow after an arrow key counts twice (P099, Step 163: the original's repeat counter stays full until the next processed input)
    # (parked with the engine patch re/pending_engine/inventory_click_quirk_P099.patch: run with INVENTORY_QUIRK=1 once it is applied)
    if os.environ.get('INVENTORY_QUIRK'):
        add('key down then click up arrow', many, 16, [('down',), ('click', 'up'), ('enter',)])
        add('key up then click up arrow', many, 16, [('up',), ('click', 'up'), ('enter',)])
        add('key down then click down arrow', many, 16, [('down',), ('click', 'down'), ('enter',)])
        add('two keys down then click up arrow', many, 16, [('down',), ('down',), ('click', 'up'), ('enter',)])
        add('key down, idle, click up arrow', many, 16, [('down',), ('noop',), ('noop',), ('noop',), ('click', 'up'), ('enter',)])
        add('key down then two clicks on the up arrow', many, 16, [('down',), ('click', 'up'), ('click', 'up'), ('enter',)])
        add('click arrow, key, click arrow', many, 16, [('click', 'up'), ('down',), ('click', 'up'), ('enter',)])
        add('click up arrow alone', many, 16, [('click', 'up'), ('enter',)])
        add('held key then click down arrow', many, 16, [('hold', 'down', 5), ('click', 'down'), ('enter',)])
    # held arrows repeat once per poll (P010, Step 155: measured in DOSBox, shadow_003.avi, one step per refresh from the first)
    add('hold down 3 polls then return', many, None, [('hold', 'down', 3), ('enter',)])
    add('hold down 7 polls then return', many, None, [('hold', 'down', 7), ('enter',)])
    add('hold down 20 polls then return', many, None, [('hold', 'down', 20), ('enter',)])
    add('hold down 20 then up 6 then return', many, None, [('hold', 'down', 20), ('hold', 'up', 6), ('enter',)])
    add('hold up 5 from the top then return', many, None, [('hold', 'up', 5), ('enter',)])
    add('hold down 4 polls, five items', five, None, [('hold', 'down', 4), ('enter',)])
    add('hold down 30 polls then use', many, 6, [('hold', 'down', 30), ('u',)])
    for i in range(24):
        n = rnd.choice([1, 2, 5, 9, 10, 11, 15, 25])
        items = sorted(rnd.sample(range(0, 120), n))
        steps = []
        for _ in range(rnd.randrange(1, 9)):
            r = rnd.random()
            if r < .5: steps.append(rnd.choice([('down',), ('up',)]))
            elif r < .7: steps.append((rnd.choice(['click', 'move']), rnd.randrange(min(n, 10) + 1)))
            elif r < .8: steps.append((rnd.choice(['click', 'move']), rnd.choice(['down', 'up'])))
            else: steps.append(rnd.choice([('enter',), ('u',), ('esc',)]))
        steps.append(rnd.choice([('enter',), ('u',), ('esc',), ('rclick',)]))
        sc.append(('random %d' % i, items, rnd.choice([None, None, items[rnd.randrange(n)]]), steps))
    return sc


def main():
    rig = Rig(); ES.install(rig); rnd = random.Random(130); w = CaseWriter('inventory'); n = 0
    for label, items, cur, steps in scenarios(rnd):
        ax, sel, st = run_original(rig, rnd, set(items), cur, steps)
        w.add(f'inventory:{n}', 'inventory', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', lang='E',
              items=','.join(map(str, items)), **({} if cur is None else {'cur': cur}), steps=engine_steps(steps), exp_ret=ax, exp_cur=sel, exp_status=';'.join('%d:%d' % kv for kv in sorted(st.items())))
        print(f'{n:3d} {label:40s} ret={ax} sel={sel} used={[k for k, v in st.items() if v == 2]}')
        n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

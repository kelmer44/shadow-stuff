#!/usr/bin/env python3
"""Case generator for kind=saveui with save=0 (loop driver, Step 128): the LOAD screen, REAL original 112a:109f in Unicorn (tools/emu_menus.py rig; the game's own loaders stubbed) vs the real engine's
GuiSaveLoadMenu::run in load mode (the game restore itself is refused by the test save manager: the request is logged). Same semantic steps as gen_saveui.py.
Observed: return value, which file the screen asked to load (original: the file opened again after the 10-file scan; engine: the extra open of a save file), title-mode paths.
Run:  re/.venv/bin/python gen/gen_loadui.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, BUILD
import emu_menus as EM
import emu_screens as ES
import gen_saveui as G
from input_rig import Rig, W16, U16

P = G.POLLS_PER_STEP


def run_original(rig, rnd, files, steps, title):
    d = EM.base_ds(rnd, rig, 2)
    for i in range(10): d[0x5C6 + i * 30] = 0
    d[0x3D4A:0x3D4C] = (b'\1\0' if title else b'\0\0'); W16(d, 0x560, 0); W16(d, 0x564, 0); W16(d, 0x5A0, 2); W16(d, 0x566, 0); d[0x3D2A] = 0
    fs = {(EM.SAVE_BASE % s): G.file_bytes(rnd, nm) for s, nm in files.items()}
    if title and not files: fs['C:INIT.SAV'] = G.file_bytes(rnd, 'INIT')
    full = G.expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, st in enumerate(full):
        for k in range(P):
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            if k == 0 and st[0] in ('click', 'move'): x, y = G.slot_centre(st[1]); e[0x5A14] = (x, 2); e[0x5A16] = (y, 2)
            if k < (1 if st[0] in ('up', 'down') else 4):
                kind = st[0]
                if kind == 'click': e[0x5A0C] = (2, 2)
                elif kind == 'rclick': e[0x5A0C] = (1, 2)
                elif kind == 'esc': e[0x5A06] = (0x01, 1)
                elif kind == 'enter': e[0x5A06] = (0x1C, 1)
                elif kind == 'down': e[0x5A04] = (2, 1)
                elif kind == 'up': e[0x5A04] = (1, 1)
            ev[i * P + k] = e
    script = lambda t: ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    rets = {'load_slot_a': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)], 'load_slot_b': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)]}
    ax, ds, rv = EM.real_only(rig, d, fs, EM.far_init(rnd), (EM.S, 0x109F, ()), script, rets, playing=[0])
    opens = [l[1] for l in rig.log if l[0] == 'open']
    extra = [o for o in opens[10:] if o.endswith('.SAV') and 'CTU' in o]
    init = int(any('INIT' in o.upper() for o in opens))
    return dict(ret=(ax & 0xFFFF) if ax is not None else -1, loaded=';'.join('%03d' % int(o[-5]) for o in extra), init=init)


def scenarios(rnd):
    sc = []
    L = lambda s: s
    def add(l, files, steps, title=0): sc.append((l, files, steps, title))
    two = {1: 'ONE', 4: 'TWO'}
    add('click named slot', two, [('click', 1)]); add('click empty slot', two, [('click', 2)]); add('enter on empty first row', two, [('enter',)])
    add('move named then enter', two, [('move', 4), ('enter',)]); add('move empty then enter', two, [('move', 3), ('enter',)])
    add('esc', two, [('esc',)]); add('right click', two, [('rclick',)])
    add('down then enter', two, [('move', 1), ('down',), ('enter',)]); add('down skips empty rows', two, [('move', 1), ('down',), ('down',), ('enter',)])
    add('up wraps', two, [('move', 1), ('up',), ('up',), ('enter',)]); add('up from top', two, [('move', 4), ('up',), ('enter',)])
    add('no files', {}, [('click', 0)]); add('no files esc', {}, [('esc',)])
    add('all slots, click 9', {i: 'S%d' % i for i in range(10)}, [('click', 9)]); add('all slots, down wraps', {i: 'S%d' % i for i in range(10)}, [('move', 9), ('down',), ('enter',)])
    add('title: click named', two, [('click', 4)], 1); add('title: esc', two, [('esc',)], 1); add('title: no files', {}, [('enter',)], 1); add('title: no files esc', {}, [('esc',)], 1)
    add('non-contiguous files', {0: 'A', 3: 'B', 8: 'C'}, [('click', 8)]); add('slot 0 only', {0: 'A'}, [('enter',)])
    for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 16):          # the number of random scenarios can be given on the command line
        files = {s: ''.join(rnd.choice('ABCDEFG') for _ in range(rnd.randrange(1, 6))) for s in rnd.sample(range(10), rnd.randrange(0, 5))}
        steps = []
        for _ in range(rnd.randrange(1, 6)):
            r = rnd.random()
            steps.append(rnd.choice([('down',), ('up',)]) if r < .35 else (rnd.choice(['click', 'move']), rnd.randrange(10)) if r < .8 else rnd.choice([('enter',), ('esc',)]))
        steps.append(rnd.choice([('enter',), ('esc',), ('rclick',), ('click', rnd.randrange(10))]))
        add('random %d' % i, files, steps, rnd.choice([0, 0, 0, 1]))
    return sc


def main():
    rig = Rig(); EM.install(rig); rnd = random.Random(135); w = CaseWriter('loadui'); n = 0
    sandbox = str(BUILD / 'saveui_sandbox')
    for label, files, steps, title in scenarios(rnd):
        o = run_original(rig, rnd, files, steps, title)
        w.add(f'loadui:{n}', 'saveui', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', sandbox=sandbox, lang='E', save=0, title=title,
              files=';'.join('%d:%s' % (s, nm) for s, nm in sorted(files.items())) or '', steps=G.engine_steps(steps, False), exp_ret=o['ret'], exp_loaded=o['loaded'], exp_init=o['init'])
        print(f"{n:3d} {label:30s} title={title} files={sorted(files)} -> {o}"); n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

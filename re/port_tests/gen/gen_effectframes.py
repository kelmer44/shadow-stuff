#!/usr/bin/env python3
"""Case generator for kind=effectframes (harness H2, row P009 of re/PORT_WORKLIST.md, CD): how many presents each screen effect takes.
Original: the REAL routines in Unicorn, the present calls counted in each rig's call log (every present of the original waits for one retrace):
  scroll transition 1b34:0d47 / 0d52 (tools/emu_scenestart.py rig)        dissolve 2004:0190 (retrace waits 2546:00e0, same rig)
  puzzle slides 14ce:0295 / 0072 (tools/emu_step36_puzzle.py rig: runs of slide presents of 150 scripted puzzle screens; every slide must have the same count)
  journal page turn 112a:2399 and text fade 112a:245b (tools/emu_screens.py rig; the fade also gives the colour the last frame is drawn in)
Engine: Screen::screenScrollEffect, Screen::screenTransitionEffect, GuiPuzzle::moveTileRow / moveTileColumn, GuiJournal::bookTurnPage / bookTurnPageTextEffect,
the retraces of the 70 Hz clock counted on the virtual clock (kind_effectframes.cpp); the fade is also checked to end on the original's last colour.
Run with the project venv:  re/.venv/bin/python gen/gen_effectframes.py"""
import collections, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter

DIR = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
TOOLS = Path(__file__).resolve().parents[2] / 'tools'


def scroll_and_dissolve():
    import emu_scenestart as E
    rnd = random.Random(11); rig = E.Rig(); out = {}
    rig.unstub_all()
    rig.stub(0x24CB, 0x000E, 'copy_screen', 4); rig.stub(0x2546, 0x0109, 'present', 0); rig.stub(0x168F, 0x05D4, 'f168f_05d4', 0)
    for off, direction in ((0x0D47, -1), (0x0D52, 1)):
        d = bytearray(rig.dseg0); scr, bg = E.fuzz_screens(rnd, rig, d); rig.reset(d); E.load_screens(rig, scr, bg)
        rig.call(0x1B34, off, ())
        out[('scroll', direction)] = sum(1 for e in rig.log if e[0] == 'present')
    rig.unstub_all(); rig.stub(0x2546, 0x00E0, 'wait_vretrace', 0)
    d = bytearray(rig.dseg0); E.W16(d, 0x59F2, E.SCR); E.W16(d, 0x59F6, 0x8000); E.W16(d, 0x3D5C, 1)
    rig.reset(d); rig.call(0x2004, 0x0190, ())
    out[('dissolve', 0)] = sum(1 for e in rig.log if e[0] == 'wait_vretrace')
    return out


def slides():
    sys.argv = ['x', '1', '1']
    src = (TOOLS / 'emu_step36_puzzle.py').read_text().replace('\nmain()', '\n')
    g = {'__name__': 'step36', '__file__': str(TOOLS / 'emu_step36_puzzle.py')}
    exec(compile(src, 'emu_step36_puzzle', 'exec'), g)
    M, rr, make_run, install, Rig, LIMIT = g['M'], g['rr'], g['make_run'], g['install'], g['Rig'], g['LIMIT']
    rig = Rig(); rig.unstub_all(); seen = {'slide_rets': set()}; runs = collections.Counter()
    for n in range(150):
        rnd = rr(5, n); d, ev, pak = make_run(rnd, rig)
        install(rig, M.Script(ev, LIMIT), pak, seen); rig.reset(d)
        try: rig.call(0x14CE, 0x0524, (), max_ins=30_000_000)
        except Exception: pass
        run = 0
        for l in rig.log:
            if l[0] == 'present' and l[1] == 1: run += 1
            elif l[0] == 'draw_element': pass
            else:
                if run: runs[run] += 1
                run = 0
        if run: runs[run] += 1
    assert len(runs) == 1, f'slides of different lengths: {dict(runs)}'
    return next(iter(runs)), sum(runs.values())


def journal():
    import emu_screens as ES
    rnd = random.Random(3); rig = ES.Rig(); ES.install(rig); S = ES.S; out = {}
    for fwd in (0, 1):
        d = ES.fill_common(rnd, bytearray(rig.dseg0))
        r, _ = ES.run_case(rig, d, (S, 0x2399, (fwd,)), lambda m: m.page_turn(fwd), lambda t: {}, {}, ES.hooks_for())
        assert r == 'ok'
        out[('turn', fwd)] = sum(1 for l in rig.log if l[0] == 'present')
    for up in (0, 1):
        d = ES.fill_common(rnd, bytearray(rig.dseg0))
        r, _ = ES.run_case(rig, d, (S, 0x245B, (up, 3, 5)), lambda m: m.page_fade(up, 3, 5), lambda t: {}, {}, ES.hooks_for())
        assert r == 'ok'
        cols = [l[1] for l in rig.log if l[0] == 'set_colour' and l[1] != 58]
        out[('fade', up)] = (sum(1 for l in rig.log if l[0] == 'present'), cols[-1])
    return out


def main():
    w = CaseWriter('effectframes'); n = 0
    sd = scroll_and_dissolve()
    for direction in (-1, 1):
        w.add(f'effectframes:{n}', 'effectframes', None, dir=DIR, group='scroll', sub='scroll', way=direction, exp=sd[('scroll', direction)], endcolor=0); n += 1
    w.add(f'effectframes:{n}', 'effectframes', None, dir=DIR, group='dissolve', sub='dissolve', exp=sd[('dissolve', 0)], endcolor=0); n += 1
    frames, count = slides()
    for axis in ('row', 'col'):
        for index in (1, 2, 3, 4):
            for d in (-1, 1):
                w.add(f'effectframes:{n}', 'effectframes', None, dir=DIR, group='slide', sub='slide', axis=axis, index=index, way=d, exp=frames, endcolor=0); n += 1
    jr = journal()
    for fwd in (0, 1):
        w.add(f'effectframes:{n}', 'effectframes', None, dir=DIR, group='turn', sub='turn', fwd=fwd, exp=jr[('turn', fwd)], endcolor=0); n += 1
    for up in (0, 1):
        fr, last = jr[('fade', up)]
        for page in range(0, 6):
            w.add(f'effectframes:{n}', 'effectframes', None, dir=DIR, group='fade', sub='fade', up=up, page=page, exp=fr, endcolor=last); n += 1
    p = w.close(); print(f'{w.n} cases written to {p} (slides measured over {count} slides of the original)')
    for k, v in {**sd, **jr}.items(): print('  original', k, v)
    print('  original slide frames', frames)


if __name__ == '__main__':
    main()

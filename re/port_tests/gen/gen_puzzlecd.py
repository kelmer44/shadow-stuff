#!/usr/bin/env python3
"""Case generator for kind=puzzlecd (harness H2, row P055 of re/PORT_WORKLIST.md, CD): the CD puzzle screen's frame rules, run to the end of a scripted game.
Original: the REAL puzzle screen 14ce:0524 in Unicorn (tools/emu_step36_puzzle.py rig, SHADOWCD/SHADOW.EXE, real slides, hit test, win test and field drawing; the
PAK / sample / EMS / present / wait callees are stand-ins). Each case is one scripted run: the board the screen starts from (the game's own start board, nearly
solved boards one slide from the win, a solved board, shuffles), the starting pointer position, and one input per presented frame (mouse buttons, scancode, direction
bits, pointer position), ended by Esc or the right button or by the 60-present limit. Observed: how the run ended, the return value, the whole board, the selection
(column DS:5DEA, row DS:5DEC), the pointer words DS:5A14 / 5A16 and the number of presents the main loop made. The hot-spot table is the game's own (the engine
has one fixed table; the 'table' case compares the rectangle id at every pointer position of the board). Inputs are limited to what the engine's input layer can produce: buttons 0..3,
direction bits 0..15, scancodes 0 / Esc / Enter / any other key.
Engine: GuiPuzzle::cdPuzzleSelectAtPointer + cdPuzzleApplyInput (the frame's own rules, the loop around them replayed by the kind) with the board slides.
Run with the project venv:  re/.venv/bin/python gen/gen_puzzlecd.py [runs] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter

TOOLS = Path(__file__).resolve().parents[2] / 'tools'
DIR = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def load_rig_module():
    sys.argv = ['x', '1', '1']
    src = (TOOLS / 'emu_step36_puzzle.py').read_text().replace('\nmain()', '\n')
    g = {'__name__': 'step36', '__file__': str(TOOLS / 'emu_step36_puzzle.py')}
    exec(compile(src, 'emu_step36_puzzle', 'exec'), g)
    return g


def main():
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 55
    g = load_rig_module()
    M, rr, make_run, install, Rig, LIMIT = g['M'], g['rr'], g['make_run'], g['install'], g['Rig'], g['LIMIT']
    rig = Rig(); rig.unstub_all(); seen = {'slide_rets': set()}
    real_rects = bytes(rig.dseg0[M.RECTS:M.RECTS + 210])
    w = CaseWriter('puzzlecd'); n = 0; kinds = {}
    # the table the original really has, as the engine's table must be (one case)
    rects = [struct.unpack_from('<5H', real_rects, 10 * k) for k in range(21)]
    def hit(x, y):
        for x1, y1, x2, y2, rid in rects:
            if x1 <= x <= x2 and y1 <= y <= y2: return rid
        return 255
    from portlib import fnv1a64
    ids = bytes(hit(x, y) for x in range(103, 232) for y in range(44, 172))
    w.add('puzzlecd:table', 'puzzlecd', None, group='table', sub='table', exp_hash='%016x' % fnv1a64(ids))
    for i in range(runs):
        rnd = rr(seed, i)
        d, ev, pak = make_run(rnd, rig)
        d[M.RECTS:M.RECTS + 210] = real_rects                                   # the engine has one fixed table: the game's
        ev = [(b & 3, key, dirs & 15, x, y) for (b, key, dirs, x, y) in ev]     # what the engine's input layer can give
        board = [struct.unpack_from('<H', d, M.INIT_BOARD + x * 12 + y * 2)[0] for x in range(6) for y in range(6)]
        mx0 = struct.unpack_from('<H', d, M.MX)[0]; my0 = struct.unpack_from('<H', d, M.MY)[0]
        scr = M.Script(ev, LIMIT); install(rig, scr, pak, seen); rig.reset(d)
        end = None; ax = 0
        try:
            ax = rig.call(0x14CE, 0x0524, (), max_ins=30_000_000) & 0xFFFF; end = 'ret'
        except M.Limit:
            end = 'limit'
        except TimeoutError:
            continue
        ds = rig.ds()
        rd = lambda a: struct.unpack_from('<H', ds, a)[0]
        out_board = [rd(M.BOARD + x * 12 + y * 2) for x in range(6) for y in range(6)]
        evs = ';'.join('%d:%d:%d:%s:%s' % (b, key, dirs, '-' if x is None else x, '-' if y is None else y) for (b, key, dirs, x, y) in ev)
        kinds[(end, ax)] = kinds.get((end, ax), 0) + 1
        w.add(f'puzzlecd:{n}', 'puzzlecd', None, dir=DIR, group='run', sub='run', board=','.join(map(str, board)), mx=mx0, my=my0, ev=evs or '-', limit=LIMIT,
              exp_end=end, exp_ax=ax if end == 'ret' else 0, exp_board=','.join(map(str, out_board)), exp_sel='%d,%d' % (rd(M.SEL_X), rd(M.SEL_Y)),
              exp_mouse='%d,%d' % (rd(M.MX), rd(M.MY)), exp_presents=scr.presents)
        n += 1
    p = w.close()
    print(f'{w.n} cases written to {p}; how the runs ended (end, AX): {dict(sorted(kinds.items(), key=str))}')


if __name__ == '__main__':
    main()

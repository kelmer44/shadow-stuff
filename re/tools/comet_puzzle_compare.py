#!/usr/bin/env python3
"""Step 36: sev-'s comet puzzle loop (reference/comet-sev/puzzle.cpp, runPuzzle) transcribed to Python and compared AFTER the fresh result with the original screen (tools/step36_puzzle_model.py, which the Unicorn test
emu_step36_puzzle.py proved identical to the real 14ce:0524 on 4,500 runs).  Both get the same scripted input (one event per main-loop iteration: buttons, key, mouse position) and the same start board.
Compared per script: how the run ends, the returned value, the list of slides performed, how many input events were used.   First the data tables are compared byte for byte.
Usage: re/.venv/bin/python re/tools/comet_puzzle_compare.py [scripts] [seed]  > re/comet_puzzle_compare_result.txt"""
import random, re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import step36_puzzle_model as M
from step35_fx_model import DS as DSV
R = Path(__file__).resolve().parents[1]
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
SRC = (R.parent / 'reference' / 'comet-sev' / 'puzzle.cpp').read_text()
img = open(EXE, 'rb').read()[0x1c0 * 16:]; DSO = 0x17c40
RECTS = [tuple(struct.unpack('<5h', img[DSO + 0xA7C + 10 * i:DSO + 0xA7C + 10 * i + 10])) for i in range(21)]
ORIG_BOARD = [struct.unpack('<6h', img[DSO + 0x9EC + 12 * x:DSO + 0x9EC + 12 * x + 12]) for x in range(6)]


def comet_tables():
    c = [tuple(int(x) for x in m) for m in re.findall(r'\{(\d+), (\d+), (\d+), (\d+), (\d+)\}', SRC.split('puzzleTileRects')[1].split('};')[0])]
    nc = SRC.split('#else')[1].split('#endif')[0]
    rows = [tuple(int(x) for x in m.split(',')) for m in re.findall(r'\{([\d, ]+)\}', nc.split('puzzleInitialTiles')[1])]
    return c, rows


def comet_run(board, events, limit):
    """comet's runPuzzle loop; one event per iteration.  returns (end, value, slides, events used)"""
    T = [list(r) for r in board]; col = row = 0; slides = []; used = 0; px, py = events[0][3] if events else 0x77, events[0][4] if events else 0x3C
    def find(x, y):
        for r in RECTS:
            if r[0] <= x <= r[2] and r[1] <= y <= r[3]: return r[4]
        return -1
    def sel_after(c, r):
        if c == 0 and r == 0: return 16
        if c == 5 and r == 0: return 17
        if c == 5 and r == 5: return 18
        if c == 0 and r == 5: return 19
        if 0 < c < 5 and r == 0: return c - 1
        if 0 < c < 5 and r == 5: return c + 7
        if 0 < r < 5 and c == 0: return r + 11
        if 0 < r < 5 and c == 5: return r + 3
        return 20
    def solved(): return sum(1 for c in range(1, 5) for r in range(1, 5) if T[c][r] == (r - 1) * 4 + (c - 1)) == 16
    def slide_row(r, d):
        if d < 0:
            T[5][r] = T[1][r]
            for c in range(0, 5): T[c][r] = T[c + 1][r]
            T[5][r] = T[1][r]
        else:
            T[0][r] = T[4][r]
            for c in range(5, 0, -1): T[c][r] = T[c - 1][r]
            T[0][r] = T[4][r]
    def slide_col(c, d):
        if d < 0:
            T[c][5] = T[c][1]
            for r in range(0, 5): T[c][r] = T[c][r + 1]
            T[c][5] = T[c][1]
        else:
            T[c][0] = T[c][4]
            for r in range(5, 0, -1): T[c][r] = T[c][r - 1]
            T[c][0] = T[c][4]
    rr = {0: (1, 0), 1: (2, 0), 2: (3, 0), 3: (4, 0), 4: (5, 1), 5: (5, 2), 6: (5, 3), 7: (5, 4), 8: (1, 5), 9: (2, 5), 10: (3, 5), 11: (4, 5), 12: (0, 1), 13: (0, 2), 14: (0, 3), 15: (0, 4), 16: (0, 0), 17: (5, 0), 18: (5, 5), 19: (0, 5)}
    status = 0; it = 0
    while status == 0:
        if it >= limit: return ('limit', None, slides, used)
        it += 1
        if used < len(events): btn, key, dirs, mx, my = events[used]; used += 1
        else: btn = key = dirs = 0; mx, my = 0x77, 0x3C
        if mx is None: mx, my = px, py                                          # the cursor stays (or was moved by the arrow-key warp below)
        s16 = M.s16; mx = min(max(s16(mx), 103), 231); my = min(max(s16(my), 44), 171); px, py = mx, my
        sel = find(mx, my)
        if 0 <= sel < 20: col, row = rr[sel]
        elif sel == 20: col, row = (mx - 119) // 24 + 1, (my - 60) // 24 + 1
        elif sel > 20: col = row = 0
        left, right = bool(btn & 2), bool(btn & 1)
        ch = False
        if dirs == 1 and row > 0: row -= 1; ch = True
        elif dirs == 2 and row < 5: row += 1; ch = True
        elif dirs == 4 and col > 0: col -= 1; ch = True
        elif dirs == 8 and col < 5: col += 1; ch = True
        if ch:
            if sel_after(col, row) < 20: r_ = RECTS[sel_after(col, row)]; px, py = (r_[0] + r_[2]) // 2, (r_[1] + r_[3]) // 2
            else: px, py = (col - 1) * 24 + 130, (row - 1) * 24 + 71
        if key == 1 or right: status = 1
        elif key == 0x1C or left:
            if col == 0 and 1 <= row <= 4: slides.append(('row', row, -1)); slide_row(row, -1)
            elif col == 5 and 1 <= row <= 4: slides.append(('row', row, 1)); slide_row(row, 1)
            elif row == 0 and 1 <= col <= 4: slides.append(('col', col, -1)); slide_col(col, -1)
            elif row == 5 and 1 <= col <= 4: slides.append(('col', col, 1)); slide_col(col, 1)
            if solved(): status = 2
    return ('ret', 2 if status == 2 else 0, slides, used)


def orig_run(board, events, limit):
    ds = bytearray(0x10000)
    for x in range(6):
        for y in range(6): struct.pack_into('<H', ds, M.INIT_BOARD + x * 12 + y * 2, board[x][y] & 0xFFFF)
    for i, r in enumerate(RECTS): struct.pack_into('<5h', ds, M.RECTS + 10 * i, *r)
    struct.pack_into('<H', ds, M.SOUND_ON, 0)
    if events: struct.pack_into('<HH', ds, M.MX, events[0][3] & 0xFFFF, events[0][4] & 0xFFFF)          # the cursor starts where the first event has it
    scr = M.Script(events, limit); sim = M.Sim(DSV(ds), scr, (0x1234, 0x5678))
    try: v = M.puzzle_screen(sim); end = 'ret'
    except M.Limit: v = None; end = 'limit'
    return (end, v, sim.slides, scr.k)


def gen(rnd, board):
    """scripts both programs can read: every event is one thing (idle / move / click / key), arrows one at a time; near-solved boards get a directed solving slide"""
    ev = []
    def pos():
        c = rnd.random()
        if c < 0.4: r = RECTS[rnd.randrange(21)]; return ((r[0] + r[2]) // 2, (r[1] + r[3]) // 2)
        if c < 0.7: return (rnd.randrange(119, 216), rnd.randrange(60, 157))
        return (rnd.randrange(0, 320), rnd.randrange(0, 200))
    x, y = pos(); mouse_mode = rnd.random() < 0.6
    ev.append((0, 0, 0, x, y)); ev.append((0, 0, 0, x, y))
    for _ in range(rnd.randrange(1, 30)):
        c = rnd.random()
        if mouse_mode:
            if c < 0.3: x, y = pos(); ev.append((0, 0, 0, x, y)); ev.append((0, 0, 0, x, y))       # move, then rest one frame (the real driver moves the cursor between frames)
            elif c < 0.55: ev.append((2, 0, 0, x, y))
            elif c < 0.8: ev.append((0, 0x1C, 0, x, y))
            else: ev.append((0, rnd.choice([0x39, 0x4B]), 0, x, y))
        else:                                                                                      # keyboard only: arrows move the selection (and the cursor), the cursor itself is not moved by hand
            if c < 0.55: ev.append((0, 0, rnd.choice([1, 2, 4, 8]), None, None))
            elif c < 0.8: ev.append((0, 0x1C, 0, None, None))
            elif c < 0.9: ev.append((0, rnd.choice([0x39, 0x4B]), 0, None, None))
            else: ev.append((0, 0, 0, None, None))
    if rnd.random() < 0.9: ev.append(rnd.choice([(0, 1, 0, None if not mouse_mode else x, None if not mouse_mode else y), (1, 0, 0, None if not mouse_mode else x, None if not mouse_mode else y)]))
    return ev


def scramble(rnd, k):
    bd = [[0] * 6 for _ in range(6)]
    for x in range(1, 5):
        for y in range(1, 5): bd[x][y] = (y - 1) * 4 + x - 1
    sol = []
    for _ in range(k):
        kind, i, d = rnd.choice('rc'), rnd.randrange(1, 5), rnd.choice([-1, 1])
        if kind == 'r':
            v = [bd[x][i] for x in range(1, 5)]; v = v[1:] + v[:1] if d < 0 else v[-1:] + v[:-1]
            for x in range(1, 5): bd[x][i] = v[x - 1]
        else:
            v = [bd[i][y] for y in range(1, 5)]; v = v[1:] + v[:1] if d < 0 else v[-1:] + v[:-1]
            for y in range(1, 5): bd[i][y] = v[y - 1]
        sol.append((kind, i, -d))
    for x in range(6):                                                   # the wrap slots mirror the inner rows / columns, as in the original
        bd[0][x] = bd[4][x] if 0 < x < 5 else 0; bd[5][x] = bd[1][x] if 0 < x < 5 else 0
    for y in range(6):
        pass
    return bd, sol


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 36
    c_rects, c_rows = comet_tables()
    print('data tables: comet hot-spot rectangles == original DS:0A7C table:', c_rects == [tuple(r) for r in RECTS])
    print('data tables: comet non-cheat start board == original DS:09EC start board (inner 4 x 4):', [list(r[1:5]) for r in c_rows[1:5]] == [list(r[1:5]) for r in ORIG_BOARD[1:5]])
    rnd = random.Random(seed); cats = {}; ex = {}
    for i in range(n):
        k = rnd.choice([0, 1, 1, 2, 3])
        bd, sol = scramble(rnd, k) if rnd.random() < 0.85 else (None, None)
        if bd is None: bd = [list(r) for r in ORIG_BOARD]
        ev = gen(rnd, bd)
        if sol and rnd.random() < 0.7:                                   # directed solve of the last scramble step, then Esc
            kind, idx, d = sol[-1]
            aid = (12 + idx - 1 if d < 0 else 4 + idx - 1) if kind == 'r' else (idx - 1 if d < 0 else 8 + idx - 1)
            r = RECTS[aid]; x, y = (r[0] + r[2]) // 2, (r[1] + r[3]) // 2
            ev = [(0, 0, 0, x, y), (0, 0x1C, 0, x, y), (0, 0x39 if rnd.random() < 0.5 else 0, 0, x, y), (0, 1, 0, x, y)] if False else [(0, 0, 0, x, y), (0, 0x1C, 0, x, y), rnd.choice([(0, 0x39, 0, x, y), (0, 1, 0, x, y), (1, 0, 0, x, y), (0, 0, 0, x, y), (0, 0, 1, x, y)]), (0, 1, 0, x, y)]
        a = orig_run(bd, ev, 400); b = comet_run(bd, ev, 400)
        if a == b: cat = 'identical (end, value, slides, events used)'
        elif a[:3] == b[:3]: cat = 'same result and slides, different number of events used'
        elif a[2] == b[2] and a[1] != b[1]: cat = 'same slides, DIFFERENT returned value'
        elif a[2] != b[2]: cat = 'different slides performed'
        else: cat = 'other'
        cats[cat] = cats.get(cat, 0) + 1
        ex.setdefault(cat, (bd, ev, a, b))
    print(f'{n} scripted runs (seed {seed}); original = tools/step36_puzzle_model.py, comet = runPuzzle transcribed:')
    for k, v in sorted(cats.items(), key=lambda kv: -kv[1]): print(f'  {v:5d}  {k}')
    for k, (bd, ev, a, b) in ex.items():
        if k.startswith('identical'): continue
        print('example for:', k); print('   events (buttons, key, dirs, x, y):', ev[:8], '...' if len(ev) > 8 else ''); print('   original:', a[:2], 'slides', a[2], 'events used', a[3]); print('   comet   :', b[:2], 'slides', b[2], 'events used', b[3])


main()

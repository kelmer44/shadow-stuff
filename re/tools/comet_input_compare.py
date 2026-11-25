#!/usr/bin/env python3
"""Comparison of the input layer with sev-'s comet engine (reference/comet-sev/input.cpp, screen.cpp, shadow.cpp), done AFTER the fresh results (Step 30).
comet's C++ is transcribed to Python (fixtures) and compared with the verified models of tools/input_model.py and with the data of the CD (scripts, tables).
Usage: re/.venv/bin/python re/tools/comet_input_compare.py > re/comet_input_compare_result.txt"""
import glob, os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import input_model as IM, script_parse as SP

EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
img = open(EXE, 'rb').read()[0x1c0 * 16:]
DS = (0x27C4 - 0x1000) * 16
def w(a): return struct.unpack_from('<H', img, DS + a)[0]
rnd = random.Random(5)

# ---------------------------------------------------------------- 1. arrow keys -> walk direction
kWalk = [0, 1, 3, 0, 4, 4, 4, 0, 2, 2, 2, 0, 0, 0, 0, 0]                       # comet Input::arrowDirectionToWalkDirection
orig = [w(0x4188 + 2 * i) for i in range(16)]
print('1. key bits -> walk direction: comet table == original DS:4188 for', sum(a == b for a, b in zip(kWalk, orig)), 'of 16 combinations')
print('   but comet stores ONE direction at a time (KEYDOWN assigns _keyDirection = 1/2/4/8, KEYUP clears its bit); the original ORs the bits (table 223e:000e type 3) and 4188 resolves'
      ' combinations: two keys at once (e.g. up+left = 5 -> 4 west, up+right = 9 -> 2 east, up+down = 3 -> 0). With comet, up held then left pressed gives LEFT only (the last key), the original gives WEST too'
      ' (left wins over up), but pressing right while left is held: original 12 -> 0 (stands still), comet -> east.')

# ---------------------------------------------------------------- 2. which keys the original installs
print('2. keys the CD game installs into the key table (DS:B4 triplets): scan 48 50 4B 4D only (arrows, type 3 = DS:5A04 bits 1 2 4 8, nostore). Every other key only sets DS:5A06 (last scan code).')
print('   comet: handles the same T G L O U D M I P Return Tab; the original has the same letters (inferred: its internal scan codes are the AZERTY key positions, M = 27; DS:5A20 = 1 for every language except French translates QWERTY hardware codes: table 223e:0144 swaps A/Q, W/Z, M/;).')
print('   Not in comet: the key code word C T H U L H U (scan 2E 14 23 16 26 23 16) which prints the text "Test OK" at (10,10) (112a:38f4); Ctrl+Alt+Del handling of the ISR; the cursor keys type 2 (never installed).')

# ---------------------------------------------------------------- 3. findRect: strict vs inclusive
rows = [struct.unpack_from('<5H', img, DS + 0x6FE + 10 * i) for i in range(7)]
def orig_hit(x, y):
    for (x1, y1, x2, y2, i) in rows:
        if x1 <= x <= x2 and y1 <= y <= y2: return i
    return 0xFFFF
def comet_hit(x, y):                                                           # CometEngine::findRect: x > x && x < x2 && y > y && y < y2
    for (x1, y1, x2, y2, i) in rows:
        if x1 < x < x2 and y1 < y < y2: return i
    return 0xFFFF
diff = sum(orig_hit(x, y) != comet_hit(x, y) for x in range(320) for y in range(200))
print(f'3. verb bar hit test (DS:6FE, 7 rectangles): comet findRect (strict inequalities) differs from the original (inclusive, 1f95:000f) on {diff} of 64000 pixels = exactly the 1-pixel border of each of the 7 rectangles (7 x 130)')

# ---------------------------------------------------------------- 4. zoom
def comet_zoom(mode, x, y):
    P = {1: (80, 159, 80, 99, 160, 100, 2), 2: (53, 213, 50, 133, 106, 66, 3), 3: (40, 239, 44, 149, 80, 50, 4)}[mode]
    dxs, mx, dys, my, nx, ny, f = P
    if x - dxs < 0: x = 0
    if x > mx: x = mx
    if y - dys < 0: y = 0
    if y > my: y = my
    return x, y                                                                # comet then reads from (x, y) and writes rows at y + f*yc
def orig_zoom(mode, x, y):
    P = {1: (0x50, 0x9F, 0x50, 0x63), 2: (0x35, 0xD5, 0x32, 0x85), 3: (0x28, 0xEF, 0x2C, 0x95)}[mode]
    cl = IM.Zoom.clamp
    return cl(x - P[0], 0, P[1]), cl(y - P[2], 0, P[3])
def zoom_stats(pairs):
    out = {}
    for mode in (1, 2, 3):
        same_src = sum(comet_zoom(mode, x, y) == orig_zoom(mode, x, y) for x, y in pairs)
        out[mode] = same_src
    return out
allp = [(x, y) for x in range(0, 320, 2) for y in range(200)]
st = zoom_stats(allp)
print(f'4. zoom effect: source window start differs between comet and the original: comet clamps the CENTRE without subtracting the half window (x-80 < 0 -> 0, else x unchanged), the original subtracts first.')
print('   equal source window for', {m: f'{st[m]} of {len(allp)} centres (even columns tested)' for m in st})
print('   destination rows: the original writes 200 rows sequentially from row 0; comet writes row (y + factor*yc): shifted down by y, so for y > 0 it writes past the end of the 200-row buffer.')
# what the game really uses
used = {}
base = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
for f in sorted(glob.glob(base + '/R0?.CC4')):
    d, offs = SP.records(f)
    for e in range(len(offs) - 1):
        rec = d[offs[e]:offs[e + 1]]
        if len(rec) < 2: continue
        so = SP.scripts_of(rec)
        for s in range(len(so) - 1):
            try: lst = SP.disasm(rec, so[s], so[s + 1])
            except Exception: continue
            for p, op, args, q in lst:
                if op in (0x33, 0x34): used[(op, tuple(args))] = used.get((op, tuple(args)), 0) + 1
print(f'   zoom commands in the CD scripts: {sum(used.values())} (distinct {len(used)}):', sorted(used.items())[:12])

# ---------------------------------------------------------------- 5. scroll transition
def comet_scroll(bg, scr, direction):
    scr = bytearray(scr); ofs = 0
    while ofs < 320:
        for y in range(200):
            row = y * 320
            if direction < 0:
                scr[row:row + 280] = scr[row + 40:row + 320]; scr[row + 280:row + 320] = bg[row + ofs:row + ofs + 40]
            else:
                scr[row + 40:row + 320] = scr[row:row + 280]; scr[row:row + 40] = bg[row + 320 - 40 - ofs:row + 320 - ofs]
        ofs += 40
    return scr
ok = 0
for direction in (-1, 1):
    ds = bytearray(img[DS:DS + 0x10000]); struct.pack_into('<HHHH', ds, 0x59F0, 0, 0, 0, 0)
    for t in range(3):
        scr = bytes(rnd.randrange(256) for _ in range(0x10000)); bg = bytes(rnd.randrange(256) for _ in range(0x10000))
        for k in range(200): struct.pack_into('<H', ds, 2 * k, 320 * k)
        m = IM.Screens(ds, scr, bg); struct.pack_into('<H', m.m, 0x5E82, 0); m.slide(0xFFFF if direction < 0 else 0)
        ok += bytes(m.scr[:64000]) == bytes(comet_scroll(bg, scr[:64000], direction)) and True
print(f'5. scroll transition (1b34:0ccd, 8 strips of 40 px): comet screenScrollEffect final pictures equal to the original model in {ok} of 6 random cases (both directions), same strip width and source columns;'
      ' the original also calls 168f:05d4 after each strip and presents the frame; comet waits one frame per strip.')

# ---------------------------------------------------------------- 6. dissolve
def phases(stride, count):
    return [set(range(i, 64000, stride)) if i + stride * (count - 1) < 64000 else None for i in range(7)]
orig_cov = set(); comet_cov = set()
for i in range(7):
    orig_cov |= {i + 7 * k for k in range(0x23B6)}
    comet_cov |= {i + 6 * k for k in range(320 * 200 // 6) if i + 6 * k < 64000}
print(f'6. dissolve transition (flag DS:3D5C, consumer 2004:0190): the original copies every 7th byte in 7 phases (start 0..6, 9142 bytes each) after waiting 2 vertical retraces: covers {len(orig_cov)} of 64000 bytes'
      f' (the last {64000 - len(orig_cov)} bytes are never copied by the dissolve: the picture is complete anyway because the work screen is presented after it).')
print(f'   comet uses stride 6 with 7 phases (phase 6 repeats phase 0): covers {len(comet_cov)} of 64000; the order of appearance differs (stride 6 vs 7). Not a fidelity issue for the end picture, a visible difference in the pattern.')

# ---------------------------------------------------------------- 7. mouse / cursor
print('7. mouse: the original keeps its own position (INT 33h function 0Bh motion counters added to DS:5A14/16, clamped 0..319 and 0..199, 5A10 enable) and polls buttons at the timer interrupt (function 3);'
      ' comet takes the host position. Equivalent for the engine; the 14-pixel mouse-direction offset and the single-key direction are the real differences (Step 29).')
print('   verb popup: arrow keys left/right move the selection (with wrap 6 -> 0 and 0 -> 6) AND shift the mouse pointer by the difference of the rectangles x1 (keeping its offset inside the rectangle); comet warps to the rectangle CENTRE (warpMouseToRect).')
print('   The command bar itself (GuiCommandBar) is declared in comet_gui.h but has no implementation in the reference snapshot: nothing to compare beyond the key letters.')

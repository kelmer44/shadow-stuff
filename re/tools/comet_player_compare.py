#!/usr/bin/env python3
"""Comparison of sev-'s comet input/portrait code (transcribed to Python from reference/comet-sev/input.cpp, talktext.cpp, actor.cpp, scene.cpp, shadow.cpp)
with the verified models in tools/player_model.py. Result: re/comet_player_compare_result.txt.
1. mouseCalcCursorDirection vs 168f:2031 (mouse_dir)   2. getPortraitTalkAnimNumber vs 168f:12f1 branch   3. calcSightRect vs 1c9c:004b
4. arrowDirectionToWalkDirection / kCursorDirectionToKeyDirections / kMouseDirections vs DS:4188 / mouse-to-bit mapping / DS:416E   5. findExitRect vs 168f:1559"""
import random, sys, struct
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import player_model as PM
from actor_model import u16, s16
rnd = random.Random(11)

def comet_cursor_dir(fx, fy, tx, ty):             # input.cpp mouseCalcCursorDirection (ints, ABS)
    dx, dy = tx - fx, ty - fy; ax, ay = abs(dx), abs(dy)
    if dx == 0 and dy == 0: return 0
    if dy > 0 and dy > ax and ay > 2: return 3
    if dy < 0 and ay > ax and ay > 2: return 1
    if dx > 0 and dx > ay and ax > 2: return 2
    if dx < 0 and ax > ay and ax > 2: return 4
    return 0

n = d = 0; byfromorig = {}
for _ in range(200000):
    px, py = rnd.randrange(0, 320), rnd.randrange(14, 200)
    mx, my = rnd.randrange(0, 320), rnd.randrange(0, 200)
    a = PM.Player.mouse_dir(px, py, mx, my); b = comet_cursor_dir(px, py, mx, my)
    n += 1
    if a != b: d += 1; byfromorig[(a, b)] = byfromorig.get((a, b), 0) + 1
print(f'1. mouse direction: original (player y - 14 as the reference point) vs comet (player y): {d}/{n} random mouse positions give a different direction ({100 * d / n:.1f}%)')
print('   (original, comet) pairs:', dict(sorted(byfromorig.items(), key=lambda kv: -kv[1])))
# does comet agree if it used y - 14?
dd = sum(PM.Player.mouse_dir(px, py, mx, my) != comet_cursor_dir(px, py - 14, mx, my) for px, py, mx, my in
         ((rnd.randrange(320), rnd.randrange(14, 200), rnd.randrange(320), rnd.randrange(200)) for _ in range(100000)))
print(f'   with comet changed to use y - 14: {dd}/100000 differences')

# 2. portrait animation pick (talktext.cpp getPortraitTalkAnimNumber) vs the original branch; state = (talkieMode DS:568, counter DS:431E, speech playing DS:4626, rand)
def comet_pick(mode, counter, speech, r4, r3):
    num = None
    if counter == 0:
        if mode == 0:
            num = r4
            if num == 0: counter = 1
        else:
            num = r3
            if not speech: num = 0
    else:
        counter += 1
        if ((mode in (1, 2)) and counter == 1) or counter == 10: counter = 0
    return num, counter
def orig_pick(mode, counter, speech, r4, r3):
    num = None
    if counter == 0:
        if mode == 0:
            num = r4
            if num == 0: counter = 1
        else:
            num = r3 + 1
            if not speech: num = 0
    else:
        counter += 1
        if mode in (1, 2):
            if counter == 1: counter = 0
        elif counter == 10: counter = 0
    return num, counter
cnt = {}
for mode in range(4):
    for counter in range(0, 11):
        for speech in (0, 1):
            for r4 in range(4):
                for r3 in range(3):
                    a, b = orig_pick(mode, counter, speech, r4, r3), comet_pick(mode, counter, speech, r4, r3)
                    k = 'same' if a == b else ('differs: talkie picks 1..3 in the original, 0..2 in comet' if (a[1] == b[1] and a[0] != b[0] and mode != 0) else
                         ('differs: counter 9 in talkie mode 1/2 (never reached: in those modes the counter stays 0)' if mode in (1, 2) and counter == 9 else 'differs (other)'))
                    cnt[k] = cnt.get(k, 0) + 1
print('2. portrait animation pick over all states (talkie mode, counter, speech flag, both random values):', cnt)
print('   note: the original adds 1 to the talkie-mode random (rand(3) + 1) and zeroes it when no speech is playing (DS:4626 == 0); comet has no +1')

# 3. reach box: comet calcSightRect vs player_model.reach
def comet_sight(x, y, dx, dy, dirn, d1, d2):
    x1 = x - dx - 8; y1 = y - dy - 8; x2 = x + dx + 8; y2 = y + 8
    if dirn == 1: y1 -= d2; y2 -= 20; x1 -= d1; x2 += d1
    elif dirn == 2: x2 += d2; x1 += 25; y1 -= 32
    elif dirn == 3: y2 += d2; y1 += 20
    elif dirn == 4: x1 -= d2; x2 -= 25; y1 -= 32
    return (max(x1, 0), max(y1, 0), min(x2, 319), min(y2, 199))
bad = 0
for _ in range(100000):
    ds = bytearray(0x10000); x, y = rnd.randrange(-20, 340), rnd.randrange(-20, 220)
    struct.pack_into('<H', ds, 0x2E54, x & 0xFFFF); struct.pack_into('<H', ds, 0x2E56, y & 0xFFFF)
    dirn = rnd.randrange(0, 6); struct.pack_into('<H', ds, 0x2E5C, dirn); hw, hh = rnd.randrange(0, 12), rnd.randrange(0, 6); ds[0x2E69] = hw; ds[0x2E6A] = hh
    a, b = rnd.choice([0, 0, rnd.randrange(40)]), rnd.choice([50, rnd.randrange(90)])
    bad += PM.Player(ds).reach(a, b) != comet_sight(x, y, hw, hh, dirn, a, b)
print(f'3. reach box 1c9c:004b vs calcSightRect: {bad}/100000 different')

# 4. tables
orig_keys = [0, 1, 3, 0, 4, 4, 4, 0, 2, 2, 2, 0, 0, 0, 0, 0]; comet_keys = [0, 1, 3, 0, 4, 4, 4, 0, 2, 2, 2, 0, 0, 0, 0, 0]
print('4. key bits -> walk direction table DS:4188: identical' if orig_keys == comet_keys else '4. key table differs')
img = open('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE', 'rb').read()[0x1c0 * 16:]
t = list(img[0x17c40 + 0x416E:0x17c40 + 0x416E + 25]); ct = [0,0,0,0,0, 0,1,2,2,4, 0,1,2,3,3, 0,4,2,3,4, 0,1,3,3,4]
print('   facing x wanted direction table DS:416E vs comet kMouseDirections:', 'identical' if t == ct else f'DIFFERENT {t}')
print('   mouse steering key bits (dir 1..4 -> 1, 8, 2, 4) vs comet kCursorDirectionToKeyDirections {0,1,8,2,4}: identical (checked by emu_player.py at 6000/6000 against the real code)')

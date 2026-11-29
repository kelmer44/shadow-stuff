#!/usr/bin/env python3
"""Case generator for kind=playerin, FLOPPY group (rows F011 / F012 / F036 / F037 of re/FLOPPY_WORKLIST.md): the engine's input layer for one game tick, as the
floppy version, against the REAL floppy keyboard interrupt (1e23:01ce) and the REAL floppy player controller (13f2:1e9c), both run in Unicorn through
tools/floppy_rig.py. Key events go through the real interrupt (scan codes on port 0x60, as the hardware sends them), then the controller runs on that state.
Tokens (d = press, u = release): U D L R arrows (scans 48 50 4B 4D), H P E N = Home, PgUp, End, PgDn (47 49 4F 51), S space (39), I Ins (52), X Del (53),
a b other keys (1E 30), T Enter (1C), g k m w = the second arrow set (grave 29 = up, backslash 2B = left, keypad minus 4A = down, keypad plus 4E = right; Step 81), and the keypad forms 8 2 4 6 7 9 1 3 (the same scan codes as U D L R H P E N).
Observed: arrow = DS:4BF6 & 0xF (steering bits), walk = DS:4BD4 (walk direction), click = DS:4996 (script variable 32).
The key dispatcher's copy of the last key (DS:41C8 -> DS:4BF8) is made here by hand, as the main loop does before each tick.
Lock mask DS:23EC = engine _blockedInput, choice menu DS:3316 = Dialog::_isRunning. The mouse fields are copied through (the floppy has no mouse).
Run with the project venv:  re/.venv/bin/python gen/gen_playerin_floppy.py [cases]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig

SCAN = {'U': 0x48, 'D': 0x50, 'L': 0x4B, 'R': 0x4D, 'H': 0x47, 'P': 0x49, 'E': 0x4F, 'N': 0x51, 'S': 0x39, 'I': 0x52, 'X': 0x53, 'a': 0x1E, 'b': 0x30, 'T': 0x1C,
        '8': 0x48, '2': 0x50, '4': 0x4B, '6': 0x4D, '7': 0x47, '9': 0x49, '1': 0x4F, '3': 0x51,
        'g': 0x29, 'k': 0x2B, 'm': 0x4A, 'w': 0x4E}
KEYS = 'UDLRHPENSIXab8246 7913Tgkmw'.replace(' ', '')


def make_events(rnd):
    n = rnd.choice([0, 1, 1, 2, 2, 3, 4, 6, 9]); ev = []; down = set()
    for _ in range(n):
        k = rnd.choice(KEYS)
        if k in down and rnd.random() < .7: ev.append('u' + k); down.discard(k)
        else: ev.append('d' + k); down.add(k)
    return ev


def main(n):
    rnd = random.Random(69); rig = FloppyRig(); rig.stub(0x13F2, 0x10C6, 'stop', 2); rig.stub(0x13F2, 0x0F64, 'dir', 3); rig.stub(0x13F2, 0x0F8F, 'mode', 3)
    w = CaseWriter('playerin_floppy'); cov = {}
    for i in range(n):
        ev = make_events(rnd)
        rig.reset(); rig.setw(0x41CC, 0)                                        # no chaining to the old keyboard handler
        for e in ev: rig.isr(0x1E23, 0x01CE, SCAN[e[1]] | (0x80 if e[0] == 'u' else 0))
        locked = rnd.random() < .25
        blocked = rnd.choice([0, 1, 2, 4, 8, 15, 5, 10]) if locked else 0
        menu = rnd.choice([0, 0, 1]) if locked else 0
        rig.setw(0x23EC, blocked); rig.setw(0x3316, menu)
        rig.setb(0x4BF8, rig.b(0x41C8))                                         # the key dispatcher (108b:2977) copies the last key to DS:4BF8 before every tick; the controller reads the copy
        rig.call(0x13F2, 0x1E9C)
        exp = dict(exp_arrow=rig.w(0x4BF6) & 0xF, exp_walk=rig.w(0x4BD4), exp_click=rig.w(0x4996), exp_mdir=0, exp_mwalk=0)
        keys = rig.b(0x41C4)
        grp = 'locked' if (blocked or menu) else 'keys'
        for k in (grp, 'keys%02x' % keys, 'click%d' % exp['exp_click']): cov[k] = cov.get(k, 0) + 1
        w.add(f'f{i}', 'playerin', None, group=grp, floppy=1, ev=','.join(ev) or '-', enter=0, btn=0, mx=0, my=0, mwalk=0, mdir=0, dialog=menu, talk=0, blocked=blocked,
              px=0, py=0, dir='/Users/gabriel/Desktop/ags/SHADOW', **exp)
    p = w.close(); print(f'{w.n} floppy playerin cases written to {p}; coverage {dict(sorted(cov.items()))}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)

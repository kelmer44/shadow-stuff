#!/usr/bin/env python3
"""Case generator for kind=playerin (harness H2, worklist rows P034, P035, P036): the engine's input layer for ONE game tick, against the ORIGINAL player
controller 168f:2100 (real code in Unicorn, tools/emu_player.py Rig) on the same state.
Input to both sides, the way the game gets it:
  keys   a sequence of arrow / other key presses and releases. Original: the keyboard interrupt 223e:01d4 (tools/input_model.py, shown identical to the
         real ISR in Step 30) with the CD's key table (only scans 48 / 50 / 4B / 4D = up / down / left / right, words 0x7001 / 7002 / 7004 / 7008) gives DS:5A04.
         Engine: the same sequence as key events through Input::handleEvent.
  mouse  position and the two buttons (DS:5A14 / 5A16 / 5A0C; engine: mouse events), whether the left button was down at the last tick (DS:4336;
         engine _mouseWalking) and the last steering direction (DS:4338; engine _mouseCursorDirection)
  state  input lock mask (DS:2E28; engine _blockedInput), choice menu (DS:3D54; engine Dialog::_isRunning), text on screen (DS:3D50; engine
         TalkText::_textActive), the player's position (the controller reads it), Enter being the last key (DS:60BE == 0x1C)
Observed after the tick (original: DS words; engine: members):
  arrow  steering bits after the mouse took over     DS:60BC & 0xF   | Input::_arrowDirection
  walk   walk direction asked for                    DS:6098         | Input::getWalkDirection()
  click  'action' flag seen by scripts (variable 32) DS:5E40         | Input::isButtonPressed()
  mdir   last steering direction                     DS:4338         | Input::getMouseCursorDirection()
  mwalk  left button was down at this tick           DS:4336         | Input::_mouseWalking
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_playerin.py [cases]
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_player as EP
import input_model as IM
from actor_model import ACT

SCAN = {'U': 0x48, 'D': 0x50, 'L': 0x4B, 'R': 0x4D, 'a': 0x1E, 'b': 0x30}      # a, b: keys that are not in the key table (no effect on DS:5A04)
TABLE = [(0x48, 0x7001), (0x50, 0x7002), (0x4B, 0x7004), (0x4D, 0x7008)]
W = lambda m, a, v: struct.pack_into('<H', m, a, v & 0xFFFF)


def keys_to_5a04(events):
    """DS:5A04 after the key events, through the model of the real keyboard ISR (key table installed as the game does)"""
    ds = bytearray(0x10000); cs = bytearray(0x200)
    m = IM.Input(ds, cs); m.install(TABLE + [(0, 0)])
    for ev in events:
        scan = SCAN[ev[1]] | (0x80 if ev[0] == 'u' else 0)
        m.isr(scan, 0)
    return m.b(0x5A04)


def make_events(rnd):
    n = rnd.choice([0, 1, 1, 2, 2, 3, 4, 6, 9])
    ev = []; down = set()
    for _ in range(n):
        k = rnd.choice('UDLRUDLRab')
        if k in down and rnd.random() < .7: ev.append('u' + k); down.discard(k)       # releases are as common as presses
        else: ev.append('d' + k); down.add(k)
    return ev


def main(n):
    rnd = random.Random(35); rig = EP.Rig()
    w = CaseWriter('playerin'); cov = {}
    for i in range(n):
        d = EP.fuzz(rnd, rig)                                      # the controller's other inputs (record, tables) are the fuzzer's
        d[0x4188:0x4188 + 32] = rig.dseg0[0x4188:0x4188 + 32]; d[0x416E:0x416E + 25] = rig.dseg0[0x416E:0x416E + 25]    # the game's own tables (the fuzzer perturbs them)
        ev = make_events(rnd)
        keys = keys_to_5a04(ev)
        d[0x5A04] = keys; d[0x5DA8] = 1; W(d, 0x5E40, rnd.randrange(65536)); W(d, 0x5E5C, 0)
        btn = rnd.choice([0, 0, 0, 1, 2, 2, 3])
        W(d, 0x5A0C, btn)
        locked = rnd.random() < .25
        dialog = rnd.choice([0, 0, 0, 1]) if locked else 0
        talk = rnd.choice([0, 0, 1]) if locked else 0
        blocked = rnd.choice([0, 1, 2, 4, 8, 15, 5, 10]) if locked else 0
        W(d, 0x3D54, 1 if dialog else 0); W(d, 0x3D50, 1 if talk else 0); W(d, 0x2E28, blocked)
        px, py = rnd.randrange(0, 320), rnd.randrange(0, 200)
        W(d, ACT, px); W(d, ACT + 2, py)
        if rnd.random() < .5: mx, my = max(0, min(319, px + rnd.randrange(-14, 15))), max(0, min(199, py - 14 + rnd.randrange(-14, 15)))   # near the player: the dead zone and its borders
        elif rnd.random() < .5: mx, my = max(0, min(319, px + rnd.randrange(-60, 61))), max(0, min(199, py + rnd.randrange(-60, 61)))
        else: mx, my = rnd.randrange(0, 320), rnd.randrange(0, 200)
        W(d, 0x5A14, mx); W(d, 0x5A16, my)
        mwalk = rnd.choice([0, 0, 1]); mdir = rnd.choice([0, 1, 2, 3, 4])
        d[0x4336] = mwalk; W(d, 0x4338, mdir)
        enter = rnd.choice([0, 0, 1]); d[0x60BE] = 0x1C if enter else rnd.choice([0, 0x01, 0x39, 0x48, 0x1D])
        rig.reset(d)
        try: rig.real.call(0x168F, 0x2100, ())
        except Exception as e: sys.exit('real code raised: %r' % (e,))
        g = rig.ds(); gw = lambda a: struct.unpack_from('<H', g, a)[0]
        exp = dict(exp_arrow=gw(0x60BC) & 0xF, exp_walk=gw(0x6098), exp_click=gw(0x5E40), exp_mdir=gw(0x4338), exp_mwalk=g[0x4336])
        grp = 'locked' if (dialog or talk or blocked) else 'mouse' if btn else 'keys'
        for k in (grp, 'btn%d' % btn, 'keys%d' % keys, 'mwalk%d' % mwalk, 'enter%d' % enter): cov[k] = cov.get(k, 0) + 1
        w.add(f'p{i}', 'playerin', None, group=grp, ev=','.join(ev) or '-', enter=enter, btn=btn, mx=mx, my=my, mwalk=mwalk, mdir=mdir, dialog=1 if dialog else 0,
              talk=talk, blocked=blocked, px=px, py=py, dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', **exp)
    p = w.close()
    print(f'{w.n} playerin cases written to {p}; coverage {dict(sorted(cov.items()))}')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3000)

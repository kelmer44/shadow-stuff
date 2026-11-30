#!/usr/bin/env python3
"""Case generator for kind=optionsrows (harness H2, row P095 of re/PORT_WORKLIST.md, CD): one input (a key or a click) on the CD's options screen: which row is
selected afterwards, what the values are, whether the screen closes, and where the pointer is.
Original: the REAL options screen 112a:17d6 in Unicorn (tools/emu_menus.py rig, SHADOWCD/SHADOW.EXE; its drawing routine 112a:1527 runs for real): start values in DS
(music DS:2E0E = 8 x shown, sample DS:2E10, game speed DS:2E12, voice mode byte DS:568, language DS:564, the language letters DS:6F3.., the remembered row DS:6FA), the pointer
put at (x, y), one input held for one poll (an arrow bit, Enter, Esc, the left or the right button), the screen closed afterwards by Esc. Observed: the last frame the screen
drew after the input (slider knobs, language and voice pictures) and the row the screen stores when it leaves; when the input closed the screen, the values it stored.
Engine: GuiOptionsMenu::applyCdInput (the loop around it is read, not run).
Run with the project venv:  re/.venv/bin/python gen/gen_optionsrows.py [cases-per-input] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_menus as EM
from input_rig import Rig, W16

S = 0x112A
T1 = 60
RECTS = [(127, 64, 189, 79), (127, 84, 189, 99), (127, 104, 164, 119), (127, 124, 189, 139), (127, 144, 142, 159), (127, 164, 142, 179), (172, 165, 199, 178),
         (106, 64, 121, 79), (106, 84, 121, 99), (106, 104, 121, 119), (106, 124, 121, 139), (106, 144, 121, 159), (106, 164, 121, 179)]
INPUTS = {'down': {0x5A04: 2}, 'up': {0x5A04: 1}, 'right': {0x5A04: 8}, 'left': {0x5A04: 4}, 'enter': {0x5A06: 0x1C}, 'esc': {0x5A06: 1}, 'click': {0x5A0C: 2}, 'rclick': {0x5A0C: 1}}


def script_for(inp):
    def f(t):
        if t == T1: return {a: (v, 2 if a == 0x5A0C else 1) for a, v in INPUTS[inp].items()}
        if t == T1 + 1: return {a: (0, 2 if a == 0x5A0C else 1) for a in INPUTS[inp]}
        if t == T1 + 4 and inp != 'esc': return {0x5A06: (1, 1)}
        if t >= T1 + 60: return {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
        return {}
    return f


def last_frame(log):
    """the drawing calls of the last frame the screen drew: from the last 'draw_element 25' (background) before the last 'present'"""
    end = max(i for i, l in enumerate(log) if l[0] == 'present')
    beg = max(i for i, l in enumerate(log[:end]) if l[0] == 'draw_element' and l[1] == 25)
    return log[beg:end]


def observe(rig, d, inp, x, y, rnd, init):
    W16(d, 0x5A14, x); W16(d, 0x5A16, y)
    ax, ds, rv = EM.real_only(rig, d, {}, EM.far_init(rnd), (S, 0x17D6, ()), script_for(inp), {})
    px, py = struct.unpack_from('<HH', ds, 0x5A14)
    row = struct.unpack_from('<H', ds, 0x6FA)[0]
    status = 1 if ax == 1 else 2 if ax == 0 and rig.log and rig.log[-1][0] == 'draw_element' and False else None
    return ax, ds, px, py, row


def main():
    per = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    rnd = random.Random(seed); rig = Rig(); EM.install(rig); w = CaseWriter('optionsrows'); n = 0
    for inp in INPUTS:
        for k in range(per):
            d = EM.base_ds(rnd, rig, 2)
            init = dict(row=rnd.randrange(7), music=rnd.randrange(16), sample=rnd.randrange(16), speed=rnd.randrange(16), voice=rnd.randrange(3), lang=rnd.randrange(5))
            avail = [rnd.choice([0, 1, 1]) for _ in range(5)]
            avail[init['lang']] = 1                                      # the language in play is available: its text file is in the game folder (the original's letters are never zero)
            for i, a in enumerate(avail): d[0x6F3 + i] = 0x54 if a else 0
            W16(d, 0x6FA, init['row']); W16(d, 0x2E0E, 8 * init['music']); W16(d, 0x2E10, 8 * init['sample']); W16(d, 0x2E12, init['speed']); d[0x568] = init['voice']; W16(d, 0x564, init['lang'])
            if rnd.random() < .85:
                x1, y1, x2, y2 = rnd.choice(RECTS)
                x, y = rnd.choice([(x1, y1), (x2, y2), (x1 - 1, y1), ((x1 + x2) // 2, (y1 + y2) // 2), (rnd.randrange(x1, x2 + 1), rnd.randrange(y1, y2 + 1)), (rnd.randrange(x1 - 3, x2 + 4), rnd.randrange(y1 - 3, y2 + 4))])
            else:
                x, y = rnd.randrange(0, 320), rnd.randrange(0, 200)
            try: ax, ds, px, py, row = observe(rig, d, inp, x, y, rnd, init)
            except TimeoutError: continue
            if ax == 1:                                                   # closed with OK: the values it stored
                st = 1; music = struct.unpack_from('<H', ds, 0x2E0E)[0] // 8; sample = struct.unpack_from('<H', ds, 0x2E10)[0] // 8; speed = struct.unpack_from('<H', ds, 0x2E12)[0]
                lang = struct.unpack_from('<H', ds, 0x564)[0]
            else:
                if not any(l[0] == 'present' for l in rig.log): continue
                fr = last_frame(rig.log)
                knobs = {l[3]: l[2] for l in fr if l[0] == 'draw_element' and l[1] == 27}
                music = (knobs[0x46] - 0x80) // 4; sample = (knobs[0x5A] - 0x80) // 4; speed = (knobs[0x82] - 0x80) // 4
                lang = next(l[1] - 0x20 for l in fr if l[0] == 'draw_element' and 0x20 <= l[1] <= 0x24 and l[2:4] == (0x81, 0x9D))
                st = 2 if inp in ('esc', 'rclick') else 0
            voice = ds[0x568]
            w.add(f'optionsrows:{n}', 'optionsrows', None, group=inp, inp=inp, x=x, y=y, row=init['row'], music=init['music'], sample=init['sample'], speed=init['speed'], voice=init['voice'],
                  lang=init['lang'], avail=''.join(map(str, avail)), exp=f'{st};{row};{music};{sample};{speed};{voice};{lang};{px};{py}'); n += 1
    p = w.close(); print(f'{w.n} cases written to {p}')


if __name__ == '__main__':
    main()

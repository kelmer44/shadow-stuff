#!/usr/bin/env python3
"""Case generator for kind=saveui (harness H2, loop driver, Step 128): the save screen end to end, REAL original 112a:0cac in Unicorn vs the real engine's GuiSaveLoadMenu::run.
Each scenario is a list of semantic steps (click slot N, type a letter / digit / space, Backspace, Enter, Esc, right click, arrow down / up) on a set of existing slots.
Original: every step holds its input for 4 polls then 4 polls released; observed: return value, the files saved (slot, name stored inside), the number of beeps, the step the screen returned in.
Two cancel steps are appended on both sides so that a screen that waits for more input still ends; 'endstep' >= number of steps means the screen did not end by itself.
Engine: same steps as scripted keys / mouse on the virtual clock. Letters are typed lowercase on the engine side (a real keyboard without Shift); the comparer uppercases both.
Run:  re/.venv/bin/python gen/gen_saveui.py"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter, BUILD
import emu_menus as EM
import emu_screens as ES
import menus_model as MM
from input_rig import Rig, W16, U16

POLLS_PER_STEP = 8
KEYCODE = {'enter': (13, 13), 'esc': (27, 27), 'bs': (8, 8), 'space': (32, 32), 'down': (274, 0), 'up': (273, 0)}


def expand(steps):
    # an idle step first (the screen swallows input still held at entry), and every click preceded by a move to the same slot (the screen reads the pointer one poll late)
    out = [('noop',)]
    for st in steps:
        if st[0] == 'click': out.append(('move', st[1]))
        out.append(st)
    return out


def slot_centre(slot): return (162, 68 + 12 * slot)


def file_bytes(rnd, name):
    nm = name.encode() + b'\0'
    blk = bytearray(rnd.randrange(256) for _ in range(30))
    for off, hi in ((4, 9), (8, 4), (10, 2), (12, 2)): blk[off:off + 2] = rnd.randrange(hi + 1).to_bytes(2, 'little')
    return MM.SIG + nm + bytes(30 - len(nm)) + bytes(blk) + bytes(rnd.randrange(256) for _ in range(MM.STATE_LEN))


def run_original(rig, rnd, files, steps, lang):
    d = EM.base_ds(rnd, rig, 2)
    for i in range(10): d[0x5C6 + i * 30] = 0
    d[0x3D4A:0x3D4C] = b'\0\0'; W16(d, 0x560, 0); W16(d, 0x564, lang); W16(d, 0x5A0, 2); d[0x3D2A] = 0
    tab = list(d[0x57C:0x57C + 0x24])
    fs = {(EM.SAVE_BASE % s).replace('C:', 'C:'): file_bytes(rnd, nm) for s, nm in files.items()}
    full = expand(steps) + [('esc',), ('esc',), ('rclick',)]
    ev = {}
    for i, st in enumerate(full):
        t0 = i * POLLS_PER_STEP
        for k in range(POLLS_PER_STEP):
            hold = k < 4
            e = {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
            if k == 0 and st[0] in ('click', 'move'):
                x, y = slot_centre(st[1]); e[0x5A14] = (x, 2); e[0x5A16] = (y, 2)
            if hold:
                kind = st[0]
                if kind == 'click': e[0x5A0C] = (2, 2)
                elif kind == 'rclick': e[0x5A0C] = (1, 2)
                elif kind == 'esc': e[0x5A06] = (0x01, 1)
                elif kind == 'enter': e[0x5A06] = (0x1C, 1)
                elif kind == 'bs': e[0x5A06] = (0x0E, 1)
                elif kind == 'space': e[0x5A06] = (0x39, 1)
                elif kind == 'down': e[0x5A04] = (2, 1)
                elif kind == 'up': e[0x5A04] = (1, 1)
                elif kind == 'letter': e[0x5A06] = (tab[ord(st[1].upper()) - 65], 1)
                elif kind == 'digit':
                    c = int(st[1]); e[0x5A06] = (tab[26 if c == 0 else 26 + c], 1)
            ev[t0 + k] = e
    def script(t): return ev.get(t, {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)})
    ax, ds, rv = EM.real_only(rig, d, fs, EM.far_init(rnd), (EM.S, 0x0CAC, ()), script, {}, playing=[0])
    beeps = sum(1 for l in rig.log if l[0] == 'puts' and l[1] == b'\x07')
    st = rv.state()[0]
    after = {}
    for n, b in st.items():
        if not n.endswith('.SAV'): continue
        slot = int(n[-5]); name = b[4:34].split(b'\0')[0].decode('latin1')
        if fs.get(n) != b: after[slot] = name
    endstep = (ES.STATE['t'] - 1) // POLLS_PER_STEP                          # index in the expanded list (0 = the idle step)
    nexp = len(expand(steps))
    return dict(ret=(ax & 0xFFFF) if ax is not None else -1, endstep=endstep, noend=endstep >= nexp + 1 or (endstep == nexp and ES.STATE['t'] > nexp * POLLS_PER_STEP + 2), saved=after, beeps=beeps)


def engine_steps(steps, lang_de):
    out = []
    for st in expand(steps) + [('esc',), ('esc',), ('rclick',)]:
        k = st[0]
        if k == 'noop': out.append('M0,0'); continue
        if k == 'click': out.append('C%d,%d' % slot_centre(st[1]))
        elif k == 'move': out.append('M%d,%d' % slot_centre(st[1]))
        elif k == 'rclick': out.append('R162,68')
        elif k == 'letter':
            ch = st[1].lower()
            if lang_de and ch in 'yz': ch = 'z' if ch == 'y' else 'y'           # the original maps keys by position and swaps Y / Z for German; a German keyboard gives the engine the letter on the keycap
            out.append('K%d,%d' % (ord(ch), ord(ch)))
        elif k == 'digit': out.append('K%d,%d' % (ord(st[1]), ord(st[1])))
        else: out.append('K%d,%d' % KEYCODE[k])
    return ';'.join(out)


def word(s): return [('letter', c) if c.isalpha() else ('digit', c) if c.isdigit() else ('space',) for c in s]


def scenarios(rnd):
    sc = []   # (label, files{slot:name}, steps, lang)
    L = lambda s: word(s)
    sc.append(('click empty slot', {}, [('click', 3)], 0))
    sc.append(('click existing slot', {3: 'OLD'}, [('click', 3)], 0))
    sc.append(('enter on empty slot', {}, [('move', 2), ('enter',)], 0))
    sc.append(('type name then enter', {}, [('move', 2)] + L('abc') + [('enter',)], 0))
    sc.append(('type name then click', {}, [('move', 2)] + L('abc') + [('click', 2)], 0))
    sc.append(('type then esc', {}, [('move', 2)] + L('abc') + [('esc',)], 0))
    sc.append(('type then right click', {}, [('move', 2)] + L('abc') + [('rclick',)], 0))
    sc.append(('type one letter then enter', {}, [('move', 4), ('letter', 'x'), ('enter',)], 0))
    sc.append(('type over existing name', {4: 'OLD'}, [('move', 4)] + L('new') + [('enter',)], 0))
    sc.append(('esc restores existing name', {4: 'OLD'}, [('move', 4)] + L('new') + [('esc',), ('esc',)], 0))
    sc.append(('backspace', {}, [('move', 1)] + L('abcd') + [('bs',), ('bs',), ('enter',)], 0))
    sc.append(('backspace to empty then enter', {}, [('move', 1)] + L('ab') + [('bs',), ('bs',), ('enter',)], 0))
    sc.append(('digits and space', {}, [('move', 5)] + L('a 1 2') + [('enter',)], 0))
    sc.append(('long name', {}, [('move', 6)] + L('abcdefghijklmnopqrstuvwxyzabcdefghij') + [('enter',)], 0))
    sc.append(('german z y', {}, [('move', 0)] + L('zy') + [('enter',)], 3))
    sc.append(('english z y', {}, [('move', 0)] + L('zy') + [('enter',)], 0))
    sc.append(('arrow down then type', {}, [('down',), ('down',)] + L('hi') + [('enter',)], 0))
    sc.append(('arrow up wraps then type', {}, [('up',)] + L('hi') + [('enter',)], 0))
    sc.append(('enter on named slot', {0: 'A', 2: 'B'}, [('move', 2), ('enter',)], 0))
    sc.append(('right click at once', {}, [('rclick',)], 0))
    sc.append(('esc at once', {}, [('esc',)], 0))
    sc.append(('non-contiguous files', {0: 'A', 3: 'B'}, [('move', 3), ('enter',)], 0))
    sc.append(('save into slot 3 with files 0 and 5', {0: 'A', 5: 'B'}, [('move', 3)] + L('c') + [('enter',)], 0))
    sc.append(('click slot 9 then type', {}, [('click', 9)] + L('end') + [('enter',)], 0))
    # the width limits (letters while the text is narrower than 128 pixels, the space below 130): strings whose prefixes end at a width of 126 .. 131, found with the real font
    import emu_text as T
    tm = T.Model(T.Font(T.load_font())); brnd = random.Random(129); found = {}
    for _ in range(20000):
        txt = ''.join(brnd.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(brnd.randrange(18, 26)))
        for n in range(15, len(txt) + 1):
            wd = tm.width(txt[:n].encode())
            if 126 <= wd <= 131 and wd not in found: found[wd] = txt[:n]
        if len(found) == 6: break
    for wd, txt in sorted(found.items()):
        sc.append(('width %d letter' % wd, {}, [('move', 2)] + L(txt.lower()) + [('letter', 'q'), ('enter',)], 0))
        sc.append(('width %d space' % wd, {}, [('move', 3)] + L(txt.lower()) + [('space',), ('letter', 'q'), ('enter',)], 0))
    for i in range(int(sys.argv[1]) if len(sys.argv) > 1 else 24):          # the number of random scenarios can be given on the command line
        slot = rnd.randrange(10); files = {s: ''.join(rnd.choice('ABCDEFG') for _ in range(rnd.randrange(1, 6))) for s in rnd.sample(range(10), rnd.randrange(0, 4))}
        steps = [('move', slot)]
        for _ in range(rnd.randrange(1, 8)):
            r = rnd.random()
            if r < .5: steps += L(''.join(rnd.choice('abcxyz 0129') for _ in range(rnd.randrange(1, 5))))
            elif r < .6: steps.append(('bs',))
            elif r < .7: steps.append(('down',))
            elif r < .75: steps.append(('up',))
            elif r < .85: steps.append(('click', rnd.randrange(10)))
            else: steps.append(('move', rnd.randrange(10)))
        steps.append(rnd.choice([('enter',), ('click', slot), ('esc',), ('rclick',)]))
        sc.append(('random %d' % i, files, steps, rnd.choice([0, 0, 3])))
    return sc


def main():
    rig = Rig(); EM.install(rig); rnd = random.Random(128); w = CaseWriter('saveui'); n = 0
    import emu_text as T                                                    # the original's string width with the REAL font (the shared screens rig scripts a stand-in)
    tm = T.Model(T.Font(T.load_font()))
    rig.stub(0x2529, 0x018E, 'string_width', 2, lambda r, a: tm.width(bytes(EM.SC.read_far_string(r.uc, a[0], a[1]))), lambda r, a: None)
    sandbox = str(BUILD / 'saveui_sandbox')
    for label, files, steps, lang in scenarios(rnd):
        o = run_original(rig, rnd, files, steps, lang)
        saved = ';'.join('%d:%s' % (s, nm) for s, nm in sorted(o['saved'].items()))
        w.add(f'saveui:{n}', 'saveui', None, group='scenario', label=label.replace(' ', '_'), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', sandbox=sandbox, lang='D' if lang == 3 else 'E',
              save=1, files=';'.join('%d:%s' % (s, nm) for s, nm in sorted(files.items())) or '', steps=engine_steps(steps, lang == 3), nsteps=len(expand(steps)),
              exp_ret=o['ret'], exp_end=o['endstep'], exp_noend=int(o['noend']), exp_saved=saved, exp_beeps=o['beeps'])
        print(f"{n:3d} {label:40s} ret={o['ret']} end={o['endstep']}/{len(expand(steps))} noend={o['noend']} saved={saved or '-'} beeps={o['beeps']}")
        n += 1
    w.close(); print(n, 'cases')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Case generator for kind=options (harness H2, rows F018 / F006 of re/FLOPPY_WORKLIST.md, floppy): the options screen's key rules.
Original: the REAL floppy options routine 108b:113f in Unicorn (tools/floppy_rig.py; drawing, volume, present and message callees stubbed, the near calls by
returning at their entry): start values in DS (music DS:23D2 = 8 x shown, sample DS:23D4, stored text speed DS:23DC = 2 - shown position, speed DS:23D6, drive
DS:00DA, language DS:009C, the language flags DS:0219 + n, the remembered row DS:0220) and a script of key states per frame (DS:41C4 direction bits, DS:41C8 last
key: 0, Esc 1, Enter 0x1C) set where the loop starts a frame; after the script the player presses Esc. Observed: the values in DS afterwards.
Engine: GuiOptionsMenu::applyFloppyKeys and textSpeedOfPosition (the loop around them is read, not run).
Run with the project venv:  re/.venv/bin/python gen/gen_options.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from floppy_rig import FloppyRig
from unicorn.x86_const import UC_X86_REG_SP, UC_X86_REG_SS, UC_X86_REG_IP

LAST = {'N': 0, 'E': 1, 'R': 0x1C}


def near_return(r):
    uc = r.uc; ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
    ip = struct.unpack('<H', bytes(uc.mem_read(ss * 16 + sp, 2)))[0]
    uc.reg_write(UC_X86_REG_SP, sp + 2); uc.reg_write(UC_X86_REG_IP, ip)


def run_original(rig, st, bits, keys):
    rig.reset()
    rig.setw(0x23D2, st['music'] * 8); rig.setw(0x23D4, st['sample'] * 8); rig.setw(0x23DC, st['stored']); rig.setw(0x23D6, st['speed'])
    rig.setw(0xDA, st['drive']); rig.setw(0x9C, st['lang']); rig.setw(0x220, st['row'])
    for i, f in enumerate(st['flags']): rig.setb(0x219 + i, f)
    cnt = {'f': 0}
    def top(r):
        f = cnt['f']; cnt['f'] += 1
        r.setb(0x41C4, bits[f] if f < len(bits) else 0); r.setb(0x41C8, LAST[keys[f]] if f < len(keys) else 1)
    rig.on(0x108B, 0x119D, top)
    for off in (0x0003, 0x0E2F, 0x037D): rig.on(0x108B, off, near_return)
    rig.call(0x108B, 0x113F, max_ins=20000000)
    return dict(row=rig.w(0x220), music=rig.w(0x23D2) // 8, sample=rig.w(0x23D4) // 8, stored=rig.w(0x23DC), speed=rig.w(0x23D6), drive=rig.w(0xDA), lang=rig.w(0x9C))


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 800; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 21
    rnd = random.Random(seed); rig = FloppyRig(); w = CaseWriter('options')
    for nm, a in (('volume', (0x1E07, 0x000F, 3)), ('present', (0x2071, 0x0111, 0)), ('refresh', (0x1829, 0x1002, 0)), ('langload', (0x13F2, 0x0946, 5))):
        rig.stub(a[0], a[1], nm, a[2])
    ok = 0
    for i in range(n):
        lang = rnd.randrange(5)
        flags = [rnd.choice([0, 0, 83]) for _ in range(5)]
        flags[lang] = 83                                                     # the language in use is available (see the engine: only the installed language is)
        if rnd.random() < 0.35: flags = [0] * 5; flags[lang] = 83
        st = dict(row=rnd.randrange(6), music=rnd.randrange(16), sample=rnd.randrange(16), stored=rnd.randrange(3), speed=rnd.randrange(16), drive=rnd.randrange(26), lang=lang, flags=flags)
        L = rnd.randrange(1, 40)
        bits = [rnd.choice([0, 1, 2, 4, 8, 4, 8, 8, 4, 2, 1, 1 | 8, 2 | 4, 5, 10]) if rnd.random() < 0.85 else 0 for _ in range(L)]
        keys = ''.join(rnd.choice('NNNNNNNNR') for _ in range(L))
        if rnd.random() < 0.3: keys = 'N' * (L - 1) + 'R'
        exp = run_original(rig, st, bits, keys)
        w.add(f'o{i}', 'options', None, group='frames', row=st['row'], music=st['music'], sample=st['sample'], stored=st['stored'], speed=st['speed'], drive=st['drive'], lang=lang,
              flags=','.join(map(str, flags)), bits=','.join(map(str, bits)), keys=keys, **{'exp_' + k: v for k, v in exp.items()})
        ok += 'R' in keys
    p = w.close(); print(f'{w.n} options cases written to {p}; {ok} of them press Enter')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Static audit of object-on-zone answers and of op 0x43.
Object-on-zone: the use verb sets the selected item's variable (2000+n) to 2 (engine inventory.cpp requestUseSelectedItem; the notebook is handled by the program).
A script answers it with `if 2000+n == 2`. For each such test this lists the zone test that guards it (the nearest preceding 0E / 3E / 3F / 41 / 42 / 61 / 28
within 14 instructions of the same script, i.e. the rectangle or proximity the player has to be in) and the first effects of the answering branch.
It then flags: items answered in a chapter before they can be obtained, answers with no zone guard, answers whose branch does nothing visible,
and items obtained but answered in no scene at all.
Op 0x43 (formerly mis-named add_verb_5ef2 in the ledger and script_parse) is NOT a verb row: 18dd:19da appends an (x1, y1, x2, y2) row to DS:5EF2 that the end-of-tick routine
1d54:04a4 draws as a lightning bolt for one frame (contracts/step35_effects.md). Every use is listed with its position.
Usage: python3 -I tools/item_zone_audit.py [install dir]"""
import os, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import script_parse as sp, text_cc4

BASE = sys.argv[1] if len(sys.argv) > 1 else '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
ZONE = {0x0e: 'in_rect', 0x3e: 'flag_use_near', 0x3f: 'flag_use_rect', 0x41: 'flag_look_near', 0x42: 'flag_look_rect', 0x61: 'near', 0x28: 'wait_in_rect'}
SHOW = {0x1f: 'set', 0x20: 'add', 0x21: 'sub', 0x36: 'say', 0x52: 'say_actor', 0x59: 'dialogue', 0x2c: 'next_scene', 0x50: 'next_chapter', 0x63: 'sample', 0x1b: 'start_script',
        0x58: 'anim', 0x57: 'anim_wait', 0x3a: 'background', 0x5b: 'sprite', 0x62: 'remove_hotspot', 0x19: 'add_hotspot', 0x4d: 'music', 0x35: 'menu', 0x1d: 'start_scripts', 0x38: 'or', 0x39: 'and'}


def main():
    lang = text_cc4.LangFile(Path(f'{BASE}/E.CC4' if os.path.exists(f'{BASE}/E.CC4') else f'{BASE}/S.CC4').read_bytes())
    name = lambda i: b' '.join(text_cc4.lines_of(lang.tables[1][i])).decode('latin1')
    obtain = defaultdict(list); answers = defaultdict(list); bolts = []
    for ch in range(10):
        f = f'{BASE}/R0{ch}.CC4'
        if not os.path.exists(f): continue
        d, offs = sp.records(f)
        for sc in range(len(offs) - 1):
            rec = d[offs[sc]:offs[sc + 1]]
            if len(rec) < 2: continue
            so = sp.scripts_of(rec)
            for s in range(len(so) - 1):
                ops = list(sp.disasm(rec, so[s], so[s + 1]))
                for k, (p, op, a, q) in enumerate(ops):
                    loc = (ch, sc, s)
                    if op == 0x43: bolts.append((loc, a))
                    if op == 0x19: obtain[a[0]].append(loc)
                    if op == 0x1f and 2000 <= a[0][1] < 2200 and a[1] in (('b', 1), ('w', 1)): obtain[a[0][1] - 2000].append(loc)
                    if op == 0x0a and 2000 <= a[0][1] < 2200 and a[1] == 0 and a[2] in (('b', 2), ('w', 2)):
                        n = a[0][1] - 2000
                        zone = next((ZONE[ops[j][1]] + str(ops[j][2][:4]) for j in range(k - 1, max(-1, k - 15), -1) if ops[j][1] in ZONE), None)
                        # the answering branch = the instructions after the test up to the else target
                        tgt = a[3][2] if isinstance(a[3], tuple) else None
                        eff = []
                        for p2, op2, a2, q2 in ops[k + 1:k + 40]:
                            if tgt is not None and p2 >= tgt: break
                            if op2 in SHOW: eff.append(SHOW[op2])
                            if op2 in (0x03, 0x02): break
                        answers[n].append((loc, zone, eff))
    print(f'## {BASE}\n')
    print('answers per item (== 2 tests): item name | obtained in (chapter,scene) | answered in (scene: zone guard, effects)')
    early, noguard, noeffect, never = [], [], [], []
    for n in range(121):
        ob = sorted({(l[0], l[1]) for l in obtain[n]})
        an = answers[n]
        if an: print(f'{n:3d} {name(n)} | got {ob} | ' + '; '.join(f'ch{l[0]} sc{l[1]} s{l[2]}: {z or "NO ZONE"} -> {",".join(e) or "NOTHING"}' for l, z, e in an))
        if ob and an and max(l[0] for l, z, e in an) < min(c for c, _ in ob): early.append(n)
        for l, z, e in an:
            if not z: noguard.append((n, l))
            if not e: noeffect.append((n, l))
        if ob and not an: never.append(n)
    print('\nanswered only in chapters before the item can be obtained:', [(i, name(i)) for i in early])
    print('answers with no zone guard (global answer):', [(i, l) for i, l in noguard])
    print('answers whose branch shows no effect op:', [(i, l) for i, l in noeffect])
    print('obtained but answered nowhere:', [(i, name(i)) for i in never])
    print(f'\nop 0x43 (lightning bolt rows), {len(bolts)} uses:')
    for l, a in bolts: print('  ch%d sc%d script %d: (x1,y1)=(%d,%d) -> (x2,y2)=(%d,%d)' % (l + tuple(a[:4])))

main()

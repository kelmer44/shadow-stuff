#!/usr/bin/env python3
"""Static audit of object / zone interactions from the scene scripts.
Model (contracts/actors.md, engine inventory.cpp): item n is variable 2000+n: 0 not owned, 1 in the inventory, 2 "being used" (set by the use verb on the selected item).
A type-0 hot spot (op 0x19, id = item n) is picked up by the take verb (variable := 1). Look / talk-or-use / take are the three verb flags 60E2 / 60E4 / 60DA that
ops 0x3D..0x42 test. Per item this lists: where it can be obtained (set to 1 or placed as a hot spot), where scripts react to it being used (test == 2),
where it is consumed (set to 0), and the odd cases. Per scene it counts verb tests (look / use-talk) next to the hot spots placed.
Usage: python3 -I re/tools/item_interaction_audit.py [install dir]"""
import os, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import script_parse as sp, text_cc4

BASE = sys.argv[1] if len(sys.argv) > 1 else '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
CMP = {0: '==', 1: '!=', 2: '>', 3: '>=', 4: '<', 5: '<=', 6: '&', 7: '|'}


def main():
    lang = text_cc4.LangFile(Path(f'{BASE}/E.CC4' if os.path.exists(f'{BASE}/E.CC4') else f'{BASE}/S.CC4').read_bytes())
    name = lambda i: b' '.join(text_cc4.lines_of(lang.tables[1][i])).decode('latin1')
    W = defaultdict(list); T = defaultdict(list); H = defaultdict(list); R = defaultdict(list)
    verbs = {}
    for ch in range(10):
        f = f'{BASE}/R0{ch}.CC4'
        if not os.path.exists(f): continue
        d, offs = sp.records(f)
        for sc in range(len(offs) - 1):
            rec = d[offs[sc]:offs[sc + 1]]
            if len(rec) < 2: continue
            so = sp.scripts_of(rec); look = use = take = spots = 0
            for s in range(len(so) - 1):
                for p, op, a, q in sp.disasm(rec, so[s], so[s + 1]):
                    loc = (ch, sc, s)
                    if op in (0x1f, 0x20, 0x21, 0x38, 0x39) and 2000 <= a[0][1] < 2200: W[a[0][1] - 2000].append((op, a[1], loc))
                    elif op == 0x0a and 2000 <= a[0][1] < 2200: T[a[0][1] - 2000].append((a[1], a[2], loc))
                    elif op == 0x19: H[a[0]].append(loc); spots += 1
                    elif op == 0x62: R[a[0]].append(loc)
                    elif op in (0x3d, 0x3e, 0x3f): use += 1
                    elif op in (0x40, 0x41, 0x42): look += 1
            verbs[(ch, sc)] = (spots, use, look)
    print(f'## {BASE}\n')
    n = 121
    cat = defaultdict(list)
    for i in range(n):
        sets1 = [w for w in W[i] if w[0] == 0x1f and w[1] == ('b', 1) or w[0] == 0x1f and w[1] == ('w', 1)]
        sets0 = [w for w in W[i] if w[0] == 0x1f and w[1] in (('b', 0), ('w', 0))]
        sets2 = [w for w in W[i] if w[0] == 0x1f and w[1] in (('b', 2), ('w', 2))]
        used = [t for t in T[i] if t[0] == 0 and t[1] in (('b', 2), ('w', 2))]
        owned = [t for t in T[i] if t[0] == 0 and t[1] in (('b', 1), ('w', 1))]
        obtain = bool(sets1 or H[i])
        if obtain and not used: cat['obtainable but no script ever reacts to "item n in use" (==2)'].append(i)
        if used and not obtain: cat['reacted to when used but never obtained by script or hot spot'].append(i)
        if sets2: cat['a script itself sets it to 2 (use state)'].append(i)
        if obtain and not (sets0 or R[i]) and not T[i]: cat['obtained, never tested, never consumed or removed'].append(i)
        if H[i] and not any(w[1] in (('b', 1), ('w', 1)) for w in W[i]) and not R[i]: cat['hot spot placed, never removed by script (relies on the take verb only)'].append(i)
    for k, v in cat.items(): print(f'{k}: {[(i, name(i)) for i in v]}\n')
    print('hot spots placed per scene vs. verb tests: scenes with hot spots but no look and no use/talk test at all:')
    print([k for k, (s, u, l) in verbs.items() if s and not u and not l])
    print('scenes with use/talk tests but no look test:', sum(1 for s, u, l in verbs.values() if u and not l), ' look but no use/talk:', sum(1 for s, u, l in verbs.values() if l and not u))


main()

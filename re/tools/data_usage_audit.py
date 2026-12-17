#!/usr/bin/env python3
"""Step 220: which game data do the scene scripts never reach? (static, from the scripts only; the engine and the original's own hard-coded loads are listed by hand in re/DATA_USAGE_AUDIT.md)

What it does: parses every scene script of one install with tools/script_parse.py and collects, per chapter, the resources the opcodes name:
  0x3A background pair, 0x5B / 0x59 sprite (A0n.PAK entry; kind 0 only), 0x1E clip entry (+ its first sample), 0x63 / 0x64 sample, 0x4D song,
  0x36 / 0x52 / 0x59 / 0x35 text ids (table = value set by 0x60, plus 3), item flags (variables 2000+), hot-spot ids (0x19 / 0x54 / 0x62).
It then lists what is left over in A0n.PAK, D0n.PAK, SMP.PAK, MUS.PAK, the text tables and the NAR voice files.
Text attribution is a UNION: a scene whose script 0 chooses the table by a story variable counts for every table it can choose, so the
"never referenced" lists are a lower bound (they cannot contain a line the scripts reach) and the "referenced" counts are an upper bound.
Usage: python3 -I re/tools/data_usage_audit.py [install dir]   (default: the CD, Spanish text file S.CC4 and English E.CC4 both read)"""
import os, struct, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import script_parse as sp, pakdec, text_cc4

BASE = sys.argv[1] if len(sys.argv) > 1 else '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def scan(base):
    refs = defaultdict(lambda: defaultdict(set))
    vars_w, vars_t = defaultdict(list), defaultdict(list)
    chap_tabs = defaultdict(set); scenes = {}
    for ch in range(10):
        f = f'{base}/R0{ch}.CC4'
        if not os.path.exists(f): continue
        d, offs = sp.records(f)
        for sc in range(len(offs) - 1):
            rec = d[offs[sc]:offs[sc + 1]]
            if len(rec) < 2: continue
            so = sp.scripts_of(rec)
            t0, anyt, items = set(), set(), []
            for s in range(len(so) - 1):
                kind = 0                                    # DS:3D5E: slot kind set by 0x2F, consumed by 0x5B
                for p, op, a, q in sp.disasm(rec, so[s], so[s + 1]):
                    R = lambda k, *v: refs[k][ch].add((sc, s) + tuple(v))
                    if op == 0x3a: R('bg', a[0])
                    elif op == 0x1e:
                        R('clip', a[0], a[1])
                        if a[5]: R('smp', a[5][0])         # the first record's byte 0 is the sample (contracts/clip_player.md)
                    elif op == 0x2f: kind = a[0]
                    elif op == 0x5b: R('sprite', kind, a[0]); kind = 0
                    elif op == 0x59: R('sprite', kind, a[3])
                    elif op in (0x63, 0x64): R('smp', a[0])
                    elif op == 0x4d and a[0] != 0xff: R('mus', a[0])
                    elif op == 0x60:
                        anyt.add(a[0]); chap_tabs[ch].add(a[0])
                        if s == 0: t0.add(a[0])
                    elif op in (0x19, 0x54, 0x62): R('hot', op, a[0])
                    if op in (0x36, 0x52, 0x59): items.append(a[0] if op == 0x36 else a[1])
                    elif op == 0x35: items += [a[0]] + [t for t, _ in a[-1]]
                    if op in (0x1f, 0x20, 0x21, 0x38, 0x39): vars_w[a[0][1]].append((op, a[1], (ch, sc, s, p)))
                    elif op == 0x0a: vars_t[a[0][1]].append((a[1], a[2], (ch, sc, s, p)))
            scenes[(ch, sc)] = (t0, anyt, items)
    return refs, vars_w, vars_t, chap_tabs, scenes


def pak(path):
    d = Path(path).read_bytes()
    return [(e[0], e[6][2:].split(b'\0')[0].decode('latin1'), e[3]) for e in pakdec.entries(d)]


def main():
    refs, W, T, CT, scenes = scan(BASE)
    print(f'## install {BASE}\n')
    for ch in range(10):
        if not os.path.exists(f'{BASE}/A0{ch}.PAK'): continue
        A, D = pak(f'{BASE}/A0{ch}.PAK'), pak(f'{BASE}/D0{ch}.PAK')
        sprites = {x[3] for x in refs['sprite'].get(ch, ()) if x[2] == 0}
        clips = {x[2] for x in refs['clip'].get(ch, ())}
        used = sprites | clips
        miss = [(i, n, u) for i, n, u in A if i not in used and n != 'DUMMY.VA2']
        bad = sorted(x for x in used if x >= len(A))
        print(f'A0{ch}.PAK {len(A)} entries; unreferenced non-dummy: {[(i, n) for i, n, u in miss]}; ids past the end: {bad}')
        bg = {x[2] for x in refs['bg'].get(ch, ())}
        un = [(p, D[2 * p][1], D[2 * p + 1][1]) for p in range(len(D) // 2) if p not in bg]
        print(f'D0{ch}.PAK {len(D) // 2} pairs; pairs no script selects: {un}')
    for pk, kind in (('SMP.PAK', 'smp'), ('MUS.PAK', 'mus')):
        e = pak(f'{BASE}/{pk}')
        used = {x[2] for c in refs[kind].values() for x in c}
        print(f'{pk} {len(e)} entries; unreferenced: {[(i, n, u) for i, n, u in e if i not in used]}' + ('  (note: SMP 75 is played by the puzzle code, not by a script)' if kind == 'smp' else ''))
    # items
    lang = text_cc4.LangFile(Path(f'{BASE}/E.CC4').read_bytes()) if Path(f'{BASE}/E.CC4').exists() else text_cc4.LangFile(Path(f'{BASE}/S.CC4').read_bytes())
    names = lang.tables[1]
    placed = {x[3] for c in refs['hot'].values() for x in c if x[2] in (0x19, 0x54)}
    wi = {v - 2000 for v in W if 2000 <= v < 2200}; ti = {v - 2000 for v in T if 2000 <= v < 2200}
    dead = [(i, b' '.join(text_cc4.lines_of(names[i])).decode('latin1')) for i in range(len(names)) if i not in wi | ti | placed]
    print(f'items: {len(names)} names; no script sets, tests or places: {dead}')
    print('items only tested, never set:', sorted(ti - wi), '  only set, never tested:', sorted(wi - ti))
    # story variables
    print('story variables tested but never written by a script:', sorted(v for v in T if v not in W))
    print('story variables written but never tested:', sorted(v for v in W if v not in T and v >= 1000))
    # text
    loose = defaultdict(set)
    for (ch, sc), (t0, anyt, items) in scenes.items():
        for tb in (t0 or anyt or CT[ch]): loose[tb + 3] |= set(items)
    def nar(k):
        p = f'{BASE}/D0{k}.NAR'
        if not os.path.exists(p): return None
        d = open(p, 'rb').read(1 << 20); j = 0
        while struct.unpack_from('<I', d, 4 * j)[0] == 0: j += 1
        n = struct.unpack_from('<I', d, 4 * j)[0] // 4
        return list(struct.unpack_from('<%dI' % n, d, 0))
    if 'SHADOWCD' not in BASE: print('(floppy: the text-table layout differs from the CD, the table/tab pairing below does not hold; ignore)')
    for k, t in enumerate(lang.tables):
        if k < 3 or k > 8: continue
        un = [i for i in range(len(t)) if i not in loose.get(k, set())]
        offs = nar(k - 3)
        print(f'text table {k} (tab {k - 3}, {len(t)} strings): never referenced {len(un)}; voiced among them: '
              f'{[i for i in un if offs and i < len(offs) and offs[i]]}')


main()

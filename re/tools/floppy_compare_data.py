#!/usr/bin/env python3
"""Compares the DATA of the CD install (SHADOWCD/SHADOW) with the floppy install (SHADOW): files, archive entries, scenes, texts, music, samples.
Output: re/floppy_compare_data.txt (and a JSON next to it).   Usage: re/.venv/bin/python re/tools/floppy_compare_data.py"""
import hashlib, json, os, struct, sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec, text_cc4, script_parse as P

RE = Path(__file__).resolve().parents[1]
CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'); FL = Path('/Users/gabriel/Desktop/ags/SHADOW')
OUT = []


def say(s=''): OUT.append(s); print(s)
def md5(b): return hashlib.md5(b).hexdigest()


def entry_data(d, e):
    i, off, disc, usize, typ, flags, name, ds = e
    return d[ds:ds + disc] if typ == 0 else pakdec.implode(d[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags))[0]


def pak_entries(path):
    d = path.read_bytes(); res = []
    for e in pakdec.entries(d):
        nm = e[6][2:12].split(b'\0')[0].decode('latin-1') if len(e[6]) > 2 else e[6].decode('latin-1')
        res.append((nm, e[3], md5(entry_data(d, e))))
    return res


def main():
    R = {}
    # ---------------------------------------------------------------- 1 files
    say('## 1. Files'); say()
    cdf = {p.name.upper(): p for p in CD.iterdir() if p.is_file()}; flf = {p.name.upper(): p for p in FL.iterdir() if p.is_file()}
    both = sorted(set(cdf) & set(flf)); only_cd = sorted(set(cdf) - set(flf)); only_fl = sorted(set(flf) - set(cdf))
    say('CD-only files (%d): %s' % (len(only_cd), ', '.join(only_cd))); say('Floppy-only files (%d): %s' % (len(only_fl), ', '.join(only_fl))); say()
    say('%-12s %10s %10s  %s' % ('file', 'CD bytes', 'floppy', 'identical'))
    for n in both:
        a, b = cdf[n].read_bytes(), flf[n].read_bytes(); say('%-12s %10d %10d  %s' % (n, len(a), len(b), 'yes' if a == b else 'no'))
    say(); say('CD folders outside SHADOW: ' + ', '.join(sorted(p.name for p in CD.parent.iterdir() if p.is_dir())))
    # ---------------------------------------------------------------- 2 archives
    say(); say('## 2. Archive entries (compared by decoded content)'); say()
    tot = collections.Counter()
    for n in sorted(set(both) | set(only_cd) | set(only_fl)):
        if not n.endswith('.PAK'): continue
        a = pak_entries(cdf[n]) if n in cdf else []; b = pak_entries(flf[n]) if n in flf else []
        da = collections.defaultdict(list); db = collections.defaultdict(list)
        for x in a: da[x[0]].append(x)
        for x in b: db[x[0]].append(x)
        same = chg = oc = of = 0; chgn = []; ocn = []; ofn = []
        for k in sorted(set(da) | set(db)):
            if k in da and k in db:
                if sorted(x[2] for x in da[k]) == sorted(x[2] for x in db[k]): same += 1
                else: chg += 1; chgn.append(k)
            elif k in da: oc += 1; ocn.append(k)
            else: of += 1; ofn.append(k)
        for k, v in (('same', same), ('changed', chg), ('cd_only', oc), ('floppy_only', of)): tot[k] += v
        say('%-8s CD %4d entries, floppy %4d: same %4d, changed %3d, CD-only %3d, floppy-only %3d' % (n, len(a), len(b), same, chg, oc, of))
        if chgn: say('    changed: ' + ' '.join(chgn[:30]) + (' ...' if len(chgn) > 30 else ''))
        if ocn and len(ocn) <= 40: say('    CD-only: ' + ' '.join(ocn))
        if ofn: say('    floppy-only: ' + ' '.join(ofn[:40]))
    say(); say('all PAK files: ' + ', '.join('%s %d' % kv for kv in tot.items()))
    # ---------------------------------------------------------------- 3 scenes
    say(); say('## 3. Chapters and scenes (R0n.CC4 records)'); say()
    scn = collections.Counter(); sce = collections.Counter(); schg = []
    for n in sorted(set(both) | set(only_cd) | set(only_fl)):
        if not (n.startswith('R0') and n.endswith('.CC4')): continue
        ra = rb = None
        if n in cdf: d, o = P.records(str(cdf[n])); ra = [d[o[i]:o[i + 1]] for i in range(len(o) - 1)]
        if n in flf: d, o = P.records(str(flf[n])); rb = [d[o[i]:o[i + 1]] for i in range(len(o) - 1)]
        na, nb = (len(ra) if ra is not None else None), (len(rb) if rb is not None else None)
        same = chg = 0; diff = []
        if ra is not None and rb is not None:
            for i in range(min(na, nb)):
                if ra[i] == rb[i]: same += 1
                else: chg += 1; diff.append(i)
        say('%s  scenes: CD %s, floppy %s%s' % (n, na, nb, ('  identical %d, different %d %s' % (same, chg, diff[:20])) if ra is not None and rb is not None else ''))
    # ---------------------------------------------------------------- 4 texts
    say(); say('## 4. Texts (language files)'); say()
    for name, p in (('floppy S.CC4', FL / 'S.CC4'), ('CD S.CC4', CD / 'S.CC4'), ('CD E.CC4', CD / 'E.CC4'), ('CD T.CC4', CD / 'T.CC4'), ('CD D.CC4', CD / 'D.CC4'), ('CD I.CC4', CD / 'I.CC4')):
        if not p.exists(): continue
        L = text_cc4.LangFile(p.read_bytes()); say('%-13s %5d bytes, %2d tables, strings per table %s (total %d)' % (name, p.stat().st_size, len(L.tables), [len(t) for t in L.tables], sum(len(t) for t in L.tables)))
    fs = text_cc4.LangFile((FL / 'S.CC4').read_bytes()).tables; cs = text_cc4.LangFile((CD / 'S.CC4').read_bytes()).tables
    pool = collections.Counter(s for t in cs for s in t)
    kept = sum(1 for t in fs for s in t if pool[s]); say('floppy Spanish strings found unchanged somewhere in the CD Spanish file: %d of %d' % (kept, sum(len(t) for t in fs)))
    say('(table-for-table comparison: ' + '; '.join('floppy table %d (%d) vs CD table %d (%d): %d identical lines' % (i, len(fs[i]), i, len(cs[i]), sum(1 for x, y in zip(fs[i], cs[i]) if x == y)) for i in range(min(len(fs), len(cs)))) + ')')
    # ---------------------------------------------------------------- 5 saves
    say(); say('## 5. Saved games'); say()
    for p in (CD / 'INIT.SAV', FL / 'INIT.SAV'): say('%s: %d bytes, header %r' % (p.parent.parent.name + '/' + p.parent.name + '/' + p.name, p.stat().st_size, p.read_bytes()[:4]))
    (RE / 'floppy_compare_data.txt').write_text('\n'.join(OUT) + '\n')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Matches the functions of SHADOWCD/SHADOW.EXE (re/ledger.json) to SHADOWCD/MUSEUM.EXE by instruction skeleton (numbers ignored, see skel.py).
Output: re/museum/match.json and match.txt, plus the museum stretches no CD function covers.  Usage: re/.venv/bin/python re/tools/museum_match.py"""
import json, sys, struct, difflib, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import skel as SK

RE = Path(__file__).resolve().parents[1]
CDROOT = Path('/Users/gabriel/Desktop/ags/SHADOWCD')


def load(p):
    d = p.read_bytes(); return d[struct.unpack_from('<H', d, 8)[0] * 16:]


def main():
    cd, mu = load(CDROOT / 'SHADOW.EXE'), load(CDROOT / 'MUSEUM.EXE')
    L = [r for r in json.load(open(RE / 'ledger.json')) if r.get('size_bytes', 0) >= 8]
    i6 = collections.defaultdict(list)
    for o in range(len(mu)):
        i6['|'.join(SK.tokens(mu, o, 40)[:6])].append(o)
    res = []
    for r in L:
        o = (int(r['seg'], 16) - 0x1000) * 16 + int(r['off'], 16); n = r['size_bytes']
        sk = SK.tokens(cd, o, n); best = (0.0, None)
        for c in i6.get('|'.join(SK.tokens(cd, o, 40)[:6]), [])[:60]:
            f = SK.tokens(mu, c, n + 24)
            ratio = max(difflib.SequenceMatcher(None, sk, f[:k], autojunk=False).ratio() for k in range(max(1, len(sk) - 2), len(sk) + 3))
            if ratio > best[0]: best = (ratio, c)
            if ratio == 1.0: break
        res.append(dict(cd=r['addr'], name=r.get('name') or r['ghidra_name'], size=n, tier=r.get('tier'), ratio=round(best[0], 3), museum=best[1]))
    (RE / 'museum' / 'match.json').write_text(json.dumps(res, indent=1))
    c = collections.Counter(('same' if x['ratio'] == 1 else 'tweaked' if x['ratio'] >= .9 else 'changed' if x['ratio'] >= .6 else 'absent', x['tier']) for x in res)
    out = ['%s %s: %d' % (k[0], k[1], v) for k, v in sorted(c.items(), key=str)]
    for x in res:
        a = '-' if x['museum'] is None or x['ratio'] < .6 else '%04x:%04x' % (0x1000 + (x['museum'] >> 4), x['museum'] & 15)
        out.append('%s  %.3f %5dB  museum %s  %s %s' % (x['cd'], x['ratio'], x['size'], a, x['tier'], x['name']))
    (RE / 'museum' / 'match.txt').write_text('\n'.join(out) + '\n')
    cov = bytearray(len(mu))
    for x in res:
        if x['ratio'] >= .6: cov[x['museum']:x['museum'] + x['size']] = b'\1' * len(cov[x['museum']:x['museum'] + x['size']])
    gaps = []; i = 0; end = (0x265c - 0x1000) * 16
    while i < end:
        if not cov[i]:
            j = i
            while j < end and not cov[j]: j += 1
            if j - i >= 48: gaps.append((i, j - i))
            i = j
        else: i += 1
    print('\n'.join(out[:12])); print('code end', hex(end), 'image', len(mu), len(cd))
    print('uncovered:', sum(g[1] for g in gaps), ['%04x:%04x+%d' % (0x1000 + (a >> 4), a & 15, n) for a, n in gaps])


main()

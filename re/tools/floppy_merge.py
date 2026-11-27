#!/usr/bin/env python3
"""Merges the two comparison passes (Ghidra function pairing in floppy_compare_code.json, all-offset search in floppy_match.json) into classes cls2:
same (1.0), tweaked (>= 0.9), changed (>= 0.6), absent. Rewrites floppy_compare_code.json and prints the counts by tier."""
import json, collections
from pathlib import Path
RE = Path(__file__).resolve().parents[1]
A = json.load(open(RE / 'floppy_compare_code.json')); M = {x['cd']: x for x in json.load(open(RE / 'floppy_match.json'))}
out = []
for r in A['pairs']:
    m = M.get(r['cd']); ro = m['ratio'] if m else 0; best = max(r['ratio'], ro)
    where = r['floppy'] if r['ratio'] >= ro else ('linear %d' % m['floppy_offset'] if m and m['floppy_offset'] is not None else None)
    out.append(dict(r, best=round(best, 4), where=where, cls2='same' if best == 1 else 'tweaked' if best >= .9 else 'changed' if best >= .6 else 'absent'))
A['pairs'] = out; json.dump(A, open(RE / 'floppy_compare_code.json', 'w'), indent=1)
cnt = collections.Counter((r['tier'], r['cls2']) for r in out); print(sorted(cnt.items()))
lines = ['%-8s %.3f  CD %s %-44s %5dB  floppy %s  [%s/%s]' % (r['cls2'], r['best'], r['cd'], r['cd_name'], r['cd_size'], r['where'] or '-', r['tier'], r['status']) for r in sorted(out, key=lambda r: (r['cls2'], r['cd']))]
(RE / 'floppy_compare_code.txt').write_text('CD functions %d; counts %s\nfloppy functions without a CD counterpart: %d\n\n' % (len(out), sorted(cnt.items()), len(A['floppy_only'])) + '\n'.join(lines) + '\n')

#!/usr/bin/env python3
"""Comparer for kind=narstream: null, rate, number of samples and hash of the samples against the file's own data (every VOC piece in turn)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS
from compare_saveui import parse


def main():
    cases = {c['id']: c for c in parse(CASES / 'narstream.cases')}; res = {r['id']: r for r in parse(RESULTS / 'narstream.results')}
    bad = 0; by = {}; tot = {}
    for id, c in cases.items():
        r = res.get(id); g = c['group']; tot[g] = tot.get(g, 0) + 1
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; by[g] = by.get(g, 0) + 1; continue
        probs = [k for k in ('null', 'samples', 'hash') if r[k] != c['exp_' + k]]
        if c['exp_null'] == '0' and r['rate'] != c['exp_rate']: probs.append('rate')
        if probs:
            bad += 1; by[g] = by.get(g, 0) + 1
            if bad <= 12: print('DIFF', id, c['label'], g, '|', ', '.join('%s %s vs %s' % (k, r[k], c['exp_' + k]) for k in probs if k != 'rate'))
    print(f'{len(cases) - bad} of {len(cases)} entries agree; differing by group {by} of {tot}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Comparer for kind=maploop: ret, place chosen, destination, final pointer: original (expected) vs engine."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS
from compare_saveui import parse


def main():
    cases = {c['id']: c for c in parse(CASES / 'maploop.cases')}; res = {r['id']: r for r in parse(RESULTS / 'maploop.results')}
    bad = 0; kinds = {}
    for id, c in cases.items():
        r = res.get(id)
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; continue
        probs = []
        if r.get('hang') == '1': probs.append('hang engine never ended')
        else:
            for k in ('ret', 'chosen', 'px', 'py') + (('module', 'scene') if c['exp_chosen'] == '1' else ()):
                if r[k] != c['exp_' + k]: probs.append('%s %s vs %s' % (k, r[k], c['exp_' + k]))
        if probs:
            bad += 1; print('DIFF', id, c['label'], '|', '; '.join(probs))
            for p in probs: k = p.split(' ')[0]; kinds[k] = kinds.get(k, 0) + 1
    print(f'{len(cases) - bad} of {len(cases)} scenarios agree; differences by kind {kinds}')


if __name__ == '__main__':
    main()

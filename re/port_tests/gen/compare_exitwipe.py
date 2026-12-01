#!/usr/bin/env python3
"""Comparer for kind=exitwipe: the final screen and the screen at each presented frame (five passes per frame) against the original's wipe with the same random numbers."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS
from compare_saveui import parse


def main():
    cases = {c['id']: c for c in parse(CASES / 'exitwipe.cases')}; res = {r['id']: r for r in parse(RESULTS / 'exitwipe.results')}
    bad = 0; kinds = {}
    for id, c in cases.items():
        r = res.get(id)
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; continue
        probs = []
        if r['out'] != c['exp_out']: probs.append('final screen')
        if r['frames'] != c['exp_frames']: probs.append('frames %d vs %d' % (len(r['frames'].split(',')), len(c['exp_frames'].split(','))))
        if r['quit'] != '1': probs.append('game not ended')
        if probs:
            bad += 1; print('DIFF', id, c['label'], '|', '; '.join(probs))
            for p in probs: k = p.split(' ')[0]; kinds[k] = kinds.get(k, 0) + 1
    print(f'{len(cases) - bad} of {len(cases)} scenarios agree; differences by kind {kinds}')
    ms = sorted(set(r['millis'] for r in res.values() if r.get('status') == 'ok')); print('wipe time on the virtual clock (ms):', ms)


if __name__ == '__main__':
    main()

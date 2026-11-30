#!/usr/bin/env python3
"""Comparer for kind=inventory: original (expected in the cases) vs engine (results). ret / item selected when the page returned 1 / statuses (the 'to be used' mark)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS
from compare_saveui import parse


def main():
    cases = {c['id']: c for c in parse(CASES / 'inventory.cases')}; res = {r['id']: r for r in parse(RESULTS / 'inventory.results')}
    bad = 0; kinds = {}
    for id, c in cases.items():
        r = res.get(id)
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; continue
        probs = []
        if r.get('hang') == '1': probs.append('hang engine never ended')
        else:
            if int(r['ret']) != int(c['exp_ret']): probs.append('ret %s vs %s' % (r['ret'], c['exp_ret']))
            if int(c['exp_ret']) == 1 and int(r['cur']) != int(c['exp_cur']): probs.append('selected %s vs %s' % (r['cur'], c['exp_cur']))
            if r.get('itemstat', '') != c['exp_status'] and r.get('itemstat', '') != '' or (r.get('itemstat', '') == '' and c['exp_status'] != ''):
                probs.append('status %r vs %r' % (r.get('itemstat'), c['exp_status']))
        if probs:
            bad += 1; print('DIFF', id, c['label'], '|', '; '.join(probs))
            for p in probs: k = p.split(' ')[0]; kinds[k] = kinds.get(k, 0) + 1
    print(f'{len(cases) - bad} of {len(cases)} scenarios agree; differences by kind {kinds}')


if __name__ == '__main__':
    main()

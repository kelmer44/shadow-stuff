#!/usr/bin/env python3
"""Comparer for kind=mainmenu: original (expected in the cases) vs engine (results). ret / order of sub-screens (quit screen not counted) / selection kept."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS
from compare_saveui import parse


def main():
    cases = {c['id']: c for c in parse(CASES / 'mainmenu.cases')}; res = {r['id']: r for r in parse(RESULTS / 'mainmenu.results')}
    bad = 0; kinds = {}
    for id, c in cases.items():
        r = res.get(id)
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; continue
        probs = []
        if r.get('hang') == '1': probs.append('hang engine never ended')
        elif int(r['ret']) != (int(c['exp_ret']) if int(c['exp_ret']) < 0x8000 else int(c['exp_ret']) - 0x10000): probs.append('ret %s vs %s' % (r['ret'], c['exp_ret']))
        exp_order = c['exp_order'].replace('Q', '')
        if r['order'] != exp_order: probs.append('order %r vs %r' % (r['order'], exp_order))
        if int(r['sel']) != int(c['exp_sel']): probs.append('sel %s vs %s' % (r['sel'], c['exp_sel']))
        if probs:
            bad += 1; print('DIFF', id, c['label'], '|', '; '.join(probs))
            for p in probs: k = p.split(' ')[0]; kinds[k] = kinds.get(k, 0) + 1
    fresh = {r.get('freshsel') for r in res.values()}
    if fresh != {'0'}:                                                      # the original starts with the data segment's value, 0
        print('DIFF freshsel | the selection right after construction is', fresh, 'not 0'); kinds['freshsel'] = 1; bad += 1
    print(f'{len(cases) - bad} of {len(cases)} scenarios agree; differences by kind {kinds}; selection member right after construction: {fresh}')


if __name__ == '__main__':
    main()

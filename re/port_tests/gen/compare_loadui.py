#!/usr/bin/env python3
"""Comparer for the load screen scenarios (kind=saveui, save=0): original (expected) vs engine. Compared: return value (title-mode with no save: engine 3 = original's INIT.SAV path), the file asked to load.
Scenarios whose original ends in the game exit (ret -1: title-mode Esc and its quit question) are not compared."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS
from compare_saveui import parse


def main():
    cases = {c['id']: c for c in parse(CASES / 'loadui.cases')}; res = {r['id']: r for r in parse(RESULTS / 'loadui.results')}
    bad = skipped = 0; kinds = {}
    for id, c in cases.items():
        r = res.get(id)
        if int(c['exp_ret']) in (-1, 65535): skipped += 1; continue
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; continue
        probs = []
        if r.get('hang') == '1': probs.append('hang engine never ended')
        else:
            if c['exp_init'] == '1':
                if r['ret'] != '3': probs.append('ret %s vs 3 (INIT.SAV path)' % r['ret'])
            elif int(r['ret']) != int(c['exp_ret']): probs.append('ret %s vs %s' % (r['ret'], c['exp_ret']))
            if r.get('loaded', '') != c['exp_loaded']: probs.append('loaded %r vs %r' % (r.get('loaded', ''), c['exp_loaded']))
            if int(r.get('beeps', 0)) != 0: probs.append('beeps %s vs 0 (the load screen never beeps)' % r.get('beeps', 0))
        if probs:
            bad += 1; print('DIFF', id, c['label'], '|', '; '.join(probs))
            for p in probs: k = p.split(' ')[0]; kinds[k] = kinds.get(k, 0) + 1
    print(f'{len(cases) - skipped - bad} of {len(cases) - skipped} compared scenarios agree ({skipped} not compared: original ends in the game exit); differences by kind {kinds}')


if __name__ == '__main__':
    main()

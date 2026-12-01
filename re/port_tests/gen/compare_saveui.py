#!/usr/bin/env python3
"""Comparer for kind=saveui: original (expected, from the cases) vs engine (results). Prints one line per scenario and the totals.
Compared: return value (1 saved / 0 cancelled), the saved names, and where the engine saves (file number vs the slot the original used). Beeps: the number of times the bell sounds (the original's `puts("\\a")`, the engine's `CometEngine::beep()`) must be equal."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RESULTS


def parse(path):
    out = []
    for l in open(path):
        if l.startswith('#') or not l.strip(): continue
        out.append(dict(kv.split('=', 1) for kv in l.rstrip('\n').split('\t') if '=' in kv))
    return out


def main():
    cases = {c['id']: c for c in parse(CASES / 'saveui.cases')}
    res = {r['id']: r for r in parse(RESULTS / 'saveui.results')}
    bad = 0; kinds = {}
    for id, c in cases.items():
        r = res.get(id)
        before = {int(x.split(':')[0]): x.split(':', 1)[1] for x in c.get('files', '').split(';') if x}
        exp_saved = {int(x.split(':')[0]): x.split(':', 1)[1] for x in c['exp_saved'].split(';') if x}
        if r is None or r['status'] != 'ok': print(id, c['label'], 'ENGINE ERROR', r); bad += 1; continue
        after = {int(x.split(':')[0]): x.split(':', 1)[1] for x in r.get('files', '').split(';') if x}
        touched = {int(x) for x in r.get('touched', '').split(';') if x}
        eng_saved = {s: nm for s, nm in after.items() if s in touched}
        # the engine numbers files 000.. in packed order of name, the original by slot: compare by the set of names, and flag a different slot number separately
        exp_names = sorted(v.upper() for v in exp_saved.values()); eng_names = sorted(v.upper() for v in eng_saved.values())
        probs = []
        if r.get('hang') == '1': probs.append('engine never ended')
        elif int(r['ret']) != int(c['exp_ret']): probs.append('ret %s vs %s' % (r['ret'], c['exp_ret']))
        if exp_names != eng_names: probs.append('saved %r vs %r' % (eng_names, exp_names))
        elif exp_saved and set(exp_saved) != set(eng_saved): probs.append('slot %r vs %r' % (sorted(eng_saved), sorted(exp_saved)))
        if int(r.get('beeps', 0)) != int(c.get('exp_beeps', 0)): probs.append('beeps %s vs %s' % (r.get('beeps', 0), c.get('exp_beeps', 0)))
        if probs:
            bad += 1; print('DIFF', id, c['label'], '|', '; '.join(probs))
            for p in probs: kinds[p.split(' ')[0]] = kinds.get(p.split(' ')[0], 0) + 1
    print(f'{len(cases) - bad} of {len(cases)} scenarios agree; differences by kind: {kinds}')


if __name__ == '__main__':
    main()

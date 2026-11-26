#!/usr/bin/env python3
"""Comparer of the port harness. Reads build/cases/<name>.cases and a results file, decides case by case and prints
'N identical, M different' in the style of the other *_result.txt files.

  python3 -I gen/compare.py <name> <results file> <title> [--out re/port_<name>_result.txt] [--expect-fail]

Rule for kind=implode (the only kind so far): a case is identical when the engine returned normally (status ok), produced
exactly the expected length and its own hash of the output equals the hash of the expected bytes computed HERE in Python
(so the runner's own byte compare is only a second opinion). Memory-safety observations (write past the buffer, stream
position) are reported next to it, they do not change identical/different.
With --expect-fail (mutation check) the exit status is 0 only if at least one case is different.
"""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import CASES, RE, read_lines, fnv1a64


def judge_implode(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    off, ln = int(case['exp_off']), int(case['exp_len'])
    exp_fnv = '%016x' % fnv1a64(blob[off:off + ln])           # recomputed here, not taken from the case file
    if int(res['len']) != ln:
        return False, 'length'
    if res['fnv'] != exp_fnv:
        return False, 'bytes differ (first at %s, %s bytes)' % (res.get('firstdiff'), res.get('ndiff'))
    return True, ''


JUDGES = {'implode': judge_implode}


def main():
    name, resfile, title = sys.argv[1], sys.argv[2], sys.argv[3]
    out = None
    if '--out' in sys.argv:
        out = Path(sys.argv[sys.argv.index('--out') + 1])
    expect_fail = '--expect-fail' in sys.argv
    cases = read_lines(CASES / f'{name}.cases')
    results = {r['id']: r for r in read_lines(resfile)}
    blobs = {}
    ident = diff = 0
    reasons = Counter()
    samples = []
    extra = Counter()
    for c in cases:
        bp = c['exp_file']
        if bp not in blobs:
            blobs[bp] = Path(bp).read_bytes()
        res = results.get(c['id'])
        ok, why = JUDGES[c['kind']](c, res, blobs[bp])
        if ok:
            ident += 1
        else:
            diff += 1
            reasons[why.split(' (')[0].split(':')[0]] += 1
            if len(samples) < 5:
                samples.append(f"    different: {c['id']}  {why}")
        if res and res.get('status') == 'ok' and c['kind'] == 'implode':
            if int(res['overrun']):
                extra['entries where the decoder wrote past the end of the destination buffer'] += 1
                extra['  bytes written past the end (sum)'] += int(res['overrun'])
            if int(res['consumed']) > int(c['disc']):
                extra['entries where the decoder read past the end of the entry (into the next one)'] += 1
            if int(res['consumed']) < int(c['disc']):
                extra['entries where stream bytes were left unread'] += 1
    lines = [f'== {title}',
             f'  cases {len(cases):,}: identical {ident:,}, different {diff:,}' +
             (('  (' + ', '.join(f'{k}: {v}' for k, v in reasons.most_common()) + ')') if diff else '')]
    lines += samples
    for k, v in extra.items():
        lines.append(f'  {k}: {v}')
    txt = '\n'.join(lines)
    print(txt)
    if out:
        out.write_text(txt + '\n')
    if expect_fail:
        print('  mutation verdict: ' + ('FAILED as it must (the harness notices the wrong variant)' if diff else
              'NOT NOTICED: the harness does not detect this wrong variant'))
        sys.exit(0 if diff else 1)
    sys.exit(0 if diff == 0 else 3)


if __name__ == '__main__':
    main()

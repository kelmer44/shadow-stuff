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
import re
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


def judge_draw(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = []
    if int(res['ndiff']): why.append('pixels differ (%s of %s expected, %s drawn)' % (res['ndiff'], res['nwant'], res['ngot']))
    if int(res.get('outside', 0)): why.append('%s bytes written outside the screen' % res['outside'])
    return (False, '; '.join(why)) if why else (True, '')


def judge_pak(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if int(res['len']) != int(case['exp_len']):
        return False, 'length %s, expected %s' % (res['len'], case['exp_len'])
    if res['fnv'] != case['exp_fnv']:
        return False, 'bytes differ'
    return True, ''


def judge_font(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = []
    if int(res['ndiff']): why.append('%s pixels differ (%s expected, %s drawn)' % (res['ndiff'], res['nwant'], res['ngot']))
    if int(res['outside']): why.append('%s bytes written outside the 64,000-byte screen' % res['outside'])
    return (False, '; '.join(why)) if why else (True, '')


def judge_rle(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = []
    if res['fnv'] != case['exp_fnv']: why.append('screen differs (%s pixels set, %s expected)' % (res['nz'], case['exp_nz']))
    if int(res['outside']): why.append('%s bytes written outside the screen' % res['outside'])
    return (False, '; '.join(why)) if why else (True, '')


def judge_pace(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if case['sub'] == 'tick':
        if int(res['q']) != int(case['exp_q']): return False, 'q %s, expected %s' % (res['q'], case['exp_q'])
        if int(res['ms']) != int(case['exp_ms']): return False, 'ms %s, expected %s' % (res['ms'], case['exp_ms'])
        return True, ''
    if case['sub'] == 'music':
        if int(res['samples']) != int(case['exp_samples']): return False, 'samples %s, expected %s' % (res['samples'], case['exp_samples'])
        if int(res['carry']) != int(case['exp_carry']): return False, 'carry %s, expected %s' % (res['carry'], case['exp_carry'])
        return True, ''
    if int(res['next']) != int(case['exp_next']): return False, 'next retrace %s, expected %s' % (res['next'], case['exp_next'])
    return True, ''


def judge_text3(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = []
    if int(res['ndiff']): why.append('%s pixels differ (%s expected, %s drawn)' % (res['ndiff'], res['nwant'], res['ngot']))
    if int(res['y']) != int(case['exp_y']): why.append('returned y %s, expected %s' % (res['y'], case['exp_y']))
    return (False, '; '.join(why)) if why else (True, '')


def judge_scriptop(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if case['group'] == 'op11':
        if (int(res['x']), int(res['y'])) != (int(case['exp_x']), int(case['exp_y'])):
            return False, 'destination (%s, %s), expected (%s, %s)' % (res['x'], res['y'], case['exp_x'], case['exp_y'])
        return True, ''
    got = 'fell' if int(res['ip']) == 6 else 'jumped' if int(res['ip']) == 12 else 'ip ' + res['ip']
    if got != case['exp_out']: return False, '%s, expected %s' % (got, case['exp_out'])
    return True, ''


def judge_playerin(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('arrow', 'walk', 'click', 'mdir', 'mwalk') if int(res[k]) != int(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_portrait(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    got, exp = set(res['seen'].split(';')), set(case['exp'].split(';'))
    if got == exp: return True, ''
    return False, 'engine gives %s, original %s' % (sorted(got), sorted(exp))


def judge_dismiss(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('dur', 'menu') if int(res[k]) != int(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_quitkey(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if int(res['yes']) == int(case['exp_yes']) else (False, 'engine yes=%s, original yes=%s' % (res['yes'], case['exp_yes']))


def judge_popup(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('sel', 'act') if int(res[k]) != int(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_puzzle(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('row', 'col', 'ret', 'board') if str(res[k]) != str(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


JUDGES = {'puzzle': judge_puzzle, 'popup': judge_popup, 'quitkey': judge_quitkey, 'dismiss': judge_dismiss, 'portrait': judge_portrait, 'playerin': judge_playerin, 'scriptop': judge_scriptop, 'text3': judge_text3, 'pace': judge_pace, 'rle': judge_rle, 'implode': judge_implode, 'draw': judge_draw, 'pak': judge_pak, 'font': judge_font}


def main():
    name, resfile, title = sys.argv[1], sys.argv[2], sys.argv[3]
    out = None
    if '--out' in sys.argv:
        out = Path(sys.argv[sys.argv.index('--out') + 1])
    expect_fail = '--expect-fail' in sys.argv
    baseline = None                       # --baseline <results of the unmutated engine>: with --expect-fail, only cases that were identical there count
    if '--baseline' in sys.argv:
        baseline = {r['id']: r for r in read_lines(sys.argv[sys.argv.index('--baseline') + 1])}
    cases = read_lines(CASES / f'{name}.cases')
    results = {r['id']: r for r in read_lines(resfile)}
    blobs = {}
    ident = diff = 0
    reasons = Counter()
    samples = []
    extra = Counter()
    groups = {}
    for c in cases:
        bp = c.get('exp_file')                                 # cases with only a length and hash have no blob
        if bp is not None and bp not in blobs:
            blobs[bp] = Path(bp).read_bytes()
        res = results.get(c['id'])
        ok, why = JUDGES[c['kind']](c, res, blobs.get(bp))
        if c['kind'] in ('draw', 'pak', 'font', 'rle', 'pace', 'text3', 'scriptop', 'playerin', 'portrait', 'dismiss', 'quitkey', 'popup', 'puzzle'):
            g = groups.setdefault((c.get('prim', c['kind']), c.get('group', c.get('sub'))), [0, 0, 0])
            g[0 if ok else 1] += 1
            if res and res['status'] != 'ok': g[2] += 1
        if baseline is not None and not ok:                  # a case that already differed with the real engine proves nothing about the mutant
            bok, _ = JUDGES[c['kind']](c, baseline.get(c['id']), blobs.get(bp))
            if not bok:
                ok = True; why = ''
        if ok:
            ident += 1
        else:
            diff += 1
            reasons[re.sub(r'\d+', 'N', why.split(' (')[0].split(':')[0]).replace('N pixels differ; N bytes', 'pixels differ + bytes outside')] += 1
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
    for (prim, grp), (gi, gd, gc) in sorted(groups.items()):
        lines.append(f'  {prim:12s} {grp:5s} identical {gi:4d}/{gi + gd:4d}' + (f'  (engine crashed or failed in {gc})' if gc else ''))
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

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
    if case['sub'] in ('wait', 'tick'):
        return (True, '') if int(res['ms']) == int(case['exp_ms']) else (False, 'ms %s, expected %s' % (res['ms'], case['exp_ms']))
    if case['sub'] == 'default':
        return (True, '') if int(res['speed']) == int(case['exp_speed']) else (False, 'speed %s, expected %s' % (res['speed'], case['exp_speed']))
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


def judge_protection(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('ret', 'grids') if str(res[k]) != str(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_music(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    got, exp = res['writes'].split(';') if res['writes'] else [], case['exp_writes'].split(';') if case['exp_writes'] else []
    if got == exp:
        return True, ''
    n = next((k for k, (a, b) in enumerate(zip(got, exp)) if a != b), min(len(got), len(exp)))
    return False, 'first difference at entry %d of %d/%d: engine %s, driver %s' % (n, len(got), len(exp), got[n] if n < len(got) else '-', exp[n] if n < len(exp) else '-')


def judge_quitcd(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('seq', 'end') if str(res[k]) != str(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_palette(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if res['out'] == case['exp']:
        return True, ''
    n = next(i for i in range(0, 768 * 2, 2) if res['out'][i:i + 2] != case['exp'][i:i + 2]) // 2
    return False, 'first difference at byte %d (colour %d, channel %d): engine %s, original %s (level %s)' % (n, n // 3, n % 3, res['out'][2 * n:2 * n + 2], case['exp'][2 * n:2 * n + 2], case['level'])


def judge_hit(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if int(res['hit']) == int(case['exp']) else (False, 'engine id %s, original %s at (%s, %s)' % (res['hit'], case['exp'], case['x'], case['y']))


def judge_screenfx(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if res['out'] == case['exp']:
        return True, ''
    if case['sub'] == 'dissolve':
        g, e = res['out'].split(','), case['exp'].split(',')
        return False, 'phases differing: %s' % [i for i in range(7) if g[i] != e[i]]
    return False, 'display differs for the centre (%s, %s)' % (case['x'], case['y'])


def judge_elemdraw(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if res['out'] == case['exp'] else (False, 'screen differs: %s element %s flips %s at (%s, %s) clip %s' % (case['sprite'].split('/')[-1], case['element'], case['flips'], case['x'], case['y'], case['clip']))


def judge_morph(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = []
    if res['out'] != case['exp']: why.append('screen differs')
    if int(res['ret']) != int(case['exp_ret']): why.append('returned step %s, original %s' % (res['ret'], case['exp_ret']))
    return (False, '; '.join(why) + ' (%s, record %s, counter %s)' % (case['group'], case['record'], case['counter'])) if why else (True, '')


def judge_initsav(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if str(res['ok']) != '1':
        return False, 'the import refused the file'
    why = [k for k in ('actors', 'anims', 'scene', 'scripts', 'inv', 'vars', 'misc') if res[k] != case['exp_' + k]]
    return (False, 'differs in: ' + ', '.join(why) + ' (%s)' % case['id']) if why else (True, '')


def judge_floor(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if res['out'] == case['exp']:
        return True, ''
    diff = [i for i in range(320) if res['out'][2 * i:2 * i + 2] != case['exp'][2 * i:2 * i + 2]]
    return False, 'floor table differs at %d bytes, first at x = %d (%s)' % (len(diff), diff[0], case['group'])


def judge_puzzleclip(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if res['out'] == case['exp'] else (False, 'clip window %s, original %s (%s, moving %s)' % (res['out'], case['exp'], case['group'], case['moving']))


def judge_journalarrow(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if str(res['out']) == str(case['exp']) else (False, 'pointer x %s, original %s (%s key at (%s, %s))' % (res['out'], case['exp'], case['key'], case['x'], case['y']))


def judge_effectframes(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if str(res['frames']) != str(case['exp']):
        return False, '%s frames, original %s (%s)' % (res['frames'], case['exp'], case['sub'])
    if str(res['same']) != '1':
        return False, 'last frame is not the page in colour %s' % case['endcolor']
    return True, ''


def judge_puzzlecd(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if case['sub'] == 'table':
        return (True, '') if res['hash'] == case['exp_hash'] else (False, 'rectangle ids differ from the original table')
    for got, want, what in (('end', 'exp_end', 'how it ended'), ('ax', 'exp_ax', 'return value'), ('board', 'exp_board', 'board'), ('sel', 'exp_sel', 'selection'),
                            ('mouse', 'exp_mouse', 'pointer'), ('presents', 'exp_presents', 'presents')):
        if str(res[got]) != str(case[want]):
            return False, '%s: engine %s, original %s' % (what, res[got], case[want])
    return True, ''


def judge_caption(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if str(res['out']) != str(case['exp']):
        return False, 'screen differs from the original (%s, counter %s)' % (case['lang'], case['counter'])
    if str(res['counter']) != str(case['exp_counter']):
        return False, 'counter %s, original %s' % (res['counter'], case['exp_counter'])
    return True, ''


def judge_blockrects(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if str(res['count']) != str(case['exp_count']):
        return False, '%s boxes, original %s' % (res['count'], case['exp_count'])
    if res['out'] != case['exp']:
        return False, 'boxes differ: engine %s original %s' % (res['out'][:48], case['exp'][:48])
    return True, ''


def judge_invdraw(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if str(res['out']) != str(case['exp']):
        return False, 'screen differs from the original (%s items, first %s, selected %s)' % (len(case['idents'].split(',')) if case['idents'] != '-' else 0, case['first'], case['sel'])
    if str(res['colour']) != str(case['exp_colour']):
        return False, 'frame colour after %s, original %s' % (res['colour'], case['exp_colour'])
    return True, ''


def judge_bubble(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if res['out'] != res['ref']:
        return False, 'frame differs from the original for box %s,%s,%s,%s (%s)' % (case['x1'], case['y1'], case['x2'], case['y2'], case['group'])
    return True, ''


def judge_choicemenu(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    bad = []
    if res['boxes'] != case['exp_boxes']: bad.append('hit boxes')
    if str(res['anim']) != str(case['exp_anim']) or str(res['step']) != str(case['exp_step']): bad.append('colour animation')
    if res['out'] != case['exp_out']: bad.append('screen')
    if bad:
        return False, 'differs from the original: ' + ', '.join(bad)
    return True, ''


def judge_lipsync(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if 'portrait' in case:
        if str(res['playing']) != str(case['exp_playing']) or str(res['anim']) != str(case['exp_anim']):
            return False, 'portrait not shown: speech playing %s, portrait animation %s (expected %s, %s)' % (res['playing'], res['anim'], case['exp_playing'], case['exp_anim'])
        return True, ''
    if str(res['closed']) != str(case['exp']):
        return False, 'mouth %s, original %s (%s ms into %s entry %s)' % ('closed' if res['closed'] == '1' else 'open', 'closed' if case['exp'] == '1' else 'open', case['ms'], case['nar'], case['index'])
    return True, ''


def judge_slots(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    got, want, ops = res['states'].split(';'), case['exp'].split(';'), case['ops'].split(';')
    for k in range(len(want)):
        if k >= len(got) or got[k] != want[k]:
            return False, 'after op %d (%s): engine %s, original %s (%s)' % (k, ops[k], got[k] if k < len(got) else '-', want[k], case['group'])
    return True, ''


def judge_heroregen(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if str(res['life']) != str(case['exp']):
        return False, 'life %s, original %s (life %s, counter %s)' % (res['life'], case['exp'], case['life'], case['counter'])
    return True, ''


def judge_blockhit(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    if res['out'] != case['exp']:
        a, b = res['out'].split(','), case['exp'].split(',')
        k = next(i for i in range(len(b)) if a[i] != b[i])
        return False, 'probe %d: engine box %s, original %s (%s)' % (k, a[k], b[k], case['group'])
    return True, ''


def judge_menuarrow(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    ex = tuple((int(v) + 0x8000) % 0x10000 - 0x8000 for v in case['exp'].split(','))
    ex = (max(0, min(ex[0], 319)), max(0, min(ex[1], 199)))                 # the original keeps what it wrote until the next tick clamps it
    return (True, '') if str(res['out']) == '%d,%d' % ex else (False, 'pointer %s, original %s (%s %s key, selection %s, from (%s, %s))' % (res['out'], case['exp'], case['menu'], case['key'], case['sel'], case['x'], case['y']))


def judge_optionsrows(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if str(res['out']) == str(case['exp']) else (False, 'state %s, original %s (%s at (%s, %s), row %s)' % (res['out'], case['exp'], case['inp'], case['x'], case['y'], case['row']))


def judge_voicemode(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if str(res['out']) == str(case['exp']) else (False, 'voice mode %s after %s, original %s (%s)' % (res['out'], case['mode'], case['exp'], case['group']))


def judge_language(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if str(res['out']) == str(case['exp']) else (False, 'language %s after %s on %s, original %s' % (res['out'], case['action'], case['index'], case['exp']))


def judge_text(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('fnv', 'count') if str(res[k]) != str(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_textdur(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    return (True, '') if int(res['dur']) == int(case['exp_dur']) else (False, 'engine %s, original %s' % (res['dur'], case['exp_dur']))


def judge_map(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in ('x', 'y', 'module', 'scene') if str(res[k]) != str(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


def judge_options(case, res, blob):
    if res is None:
        return False, 'no result'
    if res['status'] != 'ok':
        return False, res['status'] + (': ' + res['msg'] if 'msg' in res else '')
    keys = ('row', 'music', 'sample', 'stored', 'speed', 'drive', 'lang')
    why = [f"{k} {res[k]}, expected {case['exp_' + k]}" for k in keys if str(res[k]) != str(case['exp_' + k])]
    return (False, '; '.join(why)) if why else (True, '')


JUDGES = {'options': judge_options, 'map': judge_map, 'textdur': judge_textdur, 'text': judge_text, 'puzzle': judge_puzzle, 'protection': judge_protection, 'music': judge_music, 'quitcd': judge_quitcd, 'palette': judge_palette, 'hit': judge_hit, 'screenfx': judge_screenfx, 'elemdraw': judge_elemdraw, 'morph': judge_morph, 'initsav': judge_initsav, 'floor': judge_floor, 'puzzleclip': judge_puzzleclip, 'journalarrow': judge_journalarrow, 'menuarrow': judge_menuarrow, 'effectframes': judge_effectframes, 'puzzlecd': judge_puzzlecd, 'caption': judge_caption, 'blockrects': judge_blockrects, 'invdraw': judge_invdraw, 'blockhit': judge_blockhit, 'heroregen': judge_heroregen, 'slots': judge_slots, 'lipsync': judge_lipsync, 'choicemenu': judge_choicemenu, 'bubble': judge_bubble, 'optionsrows': judge_optionsrows, 'voicemode': judge_voicemode, 'language': judge_language, 'popup': judge_popup, 'quitkey': judge_quitkey, 'dismiss': judge_dismiss, 'portrait': judge_portrait, 'playerin': judge_playerin, 'scriptop': judge_scriptop, 'text3': judge_text3, 'pace': judge_pace, 'rle': judge_rle, 'implode': judge_implode, 'draw': judge_draw, 'pak': judge_pak, 'font': judge_font}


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
        if c['kind'] in ('draw', 'pak', 'font', 'rle', 'pace', 'text3', 'scriptop', 'playerin', 'portrait', 'dismiss', 'quitkey', 'popup', 'puzzle', 'protection', 'music', 'quitcd', 'palette', 'hit', 'screenfx', 'elemdraw', 'morph', 'initsav', 'floor', 'puzzleclip', 'journalarrow', 'menuarrow', 'effectframes', 'puzzlecd', 'caption', 'blockrects', 'invdraw', 'blockhit', 'heroregen', 'slots', 'lipsync', 'bubble', 'choicemenu', 'optionsrows', 'voicemode', 'language', 'text', 'textdur', 'map', 'options'):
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

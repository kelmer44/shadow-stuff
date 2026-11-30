#!/usr/bin/env python3
"""The engine's script variables 0..34 (CometEngine::initSystemVars) against the original's table (P032, Step 122).
Original: the pointer table DS:3D64 (far pointers, 4 bytes a variable) in the data segment of SHADOW.EXE (read by 18dd:0323); each entry is a DS offset: the actor records are 0x34 bytes
at DS:2E54, variable 3k+1 is the word at record + 0x1A, 3k+2 at + 0 and 3k+3 at + 2 (k = 0..9); 0 = DS:2DF6, 31 = DS:60BC, 32 = DS:5E40, 33 = DS:5E74, 34 = DS:2DF0; 35 and up are null pointers.
Engine: the assignments in initSystemVars, and the offsets the engine's own save loader gives the actor fields (saveload.cpp, the original's save layout: x +0, y +2, life +0x1A).
Usage: re/.venv/bin/python re/tools/script_vars_check.py"""
import re, struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from input_rig import Rig

ENGINE = '/Users/gabriel/Desktop/source/scummvm-shadow/engines/comet'
d = Rig().dseg0
orig = {n: struct.unpack_from('<HH', d, 0x3D64 + 4 * n) for n in range(0, 40)}
sh = open(ENGINE + '/shadow.cpp').read(); sv = open(ENGINE + '/saveload.cpp').read()
body = sh[sh.index('void CometEngine::initSystemVars()'):]; body = body[:body.index('\n}\n')]
field_off = {f: int(o, 16) for f, o in re.findall(r'actor->(_\w+) = [^;]*\(a \+ (0x[0-9A-Fa-f]+)\)', sv)}
field_off.update({f: 0 for f in ('_x',)}) if '_x' not in field_off else None
ok = True
def engine_target(n):
    if n == 0: return ('ds', '_prevSceneNumber')
    if n == 31: return ('ds', '_input->_arrowDirection')
    if n == 32: return ('ds', '_input->_scriptKeybFlag')
    if n == 33: return ('ds', '_scriptRandomValue')
    if n == 34: return ('ds', '_prevModuleNumber')
    return None
expect_ds = {0: 0x2DF6, 31: 0x60BC, 32: 0x5E40, 33: 0x5E74, 34: 0x2DF0}
for n in range(35):
    off, seg = orig[n]
    if n in expect_ds:
        good = off == expect_ds[n]; what = f'DS:{off:04X}'
        t = engine_target(n); good = good and re.search(r'_systemVars\[%d\] = &%s;' % (n, re.escape(t[1])), body) is not None
    else:
        k, r = divmod(n - 1, 3); base = 0x2E54 + 0x34 * k; delta = off - base
        want = {0: 0x1A, 1: 0, 2: 2}[r]; field = {0: '_life', 1: '_x', 2: '_y'}[r]
        pat = {0: r'_systemVars\[1 \+ i \* 3\] = &_actors->getActor\(i\)->_life;', 1: r'_systemVars\[2 \+ i \* 3\] = &_actors->getActor\(i\)->_x;', 2: r'_systemVars\[3 \+ i \* 3\] = &_actors->getActor\(i\)->_y;'}[r]
        good = delta == want and re.search(pat, body) is not None and field_off.get('actor->' + field, field_off.get(field, want)) == want
        what = f'actor {k} +0x{delta:02X} ({field})'
    ok &= good
    print(f'var {n:2d}: original {what:28s} engine {"agrees" if good else "DIFFERS"}')
print('vars 35..39 in the original:', [orig[n] for n in range(35, 40)], '(null far pointers); the engine asserts on a null entry')
print('RESULT', 'all 35 agree' if ok else 'DIFFERENCES')
sys.exit(0 if ok else 1)

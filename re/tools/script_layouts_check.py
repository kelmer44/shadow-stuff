#!/usr/bin/env python3
"""Operand layouts of the engine's script handlers against the verified layouts of the original (P031, Step 121).
The reference is OPS of tools/script_parse.py (written from the interpreter 18dd:2489 and its handlers; parses all 1,835 scripts of the CD to the slot exactly, 6,895 jump targets).
For every registered engine handler (the order of the RegisterOpcode list is the opcode) the operand reads of its body are extracted in text order (ARG_BYTE b, ARG_BYTEX x, ARG_INT16 w,
ARG_VAR I, ARG_VALUE V, and the same through script->readByte() / readInt16() / loadVarValue() / loadValue()) and compared with the reference spec (R = a jump offset word = w).
A handler whose text differs is listed: `READ` = read by hand against the reference (the text cannot show it: the handler reads through a helper, skips operands with ip, or loops), with
the note; anything else is a difference. Unused opcodes (not in any CD script) that differ are counted separately. Usage:  python3 -I re/tools/script_layouts_check.py [engine script.cpp]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import script_parse as SP

ENGINE = sys.argv[1] if len(sys.argv) > 1 else '/Users/gabriel/Desktop/source/scummvm-shadow/engines/comet/script.cpp'
READ = {   # read by hand (Step 121): the same operands in the same order and length as the reference
    0x03: 'jump(): offset word at ip, ip += offset', 0x06: 'offset word, count byte (code[ip+2]); jump or ip += 3', 0x0a: 'var, op byte, value, then ip += 2 or jump',
    0x0e: 'isHeroInZone reads x b x b, then ip += 2 or jump', 0x16: 'n pairs: ip += n * 2 + 1', 0x17: 'n rows of 5: ip += n * 5 + 1', 0x1d: 'bytes until 0xFF',
    0x1e: 'b b w b b then ip += n * 3', 0x27: 'no operands (ip-- to wait)', 0x28: 'x b x b, ip -= 5 to wait', 0x35: 'Dialog::start: w, x, b, n, n x (w, offset word)',
    0x3d: 'jump or ip += 2', 0x3e: 'b, jump or ip += 2', 0x3f: 'zone: x b x b read or ip += 4, then ip += 2 or jump', 0x40: 'jump or ip += 2',
    0x42: 'zone: x b x b read or ip += 4, then ip += 2 or jump', 0x48: 'jump', 0x57: 'o1_actorSetAnimNumber reads b', 0x5a: 'o1_selectActor reads b',
    0x61: 'b b b, then ip += 2 or jump', 0x1f: 'w + V (2-byte variable index)', 0x20: 'w + V', 0x21: 'w + V', 0x38: 'w + V', 0x39: 'w + V',
    0x3c: 'x b x b (the reference counts the four as bytes)', 0x44: 'x b (same length)', 0x41: 'b, then jump',
}
s = open(ENGINE).read()
names = re.findall(r'RegisterOpcode\((\w+)\);', s)
used = set()
base = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
import glob, struct
for f in sorted(glob.glob(base + '/R0?.CC4')):
    d, offs = SP.records(f)
    for e in range(len(offs) - 1):
        rec = d[offs[e]:offs[e + 1]]
        if len(rec) < 2: continue
        so = SP.scripts_of(rec)
        for k in range(len(so) - 1):
            for _, op, _, _ in SP.disasm(rec, so[k], so[k + 1]): used.add(op)


def body(name):
    m = re.search(r'void ScriptInterpreter::' + name + r'\(Script \*script\) \{', s)
    if not m: return None
    i = m.end(); depth = 1
    while depth:
        c = s[i]; depth += (c == '{') - (c == '}'); i += 1
    return s[m.end():i - 1]


tok = re.compile(r'ARG_BYTEX|ARG_BYTE|ARG_INT16|ARG_VAR|ARG_VALUE|script->readByte\(\)|script->readInt16\(\)|script->loadVarValue\(\)|script->loadValue\(\)|script->ip\b')
sym = {'ARG_BYTEX': 'x', 'ARG_BYTE': 'b', 'ARG_INT16': 'w', 'ARG_VAR': 'I', 'ARG_VALUE': 'V', 'script->readByte()': 'b', 'script->readInt16()': 'w', 'script->loadVarValue()': 'I', 'script->loadValue()': 'V'}
agree = hand = 0; unused_diff = []; bad = []
for op, name in enumerate(names):
    ref = SP.OPS.get(op); spec = (ref[1] if ref else '?').replace('R', 'w')
    b = body(name); seq = '' if b is None else ''.join(sym.get(t, '@') for t in tok.findall(b))
    if seq == spec: agree += 1; continue
    if op in READ: hand += 1; continue
    (bad if op in used else unused_diff).append((op, name, seq, ref[1] if ref else '?'))
print(f'registered handlers {len(names)}; agree by text {agree}; read by hand and agree {hand}; differ in an opcode used by the CD scripts: {len(bad)}; differ in an unused opcode: {len(unused_diff)}')
for r in bad: print('  DIFF  0x%02x %-26s engine:%-12s reference:%s' % r)
for r in unused_diff: print('  unused 0x%02x %-26s engine:%-12s reference:%s' % r)
sys.exit(1 if bad else 0)

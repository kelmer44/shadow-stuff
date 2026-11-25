#!/usr/bin/env python3
"""Compare the operand layout of every script opcode between the verified original table (tools/script_parse.OPS) and the reference
engine's handlers (reference/comet-sev/script.cpp). Reference side is extracted by pattern from the source text (ARG_* macros and
jump()/ip += n), so it is a first-order comparison: differences are listed for manual reading, agreements are not proof of behaviour.
Usage: python3 -I re/tools/comet_script_compare.py"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_parse import OPS
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(root + '/reference/comet-sev/script.cpp').read()
reg = re.findall(r'RegisterOpcode\((o1_\w+)\);', src)
bodies = {}
for m in re.finditer(r'void ScriptInterpreter::(o1_\w+)\(Script \*script\) \{(.*?)\n\}', src, re.S):
    bodies[m.group(1)] = m.group(2)
MAP = {'ARG_BYTE': 'b', 'ARG_BYTEX': 'x', 'ARG_WORD': 'w', 'ARG_VAR': 'I', 'ARG_VALUE': 'V'}
def ref_layout(name):
    b = bodies.get(name, '')
    toks = re.findall(r'ARG_\w+|script->jump\(\)|ip \+= \d+|readByte|readUint16|readInt16', b)
    return toks
agree = diff = 0; lines = []
for i, name in enumerate(reg):
    ours = OPS.get(i)
    toks = ref_layout(name)
    args = ''.join(MAP.get(t, '?') for t in toks if t.startswith('ARG_'))
    spec = ours[1] if ours else '?'
    simple = re.sub(r'[RNSMENUZ0-9]', '', spec) if True else spec
    flag = ''
    if name == 'o1_nop' and ours and ours[0] in ('hang', 'nop'): flag = 'both nop/unused'
    elif args == simple.replace('I', 'I'): flag = 'same ARG sequence'; agree += 1
    else: flag = 'DIFFERENT'; diff += 1
    lines.append(f'{i:02x} {name:28s} ref ARG: {args or "-":8s} ours: {spec or "-":10s} -> {flag}')
print('\n'.join(lines)); print(f'agree {agree}, different {diff}')

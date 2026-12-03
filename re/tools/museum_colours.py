#!/usr/bin/env python3
"""Small immediates that differ between matched functions of SHADOW.EXE and MUSEUM.EXE (colour numbers, mostly).
Instructions are aligned on their skeleton, then compared operand by operand. Output: museum/constants.txt."""
import json, re, struct, difflib
from pathlib import Path
import capstone
RE = Path(__file__).resolve().parents[1]
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)


def load(p):
    d = Path('/Users/gabriel/Desktop/ags/SHADOWCD/' + p).read_bytes(); return d[struct.unpack_from('<H', d, 8)[0] * 16:]


cd, mu = load('SHADOW.EXE'), load('MUSEUM.EXE')
NUM = re.compile(r'0x[0-9a-f]+|\b\d+\b')
out = []
for x in json.load(open(RE / 'museum' / 'match.json')):
    if x['tier'] != 'game' or x['ratio'] < .8: continue
    s, o = x['cd'].split(':'); o = (int(s, 16) - 0x1000) * 16 + int(o, 16)
    a = list(md.disasm(cd[o:o + x['size']], 0)); b = list(md.disasm(mu[x['museum']:x['museum'] + x['size'] + 40], 0))
    key = lambda i: i.mnemonic + ' ' + NUM.sub('N', i.op_str)
    d = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [key(i) for i in a], [key(i) for i in b], autojunk=False).get_opcodes():
        if tag != 'equal': continue
        for i, j in zip(a[i1:i2], b[j1:j2]):
            if i.mnemonic not in ('mov', 'push', 'cmp', 'add', 'sub') or '[' in i.op_str.split(',')[-1] or ',' not in i.op_str: continue
            u, v = i.op_str.split(', ')[-1], j.op_str.split(', ')[-1]
            if u != v and NUM.fullmatch(u) and max(int(u, 0), int(v, 0)) < 0x100: d.append('%x: %s | %s' % (i.address, i.op_str, v))
    if d: out.append('%s %s (museum %04x:%04x, ratio %s)\n    %s' % (x['cd'], x['name'], 0x1000 + (x['museum'] >> 4), x['museum'] & 15, x['ratio'], '\n    '.join(d)))
(RE / 'museum' / 'constants.txt').write_text('\n'.join(out) + '\n')
print('\n'.join(out))

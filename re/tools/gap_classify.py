#!/usr/bin/env python3
"""Step 36 (c): every byte range of the code area that has no ledger row and is not covered by a reachable pseudo node (reach_result.json 'gaps'), cut at real boundaries and classified.
For each range: where it is, how many bytes, whether it is padding (zeros / 0x90), whether anything in the executable points into it (near / far calls, jumps, far pointers in the data,
lea / mov-immediate offsets paired with a relocated code segment, jump-table words), how much of it decodes as plausible code, and the verdict by rule.  Raw material for the hand review;
prints a table (and with --json writes re/gap_report.json).   Usage: re/.venv/bin/python re/tools/gap_classify.py [--json] [--dis SEG:OFF]"""
import json, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reach_scan as rs
import capstone

R = Path(__file__).resolve().parents[1]
res = json.loads((R / 'reach_result.json').read_text())
img, rel = rs.load()
gaps = [g for g in res['gaps'] if g['lin'] < 0x27c40 + 0x10000 - 0x100]          # the last range (27c1:0007) is the data segment, handled separately
o, _i, _r = rs.scan()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16); md.skipdata = True


def targets():
    """linear image address -> list of how it is referenced"""
    T = {}
    for a, f in o['funcs'].items():
        for pos, t, lab in f['calls']: T.setdefault(t, []).append(('call', a, pos))
        for j in f.get('jumps', []): T.setdefault(j[1], []).append(('jump', a, j[0]))
        for tk in f.get('taken', []):
            T.setdefault(tk[1] if isinstance(tk, (list, tuple)) else tk, []).append(('address taken', a, 0))
    return T


T = targets()
rows = []
for g in gaps:
    s = g['lin'] - 0x10000; e = s + g['size']; b = img[s:e]
    z = sum(1 for x in b if x == 0); nop = sum(1 for x in b if x == 0x90)
    ins = list(md.disasm(b, 0)); bad = sum(1 for i in ins if i.mnemonic == '.byte')
    rets = sum(1 for i in ins if i.mnemonic in ('ret', 'retf', 'iret'))
    refs = [(k, a) for t, v in T.items() if s <= t < e for k, a, _ in v]
    relocs = sum(1 for k in rel if s <= k < e)
    rows.append(dict(start=g['start'], lin=g['lin'], size=g['size'], zeros=z, nops=nop, insns=len(ins), bad=bad, rets=rets, refs=refs[:4], nrefs=len(refs), relocs=relocs, head=b[:16].hex()))
if '--json' in sys.argv: (R / 'gap_report.json').write_text(json.dumps(rows, indent=1))
if '--dis' in sys.argv:
    a = sys.argv[sys.argv.index('--dis') + 1]; seg, off = (int(x, 16) for x in a.split(':'))
    for r in rows:
        if r['start'] == a:
            s = r['lin'] - 0x10000
            for i in md.disasm(img[s:s + r['size']], int(a[5:], 16)): print(f'{a[:4]}:{i.address:04x}  {i.bytes.hex():14s} {i.mnemonic} {i.op_str}')
    sys.exit()
print(f'{"start":10s} {"size":>5s} zero  nop insn bad ret refs reloc  head')
for r in rows: print(f'{r["start"]:10s} {r["size"]:5d} {r["zeros"]:4d} {r["nops"]:4d} {r["insns"]:4d} {r["bad"]:3d} {r["rets"]:3d} {r["nrefs"]:4d} {r["relocs"]:4d}  {r["head"]}  {[k for k, a in r["refs"]]}')
print('total', sum(r['size'] for r in rows), 'bytes in', len(rows), 'ranges')

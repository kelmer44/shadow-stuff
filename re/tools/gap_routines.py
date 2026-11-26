#!/usr/bin/env python3
"""Step 36 (c): find the routines inside the ranges of the code area that have no ledger row (tools/gap_classify.py) and say which of them reachable code calls.
Method: (1) in every range, entry candidates are the range start (after a leading RETF / RET), the byte after every RET/RETF/IRET, and every `push bp; mov bp,sp` (55 8B EC);
a candidate is kept as a routine when the bytes from it decode cleanly up to a RET/RETF/IRET/JMP-away.  (2) Raw reference scan of the code area (linear addresses): near call, far call
(relocated segment), near / short / far jump, and far pointers stored in the data segment; a reference counts when it comes from a ledger function that reach_result.json says is reachable or from an
already reachable gap routine (fixpoint).  (3) Report: routines with a reference from reachable code = reachable, otherwise 'no reference found'.
Usage: re/.venv/bin/python re/tools/gap_routines.py [--json]   (writes re/gap_routines.json)"""
import json, re, struct, sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reach_scan as rs
import capstone

R = Path(__file__).resolve().parents[1]
res = json.loads((R / 'reach_result.json').read_text())
img, rel = rs.load()
rows = rs.ledger()
CODE_END = 0x17c40
gaps = [g for g in res['gaps'] if g['lin'] - 0x10000 + g['size'] <= CODE_END + 0x1000 and g['start'] != '27c1:0007']
reach = set(res['all_reachable'])
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16); md.skipdata = True; md.detail = True
lin = lambda a: int(a[:4], 16) * 16 + int(a[5:], 16) - 0x10000

# ---------- ledger function extents (stretched over a following gap if the row ends exactly where a gap starts: a function and its tail)
fn = sorted((lin(r['addr']), lin(r['addr']) + max(r['size_bytes'], 1), r['addr']) for r in rows)
gap_iv = [(g['lin'] - 0x10000, g['lin'] - 0x10000 + g['size']) for g in gaps]


def decode_ok(s, e):
    """True if linear decode from s stays clean until a terminator inside [s, e); returns (ok, end)"""
    p = s
    while p < e:
        ins = list(md.disasm(img[p:min(p + 16, e + 8)], p, 1))
        if not ins or ins[0].mnemonic == '.byte': return False, p
        i = ins[0]; p += i.size
        if i.mnemonic in ('ret', 'retf', 'iret') or (i.mnemonic == 'jmp' and i.op_str.startswith('0x') and not (s <= int(i.op_str, 16) < p)): return True, p
    return False, p


routines = []
for (a, b) in gap_iv:
    cand = {a}
    for p in range(a, b):
        if img[p] in (0xC3, 0xCB, 0xCF, 0xC2, 0xCA) and p + 1 < b: cand.add(p + 1)
        if img[p:p + 3] == b'\x55\x8b\xec': cand.add(p)
    for c in sorted(cand):
        while c < b and img[c] == 0: c += 1                    # skip zero padding
        if c >= b: continue
        ok, end = decode_ok(c, b)
        if ok and end - c >= 2: routines.append(dict(lin=c, end=end, gap=(a, b)))
# merge routines that start inside another routine's extent
routines.sort(key=lambda r: r['lin']); keep = []
for r in routines:
    if keep and r['lin'] < keep[-1]['end']: continue
    keep.append(r)
routines = keep

# ---------- raw references
def refs_from(s, e):
    out = []
    p = s
    while p < e:
        i = list(md.disasm(img[p:p + 16], p, 1))
        if not i or i[0].mnemonic == '.byte': p += 1; continue
        i = i[0]; m = i.mnemonic
        if m in ('call', 'jmp') and i.op_str.startswith('0x'): out.append(int(i.op_str, 16))
        elif m in ('jcxz',) or (m.startswith('j') and i.op_str.startswith('0x')): out.append(int(i.op_str, 16))
        elif m in ('lcall', 'ljmp'):
            mm = re.fullmatch(r'(0x[0-9a-f]+), (0x[0-9a-f]+)', i.op_str)
            if mm: out.append((int(mm.group(1), 16) + 0x1000) * 16 + int(mm.group(2), 16) - 0x10000)   # far call with an immediate address (a pointer through memory is an indirect call: Step 35 resolved those)
        p += i.size
    return out


fext = {}
for s, e, a in fn:
    fext[a] = (s, e)
for r in routines: fext['gap:%05x' % (r['lin'] + 0x10000)] = (r['lin'], r['end'])
edges = collections.defaultdict(set)
for k, (s, e) in fext.items():
    for t in refs_from(s, e): edges[k].add(t)
datacells = []
for loc in rel:
    if loc >= CODE_END and loc + 2 <= len(img):
        pass
# far pointers in the data segment: (offset word, segment word) pairs
far = set()
for loc, v in rel.items():
    if loc >= CODE_END:
        off = struct.unpack_from('<H', img, loc - 2)[0]; far.add(((v + 0x1000) * 16 + off - 0x10000, loc))
def where(t):
    for k, (s, e) in fext.items():
        if s <= t < e: return k
    return None
reachable = set(a for a in reach)
# the Step 35 pseudo nodes / hooks are reachable too
for n, p in res['pseudo'].items():
    if p['reachable']: reachable.add(('pseudo', n))
import glob
cov_blocks = set()
for f_ in glob.glob(str(R / 'reach_cov' / '*.json')): cov_blocks |= set(json.load(open(f_))['blocks'])      # blocks executed inside the verified harnesses (Step 35 coverage)
known_hooks = [(rs.fkey(u[0]), u[0]) for u in res['unlisted']] + [(p_['start'] - 0x10000, n_) for n_, p_ in res['pseudo'].items() if p_['reachable']]
changed = True; reach_by = {}
for r in routines:
    k = 'gap:%05x' % (r['lin'] + 0x10000)
    if any(r['lin'] <= b - 0x10000 < r['end'] for b in cov_blocks): reachable.add(k); reach_by[k] = 'executed inside a verified test (part of a function whose ledger size is too small)'
    for l_, n_ in known_hooks:
        if r['lin'] <= l_ < r['end']: reachable.add(k); reach_by[k] = f'hook / table target {n_}'
for t, loc in far:
    k = where(t)
    if k and k.startswith('gap:'): reach_by.setdefault(k, 'far pointer in the data at image+%x' % loc)
while changed:
    changed = False
    for k in list(edges):
        if k in reachable or (k.startswith('gap:') and k in reachable): 
            for t in edges[k]:
                d = where(t)
                if d and d.startswith('gap:') and d not in reachable and d != k: reachable.add(d); reach_by[d] = f'{k} -> {hex(t + 0x10000)}'; changed = True
    for k in list(reach_by):
        if k not in reachable and k.startswith('gap:') and 'far pointer' in reach_by[k]: reachable.add(k); changed = True
out = []
for r in routines:
    k = 'gap:%05x' % (r['lin'] + 0x10000); L = r['lin'] + 0x10000
    out.append(dict(addr=f'{L >> 4:04x}:{L & 15:04x}', lin=L, size=r['end'] - r['lin'], key=k, reachable=k in reachable, via=reach_by.get(k, ''), refs_to_it=[x for x in (a_ for a_, e_ in edges.items() if any(r['lin'] <= t < r['end'] for t in e_))][:6]))
if '--json' in sys.argv: (R / 'gap_routines.json').write_text(json.dumps(out, indent=1))
for o in out: print(o['addr'], o['size'], 'REACHABLE via ' + o['via'] if o['reachable'] else 'no reference from reachable code', o['refs_to_it'])
print(len(out), 'routines;', sum(1 for o in out if o['reachable']), 'reachable;', sum(o['size'] for o in out), 'bytes')

# ---------- (4) cross-check: does any gap routine call a function that Step 35 called dead?  (the ledger size of a function can be smaller than its real code, so its calls into / from the unrecorded tail were not scanned)
dead = {a for a, v in res['funcs'].items() if not v['reachable']}
flin = {lin(r['addr']): r['addr'] for r in rows}
if '--cross' in sys.argv:
    for o in out:
        k = o['key']; s, e = fext[k]
        for t in edges[k]:
            if t in flin and flin[t] in dead: print('gap routine', o['addr'], 'calls', flin[t], 'which Step 35 listed as dead', '(the gap routine is itself ' + ('reachable' if o['reachable'] else 'unreferenced') + ')')

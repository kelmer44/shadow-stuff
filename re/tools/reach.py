#!/usr/bin/env python3
"""Step 35: reachability of every function of SHADOW.EXE from the program entry, with every indirect site resolved or listed as unknown.
Stage 1 (reach_scan.py) scans the executable itself (our own edges, compared with the Ghidra edges in ledger.json).  This stage adds the
resolution of indirect calls/jumps, builds the graph, runs the search and classifies the 272 functions that were still 'untouched' or only
'understood'.  Writes re/reach_result.json (all facts) and prints a summary; re/tools/reach_report.py writes re/REACHABILITY.md from it.
Addresses are LINEAR (seg*16+off-0x10000) inside, shown as seg:off of the ledger row.
Run: re/.venv/bin/python re/tools/reach.py"""
import json, struct, sys, bisect, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reach_scan as rs

R = Path(__file__).resolve().parents[1]
o, img, rel = rs.scan()
rows = rs.ledger()
_b = R / 'ledger_before_step35.json'
START = {r['addr']: r['status'] for r in (json.loads(_b.read_text()) if _b.exists() else rows)}      # statuses at the start of Step 35 (this analysis is about those)
rowby = {r['addr']: r for r in rows}
F = o['funcs']
flin = {int(k): v for k, v in o['flin'].items()}          # linear start -> canonical addr
starts = sorted(flin)
body = {a: (F[a]['start'], F[a]['end']) for a in F}
W = lambda seg, off: struct.unpack_from('<H', img, rs.lin(seg, off))[0]
DW = lambda off: struct.unpack_from('<H', img, rs.DS_LIN + off)[0]


def containing(l):
    """function whose body holds linear address l (exact start preferred)"""
    if l in flin: return flin[l]
    i = bisect.bisect_right(starts, l) - 1
    if i < 0: return None
    a = flin[starts[i]]
    s, e = body[a]
    return a if s <= l < max(e, s + rowby[a]['size_bytes']) else None


edges = collections.defaultdict(list)          # src addr -> [(dst addr, kind, evidence)]
unknown_targets = []                           # direct calls/jumps to an address that is not inside any function


def add(src, dst, kind, ev):
    if src != dst and not any(d == dst and k == kind for d, k, e in edges[src]): edges[src].append((dst, kind, ev))


# ---- 1. direct edges from our own scan (calls, tail jumps) --------------------------------------------------------------------
for a, f in F.items():
    for pos, t, lab in f['calls']:
        d = containing(t)
        if d is None: continue
        add(a, d, 'call', f'{pos + 0x10000:05x}')
    for pos, t in f['jumps']:
        d = containing(t)
        if d is None: continue          # a jump just past the Ghidra body end: the body is longer than size_bytes (same function)
        if d != a: add(a, d, 'tail-jump', f'{pos + 0x10000:05x}')
# ---- 1b. code that has no ledger row (a call or a table row lands on it): pseudo nodes 'seg:off*', scanned like a function ------------------------
scan_range = o['scan_range']
pseudo = {}                                           # label -> row-like dict


def ensure_pseudo(seg, off, src=None):
    global starts
    t = rs.lin(seg, off)
    if t in flin: return flin[t]
    d = containing(t)
    if d is not None: return d
    nxt = [x for x in starts if x > t] + [p['start'] for p in pseudo.values() if p['start'] > t]
    e = min(min(nxt) if nxt else t + 0x800, t + 0x800)
    name = f'{seg:04x}:{off:04x}*'
    pseudo[name] = dict(addr=name, seg=f'{seg:04x}', off=f'{off:04x}', start=t, size_bytes=e - t, status='no-row', name='', tier='unlisted', callers=[], callees=[], spills_into=[], notes='', first_called_from=src, indirect_calls=0)
    F[name] = scan_range(name, seg, off, t, e)
    flin[t] = name; starts = sorted(flin); body[name] = (t, e); rowby[name] = pseudo[name]
    return name


def expand():
    """create pseudo nodes for every direct call target that no function contains, until nothing new appears; add the edges of every pseudo node"""
    changed = True
    while changed:
        changed = False
        for a in list(F):
            for pos, t, lab in F[a]['calls']:
                if containing(t) is None and 0 <= t < 0x17c40:
                    ensure_pseudo(int(lab[:4], 16), int(lab[5:], 16), a); changed = True
    for a in list(F):
        for pos, t, lab in F[a]['calls']:
            d = containing(t)
            if d and d != a: add(a, d, 'call', f'{pos + 0x10000:05x}')
        for pos, t in F[a]['jumps']:
            d = containing(t)
            if d and d != a: add(a, d, 'tail-jump', f'{pos + 0x10000:05x}')


expand()
# ledger edges that our scan did not see (kept: the union is the safer graph)
ledger_only = 0
for r in rows:
    seen = {d for d, k, e in edges[r['addr']]}
    for c in r['callees']:
        d = containing(rs.fkey(c)) or c
        if d not in seen and d != r['addr']:
            add(r['addr'], d, 'ledger', 'Ghidra edge'); ledger_only += 1

# ---- 2. switch tables (jmp word ptr cs:[bx+X]) ---------------------------------------------------------------------------------
sw_sites = []
for a, f in F.items():
    seg = int(rowby[a]['seg'], 16)
    for s_ in f['indirect']:
        if s_['kind'] == 'jmp near' and 'cs:[bx +' in s_['text']:
            X = int(s_['text'].split('+')[1].strip(' ]'), 16)
            n = None
            for p in reversed(s_['prev']):
                if p.startswith('cmp ') and ', 0x' in p or p.startswith('cmp ') and p.split(', ')[-1].isdigit():
                    try: n = int(p.split(', ')[-1], 0) + 1
                    except ValueError: pass
                    break
            if not n:                                         # no usable cmp nearby: read words while they point into the function (or just past its end)
                base = rs.lin(seg, 0); lo, hi = body[a][0] - base, body[a][1] - base + 0x100
                n = 0
                while n < 128 and lo <= W(seg, X + 2 * n) < hi: n += 1
            tg = [W(seg, X + 2 * i) for i in range(n)]
            inside = [t for t in tg if body[a][0] <= rs.lin(seg, t) < body[a][1]]
            out = []
            for t in set(tg):
                d = containing(rs.lin(seg, t))
                if d and d != a: out.append((t, d)); add(a, d, 'switch', f'{rs.lin(seg, t) + 0x10000:05x}')
            sw_sites.append(dict(site=a, pos=hex(s_['pos'] + 0x10000), table=f'{seg:04x}:{X:04x}', entries=n, inside=len(inside), leaves_body=[(hex(t), d) for t, d in out]))

# ---- 3. the other indirect sites: how each is resolved --------------------------------------------------------------------------
# every entry: (function, linear position of the instruction, how resolved, targets as addresses, evidence)
indirect_report = []


def target(seg, off):
    t = rs.lin(seg, off)
    d = containing(t)
    if d is None and 0 <= t < 0x17c40 and off != 0 and seg >= 0x1000: d = ensure_pseudo(seg, off)
    return d


def cells(base, n, step=4):
    out = []
    for i in range(n):
        o_, s_ = DW(base + step * i), DW(base + step * i + 2)
        out.append(((s_ + 0x1000) & 0xFFFF, o_))
    return out


def rec(fa, pos, how, targets, ev, resolved=True):
    nones = sum(1 for t in targets if t is None)
    targets = [t for t in targets if t is not None]
    if nones: ev += f' ({nones} entries point at no ledger function)'
    indirect_report.append(dict(func=fa, pos=f'{pos + 0x10000:05x}', how=how, targets=sorted(set(targets)), evidence=ev, resolved=resolved))
    for t in targets:
        kind = {'ds-near': 'ds-pointer', 'cs-table': 'cs-table'}.get(how.split(':')[0], how.split(':')[0])
        add(fa, t, kind, how)


ind = {}
for a, f in F.items():
    for s_ in f['indirect']: ind[s_['pos']] = (a, s_)
by_pos = lambda p: ind[p]


def site(fa, text):
    return [s_ for s_ in F[fa]['indirect'] if text in s_['text']]


# 3a. Borland start-up vectors (call near through DS:5d7a / 5d7c / 5d7e; filled in the data image with offsets in segment 1000)
for fa, cell in (('1000:0000', 0x5d7a), ('1000:010d', 0x5d7c), ('1000:0000', 0x5d7e)):
    s_ = [x for x in F[fa]['indirect'] if f'[{cell:#x}]' in x['text']][0]
    t = target(0x1000, DW(cell))
    rec(fa, s_['pos'], 'ds-near:startup-vector', [t], f'DS:{cell:04x} holds near offset {DW(cell):04x} in segment 1000 (initialised data; no code writes it: no store to that address anywhere)')
# 3b. exit-vector cells and atexit table (25a4:0046 = 25a8:0006, 15d7:003f)
for fa, txt in (('15d7:003f', '0x5ae0'), ('25a4:0046', '0x5ae0'), ('25a4:0046', '0x5ae4'), ('25a4:0046', '0x5ae8')):
    fa2 = fa if fa in F else '25a4:0046'
for fa in F:
    for s_ in F[fa]['indirect']:
        if s_['kind'] == 'call far' and s_['text'].startswith('lcall [0x5ae'):
            cell = int(s_['text'].split('[')[1].strip(']'), 16)
            seg, off = (DW(cell + 2) + 0x1000) & 0xFFFF, DW(cell)
            rec(fa, s_['pos'], 'ds-far:exit-vector', [target(seg, off)], f'DS:{cell:04x} initialised to {seg:04x}:{off:04x} (a bare RETF); only readers, no writer anywhere')
        if s_['kind'] == 'call far' and 'bx + 0x6306' in s_['text']:
            rec(fa, s_['pos'], 'ds-far:atexit-table', [], 'table DS:6306 is BSS (zero); filled only by atexit(), which no game code calls (no code pushes a far function pointer as its argument); count DS:5aee starts at 0')
# 3c. script table and native-call table
tbl = cells(0x43b8, 104)
for fa in ('18dd:2489',):
    s_ = site(fa, '0x43b8')[0]
    rec(fa, s_['pos'], 'ds-far:script-handler-table', [target(*c) for c in tbl], 'DS:43B8, 104 initialised far pointers (relocated): the 104 command slots (Step 26/33)')
s_ = site('18dd:0b4f', '0x4554')[0]
rec('18dd:0b4f', s_['pos'], 'ds-far:native-call-table', [target(*c) for c in cells(0x4554, 4)], 'DS:4554, 4 initialised far pointers (the first is also script slot 0x67)')
# 3d. shape / bitmap type tables in the code segments
s_ = [x for x in F['207c:0483']['indirect']][0]
for fa in ('207c:0483', '207c:050b', '207c:059f', '207c:06ad'):
    s_ = F[fa]['indirect'][0]
    tg = [target(0x207c, W(0x207c, 0x15 + 2 * i)) for i in range(11)]
    rec(fa, s_['pos'], 'cs-table:shape-handlers', tg, '207c:0015, 11 near entries (types 0..10), checked in Step 17-23')
for fa in ('210c:0678', '210c:06e3'):
    s_ = F[fa]['indirect'][0]
    tg = [target(0x210c, W(0x210c, 0x578 + 2 * i)) for i in range(128)]
    rec(fa, s_['pos'], 'cs-table:type10-handlers', tg, '210c:0578..0677, 128 near entries (index = (bl & 0xC0) | patched mask 0x12/0x3C: the code patches its own OR-immediate, so every row of the table can be used; Step 18)')
# 3e. 256f:0091 printf-like with letters B..W
s_ = F['256f:0091']['indirect'][0]
tg = [target(0x256f, DW(0x5a44 + 2 * i)) for i in range(22)]
rec('256f:0091', s_['pos'], 'ds-near:letter-table', tg, 'DS:5a44, 22 near offsets in 256f, one per letter B..W after a % sign (initialised data)')
# 3f. keyboard ISR key-type table 223e:01c4 (targets inside the ISR itself)
s_ = site('223e:01d4', 'di + 0x1c4')[0]
tg = [target(0x223e, W(0x223e, 0x1c4 + 2 * i)) for i in range(5)]
rec('223e:01d4', s_['pos'], 'cs-table:key-type-handlers', tg, '223e:01c4, 5 near entries (key type 0..4), all inside the ISR body (Step 30)')
# 3g. hook lists and hooks held in data
s_ = site('236a:00de', 'cs:[si]')[0]
rec('236a:00de', s_['pos'], 'taken:timer-hook-list', [], 'resolved below from every caller of timer_hook_add (236a:0158 / 016f)')
rec('236a:00de', [x for x in F['236a:00de']['indirect'] if 'cs:[si]' in x['text']][0]['pos'], 'taken:timer-hook-list-targets', ['2282:06e7', '223e:0374', '223e:03e7'],
    'hooks put in the 6-slot list by 2282:04ed (lea ax,[6E7] + CS), 223e:0303 (lea ax,[374]), 223e:0334 (lea ax,[3E7]); 234f:00b3 adds 234f:0108 (no ledger row, see list below)')
s_ = site('236a:00de', '[0x59ac]')[0]
rec('236a:00de', s_['pos'], 'ds-far:per-tick-hook-cell', [], 'DS:59AC/59AE initialised to 236a:0030, a bare RETF with no ledger row (the relocation seen at DS:59AE); no code writes the cell')
s_ = site('2315:0031', '[0x59f8]')[0]
rec('2315:0031', s_['pos'], 'ds-far:file-error-hook', ['1dbc:0490'], 'DS:59F8 starts as 0:0 and is set to 1dbc:0490 by 1062:05ef, 112a:0716 and 168f:0ccd (mov word ptr [59F8],490 / [59FA],0DBC: relocated segment found by the scan)')
for cell, txt in ((0x5a22, 'hook before the copy'), (0x5a26, 'hook after the copy')):
    s_ = site('2546:0109', f'[{cell:#x}]')[0]
    rec('2546:0109', s_['pos'], 'ds-far:cursor-hook', ['2282:0530' if cell == 0x5a22 else '2282:0543'], f'DS:{cell:04x} ({txt}) is set to 2546:0005 (a bare RETF, no ledger row) by 2546:0006 and then to 2282:0530 / 0543 by 2282:04ed')
# 3h. runtime-built thunks
for fa, t in (('278e:0043', 'bp - 0xe'), ('27a5:0005', 'bp - 0x12')):
    s_ = site(fa, t)[0]
    rec(fa, s_['pos'], 'stack-thunk', [], 'calls code assembled on the stack (55/cd NN/cb...): an INT NN stub (Borland intr/int86x); no program function is called')
s_ = site('26e0:0060', 'bp + 0x12')[0]
rec('26e0:0060', s_['pos'], 'param-pointer', [], 'far pointer passed to the printf engine (callback that writes the formatted piece); resolved from its callers below')
# 3i. far jump chains in the ISRs: ljmp cs:[0x10e] (old INT 9) and ljmp cs:[0x10] (old INT 8)
for fa, txt in (('223e:01d4', 'cs:[0x10e]'), ('236a:00de', 'cs:[0x10]')):
    s_ = site(fa, txt)[0]
    rec(fa, s_['pos'], 'bios-chain', [], 'jumps to the previous interrupt vector saved at install time (BIOS or DOS handler, not program code)')

# 3j. function addresses taken in code (relocated segment) or through CS: installers become the sources of an edge to the handler
taken_edges = []
for a, f in F.items():
    for l, t, txt in f['taken']:
        d = flin.get(t)
        add(a, d, 'taken', txt); taken_edges.append((a, d, 'reloc segment + offset', txt))
    for l, t, isf, txt in f['taken_cs']:
        if isf and not txt.startswith(('mov ax, ', 'mov ah', 'mov al', 'mov cx', 'mov bx', 'mov dx, 0x')) or txt.startswith('lea ax, [') and isf:
            d = flin.get(t)
            if d and (txt.startswith('lea') or txt.startswith('mov dx')):
                add(a, d, 'taken-cs', txt); taken_edges.append((a, d, 'offset + CS', txt))
# hooks that are not function rows in the ledger (found by reading the installers; see the text of REACHABILITY.md)
unlisted_handlers = [
    ('230e:004b', 'INT 08h chain hook (frames-per-second counter, decrements DS:59A8)', '230e:0004', 'mov dx,4Bh after mov ax,2508h: installs it with INT 21h'),
    ('234f:0108', 'timer hook: music driver tick (xor ax,ax; int F0h)', '234f:00b3', 'lea ax,[108h] pushed with CS to timer_hook_add_b'),
    ('2546:00b7', 'INT 24h critical-error handler (returns failure to DOS)', '2546:0006', 'lea ax,[0b7h] stored at 0:0090'),
    ('2546:0005', 'default cursor hook (a bare RETF), replaced by 2282:04ed', '2546:0006', 'lea ax,[5] stored in DS:5A22 / 5A26'),
    ('236a:0030', 'default per-tick hook (a bare RETF) in DS:59AC', '-', 'initialised data'),
]

expand()

# ---- 4. data cells holding far pointers: the function that uses the cell (by displacement) reaches the target ------------------
cell_report = []
dcells = o['datacells']
for c in dcells:
    pass
clusters = []
cur = []
for c in dcells:
    if cur and c['cell'] - cur[-1]['cell'] <= 4: cur.append(c)
    else:
        if cur: clusters.append(cur)
        cur = [c]
if cur: clusters.append(cur)
disps = {a: set(f['mdisps']) for a, f in F.items()}
for cl in clusters:
    lo, hi = cl[0]['cell'], cl[-1]['cell'] + 3
    users = [a for a, d in disps.items() if any(lo <= x <= hi for x in d)]
    cell_report.append(dict(cells=f'DS:{lo:04x}..{hi:04x}', n=len(cl), targets=sorted({c['addr'] for c in cl}), users=users))

# ---- 5. roots, search -------------------------------------------------------------------------------------------------------------
ENTRY = '1000:0000'
no_caller = [r['addr'] for r in rows if not r['callers']]


def bfs(roots, skip_kinds=()):
    prev = {r: None for r in roots}
    q = collections.deque(roots)
    while q:
        u = q.popleft()
        for d, k, ev in edges.get(u, ()):
            if k in skip_kinds or d in prev or d not in rowby: continue
            prev[d] = (u, k, ev); q.append(d)
    return prev


reach = bfs([ENTRY])


def path(a):
    out = []
    while a:
        p = reach[a]
        out.append((a, p[1] if p else 'root'))
        a = p[0] if p else None
    return out[::-1]


# root groups: which ENTRY-independent roots can reach a function (direct graph only: call, tail-jump, switch, ledger)
DIRECT = ('call', 'tail-jump', 'switch', 'ledger')
group_roots = collections.OrderedDict()
group_roots['main program (entry, direct calls)'] = [ENTRY]
for a, d, how, txt in taken_edges: group_roots.setdefault(f'hook/vector installed by {a}', []).append(d)
for e in indirect_report:
    if e['how'].startswith('ds-far:script-handler-table'): group_roots['script command table DS:43B8'] = e['targets']
    if e['how'].startswith('ds-far:native-call-table'): group_roots['script native-call table DS:4554'] = e['targets']
    if e['how'].startswith('cs-table:shape'): group_roots['vector-sprite shape handlers (207c table)'] = e['targets']
    if e['how'].startswith('cs-table:type10'): group_roots['type-10 bitmap handlers (210c table)'] = e['targets']
    if e['how'].startswith('ds-near:letter-table'): group_roots['letter table DS:5a44 (256f:0091)'] = e['targets']
    if e['how'].startswith('ds-near:startup'): group_roots.setdefault('Borland start-up vectors', []).extend(e['targets'])
    if e['how'].startswith('ds-far:exit-vector'): group_roots.setdefault('Borland exit vectors', []).extend(e['targets'])
for cl in cell_report:
    if cl['cells'].startswith('DS:5ae0'): continue
    if cl['n'] > 50: continue
group_of = collections.defaultdict(set)
for g, rts in group_roots.items():
    seen = bfs([x for x in rts if x in rowby], skip_kinds=('taken', 'taken-cs', 'ds-pointer', 'cs-table', 'ds-near', 'ds-far', 'param-pointer', 'stack-thunk'))
    for a in seen: group_of[a].add(g)

# ---- 6. dynamic coverage from the verified harnesses (tools/cov_run.py): which functions ran for real inside them ------------------------------
import glob
cov = {}                                   # harness -> (set of block starts, set of stub addresses)
for fn in sorted(glob.glob(str(R / 'reach_cov' / '*.json'))):
    j = json.load(open(fn)); cov[Path(fn).stem] = (set(j['blocks']), set(j['stubs']))


def exercised(a):
    """harnesses in which function a's entry ran as real code: entry block seen, and the entry was not replaced by a stub in that run or a block inside the body also ran"""
    s, e = body[a]; sz = rowby[a]['size_bytes'] if a in rowby else e - s
    out = []
    for h, (blocks, stubs) in cov.items():
        L = s + 0x10000
        if L not in blocks: continue
        if L in stubs and not any(L < b < L + max(sz, 2) for b in blocks): continue
        out.append(h)
    return out


# runtime / startup classification
RTL_FIRST = 0x25a4
def seg_of(a): return int(a[:4], 16)
def is_runtime(a):
    s = seg_of(a)
    return s >= RTL_FIRST or s == 0x1000

# verified callers
VER = ('emu-compared', 'original-compared')
res = {}
for r in rows:
    a = r['addr']
    if _b.exists() and a not in START: continue                           # rows added after Step 35 (Step 36 gap scan): reported by reach_report.py from gap_routines.json
    s = START.get(a, r['status'])
    if s not in ('untouched', 'understood'): continue
    pr = reach.get(a)
    reachable = a in reach
    callers = [c for c in r['callers']]
    # callers by our scan too
    mycallers = sorted({src for src, lst in edges.items() for d, k, e in lst if d == a and k in ('call', 'tail-jump', 'switch', 'ledger')})
    allcallers = sorted(set(mycallers) | set(callers) - {None})
    res[a] = dict(addr=a, seg=r['seg'], status=s, size=r['size_bytes'], name=r['name'], tier=r['tier'], reachable=reachable,
                  groups=sorted(group_of.get(a, [])), path=path(a) if reachable else None,
                  callers=allcallers, callers_status={c: rowby[c]['status'] if c in rowby else '?' for c in allcallers},
                  callees=sorted({d for d, k, e in edges.get(a, ())}), runtime=is_runtime(a), notes=r['notes'], exercised=exercised(a), now=r['status'])

# ---- 6b. raw scan of the whole image for anything that points at an unreached function (near call / jump, far pointer, far call) ----------------------
unreached = {a for a in rowby if a not in reach}
tgt = {rs.fkey(a) if a in led_addrs else flin_rev[a]: a for a in unreached} if False else {}
for a in unreached:
    r_ = rowby[a]
    tgt[body[a][0]] = a
raw_refs = collections.defaultdict(list)
for p_ in range(0, 0x17c40 - 3):
    if img[p_] in (0xE8, 0xE9):
        t_ = p_ + 3 + struct.unpack_from('<h', img, p_ + 1)[0]
        if t_ in tgt: raw_refs[tgt[t_]].append((p_, 'near call' if img[p_] == 0xE8 else 'near jmp'))
for loc_, v_ in rel.items():
    if loc_ < 2 or loc_ >= 0x17c40 + 0x8000: continue
    t_ = rs.lin((v_ + 0x1000) & 0xFFFF, struct.unpack_from('<H', img, loc_ - 2)[0])
    if t_ in tgt: raw_refs[tgt[t_]].append((loc_ - 2, 'far pointer'))
dead_check = {}
for a in unreached:
    outside = [(p_, k_) for p_, k_ in raw_refs.get(a, []) if (containing(p_) is None or containing(p_) in reach)]
    dead_check[a] = dict(refs=len(raw_refs.get(a, [])), refs_from_reachable_or_unlisted_code=[(hex(p_ + 0x10000), k_, containing(p_)) for p_, k_ in outside])

# ---- 6c. regions of the code area that no ledger row and no reachable pseudo node covers (unlisted code or data) ------------------------------------
iv = sorted([(rs.fkey(r['addr']), rs.fkey(r['addr']) + r['size_bytes']) for r in rows] + [(p_['start'], p_['start'] + p_['size_bytes']) for n_, p_ in pseudo.items() if n_ in reach])
merged = []
for a_, b_ in iv:
    if merged and a_ <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], b_)
    else: merged.append([a_, b_])
gaps = []
for i_ in range(len(merged) - 1):
    ga, gb = merged[i_][1], merged[i_ + 1][0]
    nz = sum(1 for x_ in img[ga:gb] if x_)
    if gb - ga >= 4 and nz >= 4: gaps.append(dict(start=f'{(ga + 0x10000) >> 4:04x}:{(ga + 0x10000) & 15:04x}', lin=ga + 0x10000, size=gb - ga, nonzero=nz))

# ---- 7. class of every untouched / understood function ------------------------------------------------------------------------------------------
G = collections.defaultdict(set)
for a_, l_ in edges.items():
    for d_, k_, e_ in l_: G[a_].add(d_)


def reach_from(root):
    seen = {root}; q = [root]
    while q:
        u = q.pop()
        for w in G.get(u, ()):
            if w not in seen: seen.add(w); q.append(w)
    return seen


PLATFORM_SEGS = {'15d7', '15ef', '1607', '1613', '1617', '1f8c', '1f9e', '2216', '2238', '2307', '230e', '236a', '2569', '239b', '1062'}      # start-up checks, message box, CD / EMS / timer / driver glue
PLATFORM_FUNCS = {'234f:00b3', '234f:0111', '2546:0006', '2546:00cf', '1fb1:0000', '2004:0008', '2004:06db', '168f:0ccd', '168f:0a35', '168f:0263'}
PLAT_ROOTS = {'1062:01c2', '1062:05ef', '168f:0263', '2569:0045', '2569:0003', '15d7:0034', '15d7:003f', '1062:005d', '1062:012b'}      # start-up and shut-down entry points


def reach_from_excl(root, excl):
    seen = {root}; q = [root]
    while q:
        u = q.pop()
        for w in G.get(u, ()):
            if w not in seen and w not in excl: seen.add(w); q.append(w)
    return seen


script_targets = [t for e in indirect_report if e['how'].startswith('ds-far:script-handler-table') or e['how'].startswith('ds-far:native-call-table') for t in e['targets']]
tick_nodes = reach_from_excl('168f:23cf', PLAT_ROOTS)
script_nodes = set().union(*[reach_from_excl(t, PLAT_ROOTS) for t in script_targets])
FLOW = collections.OrderedDict([
    ('per-frame (game tick)', tick_nodes),
    ('script command (through the command tables)', script_nodes),
    ('puzzle minigame', reach_from_excl('14ce:0524', PLAT_ROOTS)),
    ('intro / title screens', reach_from_excl('1617:0103', PLAT_ROOTS)),
    ('main loop only', {'1062:09d4'}),
    ('debug / code-word display', reach_from_excl('256f:0091', PLAT_ROOTS)),
    ('start-up / shut-down / drivers', reach_from('1062:01c2') | reach_from('1062:05ef') | reach_from('168f:0263') | reach_from('2569:0045') | reach_from('15d7:0034') | reach_from('1062:09d4') | PLAT_ROOTS)])
for a, v in res.items():
    if v['runtime']: v['cls'] = 'runtime (Borland start-up / library)' if v['reachable'] else 'runtime, never called'
    elif not v['reachable']: v['cls'] = 'dead code (nothing reaches it)'
    elif v['exercised']: v['cls'] = 'ran for real inside verified tests'
    else:
        fl = next((n for n, st in FLOW.items() if a in st), None)
        if v['seg'] in PLATFORM_SEGS or a in PLATFORM_FUNCS: fl = 'start-up / shut-down / drivers'
        v['cls'] = 'reachable, not yet verified'
        v['flow'] = fl or 'other'
    v.setdefault('flow', '')
    if v['now'] in ('emu-compared', 'original-compared') and v['cls'] == 'reachable, not yet verified': v['cls'] = 'read and run in Step 36' if 'Step 36 emu-compared' in rowby[a]['notes'] else 'read and run in Step 35'

summary = dict(rows=len(rows), untouched=sum(1 for a_ in START if START[a_] == 'untouched'), understood=sum(1 for a_ in START if START[a_] == 'understood'),
               reachable_total=len(reach), unreachable_total=len(rowby) - len(reach), ledger_only_edges=ledger_only,
               unknown_direct_targets=len(unknown_targets))
out = dict(summary=summary, indirect=indirect_report, switches=sw_sites, cells=cell_report, taken=taken_edges, unlisted=unlisted_handlers,
           unknown_targets=unknown_targets, funcs=res, no_caller=no_caller,
           edge_counts=collections.Counter(k for l in edges.values() for _, k, _ in l),
           all_reachable=sorted(reach), dead_check=dead_check, gaps=gaps, pseudo={k: dict(start=v['start'] + 0x10000, size=v['size_bytes'], reachable=k in reach) for k, v in pseudo.items()})
(R / 'reach_result.json').write_text(json.dumps(out, indent=1, default=list))
print(json.dumps(summary))
print(dict(out['edge_counts']))
print('indirect sites resolved (non-switch):', len(indirect_report), 'switch sites:', len(sw_sites))
print('unreached functions overall:', len(rowby) - len(reach))
c = collections.Counter()
for a, v in res.items(): c[(v['status'], v['reachable'], v['runtime'], bool(v['exercised']))] += 1
for k, v in sorted(c.items()): print(k, v)

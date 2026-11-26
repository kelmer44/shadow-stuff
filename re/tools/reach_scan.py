#!/usr/bin/env python3
"""Step 35, stage 1 of the reachability analysis: our own scan of SHADOW.EXE (Capstone, 16-bit) for every kind of edge between functions.
Independent of the Ghidra edges in ledger.json (which are compared at the end).  Everything is in LINEAR image addresses (seg*16+off-0x10000),
because real-mode addresses alias (see re/README.md).

Collected per function (the body is the ledger size, stretched to the next function for the four 'spill' functions):
  calls    near call (E8), far call (9A)           -> direct edges
  jumps    near/short/far jumps that leave the body and land on another function's first byte -> tail jumps
  indirect every FF /2 /3 /4 /5 (call/jmp through register or memory): address text, kind
  taken    a relocated segment word in code (mov ax,SEG / push SEG / mov [..],SEG) that has a function offset of that segment as an
           immediate within 8 instructions: the function's address is taken here (a callback, hook, vector)
  disps    every memory displacement / 16-bit immediate used, to find which data tables the function touches (used by reach.py)
Data side: every relocated word in the data segment whose previous word is an offset that lands on a function = a far function pointer cell.
Output: JSON on stdout (or the python API: scan())."""
import json, struct, sys
from pathlib import Path
import capstone
from capstone.x86_const import *

R = Path(__file__).resolve().parents[1]
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
DS_LIN = 0x17c40            # image offset of DS (segment 27c4)


def lin(seg, off):
    return seg * 16 + off - 0x10000


def load():
    d = open(EXE, 'rb').read()
    sig, last, pages, nrel, hdr, mina, maxa, ss, sp, cks, ip, cs, relo, ov = struct.unpack('<2sHHHHHHHHHHHHH', d[:28])
    img = d[hdr * 16:]
    rel = {}
    for i in range(nrel):
        o, s = struct.unpack('<HH', d[relo + 4 * i:relo + 4 * i + 4])
        loc = s * 16 + o
        rel[loc] = struct.unpack_from('<H', img, loc)[0]       # unrelocated value (segment relative to image start)
    return img, rel


def ledger():
    return json.loads((R / 'ledger.json').read_text())


def fkey(a):
    return lin(int(a[:4], 16), int(a[5:], 16))


def scan():
    img, rel = load()
    rows = ledger()
    byaddr = {r['addr']: r for r in rows}
    flin = {fkey(r['addr']): r['addr'] for r in rows}
    order = sorted(flin)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
    md.detail = True
    out = {'funcs': {}, 'datacells': [], 'rel': {hex(k): v for k, v in rel.items() if k >= DS_LIN}}
    md.skipdata = True
    def scan_range(a, seg, off, s, e):
        F = dict(addr=a, start=s, end=e, calls=[], jumps=[], indirect=[], taken=[], disps=[], mdisps=[], far_calls=[], switch=[])
        ins = [i_ for i_ in md.disasm(img[s:e], off) if i_.mnemonic != '.byte']
        # relocated words inside the body
        relocs_here = {l: v for l, v in rel.items() if s <= l < e}
        for k, i in enumerate(ins):
            lpos = s + (i.address - off)             # linear position of this instruction
            m = i.mnemonic
            b = i.bytes
            if b[0] == 0xE8:                         # near call: target in the same segment label
                t = (i.address + i.size + struct.unpack('<h', b[1:3])[0]) & 0xFFFF
                F['calls'].append((lpos, lin(seg, t), f'{seg:04x}:{t:04x}'))
            elif b[0] == 0x9A:                       # far call, segment word relocated
                o2, s2 = struct.unpack('<HH', b[1:5])
                s2 = (s2 + 0x1000) & 0xFFFF if (lpos + 3) in rel else s2
                F['calls'].append((lpos, lin(s2, o2), f'{s2:04x}:{o2:04x}'))
                F['far_calls'].append(lpos)
            elif b[0] == 0xEA:
                o2, s2 = struct.unpack('<HH', b[1:5])
                s2 = (s2 + 0x1000) & 0xFFFF if (lpos + 3) in rel else s2
                F['jumps'].append((lpos, lin(s2, o2)))
            elif b[0] in (0xE9, 0xEB) or 0x70 <= b[0] <= 0x7F or b[0] in (0xE0, 0xE1, 0xE2, 0xE3):
                if b[0] == 0xE9: t = (i.address + 3 + struct.unpack('<h', b[1:3])[0]) & 0xFFFF
                else: t = (i.address + 2 + struct.unpack('<b', b[1:2])[0]) & 0xFFFF
                tl = lin(seg, t)
                if not (s <= tl < e): F['jumps'].append((lpos, tl))
            else:
                # indirect: FF /2 /3 /4 /5 (with optional segment prefix 26/2e/36/3e)
                j = 1 if b[0] in (0x26, 0x2e, 0x36, 0x3e) else 0
                if b[j] == 0xFF and ((b[j + 1] >> 3) & 7) in (2, 3, 4, 5):
                    reg = (b[j + 1] >> 3) & 7
                    F['indirect'].append(dict(pos=lpos, kind={2: 'call near', 3: 'call far', 4: 'jmp near', 5: 'jmp far'}[reg], text=f'{m} {i.op_str}',
                                              prev=[f'{p.mnemonic} {p.op_str}' for p in ins[max(0, k - 4):k]], k=k))
            # displacements and immediates
            for op in i.operands:
                if op.type == X86_OP_MEM and op.mem.disp:
                    F['disps'].append(op.mem.disp & 0xFFFF); F['mdisps'].append(op.mem.disp & 0xFFFF)
                elif op.type == X86_OP_IMM and i.mnemonic not in ('call', 'jmp') and not m.startswith('j') and m != 'loop':
                    F['disps'].append(op.imm & 0xFFFF)
        # address taken: relocated segment word that is NOT the operand of a far call/jump, plus a nearby offset immediate
        farpos = set(F['far_calls']) | {p for p, _ in F['jumps']}
        for l, v in relocs_here.items():
            if any(l == p + 3 for p in farpos): continue
            S = (v + 0x1000) & 0xFFFF
            if S == 0x27c4: continue
            # find the instruction that holds this word
            idx = None
            for k, i in enumerate(ins):
                lp = s + (i.address - off)
                if lp <= l < lp + i.size: idx = k; break
            if idx is None: continue
            for i in ins[max(0, idx - 8): idx + 9]:
                for op in i.operands:
                    cand = []
                    if op.type == X86_OP_IMM: cand.append(op.imm & 0xFFFF)
                    for c in cand:
                        t = lin(S, c)
                        if t in flin and t != s:
                            F['taken'].append((l, t, f'{ins[idx].mnemonic} {ins[idx].op_str} ... {i.mnemonic} {i.op_str}'))
        # address taken through CS (no relocation): lea/mov/push of an offset that is a function entry of THIS segment, with a CS use nearby
        F['taken_cs'] = []
        for k, i in enumerate(ins):
            lpos = s + (i.address - off)
            cand = None
            for op in i.operands:
                if op.type == X86_OP_IMM and i.mnemonic in ('mov', 'push'): cand = op.imm & 0xFFFF
                elif op.type == X86_OP_MEM and i.mnemonic == 'lea' and op.mem.base == 0 and op.mem.index == 0: cand = op.mem.disp & 0xFFFF
            if cand is None: continue
            t = lin(seg, cand)
            win = ins[max(0, k - 5): k + 6]
            import re as _re
            usescs = any(_re.search(r'(^|[ ,])cs($|,)', w.op_str) and not _re.search(r'cs:\[', w.op_str.split(',')[0] if False else '') or w.mnemonic == 'push' and w.op_str == 'cs' or (w.mnemonic == 'mov' and w.op_str.endswith(', cs')) for w in win)
            if usescs and t != s and 0 <= t < 0x17c40:
                F['taken_cs'].append((lpos, t, t in flin, f'{i.mnemonic} {i.op_str}'))
        return F
    for r in rows:
        a = r['addr']; seg = int(r['seg'], 16); off = int(r['off'], 16)
        s = fkey(a); e = s + r['size_bytes']
        if r['spills_into']:
            nxt = [x for x in order if x > s]
            e = min(max(e, nxt[0] if nxt else e), s + 0x700)
        out['funcs'][a] = scan_range(a, seg, off, s, e)
    out['scan_range'] = scan_range
    out['order'] = order
    # data far-pointer cells
    for loc, v in sorted(rel.items()):
        if loc < DS_LIN or loc - 2 < DS_LIN: continue
        offw = struct.unpack_from('<H', img, loc - 2)[0]
        S = (v + 0x1000) & 0xFFFF
        t = lin(S, offw)
        if t in flin:
            out['datacells'].append(dict(cell=loc - 2 - DS_LIN, target=t, addr=flin[t]))
    out['flin'] = {str(k): v for k, v in flin.items()}
    return out, img, rel


if __name__ == '__main__':
    o, img, rel = scan()

    n_ind = sum(len(f['indirect']) for f in o['funcs'].values())
    print('indirect sites', n_ind, 'taken', sum(len(f['taken']) for f in o['funcs'].values()), 'datacells', len(o['datacells']))

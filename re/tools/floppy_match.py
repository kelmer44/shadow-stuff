#!/usr/bin/env python3
"""Matches the functions of the CD program (re/ledger.json, SHADOWCD/SHADOW.EXE) to the unpacked floppy program (re/floppy/SHADOW.EXE).
Both are Turbo C real-mode programs; the floppy one is a different build, so segments, data offsets and call targets move. A function is therefore
compared by its SKELETON: the instruction list (mnemonic + operands) with every number replaced by N. Two functions with the same skeleton do the same
thing with different constants; a function whose skeleton differs is a real change (or a neighbour changed its length, which flips short / near jumps).
Method: index every offset of the floppy code by the skeleton of its first 12 instructions, look each CD function up, then compare the whole skeleton
with difflib. Ghidra addresses are seg:off with the load segment 0x1000 (image offset = (seg - 0x1000) * 16 + off).
Output: re/floppy_match.json and re/floppy_match.txt.  Usage: re/.venv/bin/python re/tools/floppy_match.py"""
import json, re, struct, sys, difflib, collections
from pathlib import Path
import capstone

RE = Path(__file__).resolve().parents[1]
CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE')
FL = RE / 'floppy' / 'SHADOW.EXE'
NUM = re.compile(r'0x[0-9a-f]+|\b\d+\b')
KEY = 12


def load(p):
    d = p.read_bytes(); h = struct.unpack_from('<14H', d, 0)
    hdr = h[4] * 16
    return d[hdr:], hdr


def skeleton(md, code, off, maxn):
    out = []; pos = off
    for _ in range(maxn):
        ins = next(md.disasm(code[pos:pos + 16], 0, 1), None)
        if ins is None: out.append('??'); pos += 1; continue
        out.append(ins.mnemonic + ' ' + NUM.sub('N', ins.op_str)); pos += ins.size
        if ins.mnemonic in ('ret', 'retf', 'iret') and maxn > 100: break
    return out, pos


def main():
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16); md.detail = False
    cd, _ = load(CD); fl, _ = load(FL)
    L = [r for r in json.load(open(RE / 'ledger.json')) if r.get('size_bytes', 0) >= 8]
    # index of the floppy: first KEY instructions at every offset that looks like a function start is too narrow (far functions start with anything), so index all offsets
    idx = collections.defaultdict(list); idx6 = collections.defaultdict(list)
    for o in range(len(fl)):
        sk, _ = skeleton(md, fl, o, KEY)
        idx['|'.join(sk)].append(o); idx6['|'.join(sk[:6])].append(o)
    res = []
    for r in L:
        seg, off = int(r['seg'], 16), int(r['off'], 16); o = (seg - 0x1000) * 16 + off
        if o < 0 or o + r['size_bytes'] > len(cd): continue
        full, end = skeleton(md, cd, o, 100000) if False else (None, None)
        # CD skeleton over exactly the function's bytes
        sk = []; pos = o; stop = o + r['size_bytes']
        while pos < stop:
            ins = next(md.disasm(cd[pos:pos + 16], 0, 1), None)
            if ins is None: sk.append('??'); pos += 1; continue
            sk.append(ins.mnemonic + ' ' + NUM.sub('N', ins.op_str)); pos += ins.size
        key = '|'.join(sk[:KEY])
        cands = idx.get(key, []) or idx6.get('|'.join(sk[:6]), [])
        best = None
        for c in cands:
            fsk = []; pos = c; stop2 = c + r['size_bytes'] + 64
            while len(fsk) < len(sk) + 8 and pos < len(fl):
                ins = next(md.disasm(fl[pos:pos + 16], 0, 1), None)
                if ins is None: fsk.append('??'); pos += 1; continue
                fsk.append(ins.mnemonic + ' ' + NUM.sub('N', ins.op_str)); pos += ins.size
            ratio = max(difflib.SequenceMatcher(None, sk, fsk[:n], autojunk=False).ratio() for n in (len(sk) - 2, len(sk) - 1, len(sk), len(sk) + 1, len(sk) + 2) if n > 0)
            if best is None or ratio > best[0]: best = (ratio, c, fsk)
        row = dict(cd=r['addr'], name=r.get('name') or r.get('ghidra_name'), size=r['size_bytes'], status=r.get('status'), tier=r.get('tier'), instr=len(sk))
        if best:
            row.update(ratio=round(best[0], 4), floppy_offset=best[1], candidates=len(cands))
        else:
            row.update(ratio=0, floppy_offset=None, candidates=0)
        res.append(row)
    json.dump(res, open(RE / 'floppy_match.json', 'w'), indent=1)
    ident = [x for x in res if x['ratio'] == 1.0]; similar = [x for x in res if 0.6 <= x['ratio'] < 1.0]; none = [x for x in res if x['ratio'] < 0.6]
    lines = [f'CD functions compared {len(res)}: identical skeleton {len(ident)}, similar (>= 0.6) {len(similar)}, no match {len(none)}', '']
    for x in sorted(res, key=lambda x: x['cd']):
        fo = x['floppy_offset']
        fa = '-' if fo is None else '%04x:%04x' % (0x1000 + (fo >> 4), fo & 15)
        lines.append(f"{x['cd']}  {x['ratio']:.3f}  {x['size']:5d}B  floppy {fa} (linear {fo})  cands {x['candidates']}  {x['name']}")
    (RE / 'floppy_match.txt').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines[:3]))


if __name__ == '__main__':
    main()

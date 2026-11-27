#!/usr/bin/env python3
"""Two-way comparison of the CD program and the floppy program, function by function (needs re/floppy_functions.json from tools/floppy_functions.py).
Each function is reduced to its SKELETON (instruction list, numbers replaced by N). A CD function is paired with the floppy function whose skeleton
is most similar (token-set prefilter, then difflib ratio); pairs are made greedily from the best ratio down, each function used once.
Classes: same (ratio 1.0), tweaked (>= 0.9), changed (>= 0.6), then CD-only and floppy-only.
Output: re/floppy_compare_code.json and re/floppy_compare_code.txt.   Usage: re/.venv/bin/python re/tools/floppy_compare_code.py"""
import collections, difflib, json, re, struct
from pathlib import Path
import capstone

RE = Path(__file__).resolve().parents[1]
CD = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'); FL = RE / 'floppy' / 'SHADOW.EXE'
NUM = re.compile(r'0x[0-9a-f]+|\b\d+\b')


def load(p):
    d = p.read_bytes(); h = struct.unpack_from('<14H', d, 0); return d[h[4] * 16:]


def skel(md, img, seg, off, size):
    o = (seg - 0x1000) * 16 + off; out = []; pos = o
    while pos < o + size and pos < len(img):
        ins = next(md.disasm(img[pos:pos + 16], 0, 1), None)
        if ins is None: out.append('??'); pos += 1; continue
        out.append(ins.mnemonic + ' ' + NUM.sub('N', ins.op_str)); pos += ins.size
    return out


def main():
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
    cdi, fli = load(CD), load(FL)
    cdf = [r for r in json.load(open(RE / 'ledger.json')) if r['size_bytes'] >= 4]
    flf = [r for r in json.load(open(RE / 'floppy_functions.json')) if r['size'] >= 4]
    for r in cdf:
        r['sk'] = skel(md, cdi, int(r['seg'], 16), int(r['off'], 16), r['size_bytes'] + 1)   # the ledger size excludes the last byte (the final ret)
    for r in flf:
        s, o = r['addr'].split(':'); r['sk'] = skel(md, fli, int(s, 16), int(o, 16), r['size'])
    for r in cdf + flf: r['bag'] = collections.Counter(r['sk'])
    pairs = []
    for i, a in enumerate(cdf):
        cands = []
        for j, b in enumerate(flf):
            if abs(len(a['sk']) - len(b['sk'])) > max(6, len(a['sk']) // 3): continue
            inter = sum((a['bag'] & b['bag']).values()); union = sum((a['bag'] | b['bag']).values())
            cands.append((inter / union if union else 0, j))
        cands.sort(reverse=True)
        for jac, j in cands[:4]:
            if jac < 0.5: break
            b = flf[j]; ratio = difflib.SequenceMatcher(None, a['sk'], b['sk'], autojunk=False).ratio()
            pairs.append((ratio, i, j))
    pairs.sort(reverse=True)
    usedc, usedf, match = set(), set(), {}
    for ratio, i, j in pairs:
        if ratio < 0.6: break
        if i in usedc or j in usedf: continue
        usedc.add(i); usedf.add(j); match[i] = (j, ratio)
    out = []
    for i, a in enumerate(cdf):
        name = a.get('name') or a.get('ghidra_name')
        row = dict(cd=a['addr'], cd_name=name, tier=a.get('tier'), status=a.get('status'), cd_size=a['size_bytes'], cluster=a.get('cluster'))
        if i in match:
            j, ratio = match[i]; b = flf[j]
            row.update(floppy=b['addr'], floppy_size=b['size'], ratio=round(ratio, 4), cls='same' if ratio == 1 else 'tweaked' if ratio >= .9 else 'changed')
        else:
            row.update(floppy=None, ratio=0, cls='cd-only')
        out.append(row)
    only_f = [dict(floppy=b['addr'], floppy_size=b['size']) for j, b in enumerate(flf) if j not in usedf]
    json.dump(dict(pairs=out, floppy_only=only_f), open(RE / 'floppy_compare_code.json', 'w'), indent=1)
    cnt = collections.Counter((r['tier'], r['cls']) for r in out)
    lines = ['CD functions %d, floppy functions %d (both: >= 4 bytes)' % (len(cdf), len(flf)), '']
    for k, v in sorted(cnt.items(), key=lambda z: (str(z[0][0]), z[0][1])): lines.append('%-10s %-8s %d' % (k[0], k[1], v))
    lines.append('floppy-only %d' % len(only_f)); lines.append('')
    for r in sorted(out, key=lambda r: (r['cls'], r['cd'])):
        lines.append('%-8s %.3f  CD %s %-44s %5dB  floppy %s  [%s/%s]' % (r['cls'], r['ratio'], r['cd'], r['cd_name'], r['cd_size'], r['floppy'] or '-', r['tier'], r['status']))
    lines.append('')
    for f in only_f: lines.append('floppy-only  %s  %dB' % (f['floppy'], f['floppy_size']))
    (RE / 'floppy_compare_code.txt').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines[:3 + len(cnt) + 2]))


if __name__ == '__main__':
    main()

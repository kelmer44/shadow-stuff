#!/usr/bin/env python3
"""Annotate exported assembly: resolve calls to function names/addresses (aliases handled) and string literals.
Usage: python3 -I re/tools/annotate.py 2546:0109 [more addrs...]   -> re/annotated/<seg>_<off>.asm (and printed)"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
rows = {r['addr']: r for r in json.loads((R / 'ledger.json').read_text())}
lin = {int(a[:4], 16) * 16 + int(a[5:], 16): a for a in rows}
img = open('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE', 'rb').read()
img = img[0x1c0 * 16:]; DG = 0x17c4 * 16
def s(off):
    b = img[DG + off:DG + off + 40].split(b'\0')[0]
    return b.decode('latin1') if len(b) >= 3 and all(32 <= c < 127 for c in b) else None
def lab(a):
    r = rows.get(a); return (r['name'] or a) if r else a
for addr in sys.argv[1:]:
    out = []
    for l in (R / 'export' / (addr.replace(':', '_') + '.asm')).read_text().splitlines():
        if not l.strip(): continue
        m = re.search(r'CALLF? 0x([0-9a-f]{4}):([0-9a-f]{4})', l)
        if m:
            t = lin.get(int(m.group(1), 16) * 16 + int(m.group(2), 16)); l = l.rstrip() + f'    ; -> {lab(t) if t else "?"}'
        m = re.search(r'MOV AX,(0x[0-9a-f]{3,4})\s*$', l)
        if m and s(int(m.group(1), 16)): l = l.rstrip() + f'    ; "{s(int(m.group(1), 16))}"'
        out.append(l)
    (R / 'annotated').mkdir(exist_ok=True)
    (R / 'annotated' / (addr.replace(':', '_') + '.asm')).write_text('\n'.join(out))
    print(f'===== {addr}  {rows[addr]["size_bytes"]} B  callers {len(rows[addr]["callers"])}'); print('\n'.join(out))

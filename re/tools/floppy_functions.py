#!/usr/bin/env python3
"""Reads the function list and function sizes of the program currently open in Ghidra (GhidraMCP HTTP server on 127.0.0.1:8089, read-only GET calls) and
writes re/floppy_functions.json: [{addr, name, size}]. Used for the FLOPPY program (re/floppy/SHADOW.EXE); check the segment list first
(floppy: CODE_1 starts at 1052:000d, the CD at 1062:0001)."""
import json, re, sys, urllib.request
from pathlib import Path
B = 'http://127.0.0.1:8089/'
def get(p): return urllib.request.urlopen(B + p, timeout=30).read().decode('latin-1')
seg = get('segments?offset=0&limit=3')
if '1052:000d' not in seg: sys.exit('the open Ghidra program is not the floppy one:\n' + seg)
rows = []
for line in get('list_functions').splitlines():
    m = re.match(r'(.+) at ([0-9a-f]{4}):([0-9a-f]{4})$', line.strip())
    if not m: continue
    addr = '%s:%s' % (m.group(2), m.group(3))
    body = get('get_function_by_address?address=' + addr)
    b = re.search(r'Body: ([0-9a-f]{4}):([0-9a-f]{4}) - ([0-9a-f]{4}):([0-9a-f]{4})', body)
    size = (int(b.group(4), 16) - int(b.group(2), 16) + 1) if b and b.group(1) == b.group(3) else 0
    rows.append(dict(addr=addr, name=m.group(1), size=size))
json.dump(rows, open(Path(__file__).resolve().parents[1] / 'floppy_functions.json', 'w'), indent=1)
print(len(rows), 'functions;', sum(1 for r in rows if r['size'] == 0), 'without a size')

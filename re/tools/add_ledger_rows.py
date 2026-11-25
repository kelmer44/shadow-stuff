#!/usr/bin/env python3
"""Add ledger rows for routines Ghidra has no function for (interrupt handlers and timer hooks reached only through vectors / hook tables).
The definitions are kept in re/ledger_extra.json (read by build_ledger.py, so a rebuild keeps them); this script writes them into ledger.json too.
Afterwards set name / status / notes with tools/mark.py as for any other row.
Usage: python3 re/tools/add_ledger_rows.py 223e:01d4:223 223e:0374:13 ...   (addr:size_in_bytes)"""
import json, re, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
ex = json.loads((R / 'ledger_extra.json').read_text()) if (R / 'ledger_extra.json').exists() else []
led = json.loads((R / 'ledger.json').read_text()); have = {r['addr'] for r in led}
for a in sys.argv[1:]:
    ad, sz = a.rsplit(':', 1)
    if not re.fullmatch(r'[0-9a-f]{4}:[0-9a-f]{4}', ad): sys.exit(f'bad address {ad}')
    if ad in have: print('already in the ledger:', ad); continue
    x = {'addr': ad, 'size_bytes': int(sz), 'name': '', 'status': 'untouched', 'engine': '', 'notes': '', 'tier': 'game'}
    ex.append(x)
    led.append(dict(x, seg=ad[:4], off=ad[5:], ghidra_name='(no Ghidra function)', spills_into=[], callers=[], callees=[], unresolved_calls=0, indirect_calls=0, ints=[], depth=0, lines=0, cluster='seg_' + ad[:4]))
    print('added', ad)
(R / 'ledger_extra.json').write_text(json.dumps(sorted({x['addr']: x for x in ex}.values(), key=lambda x: x['addr']), indent=1))
led.sort(key=lambda r: (r['seg'], r['off']))
(R / 'ledger.json').write_text(json.dumps(led, indent=1))
subprocess.run([sys.executable, str(Path(__file__).with_name('make_checklist.py'))], check=True)

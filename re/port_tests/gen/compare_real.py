#!/usr/bin/env python3
"""Weighted comparison for the real-data line measurement (gen_realdraw.py): how many of the game's real line segments does an engine draw differently
from the original?  python3 -I gen/compare_real.py <label> <results file> [...]   (needs build/cases/realline.cases)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portlib import read_lines, CASES

cases = read_lines(CASES / 'realline.cases')
for label, f in zip(sys.argv[1::2], sys.argv[2::2]):
    res = {r['id']: r for r in read_lines(f)}
    bad = tot = badv = 0
    for c in cases:
        w = int(c['weight']); r = res[c['id']]; tot += w
        if r['status'] != 'ok' or int(r['ndiff']) != 0: bad += w; badv += 1
    print(f'{label}: {badv:,} of {len(cases):,} distinct line shapes differ from the original; {bad:,} of {tot:,} real line segments ({100 * bad / tot:.1f} %)')

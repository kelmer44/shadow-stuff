#!/usr/bin/env python3
"""Step 35: wrong models must be caught.  Runs the test script once per MUT value (each MUT = one deliberate fault in a Python model) and records CAUGHT with the test group(s)
that noticed it (lines of the harness output that report 'N different' with N > 0), NOT CAUGHT, ERROR or TIMEOUT.
Usage: re/.venv/bin/python re/tools/mutation_step35.py <script> <first MUT> <last MUT> [harness args...]"""
import os, re, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
script, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rest = sys.argv[4:]
not_caught = 0
for n in range(a, b + 1):
    env = dict(os.environ, MUT=str(n))
    try:
        p = subprocess.run([sys.executable, str(here / script)] + rest, env=env, capture_output=True, text=True, timeout=1800)
    except subprocess.TimeoutExpired:
        print(f'{script} MUT={n}: TIMEOUT (not counted as caught)', flush=True); not_caught += 1; continue
    groups = []
    for l in p.stdout.splitlines():
        m = re.match(r'(.*?): \d+/\d+ identical.*?, (\d+) different', l)
        if m and int(m.group(2)) > 0: groups.append(f'{m.group(1)} ({m.group(2)} differ)')
    if p.returncode != 0 and 'Traceback' in p.stderr: verdict = 'ERROR (crashed, not counted as caught)'; not_caught += 1
    elif p.returncode != 0 and groups: verdict = 'CAUGHT by ' + '; '.join(groups)
    elif p.returncode != 0: verdict = 'CAUGHT (exit status only)'
    else: verdict = 'NOT CAUGHT'; not_caught += 1
    print(f'{script} MUT={n}: {verdict}', flush=True)
print(f'{script}: {b - a + 1 - not_caught} of {b - a + 1} wrong models caught')

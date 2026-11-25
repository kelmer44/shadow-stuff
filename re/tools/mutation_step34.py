#!/usr/bin/env python3
"""Step 34: wrong models must be caught.  Runs the given test script once per MUT value (each MUT = one deliberate fault in the Python model) and records caught / NOT caught.
Usage: re/.venv/bin/python re/tools/mutation_step34.py <script> <first MUT> <last MUT> [rounds] [seed]   (output appended by the caller to re/emu_step34_mutation_result.txt)"""
import os, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
script, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rest = sys.argv[4:]
for n in range(a, b + 1):
    env = dict(os.environ, MUT=str(n))
    try:
        p = subprocess.run([sys.executable, str(here / script)] + rest, env=env, capture_output=True, text=True, timeout=900)
        out = p.stdout.strip().splitlines()
        verdict = 'CAUGHT' if p.returncode != 0 else 'NOT CAUGHT'
        extra = (out[0] if out else '') + ('' if p.returncode == 0 else '')
        if p.returncode != 0 and 'Traceback' in p.stderr: verdict = 'ERROR (crashed, not counted as caught)'
    except subprocess.TimeoutExpired:
        verdict = 'TIMEOUT (not counted as caught)'; extra = ''
    print(f'{script} MUT={n}: {verdict}  {extra}', flush=True)

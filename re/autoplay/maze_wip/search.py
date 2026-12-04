#!/usr/bin/env python3
"""Writes routes/<name>.route from the first set of lines that passes. Deletes nothing.
python3 -I search.py <name> <spec.py>; the spec defines PREFIX and TAIL (lists) and VARIANTS (dict)."""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
name = sys.argv[1]
spec = {}
exec(Path(sys.argv[2]).read_text(), spec)
for label, lines in spec['VARIANTS'].items():
    route = here / 'routes' / f'zz_s_{name}.route'
    route.write_text('\n'.join(spec['PREFIX'] + lines + spec['TAIL'] + ['state', 'quit']) + '\n')
    out = here / f's_{name}'
    run = subprocess.run(['./drive.sh', '-q', '-s', '150', str(route), str(out)], cwd=here, capture_output=True, text=True)
    fail = next((l for l in run.stdout.splitlines() if l.startswith('drive: FAIL')), '')
    print('PASS' if run.returncode == 0 else 'fail', label, fail, flush=True)
    if run.returncode == 0:
        final = here / 'routes' / f'{name}.route'
        final.write_text(route.read_text())
        # make the checkpoint under the final name
        run = subprocess.run(['./drive.sh', '-q', '-s', '150', str(final), str(here / f'f_{name}')], cwd=here,
                             capture_output=True, text=True)
        print('saved', name, run.returncode)
        print('\n'.join(l for l in run.stdout.splitlines() if l.startswith(('state: room', 'state: exit', 'state: actor'))))
        raise SystemExit(run.returncode)
raise SystemExit(1)

#!/usr/bin/env python3
"""NOT a wrong variant: the committed (HEAD) graphics.cpp, i.e. the engine BEFORE the staged / working-tree changes. Used to measure what a change does on real data
(`gen/gen_realdraw.py` + `compare_real.py`), never as a mutation check (run.sh does not list it)."""
import subprocess, sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
head = subprocess.check_output(['git', '-C', str(src.parents[1]), 'show', 'HEAD:engines/comet/graphics.cpp'])
(out / 'graphics.cpp').write_bytes(head)

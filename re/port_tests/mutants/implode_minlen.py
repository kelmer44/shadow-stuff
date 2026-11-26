#!/usr/bin/env python3
"""Mutant 'implode_minlen': minimum match length is 3 for both modes (the literal-tree flag no longer selects 2 or 3). Must fail."""
import sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
t = (src / 'unpack.cpp').read_text()
old = "const int minMatchLen = flags & 4 ? 3 : 2;"
assert t.count(old) == 1, 'engine line not found: the engine changed, update this mutant'
out.mkdir(parents=True, exist_ok=True)
(out / 'unpack.cpp').write_text(t.replace(old, "const int minMatchLen = 3;"))

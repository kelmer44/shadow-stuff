#!/usr/bin/env python3
"""H2 mutant saveui_before: the save / load screen as the engine had it before P097 (the committed comet_gui.cpp / comet_gui.h of the commit before the fix). Used for the 'before' numbers and as a mutation check of kind=saveui / loadui.
Needs a git checkout of the engine at the path of the harness; the file is taken from git HEAD~0 only while the fix is not committed: set SAVEUI_BEFORE_REV to the revision to take (default HEAD)."""
import os, subprocess, sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
rev = os.environ.get('SAVEUI_BEFORE_REV', 'HEAD')
repo = src.parents[1]
out.mkdir(parents=True, exist_ok=True)
(out / 'comet').mkdir(exist_ok=True)                        # the header goes where '#include "comet/comet_gui.h"' finds it first
for f, dest in (('comet_gui.cpp', out / 'comet_gui.cpp'), ('comet_gui.h', out / 'comet' / 'comet_gui.h')):
    dest.write_text(subprocess.check_output(['git', '-C', str(repo), 'show', f'{rev}:engines/comet/{f}'], text=True))

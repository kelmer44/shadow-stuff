#!/usr/bin/env python3
"""Step 35: run one of the existing Unicorn harnesses unchanged and record which basic blocks of SHADOW.EXE it executed.
Usage: re/.venv/bin/python re/tools/cov_hook.py OUT.json harness.py [harness args...]
The harness is started with runpy (as __main__); unicorn.Uc is wrapped so every emulator it creates also gets a block hook on the code
range of the image (linear 0x10000..0x2F300).  Nothing in the harness or its comparison is changed; its exit status is passed on.
OUT.json: {'blocks': sorted linear block start addresses (image offset = value - 0x10000), 'stubs': addresses a harness replaced by a stub}."""
import atexit, json, runpy, sys
from pathlib import Path
import unicorn
from unicorn import UC_HOOK_BLOCK

out = Path(sys.argv[1]); script = sys.argv[2]; sys.argv = sys.argv[2:]
seen = set(); stubs = set()
_orig = unicorn.Uc.__init__


def _init(self, *a, **k):
    _orig(self, *a, **k)
    self.hook_add(UC_HOOK_BLOCK, lambda uc, addr, size, ud: seen.add(addr), None, 0x10000, 0x2F300)


_hook = unicorn.Uc.hook_add


def _hook_add(self, htype, cb, ud=None, begin=1, end=0, *a, **k):
    if htype == unicorn.UC_HOOK_CODE and begin == end and 0x10000 <= begin < 0x2F300: stubs.add(begin)      # single-address code hook = a stub standing in for a routine
    return _hook(self, htype, cb, ud, begin, end, *a, **k)


unicorn.Uc.__init__ = _init
unicorn.Uc.hook_add = _hook_add
atexit.register(lambda: out.write_text(json.dumps({'blocks': sorted(seen), 'stubs': sorted(stubs)})))
sys.path.insert(0, str(Path(script).resolve().parent))
runpy.run_path(script, run_name='__main__')

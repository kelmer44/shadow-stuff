#!/usr/bin/env python3
"""Step 33 shared pieces: environment with scripted return values (shared by the REAL stand-ins and the Python models, so both consume them in the same order),
INT 21h hook (AH=49h free) and helpers to compare a real run with a model run.  Rig = tools/input_rig.py (SHADOW.EXE at 1000 with relocations, SS == DS)."""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
from emu_script import Mem
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *

s16 = lambda v: v - 0x10000 if v & 0x8000 else v
u16 = lambda v: v & 0xFFFF
sx8 = lambda b: b - 256 if b & 0x80 else b          # CBW of AL


class Exited(Exception):
    """the game's exit routine 168f:0263 was reached (stand-in): the run stops there"""


class Env:
    """Scripted return values.  pop(name) gives the next value queued for that stand-in, or a deterministic default.
    The real stand-in and the model both call pop() in the order they reach the call, so a different call order shows as a different value."""
    def __init__(self, rets=None, default=None):
        self.q = {k: list(v) for k, v in (rets or {}).items()}; self.n = {}; self.default = default or {}
    def pop(self, name):
        i = self.n.get(name, 0); self.n[name] = i + 1
        if self.q.get(name): return self.q[name].pop(0)
        if name in self.default: return self.default[name](i)
        return (0x1234 + i, 0x7000 + i)         # (ax, dx): non-zero pair


def new_rig():
    rig = Rig(); rig.unstub_all(); rig.exit_hit = False; rig.freed = []
    def cb(r, uc, n):
        if n == 0x21:
            ax = uc.reg_read(UC_X86_REG_AX); ah = ax >> 8
            if ah == 0x49:
                r.log.append(('free', uc.reg_read(UC_X86_REG_ES)))
                fl = uc.reg_read(UC_X86_REG_EFLAGS); uc.reg_write(UC_X86_REG_EFLAGS, fl & ~1); return
            raise RuntimeError(f'unexpected DOS call ah={ah:#x}')
        raise RuntimeError(f'unexpected int {n:#x}')
    rig.int_cb = cb
    return rig


def stub_ret(env, name, pair=True):
    """stand-in return callback: values come from the Env queue; (ax, dx) pair"""
    def f(r, a):
        v = env.pop(name)
        return v if pair else v[0]
    return f


def real_call(rig, seg, off, args, max_ins=20_000_000):
    """run; return ('ok', ax) | ('exit',) | ('error', repr).  A run that does not terminate is reported as such, never swallowed."""
    try:
        return ('ok', rig.call(seg, off, args, max_ins=max_ins))
    except TimeoutError as e:
        if rig.exit_hit: return ('exit',)
        return ('error', 'TimeoutError: ' + str(e))
    except Exception as e:
        return ('error', type(e).__name__ + ': ' + str(e))


def diff_ds(a, b, limit=8):
    return [(hex(i), a[i], b[i]) for i in range(min(len(a), len(b), 0xF000)) if a[i] != b[i]][:limit]

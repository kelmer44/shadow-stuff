#!/usr/bin/env python3
"""Runs the game's REAL sound-driver wrappers (modules 234f = music, F0h; 1fb1 = samples, F1h; 1d54 = music control) in Unicorn and records the register state
at every INT F0h / INT F1h. Compares with the API table read from the code (contracts/sound.md).
Environment: DS = 27C4; the wrapper flag CS:[0] of 234f is set to 1 ('music driver found') and DS:4664 = 1 ('sample driver found'), or both 0 for the absent case.
The harness answers each INT with AX = 0x1234, DX = 0x5678 so the wrappers' return paths can be seen too.
Usage: re/.venv/bin/python re/tools/emu_sound_api.py"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_puzzle import Puzzle, DS
from unicorn import UC_HOOK_INTR
from unicorn.x86_const import *

EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
SONG = (0x5000, 0x0123)       # far pointer used as 'song' / 'sample' in the calls (segment, offset): arbitrary, only compared

def run(label, seg, off, args, music=True, samples=True, pre=None):
    p = Puzzle(EXE); uc = p.uc; log = []
    uc.mem_write(0x234f0, bytes([1 if music else 0]))                     # 234f:0000 flag
    uc.mem_write(DS * 16 + 0x4664, struct.pack('<H', 1 if samples else 0))  # DS:4664 flag
    if pre: pre(uc)
    def on_int(uc, n, ud):
        r = lambda x: uc.reg_read(x)
        log.append((n, r(UC_X86_REG_AX) >> 8, r(UC_X86_REG_AX) & 255, r(UC_X86_REG_CX), r(UC_X86_REG_DX), r(UC_X86_REG_SI), r(UC_X86_REG_ES)))
        uc.reg_write(UC_X86_REG_AX, 0x1234); uc.reg_write(UC_X86_REG_DX, 0x5678)
    uc.hook_add(UC_HOOK_INTR, on_int)
    p.stubbed = 0
    ax = p.call(seg, off, args)
    dx = uc.reg_read(UC_X86_REG_DX)
    return log, ax, dx

fails = 0
def expect(name, got, want):
    global fails
    def eq(g, w):
        if isinstance(w, list): return isinstance(g, list) and len(g) == len(w) and all(eq(a, b) for a, b in zip(g, w))
        if isinstance(w, tuple): return isinstance(g, tuple) and len(g) == len(w) and all(eq(a, b) for a, b in zip(g, w))
        return w is None or g == w                      # None in the expectation = any value
    ok = eq(got, want)
    if not ok: fails += 1
    print(('ok   ' if ok else 'FAIL ') + name + ('' if ok else f'\n       got  {got}\n       want {want}'))

H = lambda n, ah, al=0, cx=None, dx=None, si=None, es=None: (n, ah, al, cx, dx, si, es)
def match(log, want):
    """log entries are (int, AH, AL, CX, DX, SI, ES); want entries use None as wildcard."""
    if len(log) != len(want): return False
    return all(all(w is None or w == g for g, w in zip(l, wnt)) for l, wnt in zip(log, want))

# --- music wrappers 234f:0005 (command), 0033, 0061 (SFX by number), 0170/019a (load) -------------------------------------------------
log, ax, dx = run('cmd', 0x234f, 0x0005, [7, 3, 0x2000])      # (CX, SI, DX) = (volume 7, mask 3, flags 0x2000)
expect('234f:0005(7,3,0x2000) -> INT F0 AH=0Ah CX=7 SI=3 DX=0x2000, returns the driver DX:AX', (log, ax, dx), ([(0xF0, 0x0A, None, 7, 0x2000, 3, None)], 0x1234, 0x5678))
log, ax, dx = run('cmd-absent', 0x234f, 0x0005, [7, 3, 0x2000], music=False)
expect('234f:0005 with no driver: no INT, returns DX:AX = FFFF:FFFF', (log, ax, dx), ([], 0xFFFF, 0xFFFF))
log, ax, dx = run('0033', 0x234f, 0x0033, [5, 6, 0x100])
expect('234f:0033(5,6,0x100) -> INT F0 AH=0Ch (SFX-track command, same register layout)', (log, ax, dx), ([(0xF0, 0x0C, None, 5, 0x100, 6, None)], 0x1234, 0x5678))
log, ax, dx = run('load', 0x234f, 0x019A, [0, SONG[1], SONG[0]])
expect('234f:019a(_, off, seg) -> INT F0 AH=6 (ES:SI = song, DX = seg) then AH=4', (log, ax, dx), ([(0xF0, 0x06, None, None, SONG[0], SONG[1], SONG[0]), (0xF0, 0x04, None, None, None, None, None)], 0x1234, 0x5678))
log, ax, dx = run('0170', 0x234f, 0x0170, [0, SONG[1], SONG[0]])
expect('234f:0170(_, off, seg) -> INT F0 AH=8 (load SFX bank), stores the far pointer in CS:[1..4]', (log, ax, dx), ([(0xF0, 0x08, None, None, SONG[0], None, None)], 0x1234, 0x5678))
# music control wrappers in 1d54
log, ax, dx = run('1d54:000f', 0x1d54, 0x000F, [90])
expect('1d54:000f(90) set music volume -> INT F0 AH=0Ah CX=90 SI=0 DX=0x2000; DS:2E0E = 90', (log, ax, dx), ([(0xF0, 0x0A, None, 90, 0x2000, 0, None)], 0x1234, 0x5678))
log, ax, dx = run('1d54:002c', 0x1d54, 0x002C, [])
expect('1d54:002c() stop music -> INT F0 AH=0Ah CX=0 SI=0 DX=0x40', (log, ax, dx), ([(0xF0, 0x0A, None, 0, 0x40, 0, None)], 0x1234, 0x5678))
# --- sample wrappers 1fb1 -------------------------------------------------------------------------------------------------------------
log, ax, dx = run('1fb1:0036', 0x1fb1, 0x0036, [SONG[1], SONG[0]])
expect('1fb1:0036(off, seg) play sample once -> INT F1 AH=6 CX=1 ES:SI = sample', (log, ax, dx), ([(0xF1, 0x06, None, 1, None, SONG[1], SONG[0])], 0x1234, 0x5678))
log, ax, dx = run('1fb1:0052', 0x1fb1, 0x0052, [SONG[1], SONG[0], 9])
expect('1fb1:0052(off, seg, n) play sample n times -> INT F1 AH=6 CX=n', (log, ax, dx), ([(0xF1, 0x06, None, 9, None, SONG[1], SONG[0])], 0x1234, 0x5678))
for off, ah, nm in ((0x006E, 0x04, 'driver off (detach, at exit)'), (0x007C, 0x08, 'stop the sample'), (0x00B5, 0x0E, 'is a sample playing? (returns the driver AX)')):
    log, ax, dx = run(nm, 0x1fb1, off, [])
    expect(f'1fb1:{off:04x}() {nm} -> INT F1 AH={ah:02X}', (log, ax), ([(0xF1, ah, None, None, None, None, None)], 0x1234))
    log, ax, dx = run(nm + ' absent', 0x1fb1, off, [], samples=False)
    expect(f'1fb1:{off:04x}() with no sample driver: no INT, returns AX=0', (log, ax), ([], 0))
log, ax, dx = run('play-absent', 0x1fb1, 0x0036, [SONG[1], SONG[0]], samples=False)
expect('1fb1:0036 with no sample driver: no INT, AX=0', (log, ax), ([], 0))
print(f'{fails} failure(s)')
sys.exit(1 if fails else 0)

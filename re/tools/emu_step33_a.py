#!/usr/bin/env python3
"""Step 33 (a)(b)(c): REAL routines of SHADOW.EXE in Unicorn vs Python models written from the assembly (contracts/slots_exit.md).
  (b) 1dbc:056d  script-record rebasing
  (c) the resource-slot group of module 168f: 0045 find, 0089 in-use, 00c9 unlink, 0106 free-all-unused, 0173 free one actor's slot, 01f2 free-unused-not-in-use, 038b first empty slot, 03c6 fixed pointer,
      0410 load with retry ladder, 0484 get-or-load a slot, 0c66 / 0c7b free tails, 1dbc:065e free-everything-and-reload (with the earlier-verified 05e8 inside), 0332 the two fatal messages
  (a) 1dbc:06e0  the exit wipe, and 168f:0263 the whole exit routine (stand-ins for the drivers)
Real, not stubbed: everything named above, 238f:0067 (DOS free, INT 21h AH=49h hooked and logged), 168f:0762 + 27b5:0011 (random), 2768:0001 (abs), the C long multiply / divide helpers 1000:0411 / 0451, 2690:000b (strcpy).
Stand-ins (arguments logged and compared, returns scripted and shared with the model): 1ecd:000a (PAK loader, verified Step 11/12), drawing (24d5:000a line, 2529:0014 string, 1b34:0324 colour), 112a:00c0 message box,
 sound / voice / EMS / keyboard / music-driver shutdown leaves, 168f:0263 where another routine calls it (stops the run).
Compared: whole data segment (0xF000 bytes), ordered log of outside calls and DOS frees, return value(s).
Usage: re/.venv/bin/python re/tools/emu_step33_a.py [rounds] [seed]     MUT=1..n  deliberately wrong models (the test must fail)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *

MUT = int(os.environ.get('MUT', '0'))
SL, ACT = 0x3286, 0x2E54
P = 0x168F; K = 0x1DBC


# ------------------------------------------------------------------ models
class Mod:
    def __init__(s, d, env):
        s.m = Mem(d); s.env = env; s.log = []
    def rand(s):                                   # 27b5:0011 (Turbo C rand): seed = seed * 0x015A4E35 + 1 ; return (seed >> 16) & 0x7FFF
        seed = (s.m.w(0x5D6C) << 16) | s.m.w(0x5D6A)
        seed = (seed * 0x015A4E35 + 1) & 0xFFFFFFFF
        s.m.sw(0x5D6C, seed >> 16); s.m.sw(0x5D6A, seed & 0xFFFF)
        return (seed >> 16) & 0x7FFF
    def rnd(s, n):                                 # 168f:0762
        if s16(n) < 2: return 0
        return s.rand() % n

    # ---- slots
    def free(s, seg): s.log.append(('free', seg))
    def find(s, kind, id):                         # 0045
        for i in range(20):
            a = SL + 6 * i
            if sx8(s.m.by(a)) == s16(kind) and (MUT == 21 or sx8(s.m.by(a + 1)) == s16(id)): return i
        return 0xFFFF
    def in_use(s, slot):                           # 0089: any of the 11 actors with +0xB == slot (low byte) and +0x1A != 0
        for i in range(11):
            a = ACT + 0x34 * i
            if s.m.by(a + 0xB) == (slot & 0xFF) and (MUT == 22 or s.m.w(a + 0x1A) != 0): return 1
        return 0
    def unlink(s, slot):                           # 00c9: actors 1..10
        for i in range(0 if MUT == 23 else 1, 11):
            a = ACT + 0x34 * i
            if s.m.by(a + 0xB) == (slot & 0xFF): s.m.sb(a + 0xB, 0xFF); s.m.sw(a + 0x1A, 0)
    def free_all_unused(s):                        # 0106
        for i in range(20):
            a = SL + 6 * i
            if (s.m.w(a + 2) | s.m.w(a + 4)) and s.m.by(a) == 0 and (MUT == 24 or sx8(s.m.by(0x2E5F)) != i):
                s.unlink(i); s.free(s.m.w(a + 4)); s.m.sw(a + 4, 0); s.m.sw(a + 2, 0)
    def free_actor_slot(s, actor):                 # 0173 (actor = offset in DS)
        slot = s.m.by(actor + 0xB)
        if slot == 0xFF: return
        a = (SL + ((sx8(slot) * 6) & 0xFFFF)) & 0xFFFF
        if (s.m.w(a + 2) | s.m.w(a + 4)) == 0: return
        if s.m.by(a) != 0: return
        if s.in_use(slot): return
        s.unlink(slot); s.free(s.m.w(a + 4)); s.m.sw(a + 4, 0); s.m.sw(a + 2, 0)
    def free_unused(s):                            # 01f2
        for i in range(20):
            a = SL + 6 * i
            if (s.m.w(a + 2) | s.m.w(a + 4)) and s.m.by(a) == 0 and (MUT == 25 or not s.in_use(i)):
                s.unlink(i); s.free(s.m.w(a + 4)); s.m.sw(a + 4, 0); s.m.sw(a + 2, 0)
    def first_empty(s):                            # 038b
        for i in range(20):
            a = SL + 6 * i
            if (s.m.w(a + 2) | s.m.w(a + 4)) == 0: return i
        return 0xFFFF
    def fixed(s, kind):                            # 03c6 -> (ax, dx)
        k = s16(kind)
        if k == 1: return (s.m.w(0x609E), s.m.w(0x60A0))
        if k == 2: return (s.m.w(0x4212), s.m.w(0x4214))
        if k == 3: return (s.m.w(0x421A), s.m.w(0x421C))
        return (0, 0)
    def pak(s, off, seg, id):                      # stand-in 1ecd:000a
        s.log.append(('pak', off, seg, id & 0xFFFF)); return s.env.pop('pak')
    def load(s, off, seg, id):                     # 0410 -> (ax, dx)
        r = s.pak(off, seg, id)
        if r[0] | r[1]: return r
        if MUT == 27: s.free_all_and_reload()
        else: s.free_unused()
        r = s.pak(off, seg, id)
        if r[0] | r[1]: return r
        if MUT == 27: s.free_unused()
        else: s.free_all_and_reload()
        r = s.pak(off, seg, id)
        if r[0] | r[1]: return r
        s.fatal(1)
        return r
    def fatal(s, which):                           # 0332
        s.log.append(('font_colour', 0x9F))
        if which == 0: s.log.append(('font_draw', 0x64, 0x64, s.m.w(0x59F4), s.m.w(0x59F6), 0x4347, DS))
        if which == 1: s.log.append(('msgbox', 0x4357, DS))
        s.m.sb(0x5A06, 0x1C)                       # the test harness presses a key (poll_key) so that the wait loops end
        s.log.append(('exit', 7)); raise Exited()
    def get(s, kind, id):                          # 0484 -> index (low byte)
        idx = s.find(kind, id)
        if idx == 0xFFFF:
            idx = s.first_empty()
            if idx == 0xFFFF:
                if MUT != 26: s.free_unused()
                idx = s.first_empty()
        a = (SL + ((idx * 6) & 0xFFFF)) & 0xFFFF
        s.m.sb(a, kind & 0xFF); s.m.sb(a + 1, id & 0xFF if MUT != 31 else 0)
        if kind != 0:
            ax, dx = s.fixed(kind); s.m.sw(a + 4, dx); s.m.sw(a + 2, ax)
        elif (s.m.w(a + 2) | s.m.w(a + 4)) == 0:
            ax, dx = s.load(s.m.w(0x422E), s.m.w(0x4230), id); s.m.sw(a + 4, dx); s.m.sw(a + 2, ax)
        return idx & 0xFF
    def reload(s):                                 # 1dbc:05e8
        for i in range(20):
            a = SL + 6 * i
            if s.m.by(a) == 0 and (s.m.w(a + 2) | s.m.w(a + 4)):
                ax, dx = s.load(s.m.w(0x422E), s.m.w(0x4230), sx8(s.m.by(a + 1)) & 0xFFFF)
            else:
                ax, dx = s.fixed(sx8(s.m.by(a)) & 0xFFFF) if MUT != 29 else (0, 0)
            s.m.sw(a + 4, dx); s.m.sw(a + 2, ax)
    def free_all_and_reload(s):                    # 1dbc:065e
        for i in range(20):
            a = SL + 6 * i
            if s.m.by(a) == 0 and (s.m.w(a + 2) | s.m.w(a + 4)):
                s.free(s.m.w(a + 4))
                if MUT == 28: s.m.sw(a + 2, 0); s.m.sw(a + 4, 0)
        s.reload()
    def tail_c66(s):                               # 168f:0c66
        s.free_all_unused(); s.free(s.m.w(0x4214) if MUT != 30 else s.m.w(0x4212))
    def tail_c7b(s):                               # 168f:0c7b
        s.log.append(('f1b34_077c',)); s.free_all_unused()
        if s.m.w(0x4212) | s.m.w(0x4214): s.free(s.m.w(0x4214))

    # ---- rebase 1dbc:056d
    def rebase(s):
        for i in range(s.m.w(0x2E02)):
            off = s.m.w(s.m.w(0x4216) + 0) if False else None
        seg_rec = s.far_word            # filled by the test: callback reading the far record table
    # ---- exit wipe 1dbc:06e0
    def wipe(s, p6, p8):
        m = s.m
        saved = (m.w(0x59F0), m.w(0x59F2))
        m.sw(0x59F0, m.w(0x59F4)); m.sw(0x59F2, m.w(0x59F6))
        A = s.rnd(0xB4) + 0x46; B = s.rnd(0xB4) + 0x46
        for i in range(30):
            for y in range(200):
                num = A * 200 + y * (B - A)
                center = num // 200 if MUT != 11 else (num + 100) // 200
                q = abs(y - 100) // 10
                t = (q * q + i * i + s.rnd(20)) & 0xFFFF
                T = s16(t)
                half = int(T / 2) if MUT != 14 else (T >> 1) + (1 if T % 2 else 0)
                x1 = center - half
                if x1 < 0: x1 = 0
                x2 = half + center
                if x2 > 0x140: x2 = 0x140
                w = x2 - x1
                if w <= 0: continue
                if p8:
                    q8 = int(y / s16(p8)); col = (p6 + y - ((q8 * p8) & 0xFFFF)) & 0xFFFF
                    s.log.append(('line', x1 & 0xFFFF, y, x2 & 0xFFFF, y, col))
                else:
                    s.log.append(('line', x1 & 0xFFFF, y, x2 & 0xFFFF, y, p6))
                s.log.append(('line', (x1 - 2) & 0xFFFF, y, (x1 - 1) & 0xFFFF, y, 0x87 if MUT != 12 else 0x88))
                if MUT != 13: s.log.append(('line', (x2 + 1) & 0xFFFF, y, x2 & 0xFFFF, y, 0x87))
        m.sw(0x59F0, saved[0]); m.sw(0x59F2, saved[1])


def fill_slots(rnd, d, full=False, fixed_kinds=True):
    for i in range(20):
        a = SL + 6 * i
        d[a] = rnd.choice([0, 0, 0, 1, 2, 3, 4]) if fixed_kinds else 0
        d[a + 1] = rnd.choice([rnd.randrange(0, 40), rnd.randrange(256)])
        ptr = rnd.choice([0, rnd.randrange(1, 65536)]) if not full else rnd.randrange(1, 65536)
        W16(d, a + 2, ptr if rnd.random() < .5 else 0); W16(d, a + 4, rnd.choice([0, rnd.randrange(1, 65536)]) if not full else rnd.randrange(1, 65536))
        if full: W16(d, a + 2, rnd.randrange(1, 65536))
    for i in range(11):
        a = ACT + 0x34 * i
        d[a + 0xB] = rnd.choice([0xFF, rnd.randrange(20), rnd.randrange(20)]); W16(d, a + 0x1A, rnd.choice([0, 0, 1, rnd.randrange(65536)]))
    d[0x2E5F] = rnd.choice([0, 0xFF, rnd.randrange(20), rnd.randrange(20), rnd.randrange(256)])
    for a in (0x422E, 0x4230, 0x609E, 0x60A0, 0x4212, 0x4214, 0x421A, 0x421C, 0x59F4, 0x59F6, 0x59F0, 0x59F2): W16(d, a, rnd.randrange(65536))


def setup_stubs(rig, env):
    rig.unstub_all()
    def pak(r, a): return env.pop('pak')
    def pair(r, a): return env.pop('pak')
    def do_exit(r, a): r.exit_hit = True; r.uc.emu_stop(); return 0
    rig.stub(0x1ECD, 0x000A, 'pak', 3, pak)
    rig.stub(0x168F, 0x0263, 'exit', 1, do_exit)
    rig.stub(0x112A, 0x00C0, 'msgbox', 2); rig.stub(0x2529, 0x0014, 'font_draw', 6); rig.stub(0x1B34, 0x0324, 'font_colour', 1)
    rig.stub(0x1B34, 0x077C, 'f1b34_077c', 0); rig.stub(0x24D5, 0x000A, 'line', 5)
    rig.exit_hit = False


def poll_key(rig):
    """168f:0332 waits for a key: spin while DS:5A06 != 0, then spin until it is non-zero"""
    def f(uc, a, s, u): uc.mem_write(DS * 16 + 0x5A06, b'\0')
    def g(uc, a, s, u): uc.mem_write(DS * 16 + 0x5A06, b'\x1c')
    rig.uc.hook_add(UC_HOOK_CODE, f, begin=P * 16 + 0x371, end=P * 16 + 0x371)
    rig.uc.hook_add(UC_HOOK_CODE, g, begin=P * 16 + 0x378, end=P * 16 + 0x378)


# ------------------------------------------------------------------ the cases
def run_pair(rig, d, env_args, seg, off, args, model_fn, name, nret=1, regs=None):
    """one case: run real from DS image d, run the model, compare DS, logs and return values; returns (ok, info)"""
    env_r = Env(**env_args); env_m = Env(**env_args)
    setup_stubs(rig, env_r)
    rig.reset(d)
    res = real_call(rig, seg, off, args, regs=None) if False else real_call(rig, seg, off, args)
    mod = Mod(d, env_m); ret = None; exited = False
    try: ret = model_fn(mod)
    except Exited: exited = True
    if res[0] == 'error': return False, ('REAL', res)
    if (res[0] == 'exit') != exited: return False, ('exit mismatch', res, exited)
    dsr = rig.ds(); ok = dsr == bytearray(mod.m.b[:0xF000]) and rig.log == mod.log
    info = None
    if not ok: info = (name, diff_ds(dsr, mod.m.b), rig.log[:6], mod.log[:6])
    if ok and not exited and ret is not None:
        if isinstance(ret, tuple):
            r = rig.regs(('AX', 'DX')); ok = (r['AX'], r['DX']) == ret
        else: ok = (res[1] & (0xFF if name.startswith('get') else 0xFFFF)) == (ret & (0xFF if name.startswith('get') else 0xFFFF))   # 0484 returns a char: AH is stale
        if not ok: info = (name, 'return', res[1], rig.regs(('AX', 'DX')), ret)
    return ok, info


def case_slots(rnd, rig, which):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    fill_slots(rnd, d, full=(which in ('get_full', 'load_fail')))
    fails = rnd.choice([[], [], (0, 0), [(0, 0)], [(0, 0), (0, 0)], [(0, 0)] * 3, [(0, 0)] * 5]) if which in ('load', 'get', 'get_full', 'reload', 'freeall_reload', 'load_fail') else []
    fails = [(0, 0)] * len(fails) if not isinstance(fails, tuple) else [(0, 0)]
    env_args = dict(rets={'pak': fails})
    kind = rnd.choice([0, 0, 1, 2, 3, 4]); idv = rnd.choice([rnd.randrange(0, 50), rnd.randrange(256)])
    if which in ('get', 'get_full') and rnd.random() < .5:                 # ask for something that exists
        i = rnd.randrange(20); a = SL + 6 * i; kind = d[a]; idv = d[a + 1] if d[a + 1] < 0x80 else rnd.randrange(0x80)
        d[a + 1] = idv
    slot = rnd.choice([rnd.randrange(20), rnd.randrange(20), 0xFF, rnd.randrange(256)])
    actor = ACT + 0x34 * rnd.randrange(11)
    cases = {
        'find': (P, 0x0045, (kind, idv), lambda m: m.find(kind, idv)),
        'in_use': (P, 0x0089, (slot,), lambda m: m.in_use(slot)),
        'unlink': (P, 0x00C9, (slot,), lambda m: m.unlink(slot)),
        'freeall': (P, 0x0106, (), lambda m: m.free_all_unused()),
        'freeactor': (P, 0x0173, (actor, DS), lambda m: m.free_actor_slot(actor)),
        'freeunused': (P, 0x01F2, (), lambda m: m.free_unused()),
        'first': (P, 0x038B, (), lambda m: m.first_empty()),
        'fixed': (P, 0x03C6, (kind,), lambda m: m.fixed(kind)),
        'load': (P, 0x0410, (0x1111, 0x2222, idv), lambda m: m.load(0x1111, 0x2222, idv)),
        'get': (P, 0x0484, (kind, idv), lambda m: m.get(kind, idv)),
        'get_full': (P, 0x0484, (kind, idv), lambda m: m.get(kind, idv)),
        'c66': (P, 0x0C66, (), lambda m: m.tail_c66()),
        'c7b': (P, 0x0C7B, (), lambda m: m.tail_c7b()),
        'freeall_reload': (K, 0x065E, (), lambda m: m.free_all_and_reload()),
        'reload': (K, 0x05E8, (), lambda m: m.reload()),
        'fatal0': (P, 0x0332, (0,), lambda m: m.fatal(0)),
        'fatal1': (P, 0x0332, (1,), lambda m: m.fatal(1)),
        'load_fail': (P, 0x0410, (0x1111, 0x2222, idv), lambda m: m.load(0x1111, 0x2222, idv)),
    }
    seg, off, args, fn = cases[which]
    if which == 'load_fail': env_args = dict(rets={'pak': [(0, 0)] * 3})
    return run_pair(rig, d, env_args, seg, off, args, fn, which)


def case_rebase(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    n = rnd.randrange(0, 12); W16(d, 0x2E02, n)
    for i in range(n):
        a = 0x3110 + 0x16 * i
        for k in range(0, 8, 2): W16(d, a + k, rnd.randrange(65536))
        W16(d, a + 0xA, rnd.randrange(65536))
    W16(d, 0x4216, rnd.randrange(0x2000)); W16(d, 0x4218, 0x7100)
    far = bytes(rnd.randrange(256) for _ in range(0x100))
    env_r = Env(); setup_stubs(rig, env_r); rig.reset(d); rig.uc.mem_write(0x7100 * 16, far)
    # (the table of script offsets is read at DS:4218:4216 + 2*i, i.e. 0x7100:(off + 2i) -> keep the whole region non-zero random)
    big = bytes(rnd.randrange(256) for _ in range(0x2100 + 0x40)); rig.uc.mem_write(0x7100 * 16, big)
    res = real_call(rig, K, 0x056D, ())
    if res[0] != 'ok': return False, ('REAL', res)
    m = Mem(d); o4216 = m.w(0x4216); seg = m.w(0x4218)
    for i in range(m.w(0x2E02)):
        r = 0x3110 + 0x16 * i
        off = struct.unpack_from('<H', big, o4216 + 2 * i)[0]
        newstart = (o4216 + off) & 0xFFFF
        delta = (m.w(r + 4) - m.w(r)) & 0xFFFF if MUT != 1 else 0
        if MUT == 2: delta = (m.w(r + 4) - m.w(r + 2)) & 0xFFFF
        m.sw(r + 4, (newstart + delta) & 0xFFFF); m.sw(r + 6, seg if MUT != 3 else 0); m.sw(r + 2, seg); m.sw(r, newstart)
    ok = rig.ds() == bytearray(m.b[:0xF000])
    return ok, (None if ok else ('rebase', diff_ds(rig.ds(), m.b)))


def case_wipe(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    W16(d, 0x5D6A, rnd.randrange(65536)); W16(d, 0x5D6C, rnd.randrange(65536))
    for a in (0x59F0, 0x59F2, 0x59F4, 0x59F6): W16(d, a, rnd.randrange(65536))
    p6 = rnd.choice([0, 0, 0x10, rnd.randrange(256)]); p8 = rnd.choice([0, 0, 0, 16, 7, 32, 100])
    env = Env(); setup_stubs(rig, env); rig.reset(d)
    res = real_call(rig, K, 0x06E0, (p6, p8), max_ins=60_000_000)
    if res[0] != 'ok': return False, ('REAL', res)
    mod = Mod(d, Env()); mod.wipe(p6, p8)
    ok = rig.ds() == bytearray(mod.m.b[:0xF000]) and rig.log == mod.log
    return ok, (None if ok else ('wipe', diff_ds(rig.ds(), mod.m.b), rig.log[:4], mod.log[:4], len(rig.log), len(mod.log)))


def case_exit(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    fill_slots(rnd, d)
    for a in (0x427A, 0x427C, 0x5E16, 0x60D0, 0x60D2, 0x5E82, 0x5E84, 0x4216, 0x4218, 0x60A2, 0x60A4, 0x60C0, 0x60C2, 0x5E5E, 0x5E60, 0x5E76, 0x5E78, 0x60C8, 0x60CA, 0x5E8C, 0x5E8E, 0x5E7E, 0x5E80, 0x59F8, 0x59FA):
        W16(d, a, rnd.randrange(65536))
    env = Env(); log = []
    rig.unstub_all(); rig.exit_hit = False
    def do_end(r, a): r.exit_hit = True; r.uc.emu_stop(); return 0
    stubs = [(0x1F8C, 0x0063, 'f1f8c_0063', 0), (0x1FB1, 0x007C, 'sample_stop', 0), (0x2315, 0x022D, 'file_close', 2), (0x2238, 0x004E, 'ems_release', 1),
             (0x1062, 0x01A1, 'cursor', 2), (K, 0x06E0, 'wipe', 2), (0x1F04, 0x00A7, 'voice_close', 0), (0x1FB1, 0x006E, 'sample_detach', 0), (0x230E, 0x0033, 'f230e_0033', 0),
             (0x234F, 0x0111, 'music_shutdown', 0), (0x223E, 0x0365, 'kbd_remove', 0), (0x15D7, 0x0034, 'f15d7_0034', 0), (0x26B1, 0x000C, 'printf', 4), (0x2216, 0x00E5, 'f2216_00e5', 0),
             (0x15D7, 0x003F, 'system', 2)]
    for sg, of, nm, n in stubs: rig.stub(sg, of, nm, n)
    rig.stub(0x18DD, 0x1D03, 'menu_text', 3, lambda r, a: (0x4347, DS))
    rig.stub(0x25A8, 0x0006, 'exit_dos', 1, do_end)
    rig.reset(d)
    code = rnd.randrange(65536)
    res = real_call(rig, P, 0x0263, (code,))
    if res[0] != 'exit': return False, ('REAL', res)
    m = Mod(d, Env()); L = m.log; mm = m.m
    L += [('f1f8c_0063',), ('sample_stop',), ('file_close', mm.w(0x427A), mm.w(0x427C)), ('ems_release', mm.w(0x5E16)), ('menu_text', 0x11, mm.w(0x60D0), mm.w(0x60D2))]
    mm.sw(0x59FA, 0); mm.sw(0x59F8, 0)
    L += [('cursor', 0, 0x40), ('wipe', 0, 0), ('voice_close',), ('sample_detach',)]
    m.tail_c66()
    # 168f:0ea1: the far pointers are freed one after the other (the segment word is what DOS gets)
    for seg in (mm.w(0x5E84), mm.w(0x4218), DS, mm.w(0x60A4), mm.w(0x60C2), mm.w(0x5E60), mm.w(0x5E78), mm.w(0x60CA), mm.w(0x5E8E), mm.w(0x5E80)): m.free(seg)
    bp = 0xFFF0 - 6 - 2
    L += [('f230e_0033',), ('music_shutdown',), ('kbd_remove',), ('f15d7_0034',), ('printf', 0x433A, DS, bp - 0x28, DS), ('f2216_00e5',), ('system', 0x433E, DS), ('exit_dos', 0)]
    ok = rig.ds() == bytearray(mm.b[:0xF000]) and rig.log == L
    return ok, (None if ok else ('exit', diff_ds(rig.ds(), mm.b), rig.log, L))


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 33
    rnd = random.Random(seed); rig = new_rig(); poll_key(rig)
    tests = [('rebase 1dbc:056d', lambda: case_rebase(rnd, rig)), ('wipe 1dbc:06e0', lambda: case_wipe(rnd, rig)), ('exit 168f:0263 (+0c66, 0106, 0ea1)', lambda: case_exit(rnd, rig))]
    for w in ('find', 'in_use', 'unlink', 'freeall', 'freeactor', 'freeunused', 'first', 'fixed', 'load', 'load_fail', 'get', 'get_full', 'c66', 'c7b', 'freeall_reload', 'reload', 'fatal0', 'fatal1'):
        tests.append((f'slots {w}', (lambda w=w: case_slots(rnd, rig, w))))
    only = os.environ.get('ONLY'); total_bad = 0
    for name, fn in tests:
        if only and only not in name: continue
        n = rounds if not name.startswith(('wipe', 'exit')) else max(5, rounds // 20)
        good = 0; samples = []
        for _ in range(n):
            ok, info = fn()
            if ok: good += 1
            elif len(samples) < 2: samples.append(info)
        total_bad += n - good
        print(f'{name:42s} {good}/{n} identical (seed {seed})')
        for s in samples: print('   DIFF', str(s)[:900])
    return total_bad


if __name__ == '__main__': sys.exit(1 if main() else 0)

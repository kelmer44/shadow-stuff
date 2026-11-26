#!/usr/bin/env python3
"""Step 35 part 3: the REAL main routine 1062:09d4 in Unicorn (rig = tools/input_rig.py) against tools/step35_main_model.py.  All 25 routines it calls are stand-ins that log their arguments;
the data they would change (keys, scene numbers, the intro-finished flag, the pending-menu flag) and the values they return are scripted per call (the same script drives the model).
The run ends when the tick stand-in has been called LIMIT times (the real routine loops forever).  Compared: whole data segment (0xF000 bytes) and the ordered log of every call with every argument.
Usage: re/.venv/bin/python re/tools/emu_step35_main.py [rounds] [seed]     MUT=1..3 wrong models"""
import os, random, struct, sys, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16
import step35_main_model as MM
from step35_fx_model import DS as DSV
from unicorn.x86_const import *
MUT = MM.MUT
S = {(0x2216, 0x006F): ('mscdex', 0, 1), (0x2769, 0x0026): ('select_drive', 1, 1), (0x26B1, 0x000C): ('message', 2, 0), (0x25A8, 0x0006): ('exit', 1, 0), (0x2690, 0x000B): ('strcpy', 4, 0),
     (0x15D7, 0x003F): ('shell', 2, 0), (0x1062, 0x01C2): ('startup_checks', 0, 0), (0x1062, 0x05EF): ('init_resources', 0, 0), (0x1062, 0x01A1): ('cursor', 2, 0), (0x2282, 0x0485): ('cursor_show_hide', 2, 0),
     (0x168F, 0x1F9F): ('dismiss_text', 0, 0), (0x168F, 0x05D4): ('pause', 0, 0), (0x168F, 0x23CF): ('tick', 0, 0), (0x112A, 0x0006): ('wait_released', 0, 0), (0x2546, 0x00F9): ('clear_screen', 0, 0),
     (0x2546, 0x0109): ('present', 0, 0), (0x2699, 0x000F): ('memmove', 5, 0), (0x1D54, 0x0674): ('set_palette', 2, 0), (0x24CB, 0x000E): ('copy_screen', 4, 0), (0x14CE, 0x0524): ('puzzle', 0, 1),
     (0x1B34, 0x1547): ('load_background', 0, 0), (0x112A, 0x38F4): ('key_dispatch', 0, 0), (0x112A, 0x109F): ('menu_screen', 0, 1), (0x1D54, 0x002C): ('music_stop', 0, 0), (0x112A, 0x3873): ('fix_item', 0, 0)}
LIMIT = 9


def rr(seed, name, i): return random.Random(zlib.crc32(f'{seed}:{name}:{i}'.encode()))


def make_funcs(seed):
    def ret_fn(name, i, args):
        r = rr(seed, 'ret' + name, i)
        if name == 'mscdex': return r.choice([0, 1, 2, 3, 25])
        if name == 'select_drive': return r.choice([0xFFFF, 0, 1, 5, 0xFFFF]) if i == 0 else 0
        if name == 'puzzle': return r.choice([0, 1, 2, 7, 0xFFFF])
        if name == 'menu_screen': return r.choice([0, 0, 1, 2])
        return 0
    def effect_fn(name, i, ds):
        r = rr(seed, 'eff' + name, i)
        if name in ('tick', 'key_dispatch', 'dismiss_text', 'pause', 'fix_item', 'puzzle', 'wait_released'):
            if r.random() < 0.3: ds.b[0x5A06] = r.choice([0, 1, 0x1C, 0x19, 0x39])
            if r.random() < 0.3: ds.sw(0x3D60, r.choice([0, 1]))
            if r.random() < 0.3: ds.sw(0x2DF2, r.choice([0, 2, 3, 5, 7, 9]))
            if r.random() < 0.3: ds.sw(0x2DF8, r.choice([0, 1, 0x16, 4]))
            if r.random() < 0.2: ds.sw(0x3D4A, r.choice([0, 1]))
            if r.random() < 0.2: ds.sw(0x3D50, r.choice([0, 0, 1]))
            if r.random() < 0.2: ds.sw(0x3D54, r.choice([0, 0, 1]))
            if r.random() < 0.2: ds.sw(0x5A0C, r.choice([0, 1, 2, 3]))
            if r.random() < 0.2: ds.sw(0x4274, r.choice([0, 1, 2, 3]))
            if r.random() < 0.2: ds.sw(0x566, r.choice([0, 1]))
    return ret_fn, effect_fn


def rds(rnd, rig):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000); w = lambda a, v: W16(d, a, v)
    w(0x3D60, rnd.choice([0, 0, 0, 1])); d[0x5A06] = rnd.choice([0, 1, 0x1C, 0x19]); w(0x2DF8, rnd.choice([0, 1, 0x16, 3])); w(0x2DF2, rnd.choice([0, 2, 3, 5, 7, 9, 4]))
    w(0x566, rnd.choice([0, 1])); w(0x4274, rnd.choice([0, 1, 3])); d[0x2E6D] = rnd.choice([0, 4, 1]); w(0x3D2E, rnd.choice([0, 0, 1])); w(0x3D50, rnd.choice([0, 0, 1])); w(0x3D54, rnd.choice([0, 0, 1]))
    w(0x5A0C, rnd.choice([0, 1, 3])); w(0x3D4A, rnd.choice([0, 0, 1])); d[0x5DA8] = rnd.randrange(256)
    for a in (0x5E76, 0x5E78, 0x5D96, 0x5D98, 0x5D9A, 0x5D9C, 0x5E5E, 0x5E60, 0x59F4, 0x59F6, 0x5E82, 0x5E84): w(a, rnd.randrange(65536))
    for i in range(8): w(0x3B2A + 2 * i, rnd.choice([0, 1, 1, 2, rnd.randrange(65536)]))
    w(0x2DFA, rnd.randrange(65536))
    return d


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 500; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 35
    rnd = random.Random(seed); fails = []; cov = {}
    for n in range(rounds):
        rig = Rig(); rig.unstub_all(); sd = seed * 1000 + n; ret_fn, effect_fn = make_funcs(sd); st = {'ticks': 0}; cnt = {}
        def mk(name, retk):
            def ret(r, a):
                i = cnt.get(name, 0); cnt[name] = i + 1
                from step35_fx_model import DS as D
                v = ret_fn(name, i, a)
                effect_fn(name, i, D(bytearray(0)) if False else DSLive(r))
                if name == 'tick':
                    st['ticks'] += 1
                    if st['ticks'] >= LIMIT: raise MM.Exited()
                return v
            return ret
        class DSLive:
            def __init__(self, r): self.r = r; self.b = self
            def w(self, o): return struct.unpack('<H', bytes(self.r.uc.mem_read(DS * 16 + (o & 0xFFFF), 2)))[0]
            def sw(self, o, v): self.r.uc.mem_write(DS * 16 + (o & 0xFFFF), struct.pack('<H', v & 0xFFFF))
            def __setitem__(self, o, v): self.r.uc.mem_write(DS * 16 + o, bytes([v & 255]))
            def __getitem__(self, o): return bytes(self.r.uc.mem_read(DS * 16 + o, 1))[0]
        for (sg, of), (nm, na, hasret) in S.items(): rig.stub(sg, of, nm, na, mk(nm, hasret))
        d = rds(rnd, rig); m = bytearray(d); rig.reset(d)
        ret_fn2, effect_fn2 = make_funcs(sd); sim = MM.Sim(DSV(m), effect_fn2, ret_fn2, LIMIT)
        ended = None
        try: rig.call(0x1062, 0x09D4, (), max_ins=400000)
        except MM.Exited: ended = 'exited'
        except TimeoutError: ended = 'timeout'
        mend = None
        try: MM.main_model(sim)
        except MM.Exited: mend = 'exited'
        e = None
        if ended != mend: e = f'ended differently: real {ended} model {mend}'
        elif rig.log != sim.log:
            i = next((i for i in range(min(len(rig.log), len(sim.log))) if rig.log[i] != sim.log[i]), min(len(rig.log), len(sim.log)))
            e = f'log differs at {i}: real {rig.log[i] if i < len(rig.log) else None} model {sim.log[i] if i < len(sim.log) else None}'
        else:
            a = rig.ds()
            if a != bytearray(m[:0xF000]):
                i = next(i for i in range(0xF000) if a[i] != m[i]); e = f'data segment differs at {i:#06x}: real {a[i]:#04x} model {m[i]:#04x}'
        if e: fails.append((n, e))
        for x in {y[0] for y in sim.log}: cov[x] = cov.get(x, 0) + 1
    print(f'main 1062:09d4: {rounds - len(fails)}/{rounds} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else ''))
    for n, e in fails[:3]: print(f'   run {n}: {e}')
    print('   runs in which each call happened:', dict(sorted(cov.items())))
    sys.exit(1 if fails else 0)


main()

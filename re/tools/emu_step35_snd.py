#!/usr/bin/env python3
"""Step 35 part 3: the REAL music wrappers 1d54:006e (play song), 1d54:0103 (jingle), 234f:0061 (effect-bitmask loop with INT F0h) in Unicorn (rig = tools/input_rig.py) against tools/step35_snd_model.py.
Stand-ins (arguments logged, results scripted and shared with the model): music command 234f:0005, music stop 1d54:002c, PAK load 2436:000c, load song 234f:019a, exit 168f:0263.  INT F0h is logged with all registers.
Compared: whole data segment (0xF000 bytes), the code-segment bytes the routine writes (234f:0000..0x1ff), the ordered log.   Usage: re/.venv/bin/python re/tools/emu_step35_snd.py [rounds] [seed]     MUT=1..4"""
import os, random, struct, sys, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16
import step35_snd_model as M
from step35_fx_model import DS as DSV
from unicorn.x86_const import *
MUT = M.MUT
S = {(0x234F, 0x0005): ('command', 3), (0x1D54, 0x002C): ('music_stop', 0), (0x2436, 0x000C): ('pak_load', 5), (0x234F, 0x019A): ('load_song', 3), (0x168F, 0x0263): ('exit', 1)}
CS = 0x234F


def retf(seed):
    def f(name, i):
        r = random.Random(zlib.crc32(f'{seed}:{name}:{i}'.encode()))
        if name == 'command': return (r.choice([0xFFFF, 0xFFFF, 0, 5, 0x1234]), r.choice([0xFFFF, 0xFFFF, 0, 7]))
        if name == 'pak_load': return (r.choice([0, 1, 1, 0x101, 0xFF00]), 0)
        return (0, 0)
    return f


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 35; bad = 0
    for name, entry, nargs in (('music play 1d54:006e', (0x1D54, 0x006E), 1), ('music jingle 1d54:0103', (0x1D54, 0x0103), 1), ('sfx start 234f:0061', (0x234F, 0x0061), 3)):
        rnd = random.Random(seed); fails = []; cov = {}
        for n in range(rounds):
            rig = Rig(); rig.unstub_all(); sd = seed * 1000 + n; rf = retf(sd); cnt = {}
            def mk(nm):
                def ret(r, a):
                    i = cnt.get(nm, 0); cnt[nm] = i + 1; v = rf(nm, i); return v if nm in ('command',) else v[0]
                return ret
            for (sg, of), (nm, na) in list(S.items()) + ([((0x234F, 0x0061), ('sfx_start', 3))] if name.startswith('music jingle') else []): rig.stub(sg, of, nm, na, mk(nm))
            def cb(r, uc, intno):
                if intno != 0xF0: raise RuntimeError(f'unexpected int {intno:#x}')
                g = lambda k: uc.reg_read(k)
                r.log.append(('int', 0xF0, g(UC_X86_REG_AX), g(UC_X86_REG_BX), g(UC_X86_REG_CX), g(UC_X86_REG_DX), g(UC_X86_REG_SI), g(UC_X86_REG_DI), g(UC_X86_REG_BP)))
            rig.int_cb = cb
            d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000); w = lambda a, v: W16(d, a, v)
            for a in (0x423E, 0x4240, 0x421E, 0x4220, 0x2E0C): w(a, rnd.randrange(65536))
            w(0x2E0E, rnd.choice([0, 0x31, 0x32, 0x33, 0x40, 0xFFFF, rnd.randrange(65536)]))
            rig.reset(d)
            cs_bytes = bytearray(rig.uc.mem_read(CS * 16, 0x200))
            cs_bytes[0] = rnd.choice([0, 1, 1, 0xFF])
            base = 0x7000
            cs_bytes[1:3] = struct.pack('<H', base); cs_bytes[3:5] = struct.pack('<H', DS)
            rig.uc.mem_write(CS * 16, bytes(cs_bytes))
            region = bytearray(rnd.randbytes(0x600)); struct.pack_into('<H', region, 0xE, rnd.randrange(0x20, 0x80))
            tbl = struct.unpack_from('<H', region, 0xE)[0]
            for k in range(64): struct.pack_into('<H', region, tbl + 2 * k, rnd.randrange(0x100, 0x400))
            for k in range(0, 0x600 - 40, 2):
                if k > tbl + 128: struct.pack_into('<H', region, k, rnd.choice([0, rnd.randrange(65536), 0xFFFF, 0x7FF, 0x5, 0x2AA]))
            rig.uc.mem_write(DS * 16 + base, bytes(region))
            mem = bytearray(0x100000); mem[DS * 16:DS * 16 + 0x10000] = bytes(rig.uc.mem_read(DS * 16, 0x10000))
            m = bytearray(mem[DS * 16:DS * 16 + 0x10000])
            c = M.SC(DSV(m), cs_bytes, retf(sd)); c.mem = mem
            args = [rnd.randrange(65536)] if nargs == 1 else [rnd.randrange(0, 40), rnd.randrange(65536), rnd.choice([0x40, 0x80, rnd.randrange(65536)])]
            if nargs == 1 and name.startswith('music jingle'): args = [rnd.choice([0, 1, 5, rnd.randrange(65536)])]
            rig.call(entry[0], entry[1], args, max_ins=200000)
            {'music play 1d54:006e': M.music_play, 'music jingle 1d54:0103': M.music_jingle, 'sfx start 234f:0061': M.sfx_start}[name](c, *args)
            e = None
            if rig.log != c.log:
                i = next((i for i in range(min(len(rig.log), len(c.log))) if rig.log[i] != c.log[i]), min(len(rig.log), len(c.log)))
                e = f'log differs at {i}: real {rig.log[i] if i < len(rig.log) else None} model {c.log[i] if i < len(c.log) else None}'
            else:
                a = rig.ds(); b = bytearray(m[:0xF000])
                if a != b: i = next(i for i in range(0xF000) if a[i] != b[i]); e = f'data segment differs at {i:#06x}'
                else:
                    real_cs = bytes(rig.uc.mem_read(CS * 16, 0x200))
                    if real_cs != bytes(cs_bytes): i = next(i for i in range(0x200) if real_cs[i] != cs_bytes[i]); e = f'code segment byte {i:#05x} differs: real {real_cs[i]:#04x} model {cs_bytes[i]:#04x}'
            if e: fails.append((n, e))
            cov['int calls'] = cov.get('int calls', 0) + sum(1 for x in c.log if x[0] == 'int'); cov['exit'] = cov.get('exit', 0) + sum(1 for x in c.log if x[0] == 'exit')
            cov['loaded'] = cov.get('loaded', 0) + sum(1 for x in c.log if x[0] == 'load_song')
        print(f'{name}: {rounds - len(fails)}/{rounds} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else ''))
        for n, e in fails[:2]: print(f'   run {n}: {e}')
        print('   coverage:', cov)
        bad += len(fails)
    sys.exit(1 if bad else 0)


main()

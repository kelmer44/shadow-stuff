#!/usr/bin/env python3
"""Module 223E (keyboard, mouse) : the REAL routines in Unicorn against tools/input_model.py, the WHOLE data segment, the key-table part of the code segment, the port log and the
outside-call log compared. Tests: keyboard ISR 223e:01d4, table install 02d3 / clear 0427, cursor keys 0374 (+ clamp 03ac), mouse reader 03e7, init 0334 / 0303, exit 0365.
Usage: re/.venv/bin/python re/tools/emu_input.py [rounds] [seed]      MUT=1..4 : deliberately wrong models (the test must fail)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, CS_KEY, W16, U16
import input_model as IM
from unicorn.x86_const import *

MUT = int(os.environ.get('MUT', '0'))
CHAIN = (0x9E00, 0x0000)


def fuzz_cs(rnd, rig, game=False):
    cs = rig.cs(0x500)
    for i in range(0x0E, 0x10E): cs[i] = 0
    if game:                                         # the table the game installs: 4 arrows
        for s, wd in ((0x48, 0x7001), (0x50, 0x7002), (0x4B, 0x7004), (0x4D, 0x7008)): struct.pack_into('<H', cs, 0x0E + 2 * s, wd)
    else:
        for s in range(128):
            if rnd.random() < 0.25: struct.pack_into('<H', cs, 0x0E + 2 * s, rnd.randrange(8) << 13 | rnd.randrange(2) << 12 | rnd.randrange(4096))
    if rnd.random() < .3:
        for i in range(128): cs[0x144 + i] = rnd.randrange(256)
    struct.pack_into('<HH', cs, 0x10E, CHAIN[1], CHAIN[0])
    return cs


def fuzz_ds(rnd, rig):
    d = bytearray(rig.dseg0)
    for a in (0x5A02, 0x5A04, 0x5A06, 0x5A0C, 0x5A18, 0x5A14, 0x5A16, 0x5338, 0x5A0E, 0x5A10, 0x5A20, 0x5A0A):
        W16(d, a, rnd.choice([0, 1, 2, 3, 4, 5, 0x80, 0x8F, 0xFF, 0x100, 0x1234, rnd.randrange(65536), rnd.randrange(65536)]))
    W16(d, 0x5A10, rnd.choice([0, 1, 1, 1])); W16(d, 0x5A20, rnd.choice([0, 1, 0x100])); d[0x5A0A] = rnd.choice([0, 0, 1, 0xFF]); W16(d, 0x5A0E, rnd.choice([0, 1, 2, 3, 4, 16, 17, 33, 0x100 + 2]))
    if rnd.random() < .5: W16(d, 0x5A14, rnd.randrange(-20, 340)); W16(d, 0x5A16, rnd.randrange(-20, 220))
    return d


def cmp_state(rig, m, extra_ok=True):
    got = rig.ds(); ok = got[:0xF000] == bytes(m.m[:0xF000])
    csg = rig.cs(0x500)
    ok &= csg[0x0E:0x10E] == m.cs[0x0E:0x10E]
    return ok, got


def diffs(got, m): return [(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:8]


# ---------------------------------------------------------------- tests
def t_isr(rig, rnd, rounds):
    good = bad = 0; cov = {}; samples = []
    rig.stub(*CHAIN, 'chain', 0)
    rig.int_cb = None
    for n in range(rounds):
        game = rnd.random() < .3
        cs = fuzz_cs(rnd, rig, game); d = fuzz_ds(rnd, rig)
        if game: W16(d, 0x5A20, 0)
        scan = rnd.choice([0x48, 0x50, 0x4B, 0x4D, 0xC8, 0xD0, 0xCB, 0xCD, 0x53, 0xD3, 0x1D, 0x38, 0x39, 0x1C, rnd.randrange(256), rnd.randrange(256)])
        if rnd.random() < .15: scan = rnd.choice([0x53, 0xD3]); W16(d, 0x5A18, rnd.choice([5, 7, 0xFF, 4, 1])); d[0x5A0A] = rnd.choice([0, 1])
        p61 = rnd.randrange(256)
        rig.reset(d); rig.set_cs(0, cs); rig.ports = {0x60: scan, 0x61: p61}
        try: rig.call(CS_KEY, 0x01D4, (), regs={UC_X86_REG_AX: 0x1111, UC_X86_REG_BX: 0x2222, UC_X86_REG_CX: 0x3344, UC_X86_REG_DI: 0x5555, UC_X86_REG_DS: 0x0000}, iret=True)
        except Exception as e: print('REAL RAISED', type(e).__name__, e); bad += 1; continue
        m = IM.Input(d, cs); path = m.isr(scan, p61, MUT)
        if MUT == 1: pass
        rpath = 'reset' if rig.reset_hit else ('chain' if any(l[0] == 'chain' for l in rig.log) else 'iret')
        # the register preservation is part of the contract: AX BX CX DI and DS restored
        rr = rig.regs(); regs_ok = path == 'reset' or (rr['AX'] == 0x1111 and rr['BX'] == 0x2222 and rr['CX'] == 0x3344 and rr['DI'] == 0x5555 and rr['DS'] == 0)
        log = [l for l in rig.log if l[0] != 'chain']
        ok, got = cmp_state(rig, m); ok = ok and rpath == path and log == m.log and regs_ok
        cov[path] = cov.get(path, 0) + 1
        e = cs and (m.cw(0x0E + ((((scan & 0x7F) if not d[0x5A20] and not d[0x5A21] else cs[0x144 + (scan & 0x7F)] & 0x7F)) << 1)) >> 13)
        cov['type %d' % e] = cov.get('type %d' % e, 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, hex(scan), path, rpath, diffs(got, m), rig.log[:6], m.log[:6], regs_ok))
    return good, bad, cov, samples


def t_table(rig, rnd, rounds):
    good = bad = 0; samples = []
    for n in range(rounds):
        cs = fuzz_cs(rnd, rig); d = fuzz_ds(rnd, rig)
        tab = []
        for _ in range(rnd.randrange(0, 30)): tab.append((rnd.randrange(1, 256), rnd.randrange(65536)))
        tab.append((0, rnd.randrange(65536)))
        tab += [(rnd.randrange(1, 256), 0x1111)] * rnd.randrange(0, 3)                     # junk after the terminator: must be ignored
        raw = b''.join(struct.pack('<BH', s, w) for s, w in tab); d[0x7000:0x7000 + len(raw)] = raw
        rig.reset(d); rig.set_cs(0, cs)
        rig.call(CS_KEY, 0x02D3, (0x7000, DS))
        m = IM.Input(d, cs); m.install(tab)
        ok = rig.cs(0x500)[0x0E:0x10E] == m.cs[0x0E:0x10E] and rig.ds() == bytearray(m.m[:0xF000])
        rig.reset(d); rig.set_cs(0, cs); rig.call(CS_KEY, 0x0427, ()); m2 = IM.Input(d, cs); m2.clear_table()
        ok = ok and rig.cs(0x500)[0x0E:0x10E] == m2.cs[0x0E:0x10E] == bytes(256)
        if ok: good += 1
        else: bad += 1
    return good, bad


def t_cursor(rig, rnd, rounds):
    good = bad = 0; cov = {}; samples = []
    for n in range(rounds):
        cs = fuzz_cs(rnd, rig); d = fuzz_ds(rnd, rig)
        if rnd.random() < .3:                            # the real step tables
            pass
        else:
            for i in range(17): cs[0x112 + i] = rnd.randrange(256); cs[0x123 + i] = rnd.randrange(256)
        rig.reset(d); rig.set_cs(0, cs)
        rig.call(CS_KEY, 0x0374, (), regs={UC_X86_REG_AX: 0x1111, UC_X86_REG_BX: 0x2222, UC_X86_REG_CX: 0x3333, UC_X86_REG_DX: 0x4444})
        m = IM.Input(d, cs); m.key_cursor(MUT)
        ok, got = cmp_state(rig, m)
        cov['clamp on'] = cov.get('clamp on', 0) + (1 if m.w(0x5A10) else 0)
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, diffs(got, m)))
    return good, bad, cov, samples


def mouse_cb(state):
    def cb(rig, uc, intno):
        ax = uc.reg_read(UC_X86_REG_AX)
        rig.log.append(('int', intno, ax))
        if intno == 0x33 and ax == 3: uc.reg_write(UC_X86_REG_BX, state['bx']); uc.reg_write(UC_X86_REG_CX, 0x1111); uc.reg_write(UC_X86_REG_DX, 0x2222)
        elif intno == 0x33 and ax == 0xB: uc.reg_write(UC_X86_REG_CX, state['cx']); uc.reg_write(UC_X86_REG_DX, state['dx'])
        elif intno == 0x33 and ax == 0: uc.reg_write(UC_X86_REG_AX, 0xFFFF); uc.reg_write(UC_X86_REG_BX, 2)
        elif intno == 0x21 and ax >> 8 == 0x35:
            uc.reg_write(UC_X86_REG_BX, state['vo']); uc.reg_write(UC_X86_REG_ES, state['vs'])
        elif intno == 0x21 and ax >> 8 == 0x25:
            rig.log[-1] = ('int21set', ax & 0xFF, uc.reg_read(UC_X86_REG_DS), uc.reg_read(UC_X86_REG_DX))
        else: raise RuntimeError(f'unexpected int {intno:#x} ax {ax:#x}')
    return cb


def t_mouse(rig, rnd, rounds):
    good = bad = 0; cov = {}; samples = []; state = {}
    rig.int_cb = mouse_cb(state)
    for n in range(rounds):
        cs = fuzz_cs(rnd, rig); d = fuzz_ds(rnd, rig)
        if rnd.random() < .6:
            for i, v in enumerate((0, 2, 1, 3)): struct.pack_into('<H', cs, 0x134 + 2 * i, v)
            for i, v in enumerate((0, 0, 0x80, 0x80)): struct.pack_into('<H', cs, 0x13C + 2 * i, v)
        else:
            for i in range(4): struct.pack_into('<HH', cs, 0x134 + 2 * i, rnd.randrange(65536), 0); struct.pack_into('<H', cs, 0x13C + 2 * i, rnd.randrange(65536))
        bx = rnd.choice([0, 1, 2, 3, rnd.randrange(65536)]); state.update(bx=bx, cx=rnd.choice([rnd.randrange(-8, 9) & 0xFFFF, rnd.randrange(65536)]), dx=rnd.choice([rnd.randrange(-8, 9) & 0xFFFF, rnd.randrange(65536)]))
        if rnd.random() < .4: W16(d, 0x5338, bx & 3)
        rig.reset(d); rig.set_cs(0, cs)
        rig.call(CS_KEY, 0x03E7, ())
        m = IM.Input(d, cs); m.mouse(bx, state['cx'], state['dx'], MUT)
        ok, got = cmp_state(rig, m)
        expect = [('int', 0x33, 3)] + [('int', 0x33, 0xB)]
        ok = ok and rig.log == expect
        cov['button changed'] = cov.get('button changed', 0) + (1 if (bx & 3) != U16(d, 0x5338) else 0)
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, diffs(got, m), rig.log))
    return good, bad, cov, samples


def t_init(rig, rnd, rounds):
    """223e:0334 (mouse detect + hook) -> 0303 (keyboard hook), 0365 (restore)."""
    good = bad = 0; cov = {}; samples = []; state = {}
    rig.int_cb = mouse_cb(state)
    rig.stub(0x236A, 0x0158, 'timer_hook_add', 2)
    for n in range(rounds):
        d = fuzz_ds(rnd, rig); cs = fuzz_cs(rnd, rig)
        vo = rnd.randrange(65536); vs = rnd.choice([0x9D00, 0x9C00, 0x0000]); state.update(vo=vo, vs=vs, bx=0, cx=0, dx=0)
        mode = rnd.choice(['driver', 'iret', 'null'])
        rig.reset(d); rig.set_cs(0, cs)
        ivt33 = {'driver': (0x0010, 0x9B00), 'iret': (0x0020, 0x9B00), 'null': (0, 0)}[mode]
        rig.uc.mem_write(0, bytes(4))
        rig.uc.mem_write(0xCC, struct.pack('<HH', *ivt33))
        rig.uc.mem_write(0x9B000 + 0x10, b'\x90'); rig.uc.mem_write(0x9B000 + 0x20, b'\xcf')
        rig.call(CS_KEY, 0x0334, ())
        exp = []
        m = IM.Input(d, cs)
        lin = ivt33[1] * 16 + ivt33[0]; first = rig.uc.mem_read(lin, 1)[0] if mode != 'null' else rig.uc.mem_read(0, 1)[0]
        if not (first == 0xCF or (ivt33[0] | ivt33[1]) == 0):
            exp += [('int', 0x33, 0), ('timer_hook_add', 0x03E7, CS_KEY)]
        exp += [('timer_hook_add', 0x0374, CS_KEY), ('int', 0x21, 0x3509), ('int21set', 9, CS_KEY, 0x01D4)]
        got_cs = rig.cs(0x500)
        ok = rig.log == exp and U16(got_cs, 0x10E) == vo and U16(got_cs, 0x110) == vs and rig.ds() == bytearray(d[:0xF000])
        cov[mode] = cov.get(mode, 0) + 1
        # 0365: restore the old vector
        rig.log = []
        rig.call(CS_KEY, 0x0365, ())
        ok = ok and rig.log == [('int21set', 9, vs, vo)]
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, mode, rig.log, exp))
    return good, bad, cov, samples


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig(); fails = 0
    for name, fn in (('keyboard ISR 223e:01d4', t_isr), ('key table 223e:02d3 / 0427', t_table), ('key cursor 223e:0374 (+03ac clamp)', t_cursor),
                     ('mouse reader 223e:03e7 (+03ac)', t_mouse), ('init 223e:0334 / 0303, exit 0365', t_init)):
        r = fn(rig, rnd, rounds); good, bad = r[0], r[1]; fails += bad
        print(f'{name}: {good}/{rounds} identical, {bad} different, seed {seed}' + (f'\n  coverage: {r[2]}' if len(r) > 2 else ''))
        if len(r) > 3:
            for s in r[3]: print('  DIFF', s)
    return fails


if __name__ == '__main__': sys.exit(1 if main() else 0)

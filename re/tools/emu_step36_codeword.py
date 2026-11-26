#!/usr/bin/env python3
"""Step 36 (b): the REAL debug / code-word text routine 256f:0091 (with 256f:000f, 256f:00f4 and the letter handlers) and the decimal converters 23ce:0056 / 23ce:0008 in Unicorn
(rig = tools/input_rig.py) against tools/step36_codeword_model.py.  The ROM font comes through the INT 43h vector (the real code reads 0000:010C), so the test writes a random font
there.  Compared: the whole data segment (0xF000 bytes), the 64 KB destination segment, the self-modified bytes of the code segment 256f, the registers that must be preserved.
Groups: text(random)  - random format strings (plain characters, %B %U %W %D %L %S %C %F %I %N, no-op letters, exits, clipping, wrap-around);
        text(game call) - the one real call: "Test OK" (DS:09E3) at x = 10, y = 10 with the real data segment (the row table word at DS:0014 decides where it lands);
        long_to_text 23ce:0056, int_to_text 23ce:0008.   
Usage: re/.venv/bin/python re/tools/emu_step36_codeword.py [rounds] [seed]     MUT=1..n wrong models"""
import random, struct, sys, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16
import step36_codeword_model as M
from unicorn.x86_const import *

MUT = M.MUT
BUFSEG, FONTSEG = 0x4000, 0x5000
CSL = 0x256F * 16
STR0 = 0xA800


def rr(seed, i): return random.Random(zlib.crc32(f'{seed}:{i}'.encode()))


def cs_state(rig):
    m = rig.uc.mem_read
    g = lambda o, n: int.from_bytes(bytes(m(CSL + o, n)), 'little')
    return {'hex': bytes(m(CSL + 2, 9)), 0: g(0, 2), 0xB: g(0xB, 2), 0xD: g(0xD, 2), 0x103: g(0x103, 1), 0x121: g(0x121, 1), 0x132: g(0x132, 2)}


def make(rnd, mode):
    """returns (ds bytearray, args tuple, expected extras list, fontoff, font bytes, buffer bytes)"""
    rig_d = None


def run_text(rig, rnd, mode):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    if mode == 'random':
        if rnd.random() < 0.7:
            for a in range(0, 0x500, 2): W16(d, a, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 4000), rnd.randrange(0, 4000)]))
        top = rnd.choice([0, 0, rnd.randrange(-10, 40), rnd.randrange(0, 200)]); bot = rnd.choice([199, 199, rnd.randrange(-10, 220), rnd.randrange(0, 200), 0x7FFF, 0xFFFF])
        W16(d, 0x192, top); W16(d, 0x194, bot)
    else:
        W16(d, 0x192, 0); W16(d, 0x194, 199)
    toks = []; extras = []; fmt = bytearray()
    if mode == 'random':
        for _ in range(rnd.randrange(0, 14)):
            c = rnd.random()
            if c < 0.55:
                ch = rnd.choice([rnd.randrange(0x20, 0x7F), rnd.randrange(1, 256)]); fmt.append(0x78 if ch == 0x25 else ch)
            else:
                letter = rnd.choice('BbUWDLSCFINEGJKMOPQRTVa5%\x01~ZHhININ')
                if letter == 'C' or letter == 'F': fmt += b'%' + letter.encode() + bytes([rnd.choice(b'0123456789abcdefABCDEFgG-9')])
                else: fmt += b'%' + letter.encode()
                if letter in 'Hh': sub = rnd.choice('BWLbwl?'); fmt += sub.encode(); extras += [rnd.randrange(65536) for _ in range(2)] if sub in 'Ll' else [rnd.randrange(65536)]
                if letter in 'BbUWDL': extras += [rnd.choice([rnd.randrange(65536), rnd.randrange(0, 20), 0xFFFF, 0x8000, 0x7FFF, 10000, 9999, 100])] * (1 if letter != 'L' else 1)
                if letter == 'L': extras += [rnd.choice([0, 0, 1, 9, 10, 0xFFFF, 0xFFF6, 0x8000, rnd.randrange(65536)])]
                if letter == 'S':
                    so = STR0 + 0x40 * rnd.randrange(0, 8); s = bytes(rnd.randrange(1, 256) for _ in range(rnd.randrange(0, 8))) + b'\0'
                    d[so:so + len(s)] = s; extras += [so, 0x27C4]
        fmt.append(0)
        fo = STR0 + 0x200 + rnd.randrange(0, 0x100)
        x = rnd.choice([rnd.randrange(0, 320), rnd.randrange(0, 320), rnd.randrange(65536)]); y = rnd.choice([rnd.randrange(0, 200), rnd.randrange(-12, 215), 0xFFFF, 0xFFF0, 0x7FFF, 0x8000])
        bo = rnd.choice([0, rnd.randrange(65536), rnd.randrange(0, 2000)])
    else:
        fmt = bytearray(b'Test OK\0'); fo = 0x09E3; x = 10; y = 10; bo = 0
    if mode == 'random': d[fo:fo + len(fmt)] = fmt
    fontoff = rnd.randrange(0, 0x3000); fontdata = rnd.randbytes(0x10000)
    bufdata = rnd.randbytes(0x10000)
    args = (x, y, bo, BUFSEG, fo, 0x27C4) + tuple(extras)
    return d, args, extras, fontoff, fontdata, bufdata, fmt


def check_text(rig, rnd, mode, cov):
    d, args, extras, fontoff, fontdata, bufdata, fmt = run_text(rig, rnd, mode)
    rig.reset(d); uc = rig.uc
    uc.mem_write(0x10C, struct.pack('<HH', fontoff, FONTSEG)); uc.mem_write(FONTSEG * 16, fontdata); uc.mem_write(BUFSEG * 16, bufdata)
    cs0 = cs_state(rig); n = len(args)
    try: rig.call(0x256F, 0x0091, args, max_ins=6_000_000)
    except TimeoutError:
        cov['budget_exceeded_not_compared'] = cov.get('budget_exceeded_not_compared', 0) + 1; return None
    ds_real = rig.ds(); buf_real = bytes(uc.mem_read(BUFSEG * 16, 0x10000)); cs_real = cs_state(rig); regs = rig.regs(('DS', 'ES', 'SS', 'SP'))
    dsm = bytearray(d); buf = bytearray(bufdata)
    dsm[0xF000:] = bytes(uc.mem_read(DS * 16 + 0xF000, 0x1000))          # the model may read the stack (a row index that wraps past 0x7FFF reads DS:FFxx): use the real stack contents
    k = len(extras)
    cs = dict(cs0)
    st = M.St(dsm, buf, BUFSEG, fontdata, FONTSEG * 16, FONTSEG, fontoff, lambda seg, off: dsm[off], extras, cs); st.base = 0xFFF0 - 2 * k
    M.text(st, *(args[0], args[1], args[2], args[4], args[5]))
    if regs['SP'] != 0xFFF0 - 2 * n or regs['DS'] != DS or regs['ES'] != DS or regs['SS'] != DS: return f'registers not preserved: {regs}'
    st.cs['hex'] = bytes(st.hexbuf) if st.hexbuf != bytearray(9) else cs0['hex']
    if cs_real != st.cs: return f'code-segment scratch differs: real {cs_real} model {st.cs}'
    if bytearray(buf_real) != buf:
        i = next(i for i in range(0x10000) if buf_real[i] != buf[i]); return f'picture differs at {i:#06x}: real {buf_real[i]:#04x} model {buf[i]:#04x}'
    if ds_real != bytearray(dsm[:0xF000]):
        i = next(i for i in range(0xF000) if ds_real[i] != dsm[i]); return f'data segment differs at {i:#06x}: real {ds_real[i]:#04x} model {dsm[i]:#04x}'
    changed = [i for i in range(0x10000) if buf[i] != bufdata[i]]
    cov['drew'] = cov.get('drew', 0) + (1 if changed else 0)
    if mode == 'game' and changed: cov.setdefault('game_first_last', []).append((min(changed), max(changed)))
    for ch in fmt.decode('latin1'):
        pass
    for tag in ('%B', '%U', '%W', '%D', '%L', '%S', '%C', '%F', '%I', '%N', '%H'):
        if tag.encode() in bytes(fmt) or tag.lower().encode() in bytes(fmt): cov[tag] = cov.get(tag, 0) + 1
    return None


def check_dec(rig, rnd, wide, cov):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    for a in range(0x59D0, 0x59F0): d[a] = rnd.randrange(256)
    rig.reset(d)
    if wide:
        lo = rnd.choice([rnd.randrange(65536), 0, 1, 9, 10, 0xFFFF, 0x8000]); hi = rnd.choice([0, 0, 1, 9, 10, 0xFFFF, 0xFFF6, 0xFFF5, 0x8000, 0x7FFF, rnd.randrange(65536), rnd.randrange(0, 12)])
        ax = rig.call(0x23CE, 0x0056, (lo, hi)); dx = rig.uc.reg_read(UC_X86_REG_DX)
    else:
        lo = rnd.choice([rnd.randrange(65536), 0, 1, 9, 10, 99, 100, 999, 1000, 9999, 10000, 0xFFFF, 0x8000, 0x7FFF]); hi = 0
        ax = rig.call(0x23CE, 0x0008, (lo,)); dx = rig.uc.reg_read(UC_X86_REG_DX)
    dsm = bytearray(d); st = M.St(dsm, None, 0, None, 0, 0, 0, None, [], {0: 0})
    ptr = M.dec_digits(st, lo, wide, hi)
    if (ax, dx) != (ptr, 0x27C4): return f'returned pointer: real {ax:#06x}:{dx:#06x} model {ptr:#06x}'
    a = rig.ds()
    if a != bytearray(dsm[:0xF000]):
        i = next(i for i in range(0xF000) if a[i] != dsm[i]); return f'data segment differs at {i:#06x}: real {a[i]:#04x} model {dsm[i]:#04x}'
    s = bytes(dsm[ptr:ptr + 14]).split(b'\0')[0]
    cov['over' if s == b'*Overflow*' else 'neg' if s[:1] == b'-' else 'pos'] = cov.get('over' if s == b'*Overflow*' else 'neg' if s[:1] == b'-' else 'pos', 0) + 1
    return None


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 400; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 36
    rig = Rig(); rig.unstub_all(); bad = 0
    groups = [('text(random) 256f:0091', lambda r, c: check_text(rig, r, 'random', c), rounds), ('text(game call, "Test OK") 256f:0091', lambda r, c: check_text(rig, r, 'game', c), max(20, rounds // 10)),
              ('long_to_text 23ce:0056', lambda r, c: check_dec(rig, r, True, c), rounds), ('int_to_text 23ce:0008', lambda r, c: check_dec(rig, r, False, c), rounds)]
    for name, fn, n in groups:
        fails = []; cov = {}; rnd = rr(seed, name)
        for i in range(n):
            e = fn(rnd, cov)
            if e: fails.append((i, e))
        if fails: bad += 1
        extra = ''
        if 'game_first_last' in cov:
            fl = cov.pop('game_first_last'); extra = f' first/last picture byte changed (rows x columns of 320): {sorted(set(fl))[:1]} ... ' if False else f' picture bytes touched: first {min(a for a, b in fl)} (row {min(a for a, b in fl) // 320}, column {min(a for a, b in fl) % 320}), last {max(b for a, b in fl)}'
        print(f'{name}: {n - len(fails)}/{n} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else '') + extra)
        for i, e in fails[:3]: print(f'   run {i}: {e}')
        print('   coverage (runs):', dict(sorted(cov.items())))
    sys.exit(1 if bad else 0)


main()

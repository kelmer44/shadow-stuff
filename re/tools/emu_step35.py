#!/usr/bin/env python3
"""Step 35: the REAL 2546:0109 (present frame) and 2004:04e8 (dotted clipped line) in Unicorn (rig = tools/input_rig.py, SHADOW.EXE at 1000 with relocations,
SS == DS) against tools/step35_model.py (Python written from the assembly).
 present: real 2546:00e0 (vertical-retrace wait) runs inside; the two hooks DS:5A22 / 5A26 are stand-ins that log their argument; port 3DA reads come from a script shared by
          the real run and the model (same bytes in the same order); the screen copy is checked over both full 64 KB segments (also with segment wrap and overlapping source/destination).
 line:    no outside call at all; random lines against random clip windows (inside / rejected / clipped at one or both ends / degenerate / huge coordinates that make the CPU's own
          divide fault); the model must predict the fault exactly.
Compared: whole data segment (0xF000 bytes), both screen segments (64 KB each), the ordered outside log, the registers a caller can rely on (DS ES SI DI BP SS SP) and the stack.
Usage: re/.venv/bin/python re/tools/emu_step35.py [present|line] [rounds] [seed]      MUT=1..9 (present) / 11..27 (line): deliberately wrong models, the test must fail."""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import step35_model as M
from unicorn import UcError
from unicorn.x86_const import *

MUT = M.MUT
SEGS = [0x5000, 0x6000, 0x7000, 0x8000]
HOOK_SEG = 0x9000


class Ports:
    """scripted reads of port 3DA: the real run and the model read the same list in the same order"""
    def __init__(self, rnd, n=4000, p=0.5):
        self.v = [(rnd.randrange(256) & ~8) | (8 if rnd.random() < p else 0) for _ in range(n)]; self.i = 0
    def __getitem__(self, port):
        assert port == 0x3DA, f'unexpected port {port:#x}'
        v = self.v[self.i]; self.i += 1; return v
    def next(self):
        v = self.v[self.i]; self.i += 1; return v


class DSView:
    def __init__(self, b): self.b = b
    def w(self, off): return struct.unpack_from('<H', self.b, off)[0]
    def setw(self, off, v): struct.pack_into('<H', self.b, off, v & 0xFFFF)


def new_rig():
    rig = Rig(); rig.unstub_all(); rig.fault = False
    def cb(r, uc, n):
        r.fault = True; uc.emu_stop()          # the line routine never executes INT: any interrupt here is a CPU exception (divide error, or the double fault the empty vector table turns it into): the run ends
    rig.int_cb = cb
    # divide error: real mode delivers INT 0 through the vector table; point it at a stop address so the run ends there (and say so)
    FAULT = 0x9E00
    rig.uc.mem_write(0, struct.pack('<HH', 0, FAULT))
    from unicorn import UC_HOOK_CODE
    def stop(uc, addr, size, ud): rig.fault = True; uc.emu_stop()
    rig.uc.hook_add(UC_HOOK_CODE, stop, begin=FAULT * 16, end=FAULT * 16)
    return rig


def window(rig, seg): return bytearray(rig.uc.mem_read(seg * 16, 0x10000))


def regs_check(rig, want, what):
    got = rig.regs(('DS', 'ES', 'SI', 'DI', 'BP', 'SS', 'SP'))
    for k, v in want.items():
        if got[k] != v: return f'{what}: register {k} real {got[k]:#06x} model {v:#06x}'
    return None


# ---------------------------------------------------------------------------------------------------------------------------------- present
def run_present(box, rnd, cov):
    rig = box[0]
    rig.stub(HOOK_SEG, 0x10, 'hook1', 1); rig.stub(HOOK_SEG, 0x20, 'hook2', 1)
    ds = bytearray(rig.dseg0); d = DSView(ds)
    kind = rnd.choice(['apart', 'apart', 'same', 'overlap'])
    if kind == 'apart':
        s, t = rnd.sample(SEGS, 2); so = rnd.randrange(0, 0x10000, 2); do = rnd.randrange(0, 0x10000, 2)
    elif kind == 'same':
        s = t = rnd.choice(SEGS); so = rnd.randrange(0, 0x10000, 2); do = rnd.randrange(0, 0x10000, 2)
    else:
        s = t = rnd.choice(SEGS); so = rnd.randrange(0, 0x10000, 2); do = (so + 2 * rnd.randrange(-300, 300)) & 0xFFFE
    df = 1 if rnd.random() < 0.15 else 0
    d.setw(0x59F0, so); d.setw(0x59F2, s); d.setw(0x59F4, do); d.setw(0x59F6, t)
    d.setw(0x5A22, 0x10); d.setw(0x5A24, HOOK_SEG); d.setw(0x5A26, 0x20); d.setw(0x5A28, HOOK_SEG)
    d.setw(0x5A1E, rnd.choice([0, 1, 0xFFFF, rnd.randrange(65536)]))
    rig.reset(ds)
    mem = bytearray(0x100000)
    for sg in set(SEGS):
        blk = rnd.randbytes(0x10000); rig.uc.mem_write(sg * 16, blk); mem[sg * 16:sg * 16 + 0x10000] = blk
    ports = Ports(rnd, p=rnd.choice([0.5, 0.5, 0.1, 0.9])); rig.ports = ports
    ports_m = Ports(random.Random(0), 1); ports_m.v = list(ports.v); ports_m.i = 0
    start = dict(ES=rnd.randrange(65536), SI=rnd.randrange(65536), DI=rnd.randrange(65536), BP=rnd.randrange(65536), DS=rnd.randrange(65536))
    regs = {UC_X86_REG_ES: start['ES'], UC_X86_REG_SI: start['SI'], UC_X86_REG_DI: start['DI'], UC_X86_REG_BP: start['BP'], UC_X86_REG_DS: start['DS'],
            UC_X86_REG_EFLAGS: 2 | (0x400 if df else 0)}
    rig.call(0x2546, 0x0109, (), regs=regs, max_ins=3_000_000)
    mlog, mout = M.present_model(mem, d, None, None, ports_m, df)
    if rig.fault: return 'real run raised a divide error'
    if rig.log != mlog: return f'log differs: real {rig.log[:6]}.. ({len(rig.log)}) model {mlog[:6]}.. ({len(mlog)})'
    if ports.i != ports_m.i: return f'port reads real {ports.i} model {ports_m.i}'
    if rig.ds() != bytearray(ds[:0xF000]): 
        a, b = rig.ds(), ds
        i = next(i for i in range(0xF000) if a[i] != b[i]); return f'data segment differs at {i:#06x}: real {a[i]:#04x} model {b[i]:#04x}'
    for sg in set(SEGS):
        if window(rig, sg) != mem[sg * 16:sg * 16 + 0x10000]:
            a = window(rig, sg); b = mem[sg * 16:sg * 16 + 0x10000]; i = next(i for i in range(0x10000) if a[i] != b[i])
            return f'screen segment {sg:04x} differs at {i:#06x}: real {a[i]:#04x} model {b[i]:#04x}'
    want = dict(DS=start['DS'], ES=start['ES'], SI=start['SI'], DI=start['DI'], BP=start['BP'], SS=DS, SP=0xFFF0 - 4 + 4)
    got = rig.regs(('DS', 'ES', 'SI', 'DI', 'BP', 'SS', 'SP', 'AX', 'CX', 'DX'))
    for k in ('DS', 'ES', 'SI', 'DI', 'BP', 'SS'):
        if got[k] != want[k]: return f'register {k} real {got[k]:#06x} expected {want[k]:#06x}'
    if got['SP'] != 0xFFF0 - 4 + 4: return f'SP real {got["SP"]:#06x} expected {0xFFF0:#06x}'
    if (got['AX'], got['CX'], got['DX']) != (mout['AX'], mout['CX'], mout['DX']): return f'AX/CX/DX real {got["AX"]:#x},{got["CX"]:#x},{got["DX"]:#x} model {mout}'
    cov[('kind', kind)] = cov.get(('kind', kind), 0) + 1
    if df: cov['df=1'] = cov.get('df=1', 0) + 1
    if (so + 64000) > 0xFFFF or (do + 64000) > 0xFFFF: cov['offset wrap'] = cov.get('offset wrap', 0) + 1
    cov[('port reads', min(ports.i, 12))] = cov.get(('port reads', min(ports.i, 12)), 0) + 1
    return None


# ---------------------------------------------------------------------------------------------------------------------------------- line
def run_line(box, rnd, cov):
    rig = box[0]
    ds = bytearray(rig.dseg0); d = DSView(ds)
    seg = rnd.choice(SEGS); off = rnd.choice([0, 0, 0, rnd.randrange(0, 0x400, 2), rnd.randrange(0, 0x10000, 2)])
    r = rnd.random()
    if r < 0.12: clip = (0, 199, 0, 319)
    elif r < 0.20: clip = (rnd.randrange(0, 10), rnd.randrange(190, 216), rnd.randrange(-60, 10), rnd.randrange(310, 380))     # beyond the screen to the right and below (y stays >= 0: a negative row index would read the harness's stack): the original has no bounds check
    else:
        ya, yb = sorted((rnd.randrange(0, 200), rnd.randrange(0, 200))); xa, xb = sorted((rnd.randrange(0, 320), rnd.randrange(0, 320))); clip = (ya, yb, xa, xb)
    ymin, ymax, xmin, xmax = clip
    for o, v in ((0x192, ymin), (0x194, ymax), (0x196, xmin), (0x198, xmax), (0x59F0, off), (0x59F2, seg)): d.setw(o, v)
    kind = rnd.choice(['in', 'rej', 'one', 'both', 'rand', 'rand', 'axis', 'degenerate', 'huge'])
    def inside(): return rnd.randrange(xmin, xmax + 1), rnd.randrange(ymin, ymax + 1)
    def outside():
        while True:
            x, y = rnd.randrange(xmin - 150, xmax + 150), rnd.randrange(ymin - 120, ymax + 120)
            if not (xmin <= x <= xmax and ymin <= y <= ymax): return x, y
    if kind == 'in': (x1, y1), (x2, y2) = inside(), inside()
    elif kind == 'rej':
        side = rnd.randrange(4); pts = []
        for _ in range(2):
            if side == 0: pts.append((rnd.randrange(xmin - 200, xmin), rnd.randrange(ymin - 100, ymax + 100)))
            elif side == 1: pts.append((rnd.randrange(xmax + 1, xmax + 200), rnd.randrange(ymin - 100, ymax + 100)))
            elif side == 2: pts.append((rnd.randrange(xmin - 100, xmax + 100), rnd.randrange(ymin - 100, ymin)))
            else: pts.append((rnd.randrange(xmin - 100, xmax + 100), rnd.randrange(ymax + 1, ymax + 100)))
        (x1, y1), (x2, y2) = pts
    elif kind == 'one':
        (x1, y1), (x2, y2) = (inside(), outside()) if rnd.random() < 0.5 else (outside(), inside())
    elif kind == 'both': (x1, y1), (x2, y2) = outside(), outside()
    elif kind == 'axis':
        x1, y1 = rnd.choice([inside(), outside()]); x2, y2 = (x1, rnd.randrange(-80, 300)) if rnd.random() < 0.5 else (rnd.randrange(-80, 400), y1)
    elif kind == 'degenerate':
        x1, y1 = rnd.choice([inside(), outside()]); x2, y2 = (x1, y1) if rnd.random() < 0.6 else (x1 + rnd.randrange(-1, 2), y1 + rnd.randrange(-1, 2))
    elif kind == 'huge': (x1, y1), (x2, y2) = [(rnd.randrange(-32768, 32768), rnd.randrange(-32768, 32768)) for _ in range(2)]
    else: (x1, y1), (x2, y2) = [(rnd.randrange(-100, 430), rnd.randrange(-100, 310)) for _ in range(2)]
    colour = rnd.randrange(65536)
    base = rnd.randbytes(0x10000)
    rig.reset(ds); rig.uc.mem_write(seg * 16, base)
    rig.fault = False
    start = dict(ES=rnd.randrange(65536), SI=rnd.randrange(65536), DI=rnd.randrange(65536), BP=rnd.randrange(65536))
    regs = {UC_X86_REG_ES: start['ES'], UC_X86_REG_SI: start['SI'], UC_X86_REG_DI: start['DI'], UC_X86_REG_BP: start['BP']}
    arg = [v & 0xFFFF for v in (x1, y1, x2, y2, colour)]
    # the model first (it works on its own copy of the data segment and of the screen window)
    writes, dsw = [], {}
    try:
        res = M.line_model(lambda y: d.w((y * 2) & 0xFFFF), clip, *arg, off, writes, dsw)
    except M.DivideError as e:
        res = 'fault'
    except M.ModelLoop:
        res = 'model did not terminate'
    try:
        rig.call(0x2004, 0x04E8, arg, regs=regs, max_ins=3_000_000)
        real_fault = rig.fault
    except TimeoutError:
        real_fault = rig.fault
        if not real_fault:
            if res == 'model did not terminate':          # both loop forever: the clipping loop of the original really can cycle for far-out coordinates
                cov['neither terminates (real and model)'] = cov.get('neither terminates (real and model)', 0) + 1; box[0] = new_rig(); return None
            return f'real routine did not return (instruction limit) args {arg} clip {clip} model {res}'
    except UcError as e:
        return f'unicorn error {e}'
    except RuntimeError as e:
        return f'{e} (args {arg}, clip {clip}, model {res})'
    if real_fault or res == 'fault':
        box[0] = new_rig()          # after a CPU exception the emulator is not trusted for the next run (it can stop silently at the next divide): start a fresh one
        if real_fault and res == 'fault': cov['divide fault (real and model)'] = cov.get('divide fault (real and model)', 0) + 1; return None
        return f'fault mismatch: real {"fault" if real_fault else "no fault"}, model {res}'
    scr = bytearray(base)
    for o, v in writes: scr[o] = v
    for o, v in dsw.items(): W16(ds, o, v)
    if window(rig, seg) != scr:
        a = window(rig, seg); i = next(i for i in range(0x10000) if a[i] != scr[i]); return f'screen differs at {i:#06x}: real {a[i]:#04x} model {scr[i]:#04x} (model {res}, {len(writes)} pixels, args {arg}, clip {clip})'
    if rig.ds() != bytearray(ds[:0xF000]):
        a = rig.ds(); i = next(i for i in range(0xF000) if a[i] != ds[i]); return f'data segment differs at {i:#06x}: real {a[i]:#04x} model {ds[i]:#04x} (args {arg}, clip {clip})'
    got = rig.regs(('DS', 'ES', 'SI', 'DI', 'BP', 'SS', 'SP'))
    for k, v in (('DS', DS), ('ES', start['ES']), ('SI', start['SI']), ('DI', start['DI']), ('BP', start['BP']), ('SS', DS), ('SP', 0xFFF0 - 10)):
        if got[k] != v: return f'register {k} real {got[k]:#06x} expected {v:#06x}'
    cov[res] = cov.get(res, 0) + 1; cov[('kind', kind)] = cov.get(('kind', kind), 0) + 1
    if 0x4B28 in dsw: cov['clipped'] = cov.get('clipped', 0) + 1
    if res == 'drawn':
        cov['pixels>1'] = cov.get('pixels>1', 0) + (len(writes) > 1)
        if abs(x2 - x1) > abs(y2 - y1): cov['shallow'] = cov.get('shallow', 0) + 1
        else: cov['steep'] = cov.get('steep', 0) + 1
    return None


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'both'
    rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 1000; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 35
    bad = 0
    for name, fn in (('present 2546:0109', run_present), ('line 2004:04e8', run_line)):
        if which not in ('both', name.split()[0]): continue
        rnd = random.Random(seed); box = [new_rig()]; cov = {}; fails = []
        for n in range(rounds):
            e = fn(box, rnd, cov)
            if e: fails.append((n, e))
        print(f'{name}: {rounds - len(fails)}/{rounds} identical (seed {seed}), {len(fails)} different' + (f', MUT={MUT}' if MUT else ''))
        for n, e in fails[:3]: print(f'   run {n}: {e}')
        print('   coverage:', {str(k): v for k, v in sorted(cov.items(), key=str)})
        bad += len(fails)
    sys.exit(1 if bad else 0)


main()

#!/usr/bin/env python3
"""Module 112A input handling: the REAL routines in Unicorn against tools/input_model.py (class Keys), WHOLE data segment + the log of every outside call (name and arguments) compared.
  112a:38f4 in-game key dispatcher (incl. the 7-key code word)   112a:0006 wait until all inputs are released (three spin loops, run for real with scripted releases)
  112a:04c7 verb bar redraw   112a:2e01 verb popup (stubs: frame presenter 2546:0109 applies the scripted mouse / key changes, the verb screens return scripted values)
Outside routines are stubs (arguments recorded, not run): see STUBS. A routine the original could never leave (the 04c7 loop) is counted as 'hang', both sides must hang.
Usage: re/.venv/bin/python re/tools/emu_verbs.py [rounds] [seed]       MUT=1..6 : wrong models, the test must fail"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import input_model as IM
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *

MUT = int(os.environ.get('MUT', '0'))
S = 0x112A
DISPATCH_STUBS = [(S, 0x0006, 'wait', 0), (S, 0x24BD, 'f24bd', 0), (S, 0x2788, 'f2788', 0), (S, 0x2998, 'f2998', 0), (S, 0x1E9E, 'f1e9e', 0), (S, 0x2E01, 'verb_popup', 0), (S, 0x37BF, 'f37bf', 0),
                  (0x168F, 0x05D4, 'f168f_05d4', 0), (0x168F, 0x1F9F, 'f168f_1f9f', 0), (0x2282, 0x041B, 'cursor', 3), (0x1062, 0x01A1, 'show', 2), (0x256F, 0x0091, 'text', 6)]


def setup(rig, kind, rets=None, script_state=None):
    rig.unstub_all()
    if kind == 'dispatch':
        for sg, of, nm, n in DISPATCH_STUBS: rig.stub(sg, of, nm, n)
    elif kind == 'bar':
        rig.stub(0x207C, 0x0483, 'draw_element', 5); rig.stub(S, 0x03A1, 'verb_item', 6)
    elif kind == 'popup':
        rig.stub(0x207C, 0x0483, 'draw_element', 5); rig.stub(S, 0x03A1, 'verb_item', 6)
        def release(r, a):
            for ad, n in ((0x5A0C, 2), (0x5A06, 1), (0x5A04, 1)): r.uc.mem_write(DS * 16 + ad, bytes(n))
            return 0
        def present(r, a):
            t = script_state['t']; script_state['t'] += 1
            for ad, (v, n) in script_state['script'](t).items(): r.uc.mem_write(DS * 16 + ad, struct.pack('<H', v & 0xFFFF)[:n])
            return 0
        def q(name): return lambda r, a: (script_state['rets'][name].pop(0) if script_state['rets'][name] else 0)
        rig.stub(S, 0x0006, 'wait', 0, release); rig.stub(S, 0x001C, 'sound_stop', 0); rig.stub(0x1062, 0x01A1, 'show', 2); rig.stub(0x24CB, 0x000E, 'copy_screen', 4)
        rig.stub(0x2282, 0x041B, 'cursor', 3); rig.stub(0x2546, 0x0109, 'present', 0, present)
        for of, nm in ((0x2788, 'f2788'), (0x2998, 'f2998'), (0x37BF, 'f37bf'), (0x1E9E, 'f1e9e')): rig.stub(S, of, nm, 0, q(nm))
        rig.stub(0x1B34, 0x1547, 'load_bg', 0)


def base_ds(rnd, rig):
    d = bytearray(rig.dseg0)
    for a in (0x5A06, 0x5A04): d[a] = 0
    return d


# ---------------------------------------------------------------- 38f4
def t_dispatch(rig, rnd, rounds):
    setup(rig, 'dispatch'); good = bad = 0; cov = {}; samples = []
    for n in range(rounds):
        d = base_ds(rnd, rig)
        if rnd.random() < .5: W16(d, 0x55A, rnd.choice([0, 1, 2, 3, 4, 5, 6, 7, 7, 8, rnd.randrange(65536)]))
        if rnd.random() < .15:
            for i in range(0, 14, 2): W16(d, 0x54C + i, rnd.randrange(256))
        key = rnd.choice([0, 0, 0x0F, 0x14, 0x16, 0x17, 0x18, 0x19, 0x1C, 0x20, 0x22, 0x26, 0x27, 0x2E, 0x23, 0x15, 0x1D, 0x28, rnd.randrange(256), 7, 8])
        d[0x5A06] = key; W16(d, 0x5A0C, rnd.choice([0, 0, 1, 2, 3, rnd.randrange(65536)])); d[0x60BE] = rnd.randrange(256)
        for a in (0x5E82, 0x5E84, 0x60E4, 0x60DA, 0x60E2): W16(d, a, rnd.randrange(65536))
        rig.reset(d)
        try: rig.call(S, 0x38F4, ())
        except Exception as e: print('REAL RAISED', type(e).__name__, e); bad += 1; continue
        m = IM.Keys(d, mut=MUT); m.key_dispatch()
        got = rig.ds(); ok = got == bytearray(m.m[:0xF000]) and rig.log == m.log
        k = (d[0x5A06] if not (U16(d, 0x5A0C) & 1) else 0x0F)
        cov[m.log[0][0] if m.log else 'none'] = cov.get(m.log[0][0] if m.log else 'none', 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, hex(key), rig.log, m.log, [(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:6]))
    return good, bad, cov, samples


def t_cheat(rig, rnd, rounds):
    """The seven-key sequence 2E 14 23 16 26 23 16 (C T H U L H U on a US keyboard) typed over successive calls, with wrong keys and idle ticks mixed in. DS persists between the calls."""
    setup(rig, 'dispatch'); good = bad = 0; shown = 0; samples = []
    for n in range(rounds):
        d = base_ds(rnd, rig); W16(d, 0x55A, 0)
        seq = [0x2E, 0x14, 0x23, 0x16, 0x26, 0x23, 0x16]
        keys = []
        i = 0
        while i < 7:
            r = rnd.random()
            if r < .15: keys.append(rnd.choice([0, 0x15, 0x2E, rnd.randrange(256)]))        # noise: a wrong key or an idle tick resets (idle does not)
            else: keys.append(seq[i]); i += 1
        keys += [0, 0, rnd.choice([0, 0x14])]
        rig.reset(d); m = IM.Keys(d, mut=MUT); ok = True
        for key in keys:
            rig.uc.mem_write(DS * 16 + 0x5A06, bytes([key])); m.m[0x5A06] = key
            rig.log = []; m.log = []
            rig.call(S, 0x38F4, ()); m.key_dispatch()
            got = rig.ds()
            if not (got == bytearray(m.m[:0xF000]) and rig.log == m.log): ok = False; samples.append((n, keys, rig.log, m.log)); break
            shown += sum(1 for l in rig.log if l[0] == 'text')
        if ok: good += 1
        else: bad += 1
    return good, bad, {'"Test OK" text calls': shown}, samples[:2]


# ---------------------------------------------------------------- 0006 (spin loops, real code, scripted releases)
def t_wait(rig, rnd, rounds):
    rig.unstub_all(); good = bad = 0; samples = []; hooks = []
    state = {}
    def head(uc, addr, size, ud):
        state['n'] += 1; n = state['n']; r = random.Random(state['seed'] * 1000 + n)
        scr = script(state['seed'], n)
        for ad, v, sz in scr: uc.mem_write(DS * 16 + ad, struct.pack('<H', v)[:sz])
    def script(seed, n):
        r = random.Random(seed * 1000 + n)
        if n >= state['K']: return [(0x5A0C, 0, 2), (0x5A06, 0, 1), (0x5A04, 0, 1)]
        out = []
        if r.random() < .5: out.append(r.choice([(0x5A0C, r.randrange(4), 2), (0x5A06, r.randrange(256), 1), (0x5A04, r.randrange(16), 1), (0x5A0C, 0, 2), (0x5A06, 0, 1), (0x5A04, 0, 1)]))
        return out
    for a in (0x0006, 0x000D, 0x0014): hooks.append(rig.uc.hook_add(UC_HOOK_CODE, head, begin=S * 16 + a, end=S * 16 + a))
    cov = {'loop heads run': 0}
    for n in range(rounds):
        d = base_ds(rnd, rig); W16(d, 0x5A0C, rnd.choice([0, 1, 2, 3])); d[0x5A06] = rnd.choice([0, 0, 0x14, 0x3B]); d[0x5A04] = rnd.choice([0, 0, 1, 8, 0x80])
        state.update(n=0, seed=rnd.randrange(10**6), K=rnd.randrange(1, 30))
        rig.reset(d)
        try: rig.call(S, 0x0006, ())
        except Exception as e: print('REAL RAISED', type(e).__name__, e); bad += 1; continue
        real_n = state['n']; got = rig.ds()
        m = IM.Keys(d, mut=MUT); cnt = [0]
        def mh(n):
            cnt[0] = n
            for ad, v, sz in script(state['seed'], n): (m.sw if sz == 2 else m.sb)(ad, v)
        m.wait_released(mh)
        ok = got == bytearray(m.m[:0xF000]) and cnt[0] == real_n          # same state AND the same number of loop-head evaluations
        cov['loop heads run'] += real_n
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, real_n, cnt[0]))
    for h in hooks: rig.uc.hook_del(h)
    return good, bad, cov, samples


# ---------------------------------------------------------------- 04c7
def avoid_stack(d):
    """the selected index 55e addresses DS:392A + 2*index: keep that inside the compared 0xF000 bytes (the harness stack lives above them)"""
    if (0x392A + 2 * U16(d, 0x55E)) & 0xFFFF >= 0xF000: W16(d, 0x55E, 0)


def fuzz_bar(rnd, rig):
    d = base_ds(rnd, rig)
    if rnd.random() < .5:
        for i in range(0, 512, 2): W16(d, 0x392A + i, rnd.choice([1, 1, 1, 1, 1, 1, 0, 2, 0xFFFF, rnd.randrange(65536)]))
    if rnd.random() < .85: W16(d, 0x392A, 1)
    W16(d, 0x55E, rnd.choice([0, 1, 2, 3, 6, 0xFFFF, 255, 256, 0x8000, rnd.randrange(65536)]))
    for a in (0x5DB4, 0x5DB6, 0x5DAA, 0x5DAC): W16(d, a, rnd.randrange(65536))
    avoid_stack(d)
    return d


def t_bar(rig, rnd, rounds):
    setup(rig, 'bar'); good = bad = hang = 0; samples = []; cov = {'55e reselected': 0, 'drawn item': 0}
    for n in range(rounds):
        d = fuzz_bar(rnd, rig); v = rnd.choice([0, 1, 2, 3, 4, 5, 6, rnd.randrange(65536)]); cnt = rnd.randrange(256)
        rig.reset(d); m = IM.Keys(d, mut=MUT); real_hang = model_hang = False
        try: rig.call(S, 0x04C7, (v, cnt), max_ins=20000)
        except TimeoutError: real_hang = True
        try: m.verb_bar(v, cnt)
        except IM.Hang: model_hang = True
        if real_hang or model_hang:
            if real_hang == model_hang: hang += 1; continue
            bad += 1; samples.append((n, 'hang mismatch', real_hang, model_hang)); continue
        got = rig.ds(); ok = got == bytearray(m.m[:0xF000]) and rig.log == m.log
        cov['55e reselected'] += U16(d, 0x55E) != m.w(0x55E); cov['drawn item'] += any(l[0] == 'verb_item' for l in m.log)
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, rig.log, m.log))
    cov['both hang (skipped, same behaviour)'] = hang
    return good, bad, cov, samples


# ---------------------------------------------------------------- 2e01
def make_script(rnd):
    T = rnd.randrange(3, 25); ev = {}
    for t in range(T):
        e = {}
        r = rnd.random()
        if r < .5:
            rects = [(6, 4, 41, 34), (51, 4, 86, 34), (96, 4, 131, 34), (141, 4, 176, 34), (186, 4, 221, 34), (231, 4, 266, 34), (276, 4, 311, 34)]
            if rnd.random() < .7:
                x1, y1, x2, y2 = rnd.choice(rects); e[0x5A14] = (rnd.randrange(x1 - 2, x2 + 3), 2); e[0x5A16] = (rnd.randrange(y1 - 2, y2 + 3), 2)
            else: e[0x5A14] = (rnd.randrange(0, 320), 2); e[0x5A16] = (rnd.randrange(0, 200), 2)
        r = rnd.random()
        if r < .25: e[0x5A0C] = (rnd.choice([1, 2, 2, 2, 3]), 2)
        elif r < .45: e[0x5A04] = (rnd.choice([4, 8, 4, 8, 12, 1, 2]), 1)
        elif r < .65: e[0x5A06] = (rnd.choice([0x14, 0x16, 0x18, 0x1C, 0x20, 0x22, 0x26, 0x27, 0x0F, 0x01, 0x1D, 0x30, rnd.randrange(256)]), 1)
        ev[t] = e
    last = T + 1
    def script(t):
        if t in ev: return ev[t]
        if t >= last: return {0x5A0C: (1, 2)}                # force the right button so every run ends
        return {}
    return script


def t_popup(rig, rnd, rounds):
    good = bad = hang = 0; samples = []; cov = {}
    st = {}
    setup(rig, 'popup', script_state=st)
    for n in range(rounds):
        d = base_ds(rnd, rig)
        for a in (0x5DAE, 0x5DB4, 0x5DB6, 0x5DAA, 0x5DAC, 0x59F4, 0x59F6, 0x59F0, 0x59F2, 0x5E82, 0x5E84, 0x562, 0x60E4, 0x60DA, 0x60E2): W16(d, a, rnd.randrange(65536))
        W16(d, 0x562, rnd.choice([0, 1, 2, 3, 4, 5, 6, 7, 0xFFFF, rnd.randrange(65536)])); W16(d, 0x55E, rnd.choice([0, 1, 2, 3, 6, rnd.randrange(65536)]))
        W16(d, 0x5A14, rnd.randrange(-5, 330)); W16(d, 0x5A16, rnd.randrange(-5, 205)); W16(d, 0x5A0C, rnd.choice([0, 0, 3])); d[0x5A06] = rnd.choice([0, 0, 1]); d[0x5A04] = rnd.choice([0, 0, 4])
        avoid_stack(d)
        for i in range(0, 512, 2): W16(d, 0x392A + i, 1)
        if rnd.random() < .05: W16(d, 0x392A, 0)
        if rnd.random() < .1:                                                      # perturbed verb rectangles: ids, and positions
            for i in range(7): W16(d, 0x6FE + 10 * i + 8, rnd.choice([i, i, i, rnd.randrange(8), 0xFFFF]))
        script = make_script(rnd); rets = {k: [rnd.choice([0, 1, 5]) for _ in range(30)] for k in ('f2788', 'f2998', 'f37bf', 'f1e9e')}
        st['script'] = script; st['t'] = 0; st['rets'] = {k: list(v) for k, v in rets.items()}
        rig.reset(d); real_hang = model_hang = False
        try: rig.call(S, 0x2E01, (), max_ins=400000)
        except TimeoutError: real_hang = True
        m = IM.Keys(d, script, {k: list(v) for k, v in rets.items()}, MUT)
        try: m.popup()
        except IM.Hang: model_hang = True
        if real_hang or model_hang:
            if real_hang == model_hang: hang += 1; continue
            bad += 1; samples.append((n, 'hang mismatch', real_hang, model_hang)); continue
        got = rig.ds(); ok = got == bytearray(m.m[:0xF000]) and rig.log == m.log and st['t'] == m.tick
        for l in m.log: cov[l[0]] = cov.get(l[0], 0) + 1
        for k2, v2 in m.cov.items(): cov[k2] = cov.get(k2, 0) + v2
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, [(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:6], rig.log[-6:], m.log[-6:], st['t'], m.tick))
    cov['both hang (skipped, same behaviour)'] = hang
    return good, bad, cov, samples


def t_small(rig, rnd, rounds):
    """112a:2788 use item, 38ce enable all, 3873 fix the selection, 37bf map gate"""
    rig.unstub_all(); rig.stub(S, 0x24BD, 'f24bd', 0); rig.stub(S, 0x001C, 'sound_stop', 0); rig.stub(S, 0x32E2, 'map_screen', 0)
    good = bad = 0; samples = []; cov = {}
    for n in range(rounds):
        d = base_ds(rnd, rig); kind = rnd.choice(['2788', '38ce', '3873', '37bf'])
        for i in range(256): W16(d, 0x392A + 2 * i, rnd.choice([1, 1, 1, 0, 2, 2, 0xFFFF, 3, rnd.randrange(65536)]))
        W16(d, 0x55E, rnd.choice([0xFFFF, 0, 1, 2, 5, 100, 255, 256, rnd.randrange(65536)])); avoid_stack(d)
        for a in (0x3D50, 0x2E28, 0x3D54): W16(d, a, rnd.choice([0, 0, 0, 0, 1, 2]))
        d[0x4626] = rnd.choice([0, 0, 0, 1]); W16(d, 0x4270, rnd.randrange(0, 40)); W16(d, 0x4272, rnd.randrange(0, 40))
        for i in range(0, 80, 2): W16(d, 0x3B2A + i, rnd.choice([0, 0, 0, 1, 2, 3]))
        W16(d, 0x2DF2, rnd.choice([0, 0, 6, 6, 1, rnd.randrange(10)])); W16(d, 0x2DF8, rnd.choice([rnd.randrange(0, 0x60), rnd.randrange(0, 0x60), 0x16, 0x17, 0x1E, 0x34, 0x35, 0x3C, 0x52, 0x53, 0xFFFF]))
        if rnd.random() < .5: W16(d, 0x3B2A + 2 * U16(d, 0x4270), 0); W16(d, 0x3B2A + 2 * U16(d, 0x4272), 0)
        rig.reset(d); m = IM.Keys(d, mut=MUT)
        try: rig.call(S, int(kind, 16), (), max_ins=200000)
        except TimeoutError: print('REAL HUNG', kind); bad += 1; continue
        {'2788': m.use_item, '38ce': m.verbs_enable_all, '3873': m.fix_selection, '37bf': m.map_gate}[kind]()
        ok = rig.ds() == bytearray(m.m[:0xF000]) and rig.log == m.log
        cov[kind] = cov.get(kind, 0) + 1
        if kind == '37bf' and any(l[0] == 'map_screen' for l in m.log): cov['37bf opened the map'] = cov.get('37bf opened the map', 0) + 1
        if kind == '3873' and U16(d, 0x55E) != m.w(0x55E): cov['3873 moved the selection'] = cov.get('3873 moved the selection', 0) + 1
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append((n, kind, rig.log, m.log, [(hex(i), rig.ds()[i], m.m[i]) for i in range(0xF000) if rig.ds()[i] != m.m[i]][:5]))
    return good, bad, cov, samples


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    rnd = random.Random(seed); rig = Rig(); fails = 0
    for name, fn in (('key dispatcher 112a:38f4', t_dispatch), ('key dispatcher, code-word sequences', t_cheat), ('wait until released 112a:0006', t_wait),
                     ('verb bar 112a:04c7', t_bar), ('verb popup 112a:2e01', t_popup), ('small verb routines 112a:2788 / 38ce / 3873 / 37bf', t_small)):
        good, bad, cov, samples = fn(rig, rnd, rounds); fails += bad
        print(f'{name}: {good}/{rounds} identical, {bad} different, seed {seed}\n  coverage: {cov}')
        for s in samples: print('  DIFF', s)
    return fails


if __name__ == '__main__': sys.exit(1 if main() else 0)

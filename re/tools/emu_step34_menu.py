#!/usr/bin/env python3
"""Step 34 (b)(c): the REAL menu / speech-text routines in Unicorn (rig = tools/input_rig.py) against tools/step34_menu_model.py:
 1b34:0caf, 0b52 (speech tick), 078e (menu text), 0966 (menu update), 168f:1fc8 (menu accept), 1f04:0579 (voice-only menu), 1b34:0f1e, 10b9, 15f4.
Real inside the runs: the routine itself, 1b34:077c (text-state reset), 18dd:00ac (actor record pointer).  Stand-ins (arguments compared, results / side effects scripted and shared with the model):
the text chain 1b34:0483 / 03c2 / 0563 (verified in Step 27; the stand-in of the measure routine writes seven globals from the script), drawing leaves, the hit test 1f95:000f, the wait 112a:0006,
voice and sample calls, random.  Polling loops of 168f:1fc8 read scripted key values through code hooks.
Compared: whole data segment (0xF000), ordered log of outside calls.   Usage: re/.venv/bin/python re/tools/emu_step34_menu.py [rounds] [seed]     MUT=n   ONLY=name"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *
import step34_menu_model as MM
from emu_script import Mem
from unicorn import UC_HOOK_CODE

ALL = {
    (0x1B34, 0x0563): ('frame', 4, None), (0x1B34, 0x03C2): ('text_block', 6, 'ty'), (0x1B34, 0x0483): ('measure', 2, 'measure'), (0x1B34, 0x078E): ('draw_menu', 0, None),
    (0x1B34, 0x0B52): ('speech_tick', 0, None), (0x1B34, 0x0966): ('menu_update', 0, None), (0x168F, 0x1FC8): ('menu_accept', 0, None), (0x1F04, 0x0579): ('voice_menu', 0, None),
    (0x1F04, 0x0428): ('voice_play', 1, None), (0x24FF, 0x002A): ('fill_rect', 5, None), (0x2524, 0x000E): ('outline', 5, None), (0x1B34, 0x0324): ('font_colour', 1, None),
    (0x2529, 0x0014): ('font_draw', 6, None), (0x112A, 0x0006): ('wait', 0, None), (0x1F95, 0x000F): ('hit', 6, 'hit'), (0x18DD, 0x1E18): ('say', 4, None),
    (0x1F04, 0x0516): ('voice_tick', 0, None), (0x1FB1, 0x00B5): ('playing', 0, 'playing'), (0x168F, 0x0762): ('random', 1, 'rand'), (0x2004, 0x04E8): ('line', 5, None),
    (0x24D5, 0x000A): ('line', 5, None),
}
# routine -> (entry, method name, stubs that stay OFF (the routine itself and the real helpers))
CASES = {
    'housekeeping': ((0x1B34, 0x0CAF), 'housekeeping', {'speech_tick', 'menu_update'}),
    'speech_tick': ((0x1B34, 0x0B52), 'speech_tick', {'frame', 'text_block', 'measure'}),
    'draw_menu': ((0x1B34, 0x078E), 'draw_menu', {'frame', 'text_block', 'measure', 'voice_menu'}),
    'menu_update': ((0x1B34, 0x0966), 'menu_update', {'wait', 'hit', 'draw_menu', 'menu_accept'}),
    'menu_accept': ((0x168F, 0x1FC8), 'accept', {'say', 'playing', 'voice_tick'}),
    'voice_menu': ((0x1F04, 0x0579), 'voice_menu', {'voice_play', 'fill_rect', 'outline', 'font_colour', 'font_draw'}),
    'pointer_line': ((0x1B34, 0x0F1E), 'pointer_line', {'random', 'line'}),
    'clear_screen': ((0x1B34, 0x10B9), 'clear_screen', {'fill_rect'}),
    'exit_boxes': ((0x1B34, 0x15F4), 'exit_boxes', {'outline', 'line'}),
}
COV = {}


def cov(k): COV[k] = COV.get(k, 0) + 1


def rw(d, a, v): W16(d, a, v)


def make_ds(rnd, rig, name):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    rand_words = [0x5EEE, 0x5EF0, 0x4600, 0x45FE, 0x420E, 0x60C4, 0x3D52, 0x5E54, 0x5E56, 0x60E8, 0x6086, 0x6088, 0x60A6, 0x3D50, 0x3D54, 0x427E, 0x3D56, 0x5E58, 0x5E5A, 0x3D48, 0x3D4C, 0x3D4E,
                  0x60BC, 0x463C, 0x4282, 0x5A14, 0x5A16, 0x463E, 0x4640, 0x60B6, 0x5E66, 0x5A0C, 0x59F0, 0x59F2, 0x3D40, 0x5E90, 0x6082, 0x5EEC, 0x2E54, 0x2E56, 0x2DFC]
    for a in rand_words: rw(d, a, rnd.choice([rnd.randrange(65536), rnd.randrange(0, 40), rnd.randrange(0, 40)]))
    for a in (0x568, 0x4626, 0x3D62, 0x2E70, 0x5DA8, 0x5A06, 0x4639): d[a] = rnd.choice([0, 1, 2, rnd.randrange(256)])
    d[0x568] = rnd.choice([0, 1, 2]); d[0x5DA8] = rnd.choice([0, 1, 1, 2]); d[0x2E70] = rnd.choice([0x19, 0x19, 0x10, 0x00, rnd.randrange(256)])
    d[0x5A06] = rnd.choice([0, 0x1C, 0x1C, 1, 0x39])
    n = rnd.choice([0, 1, 2, 3, 4, 6])
    rw(d, 0x5E66, n if name != 'exit_boxes' else rnd.choice([0, 1, 2, 3, 5]))
    rw(d, 0x2DFC, rnd.choice([0, 1, 3, 5, 8]))
    rw(d, 0x3D56, rnd.choice([0xFFFF, 0, 0, 1, 2, n - 1 if n else 0, n, rnd.randrange(65536)]))
    rw(d, 0x3D4C, rnd.choice([0x16, 0x17, 0x18, 0x19, 0x1A, rnd.randrange(65536)])); rw(d, 0x3D4E, rnd.choice([1, 0xFFFF, 1, 2]))
    rw(d, 0x463E, rnd.choice([0x52, 0x53, 0x5C, 0x5D, 0x5E, rnd.randrange(65536)])); rw(d, 0x4640, rnd.choice([1, 0xFFFF, 1, 2]))
    rw(d, 0x60BC, rnd.choice([0, 1, 2, 3, 4, 5, 7, 0, 0, rnd.randrange(65536)])); rw(d, 0x60B6, rnd.choice([0xFFFF, 0xFFFE, 0, 5, 0x8000, rnd.randrange(65536)]))
    rw(d, 0x420E, rnd.choice([0, 0, 1])); rw(d, 0x3D52, rnd.choice([0, 1])); rw(d, 0x60C4, rnd.choice([1, 2, 3, 0, 0xFFFF, 0x8000, rnd.randrange(65536)]))
    rw(d, 0x427E, rnd.choice([0, 1])); rw(d, 0x3D40, rnd.choice([0, 1, 1])); rw(d, 0x5E90, rnd.choice([0, 1, 2, 3, 4, 5]))
    rw(d, 0x60D4, rnd.randrange(0, 11)); rw(d, 0x4600, 4); rw(d, 0x45FE, 8)
    for i in range(11):                                  # actor records: +0x1E may be -1 (use x, y) or a fixed speech position
        a = 0x2E54 + 0x34 * i
        rw(d, a + 0x1E, rnd.choice([0xFFFF, 0xFFFF, rnd.randrange(65536)])); rw(d, a, rnd.randrange(65536)); rw(d, a + 2, rnd.randrange(65536)); rw(d, a + 0x20, rnd.randrange(65536))
    for i in range(10):                                  # menu entries: (voice id, text far pointer) 10 bytes each
        for k in range(5): rw(d, 0x5E9A + 10 * i + 2 * k, rnd.randrange(65536))
        for k in range(5): rw(d, 0x4368 + 10 * i + 2 * k, rnd.randrange(65536))
    for i in range(10):                                  # exit table rows (8 bytes: type byte + ...)
        d[0x3090 + 8 * i] = rnd.choice([0, 3, 3, 1]); rw(d, 0x3090 + 8 * i + 4, rnd.randrange(320)); rw(d, 0x3090 + 8 * i + 6, rnd.randrange(320))
    return d


def make_env(rnd):
    q = {'ty': [rnd.randrange(65536) for _ in range(12)], 'measure': [tuple(rnd.choice([rnd.randrange(65536), rnd.randrange(0, 60)]) for _ in range(7)) for _ in range(12)],
         'hit': [rnd.choice([0xFFFF, 0, 1, 2, 3, rnd.randrange(65536)]) for _ in range(4)], 'playing': [rnd.choice([0, 1, 1]) for _ in range(6)] + [0] * 8,
         'rand': [rnd.randrange(3) for _ in range(6)], 'p06': [rnd.choice([0, 0x1C, 1]) for _ in range(rnd.randrange(0, 4))] + [0], 'p0c': [rnd.choice([0, 2, 3]) for _ in range(rnd.randrange(0, 4))] + [0]}
    return q


HOOK = {'env': None}


def install(rig, name, env):
    rig.unstub_all(); rig.exit_hit = False
    off = CASES[name][2]
    for (sg, of), (nm, n, kind) in ALL.items():
        if nm in off and name not in ('housekeeping',) or (name == 'housekeeping' and nm in off):
            pass
        # a stub is installed for everything the routine calls and is not real; stubs named in `off` are the routine's own callees that we DO stub
    for (sg, of), (nm, n, kind) in ALL.items():
        if nm not in off: continue
        if kind == 'measure':
            def ret(r, a, env=env):
                v = env.pop('measure')
                for adr, val in zip((0x5EEE, 0x5EF0, 0x60C4, 0x3D52, 0x5E54, 0x5E56, 0x60E8), v): r.uc.mem_write(DS * 16 + adr, struct.pack('<H', val & 0xFFFF))
                return 0
        elif kind: ret = (lambda r, a, k=kind, env=env: env.pop(k) & 0xFFFF)
        else: ret = None
        rig.stub(sg, of, nm, n, ret)
    HOOK['env'] = env


def poll_hooks(rig):
    def mk(kind, addr):
        def h(uc, a, s, u):
            e = HOOK['env']
            if e is None or not HOOK.get('on'): return
            v = e.pop(kind)
            if kind == 'p06': uc.mem_write(DS * 16 + 0x5A06, bytes([v & 0xFF]))
            else: uc.mem_write(DS * 16 + 0x5A0C, struct.pack('<H', v & 0xFFFF))
        return h
    rig.uc.hook_add(UC_HOOK_CODE, mk('p06', 0x2022), begin=0x168F * 16 + 0x2022, end=0x168F * 16 + 0x2022)
    rig.uc.hook_add(UC_HOOK_CODE, mk('p0c', 0x2029), begin=0x168F * 16 + 0x2029, end=0x168F * 16 + 0x2029)


class PollEnv(Env):
    """Env whose p06 / p0c default is 0 (release) and whose other defaults are the non-zero pair"""
    pass


def one(rig, rnd, name):
    d = make_ds(rnd, rig, name); q = make_env(rnd)
    seg, ent = CASES[name][0]
    rig.reset(d); env_r = Env({k: list(v) for k, v in q.items()}, {'p06': lambda i: 0, 'p0c': lambda i: 0, 'playing': lambda i: 0, 'hit': lambda i: 0xFFFF}); install(rig, name, env_r); HOOK['on'] = (name == 'menu_accept')
    res = real_call(rig, seg, ent, (), max_ins=2_000_000)
    got_ds, got_log = rig.ds(), list(rig.log)
    env_m = Env({k: list(v) for k, v in q.items()}, {'p06': lambda i: 0, 'p0c': lambda i: 0, 'playing': lambda i: 0, 'hit': lambda i: 0xFFFF})
    m = Mem(d); mod = MM.MM(m, env_m); err = None
    try: getattr(mod, CASES[name][1])()
    except Exception as e: err = repr(e)
    bad = []
    if res[0] != 'ok': bad.append(('real run did not finish', res))
    if err: bad.append(('model raised', err))
    if got_log != mod.log: bad.append(('log', next(((i, a, b) for i, (a, b) in enumerate(zip(got_log, mod.log)) if a != b), (len(got_log), len(mod.log)))))
    dd = diff_ds(got_ds, m.b)
    if dd: bad.append(('data segment', dd, 'init keys/sel/cnt/5da8/5a14/5a16', [hex(struct.unpack_from('<H', d, a)[0]) for a in (0x60BC, 0x3D56, 0x5E66, 0x5A14, 0x5A16)], d[0x5DA8]))
    cov(name); names = [x[0] for x in got_log]
    for k in set(names): cov(f'{name}:{k}')
    return bad


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1993
    only = os.environ.get('ONLY'); rnd = random.Random(seed); rig = new_rig(); poll_hooks(rig)
    res = {}; fails = []
    for name in CASES:
        if only and name != only: continue
        g = 0
        for n in range(rounds):
            b = one(rig, rnd, name)
            if b: fails.append((name, n, b))
            else: g += 1
        res[name] = g
    print(f'seed {seed}: ' + ', '.join(f'{k} {v}/{rounds}' for k, v in res.items()) + f'; MUT={MM.MUT}')
    print('  coverage:', dict(sorted(COV.items())))
    for f in fails[:4]: print('  FAIL', f)
    sys.exit(1 if fails else 0)


if __name__ == '__main__': main()

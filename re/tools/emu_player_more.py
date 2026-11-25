#!/usr/bin/env python3
"""Actor init 168f:0fd9, portrait animation + frame pacing 168f:12f1, player placement on scene entry 168f:1559, reach box 1c9c:004b, hot-spot hit 1cc6:0572,
hover/take/show-name 1c9c:0130 / 029b / 01f5 / 000c: the REAL routines in Unicorn vs tools/player_model.py, WHOLE data segment compared, plus the log of every outside
call (hooked, args recorded; see contracts/168f_2100.md for what stays stubbed).
Usage: re/.venv/bin/python re/tools/emu_player_more.py [rounds] [seed]       MUT=1..4: deliberately wrong model variants (must be detected)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_actor as EA
import player_model as PM
import actor_model as M
import scene_geom
from emu_puzzle import DS
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
ACT = M.ACT
MUT = int(os.environ.get('MUT', '0'))
w16 = EA.w16
# outside calls that are hooked: (seg, off) -> (name, nargs, return function or None)
HOOKS = {(0x24CB, 0x000E): ('copy_screen', 4), (0x168F, 0x0939): ('0939', 0), (0x168F, 0x1F2E): ('1f2e', 0), (0x1B34, 0x13E5): ('13e5', 0),
         (0x1B34, 0x0D47): ('0d47', 0), (0x1B34, 0x0D52): ('0d52', 0), (0x1B34, 0x1547): ('1547', 0), (0x2073, 0x000E): ('scale_palette', 6),
         (0x1D54, 0x0674): ('set_palette', 2), (0x18DD, 0x1D03): ('1d03', 3), (0x1B34, 0x0483): ('0483', 2)}


class Rig(EA.Rig):
    def __init__(self):
        super().__init__(); self.log = []
        for (seg, off), (nm, n) in HOOKS.items():
            a = seg * 16 + off; self.uc.hook_add(UC_HOOK_CODE, self._hook, begin=a, end=a, user_data=(nm, n))
    def _hook(self, uc, addr, size, ud):
        nm, n = ud
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        raw = bytes(uc.mem_read(ss * 16 + sp, 4 + 2 * n)); ip, cs = struct.unpack_from('<HH', raw); a = struct.unpack_from(f'<{n}H', raw, 4)
        self.log.append((nm,) + a)
        if nm == '1d03':
            r = PM.ret_1d03(a); uc.reg_write(UC_X86_REG_AX, r[0]); uc.reg_write(UC_X86_REG_DX, r[1])
        uc.reg_write(UC_X86_REG_SP, sp + 4); uc.reg_write(UC_X86_REG_CS, cs); uc.reg_write(UC_X86_REG_IP, ip)
    def start(self, d): self.reset(d); self.log = []


def check(rig, name, d, call, model_fn, st, extra=None):
    """run real `call()` and model `model_fn(m)` from data segment d; compare whole DS (0..0xF000) and the call log"""
    rig.start(d)
    try: call()
    except Exception as e:
        rig.skip(name + ': real code raised ' + type(e).__name__); st.setdefault(name, [0, 0, 0])[2] += 1; return
    got = rig.ds()
    m = PM.Player(d, {0: rig.anim, 1: rig.anim, -1: rig.anim}); m.mut = MUT
    try: model_fn(m)
    except RuntimeError as e:
        rig.skip(name + ': model ' + str(e)); st.setdefault(name, [0, 0, 0])[2] += 1; return
    g = st.setdefault(name, [0, 0, 0])
    if got[:0xF000] == bytes(m.m[:0xF000]) and rig.log == m.log: g[0] += 1; return m
    g[1] += 1
    if len(st.setdefault('_bad', [])) < 6: st['_bad'].append((name, [(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:8], rig.log, m.log))
    return m


def hot_ds(rnd, rig, scene=None):
    d = EA.base_ds(rig, rnd)
    for i in range(20):
        a = 0x32FE + 8 * i
        w16(d, a, rnd.choice([rnd.randrange(0, 40), rnd.randrange(0, 0x1400)])); d[a + 2] = rnd.choice([0, 1, 1, 1, 2]); d[a + 3] = rnd.choice([0, 0, 1, 2])
        w16(d, a + 4, rnd.randrange(0, 330)); w16(d, a + 6, rnd.randrange(0, 210))
    p = ACT
    w16(d, p, rnd.randrange(0, 330)); w16(d, p + 2, rnd.randrange(0, 210)); w16(d, 0x2E5C, rnd.choice([0, 1, 2, 3, 4, 4, 3, 2, 1, 5]))
    d[0x2E69] = rnd.randrange(0, 12); d[0x2E6A] = rnd.randrange(0, 6)
    # put some hot spots where the reach box is: a few random rows are moved onto the player
    for i in rnd.sample(range(20), 3):
        a = 0x32FE + 8 * i; w16(d, a + 4, (struct.unpack_from('<H', d, p)[0] + rnd.randrange(-30, 40)) & 0xFFFF); w16(d, a + 6, (struct.unpack_from('<H', d, p + 2)[0] + rnd.randrange(-50, 30)) & 0xFFFF)
    w16(d, 0x2E28, rnd.choice([0, 0, 0, 0xF, 1, 5])); w16(d, 0x3D54, rnd.choice([0, 0, 1])); w16(d, 0x3D50, rnd.choice([0, 0, 1]))
    for a in (0x60C8, 0x60CA, 0x60A2, 0x60A4, 0x60D0, 0x60D2): w16(d, a, rnd.randrange(65536))
    return d


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    rnd = random.Random(seed); rig = Rig(); st = {}; cov = {}
    scenes = [s for s in scene_geom.all_scenes() if s['walk'] and s['exits']]
    def C(k): cov[k] = cov.get(k, 0) + 1
    for n in range(rounds):
        # ---- 168f:0fd9 actor init
        d = EA.base_ds(rig, rnd); idx = rnd.randrange(11); kind = rnd.choice([0, 1, 0xFF, rnd.randrange(256)])
        for i in range(0x34): d[ACT + 0x34 * idx + i] = rnd.randrange(256)
        check(rig, '168f:0fd9 actor init', d, lambda: rig.call(0x168F, 0x0FD9, (idx, kind)), lambda m: m.init_actor(idx, kind), st)
        # ---- 168f:12f1 portrait animation + pacing wait
        d = EA.base_ds(rig, rnd); EA.random_actor(d, rnd, rig, 10)
        rec = ACT + 0x34 * 10
        if rnd.random() < .7: w16(d, rec + 0xC, rnd.randrange(4))
        if rnd.random() < .5: w16(d, rec + 0xE, max(0, struct.unpack_from('<H', d, rec + 0x12)[0] - 1))
        d[0x568] = rnd.choice([0, 1, 2, 3]); d[0x4626] = rnd.choice([0, 1]); w16(d, 0x431C, rnd.randrange(4)); w16(d, 0x431E, rnd.choice([0, 0, 1, 2, 9, 10, rnd.randrange(12)]))
        w16(d, 0x2E12, rnd.choice([0, 8, 8, 3, 15, rnd.randrange(30)])); w16(d, 0x190, 0x23 // ((struct.unpack_from('<H', d, 0x2E12)[0] + 8) & 0xFFFF) + rnd.choice([0, 0, 1, 7]))
        pre = bytes(d[rec:rec + 0x34]); m = check(rig, '168f:12f1 portrait + pacing', d, lambda: rig.call(0x168F, 0x12F1, (rec, DS)), lambda m: m.portrait(rec), st)
        if m is not None:
            if m.b(rec + 0x14) != 0xFF: C('portrait: held')
            elif m.w(rec + 0xE) == 0 and pre[0xE:0x10] != b'\0\0': C('portrait: wrapped')
            if m.w(rec + 0xC) != struct.unpack_from('<H', pre, 0xC)[0]: C('portrait: new mouth anim')
        # ---- 1c9c:004b reach box, 1cc6:0572 hot-spot hit
        d = hot_ds(rnd, rig); a_ = rnd.choice([0, 0, rnd.randrange(0, 40)]); b_ = rnd.choice([0x32, 0x32, rnd.randrange(0, 90)])
        PTR = 0x7A00
        rig.start(d)
        try: rig.call(0x1C9C, 0x004B, (0, PTR, a_, b_))
        except Exception as e: rig.skip('reach raised ' + type(e).__name__); continue
        got = struct.unpack('<4h', bytes(rig.uc.mem_read(PTR * 16, 8)))
        mm = PM.Player(d); mm.mut = MUT; exp = mm.reach(a_, b_); g = st.setdefault('1c9c:004b reach box', [0, 0, 0])
        if got == exp: g[0] += 1
        else:
            g[1] += 1
            if len(st.setdefault('_bad', [])) < 6: st['_bad'].append(('reach', got, exp, a_, b_))
        # hot-spot hit with a rectangle near a hot spot
        box = [rnd.randrange(-20, 340), rnd.randrange(-20, 220)]; box = (box[0], box[1], box[0] + rnd.randrange(0, 40), box[1] + rnd.randrange(0, 40))
        if rnd.random() < .5:
            a = 0x32FE + 8 * rnd.randrange(20); hx, hy = struct.unpack_from('<HH', d, a + 4); box = (hx - 8 - rnd.randrange(0, 6) * rnd.choice([1, -1]), hy - 8 + rnd.choice([-9, -8, 0, 17, 16]), hx + 8 + rnd.randrange(-3, 4), hy + 8 + rnd.randrange(-3, 4))
        rig.start(d); box = tuple(M.s16(v) for v in box); rig.uc.mem_write(PTR * 16, struct.pack('<4h', *box))
        try: ax, _ = rig.call(0x1CC6, 0x0572, (0, PTR))
        except Exception as e: rig.skip('hit raised ' + type(e).__name__); continue
        exp = PM.Player(d).hotspot_hit(box); g = st.setdefault('1cc6:0572 hot-spot hit', [0, 0, 0])
        if (ax & 0xFFFF) == exp: g[0] += 1; C('hit' if exp else 'miss')
        else: g[1] += 1; st.setdefault('_bad', []).append(('hit', ax, exp, box))
        # ---- 1c9c:0130 hover (with/without text), 029b, 01f5 take, 000c show text
        d = hot_ds(rnd, rig)
        for nm, off, args, fn in (('1c9c:0130 hover', 0x0130, (rnd.choice([0, 1]),), None), ('1c9c:029b hover+text', 0x029B, (), None), ('1c9c:01f5 take', 0x01F5, (), None),
                                  ('1c9c:000c show name text', 0x000C, (rnd.randrange(0, 0x1400), rnd.choice([0x14, 0xA, rnd.randrange(65536)]), rnd.randrange(65536), rnd.randrange(65536)), None)):
            f = {'1c9c:0130 hover': lambda m, a=args: m.hover(a[0]), '1c9c:029b hover+text': lambda m: m.hover(1), '1c9c:01f5 take': lambda m: m.take(),
                 '1c9c:000c show name text': lambda m, a=args: m.show_timed(*a)}[nm]
            m = check(rig, nm, d, lambda off=off, args=args: rig.call(0x1C9C, off, args), f, st)
            if m is not None and nm == '1c9c:0130 hover': C('hover: hot spot found' if m.w(0x3D40) else 'hover: nothing / locked')
            if m is not None and nm == '1c9c:01f5 take': C('take: log ' + str(len(m.log)))
        # ---- 168f:1559 placement on scene entry
        sc = rnd.choice(scenes); d = EA.base_ds(rig, rnd); EA.install_scene(d, sc, rnd); d = EA.real_floor(rig, d)
        d = bytearray(d); ex = sc['exits'][0][2]
        if rnd.random() < .75 and ex:
            r = rnd.choice(ex); ps, pc = r[2], r[1]            # the exit row leads back to ps, pc
            if rnd.random() < .5: ps, pc = ps & 0xFF, pc & 0xFF
        else: ps, pc = rnd.randrange(0, 12), rnd.randrange(0, 9)
        w16(d, 0x2E5C, rnd.choice([1, 2, 3, 4, 1, 2, 3, 4, rnd.randrange(1, 5)]))
        if rnd.random() < .5 and ex:                           # make the first matching row also match the player's direction
            r = rnd.choice(ex); w16(d, 0x2E5C, [0, 3, 4, 1, 2][r[0]] if 0 < r[0] < 5 else 1); ps, pc = r[2], r[1]
        if rnd.random() < .25 and d[0x2DFC]:                  # rows with the high bit set (scene 0xFF = 'end of game' rows exist in the data): sign extension matters
            a = 0x3090 + 8 * rnd.randrange(d[0x2DFC]); d[a + 2] = rnd.choice([0xFF, 0x80, rnd.randrange(128, 256)]); d[a + 1] = rnd.choice([d[a + 1], rnd.randrange(128, 256)])
            ps = rnd.choice([d[a + 2], d[a + 2] - 256, 0xFFFF if d[a + 2] == 0xFF else 0]); pc = rnd.choice([d[a + 1], d[a + 1] - 256]); w16(d, 0x2E5C, [0, 3, 4, 1, 2][d[a]] if 0 < d[a] < 5 else 1)
        w16(d, 0x3D46, rnd.choice([0, 0, 1])); w16(d, 0x6084, rnd.choice([0, 0, 1, 2])); w16(d, 0x2DFC, d[0x2DFC] | d[0x2DFD] << 8)
        for a in (0x5E82, 0x5E84, 0x59F0, 0x59F2, 0x5E76, 0x5E78, 0x5E5E, 0x5E60): w16(d, a, rnd.randrange(65536))
        d[0x2E06] = rnd.randrange(256)
        m = check(rig, '168f:1559 player placement', d, lambda: rig.call(0x168F, 0x1559, (ps, pc)), lambda m: m.place_player(ps, pc), st)
        if m is not None: C('1559: arrival dir ' + str(m.w(0x2E5C))); C('1559: center of an exit' if (m.w(ACT), m.w(ACT + 2)) != (0xA0, 0xBE) else '1559: default spot (0xA0,0xBE)')
    bad = 0
    for k, v in st.items():
        if k == '_bad': continue
        print(f'  {k:32s} identical {v[0]}/{v[0] + v[1]}   (real code raised/skipped: {v[2]})'); bad += v[1]
    print('coverage:', dict(sorted(cov.items()))); print('skips:', rig.skips)
    for s in st.get('_bad', []): print('MISMATCH', s)
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)

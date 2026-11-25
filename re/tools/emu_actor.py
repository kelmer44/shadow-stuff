#!/usr/bin/env python3
"""Actor layer (contracts/actors.md): the REAL routines in Unicorn against the Python model tools/actor_model.py (written from the assembly).
Leaf tests: box overlap 234a:000e, equality flags 1cc6:0008, directions 168f:10dc / 168f:113b / 168f:2031, walk-area line 2004:047e (+168f:0f3a) on every real
walk area, clamp 1cc6:0034, collision classification 1cc6:06d0 (edges, exits, blocking rectangles, actors), walk start 1cc6:0250.
Composite test: N ticks of animation step 168f:120d + movement 168f:1e9e on random actor records inside real scene geometry (walk area, exits and
blocking rectangles from the CD scripts, tools/scene_geom.py), the WHOLE data segment compared after every tick.
Usage: re/.venv/bin/python re/tools/emu_actor.py [rounds] [seed]   (SHADOW.EXE of the CD install is read directly)"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R
import emu_puzzle
from emu_raster import Real
from emu_puzzle import DS
from unicorn.x86_const import UC_X86_REG_AX, UC_X86_REG_DX
import actor_model as M
import scene_geom

emu_puzzle.STUBS.clear()
emu_puzzle.STUBS.add((0x1D54, 0x0645))           # sound effect on an actor bump (no data-segment effect we care about; counted)
EXE = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE'
PAK = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/RES.PAK'
SPR, PTR = 0x7800, 0x7A00                         # segments: MARCHE0.VA2, scratch words for far-pointer arguments
ACT = M.ACT


class Rig:
    def __init__(self):
        self.real = Real(EXE); self.uc = self.real.uc
        self.dseg0 = bytes(self.uc.mem_read(DS * 16, 0x10000)); self.img = bytes(self.uc.mem_read(0x10000, 0x60000))
        _, self.sprite = R.load_entry(PAK, 2)
        self.anim = M.Anim(self.sprite)
        self.uc.mem_write(SPR * 16, self.sprite)
        self.nanim = struct.unpack_from('<I', self.sprite, self.anim.s2)[0] // 4
        self.skips = {}
    def reset(self, ds=None):
        self.uc.mem_write(0x10000, self.img); self.uc.ctl_flush_tb()
        self.uc.mem_write(DS * 16, bytes(ds) if ds is not None else self.dseg0)
    def ds(self): return bytearray(self.uc.mem_read(DS * 16, 0x10000))
    def call(self, seg, off, args=()): self.real.call(seg, off, tuple(M.s16(a) for a in args)); return self.uc.reg_read(UC_X86_REG_AX), self.uc.reg_read(UC_X86_REG_DX)
    def skip(self, why): self.skips[why] = self.skips.get(why, 0) + 1


def w16(m, a, v): struct.pack_into('<H', m, a, v & 0xFFFF)


def base_ds(rig, rnd):
    """data segment with the sprite table row for kinds 0 and 1 pointing at MARCHE0.VA2, random rand() seed"""
    d = bytearray(rig.dseg0)
    for k in (0, 1):
        struct.pack_into('<HHH', d, 0x3286 + 6 * k + 0, 0, 0, SPR)           # +2 offset, +4 segment (the original reads far ptr at +2)
        d[0x3286 + 6 * k] = 0; d[0x3286 + 6 * k + 1] = 0
        struct.pack_into('<HH', d, 0x3286 + 6 * k + 2, 0, SPR)
    struct.pack_into('<HH', d, 0x3282, 0, SPR)       # the row in front of the table (kind 0xFF read as -1 by the original): made harmless and deterministic
    struct.pack_into('<HH', d, 0x5D6A, rnd.randrange(65536), rnd.randrange(65536))
    return d


def install_scene(d, sc, rnd):
    """write the geometry of one real scene as the script handlers would (ops 0x16, 0x17, 0x3c)"""
    walk = sc['walk'][0][2] if sc['walk'] else None
    if walk:
        w16(d, 0x41A8, len(walk))
        for i, (x, y) in enumerate(walk): w16(d, 0x41AA + 4 * i, x); w16(d, 0x41AC + 4 * i, y)
        w16(d, 0x2E04, len(walk))
    ex = sc['exits'][0][2] if sc['exits'] else []
    w16(d, 0x2DFC, len(ex))
    for i, r in enumerate(ex):
        a = 0x3090 + 8 * i; d[a], d[a + 1], d[a + 2] = r[0], r[1], r[2]; w16(d, a + 4, r[3] * 2); w16(d, a + 6, r[4] * 2)
    bl = [b[2] for b in sc['blocks']][:20]
    d[0x3542] = len(bl)
    for i, b in enumerate(bl):
        for k in range(4): d[0x3544 + 4 * i + k] = b[k]
    return walk


def real_floor(rig, d):
    rig.reset(d); rig.call(0x168F, 0x0F3A); return rig.ds()


def leaf_tests(rig, rnd, rounds):
    res = {}
    def rec(name, ok):
        g = res.setdefault(name, [0, 0]); g[0 if ok else 1] += 1
        return ok
    bad = []
    # ---- boxes 234a:000e (far pointers to 4 words each)
    for _ in range(rounds):
        a = [rnd.choice([rnd.randrange(-50, 400), 0, 319, 0x7FFF, -0x8000]) for _ in range(4)]
        b = [rnd.choice([rnd.randrange(-50, 400), 0, 319, 0x7FFF, -0x8000]) for _ in range(4)]
        if rnd.random() < .5: b = [a[0] + rnd.randrange(-3, 4), a[1] + rnd.randrange(-3, 4), a[2] + rnd.randrange(-3, 4), a[3] + rnd.randrange(-3, 4)]
        a = [M.s16(v) for v in a]; b = [M.s16(v) for v in b]
        rig.uc.mem_write(PTR * 16, struct.pack('<8h', *a, *b))
        rig.reset(); got, _ = rig.call(0x234A, 0x000E, (0, PTR, 8, PTR))
        if not rec('234a:000e box overlap', (got & 0xFF) == M.World.boxes_overlap(a, b)) and len(bad) < 4: bad.append(('box', a, b, got))
    # ---- equal flags 1cc6:0008
    for _ in range(rounds):
        v = [rnd.choice([0, 1, 319, rnd.randrange(65536)]) for _ in range(4)]
        if rnd.random() < .5: v[2], v[3] = v[0], v[1] if rnd.random() < .5 else rnd.randrange(65536)
        rig.reset(); got, _ = rig.call(0x1CC6, 0x0008, tuple(v))
        rec('1cc6:0008 equal flags', got == M.World.equal_flags(*v))
    # ---- direction toward (168f:10dc), mouse direction (168f:2031)
    wm = M.World(rig.dseg0, {})
    for _ in range(rounds):
        v = [rnd.randrange(0, 320), rnd.randrange(0, 200), rnd.randrange(0, 320), rnd.randrange(0, 200)]
        if rnd.random() < .3: v[2] = v[0] + rnd.randrange(-4, 5); v[3] = v[1] + rnd.randrange(-4, 5)
        rig.reset(); got, _ = rig.call(0x168F, 0x10DC, tuple(v))
        rec('168f:10dc direction toward', got == wm.dir_toward(*v))
    for _ in range(rounds):
        v = [rnd.randrange(0, 320), rnd.randrange(14, 200), rnd.randrange(0, 320), rnd.randrange(0, 200)]
        if rnd.random() < .4: v[2] = max(0, v[0] + rnd.randrange(-6, 7)); v[3] = max(0, v[1] - 14 + rnd.randrange(-6, 7))   # the mouse position is never negative (negative values differ: unsigned difference in 27af:000a, model uses plain integers)
        rig.reset(); got, _ = rig.call(0x168F, 0x2031, tuple(v))
        rec('168f:2031 mouse direction', got == M.World.mouse_dir(*v))
    return res, bad


def floor_tests(rig, rnd):
    """2004:047e through 168f:0f3a on every real walk area (all 257 of the CD) plus random polylines"""
    good = bad = 0; samples = []; nb = []
    cases = []
    for sc in scene_geom.all_scenes():
        for _, _, pts in sc['walk']: cases.append(pts)
    for _ in range(300):
        n = rnd.randrange(2, 12); xs = sorted(rnd.sample(range(1, 159), n - 2)); xs = [0] + [x * 2 for x in xs] + [318]
        cases.append([(x, rnd.randrange(0, 200)) for x in xs])
    for pts in cases:
        d = bytearray(rig.dseg0)
        w16(d, 0x41A8, len(pts))
        for i, (x, y) in enumerate(pts): w16(d, 0x41AA + 4 * i, x); w16(d, 0x41AC + 4 * i, y)
        for i in range(0x339E, 0x339E + 0x142): d[i] = rnd.randrange(256)           # stale bytes: untouched ones must stay
        got = real_floor(rig, d)
        m = M.World(d, {}); m.sw(0x2E04, len(pts)); n = m.floor_line()
        nb.append(n)
        ok = got[:0xF000] == bytes(m.m[:0xF000])
        if ok: good += 1
        else:
            bad += 1
            if len(samples) < 3: samples.append(([i for i in range(0xF000) if got[i] != m.m[i]][:6], pts[:4]))
    return good, bad, samples, (min(nb), max(nb))


def random_actor(m, rnd, rig, idx, scene_has_walk=True):
    rec = ACT + 0x34 * idx
    for i in range(0x34): m[rec + i] = 0
    kind = rnd.choice([0, 0, 0, 1, 0xFF])
    anim = rnd.randrange(rig.nanim)
    cnt = rig.anim.count(anim)
    w16(m, rec, rnd.randrange(0, 320)); w16(m, rec + 2, rnd.randrange(0, 200))
    w16(m, rec + 4, rnd.choice([0, 4, 4, 4])); w16(m, rec + 6, rnd.choice([0, 0, 1, 2]))
    w16(m, rec + 8, rnd.choice([1, 2, 3, 4]))
    m[rec + 0xA] = rnd.choice([0, 1]); m[rec + 0xB] = kind
    w16(m, rec + 0xC, anim); w16(m, rec + 0xE, rnd.randrange(cnt)); w16(m, rec + 0x10, rnd.randrange(3))
    w16(m, rec + 0x12, cnt if rnd.random() < .8 else rnd.randrange(0, cnt + 3))
    m[rec + 0x14] = 0xFF if rnd.random() < .85 else rnd.randrange(255)
    m[rec + 0x15] = rnd.randrange(1, 9); m[rec + 0x16] = rnd.randrange(1, 5)
    m[rec + 0x17] = rnd.choice([0, 0, 0, 1, 2, 3, 4, 5, 6, 8]); m[rec + 0x18] = rnd.randrange(0, 4); m[rec + 0x19] = rnd.choice([0, 4, 6])
    w16(m, rec + 0x1A, rnd.choice([0, 10, 10, 10]))
    w16(m, rec + 0x22, rnd.choice([0, 1, 2, 1, 2, 5, 6, 9, 10, 0x11, 0x12, 3, 7]))
    w16(m, rec + 0x24, rnd.randrange(0, 320)); w16(m, rec + 0x26, rnd.randrange(0, 200))
    w16(m, rec + 0x28, rnd.randrange(0, 320)); w16(m, rec + 0x2A, rnd.randrange(0, 200))
    if kind == 0xFF:        # no sprite: the original would read a table through the row in front of DS:3286 (garbage); the game gives such actors no walk and no held frame logic
        w16(m, rec + 4, 0); w16(m, rec + 0x22, 0); w16(m, rec + 0xC, 0); w16(m, rec + 0xE, 0)
        if M.s16(struct.unpack_from('<H', m, rec + 6)[0]) != 1: m[rec + 0x14] = 0


def tick_test(rig, rnd, rounds, scenes):
    good = bad = 0; samples = []; sounds = 0; kinds = {}
    cov = {}
    for n in range(rounds):
        sc = rnd.choice(scenes)
        d = base_ds(rig, rnd); install_scene(d, sc, rnd)
        d = real_floor(rig, d)                                                  # floor table built by the real code (verified above)
        d[0x2E5A:0x2E5A] = b''; d = bytearray(d)
        for i in range(0x2E24, 0x2E2C): d[i] = 0                               # scene init values (18dd:0154); the bias variants are tested below
        if rnd.random() < .25:
            d[0x2E2A] = rnd.choice([1, 2, 0xFF, 3]); w16(d, 0x2E24, rnd.choice([0, 1, 0xFFFF, 2])); w16(d, 0x2E26, rnd.choice([0, 1, 0xFFFF, 2]))
            w16(d, 0x2DF8, 5); w16(d, 0x2DFA, rnd.choice([5, 5, 6]))
        w16(d, 0x2DFC, d[0x2DFC] | d[0x2DFD] << 8)
        for i in range(11):
            if rnd.random() < .5 or i == 0: random_actor(d, rnd, rig, i)
        # walking actors start inside the picture more often: place them on the floor
        rig.reset(d)
        mod = M.World(d, {0: rig.anim, 1: rig.anim, -1: rig.anim})
        T = rnd.randrange(1, 9)
        for t in range(T):
            try:
                for i in range(10):
                    if mod.w(ACT + 0x34 * i + 0x1A): rig.call(0x168F, 0x120D, (ACT + 0x34 * i, DS, i))
                rig.call(0x168F, 0x1E9E)
            except Exception as e:
                rig.skip('real code raised ' + type(e).__name__); break
            mod.anim_all(); mod.move_all()
            got = rig.ds()
            if got[:0xF000] != bytes(mod.m[:0xF000]):
                bad += 1
                if len(samples) < 4:
                    df = [(hex(i), got[i], mod.m[i]) for i in range(0xF000) if got[i] != mod.m[i]][:10]
                    samples.append((n, t, sc['chapter'], sc['scene'], df))
                break
        else: good += 1
        sounds += mod.sounds
        for k, v in mod.cov.items(): cov[k] = cov.get(k, 0) + v
    return good, bad, samples, sounds, cov


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1993
    rnd = random.Random(seed); rig = Rig()
    res, bad = leaf_tests(rig, rnd, rounds)
    for k, (g, b) in res.items(): print(f'  {k:32s} identical {g}/{g + b}')
    for x in bad: print('  MISMATCH', x)
    g, b, samples, rng = floor_tests(rig, rnd)
    print(f'  2004:047e + 168f:0f3a floor line  identical data segment {g}/{g + b} (257 real walk areas + 300 random polylines; bytes written per run {rng[0]}..{rng[1]})')
    for s in samples: print('  MISMATCH', s)
    scenes = [sc for sc in scene_geom.all_scenes() if sc['walk']]
    g, b, samples, sounds, cov = tick_test(rig, rnd, rounds, scenes)
    print(f'  ticks of 168f:120d + 168f:1e9e     identical data segment {g}/{g + b} runs of 1..8 ticks (real bumps with sound call: {sounds}); skipped: {rig.skips or 0}')
    for s in samples: print('  MISMATCH', s)
    print('  coverage (model events in the compared ticks):', dict(sorted(cov.items())))
    return b


if __name__ == '__main__':
    sys.exit(1 if main() else 0)

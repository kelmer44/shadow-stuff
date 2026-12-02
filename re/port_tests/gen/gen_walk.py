#!/usr/bin/env python3
"""kind=walk: walking on real CD scenes, the ORIGINAL routines in Unicorn (animation step 168f:120d, movement 168f:1e9e, walk start 1cc6:0250) against the
engine (build/h2/port_h2_walk and its patched copies). Writes the cases, runs the binaries, compares the actor records tick by tick.
A walk order is op 0x24: the original handler clears actor word +6 and calls 1cc6:0250 (read in the disassembly; the same is done here).
Scene = first walk area, first exit table, first 20 blocking rectangles of the scene's scripts (as tools/emu_actor.py does).
Usage: re/.venv/bin/python gen/gen_walk.py [scenarios] [seed]"""
import random, struct, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(H / 'gen')); sys.path.insert(0, str(H.parent / 'tools'))
import emu_actor as A
import scene_geom
import actor_model as M
from emu_puzzle import DS

ACT = M.ACT
VARIANTS = ['', 'p106', 'p107', 'p108', 'end', 'all', 'no_p106', 'no_p107', 'no_p108', 'no_end']
FIELDS = 'actor x y mode dir anim frame coll collidx walkflags tx ty savedx savedy clip1 clip2 restart'.split()


def U16(d, a): return struct.unpack_from('<H', d, a)[0]


def record(ds, i):
    r = ACT + 0x34 * i
    f = U16(ds, r + 0x22)
    s = lambda a: M.s16(U16(ds, r + a))
    return (i, s(0), s(2), s(4), s(8), U16(ds, r + 0xC), U16(ds, r + 0xE), ds[r + 0x17], ds[r + 0x18], f, s(0x24), s(0x26),
            s(0x28) if f & 4 else 0, s(0x2A) if f & 4 else 0, s(0x2C), s(0x2E), U16(ds, r + 6))


def scenario(rig, rnd, sc, reorder):
    seed = rnd.randrange(1 << 32)
    d = A.base_ds(rig, rnd); A.install_scene(d, sc, rnd)
    d = bytearray(A.real_floor(rig, d))
    for i in range(0x2E24, 0x2E2C): d[i] = 0
    for i in range(11): d[ACT + 0x34 * i:ACT + 0x34 * (i + 1)] = bytes(0x34)
    struct.pack_into('<I', d, 0x5D6A, seed)
    d[0x5E42:0x5E4A] = bytes(8)
    wm = M.World(d, {})
    used = [0] + sorted(rnd.sample(range(1, 10), rnd.choice([0, 0, 1, 2])))
    acts = b''
    for i in used:
        r = ACT + 0x34 * i
        x, y = wm.clamp(rnd.randrange(8, 310), rnd.randrange(60, 199), 4, 2)
        dr = rnd.randrange(1, 5)
        A.w16(d, r, x); A.w16(d, r + 2, y); A.w16(d, r + 8, dr); A.w16(d, r + 0xC, dr - 1); A.w16(d, r + 0x12, rig.anim.count(dr - 1))
        d[r + 0x14] = 0xFF; d[r + 0x15] = 4; d[r + 0x16] = 2; A.w16(d, r + 0x1A, 10); A.w16(d, r + 0x2E, 319)
        acts += struct.pack('<BHHBBB', i, x, y, dr, 4, 2)
    T = 120
    orders = [(0, i, rnd.randrange(0, 160), rnd.randrange(40, 200)) for i in used]
    if reorder:
        for _ in range(rnd.randrange(1, 4)):
            orders.append((rnd.randrange(3, 40), rnd.choice(used), rnd.randrange(0, 160), rnd.randrange(40, 200)))
    rig.reset(d)
    start = (U16(d, 0x2DF4), U16(d, 0x2DFA))
    trace = []; end = -1
    for t in range(T):
        for ot, i, x2, y in orders:
            if ot != t: continue
            rig.uc.mem_write(DS * 16 + ACT + 0x34 * i + 6, b'\0\0')
            rig.call(0x1CC6, 0x0250, (i, x2 * 2, y))
        for i in range(10):
            if U16(rig.ds(), ACT + 0x34 * i + 0x1A): rig.call(0x168F, 0x120D, (ACT + 0x34 * i, DS, i))
        rig.call(0x168F, 0x1E9E)
        ds = rig.ds()
        trace.append([record(ds, i) for i in used])
        if (U16(ds, 0x2DF4), U16(ds, 0x2DFA)) != start: end = t; break     # the hero left the scene
    walk = sc['walk'][0][2]
    ex = sc['exits'][0][2] if sc['exits'] else []
    bl = [b[2] for b in sc['blocks']][:20]
    case = dict(dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW', seed=seed, ticks=T, endtick=end, acts=acts.hex(),
                bounds=(bytes([len(walk)]) + b''.join(bytes([x // 2, y]) for x, y in walk)).hex(),
                exits=(bytes([len(ex)]) + b''.join(bytes(r) for r in ex)).hex(),
                blocks=(bytes([len(bl)]) + b''.join(bytes(b[:4]) for b in bl)).hex(),
                orders=','.join('%d:%d:%d:%d' % o for o in orders))
    return case, trace


def main(n, seed):
    rig = A.Rig(); rnd = random.Random(seed)
    scenes = [s for s in scene_geom.all_scenes() if s['walk']]
    cases, exp, meta, skipped = [], {}, {}, 0
    while len(cases) < n:
        sc = rnd.choice(scenes); reorder = len(cases) % 2 == 1
        try: case, trace = scenario(rig, rnd, sc, reorder)
        except Exception as e:
            skipped += 1
            if skipped > n: raise
            continue
        cid = f'w{len(cases)}'
        cases.append('\t'.join([f'id={cid}', 'kind=walk'] + [f'{k}={v}' for k, v in case.items()]))
        exp[cid] = trace; meta[cid] = ('reorder' if reorder else 'single', sc['chapter'], sc['scene'])
    path = H / 'build/cases/walk.cases'; path.write_text('\n'.join(cases) + '\n')
    print(f'{n} scenarios, seed {seed}, skipped (original raised) {skipped}, ticks compared at most {sum(map(len, exp.values()))}')
    for v in VARIANTS:
        res = H / f'build/results/walk{"_" + v if v else ""}.res'
        subprocess.run([str(H / f'build/h2/port_h2_walk{"_" + v if v else ""}'), str(path), str(res)], check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        diff = {'single': 0, 'reorder': 0}; fields = {}; status = {}; first = []
        for line in res.read_text().splitlines():
            kv = dict(p.split('=', 1) for p in line.split('\t'))
            cid = kv['id']
            if kv['status'] != 'ok':
                status[kv['status']] = status.get(kv['status'], 0) + 1; diff[meta[cid][0]] += 1
                if len(first) < 3: first.append(f'{cid}: {kv}')
                continue
            got = [[tuple(map(int, a.split(','))) for a in t.split('/')] for t in kv['trace'].split(';') if t]
            for t, (e, g) in enumerate(zip(exp[cid], got)):
                if e != g:
                    diff[meta[cid][0]] += 1
                    names = sorted({FIELDS[k] for ea, ga in zip(e, g) for k in range(len(FIELDS)) if ea[k] != ga[k]})
                    for f in names: fields[f] = fields.get(f, 0) + 1
                    if len(first) < 3:
                        ea, ga = next((a, b) for a, b in zip(e, g) if a != b)
                        first.append(f'{cid} ch{meta[cid][1]} sc{meta[cid][2]} tick {t} actor {ea[0]}: ' + ', '.join(f'{FIELDS[k]} original {ea[k]} engine {ga[k]}' for k in range(len(FIELDS)) if ea[k] != ga[k]))
                    break
            else:
                if len(exp[cid]) != len(got): diff[meta[cid][0]] += 1; fields['length'] = fields.get('length', 0) + 1
        half = n // 2
        print(f'\n[{v or "engine as committed"}] differ: single order {diff["single"]}/{n - half}, with later orders {diff["reorder"]}/{half}  {status or ""}')
        print('  fields at first difference:', dict(sorted(fields.items(), key=lambda x: -x[1])))
        for f in first: print('  ' + f)


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000, int(sys.argv[2]) if len(sys.argv) > 2 else 1993)

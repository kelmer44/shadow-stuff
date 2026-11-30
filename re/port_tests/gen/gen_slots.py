#!/usr/bin/env python3
"""Case generator for kind=slots (harness H2, row P096 of re/PORT_WORKLIST.md, CD): the animation slot manager.
Original: the REAL slot routines of the CD executable in Unicorn (tools/input_rig.py Rig over SHADOWCD/SHADOW.EXE): 168f:0484 get or load (find, first empty, free the unused ones and take the first empty), 168f:0173
free the actor's slot when nothing uses it, 168f:0106 free every slot but the hero's (the scene change), in the order the script command 'load actor sprite' (18dd:08bc) uses them: free the actor's old
slot, get the new resource, store the slot in the actor. Stand-ins: the PAK loader 1ecd:000a (returns a non-null pointer) and the DOS free 238f:0067. The 20 slots (DS:3286) start empty, the 11 actors
(DS:2E54, 0x34 bytes) without a slot; an actor is busy when its word +0x1A is not 0 (the engine: life != 0).
Each case is a sequence of operations (get kind id actor / rel actor / busy actor 0|1 / purge); after each one the state is written the way the kind reads it from the engine: per actor 'kind:id/busy'
(or '-' without a resource) and the sorted list of what is loaded. Slot NUMBERS are not compared (they are not visible: only the actors and the loaded set are), nor are cases where the table is full and
nothing can be freed (the original's index 0xFFFF quirk, the engine has none: it indexes slot -1). The hero is never given a freeable (kind 0) resource: when a resource is freed the original
leaves the hero's slot byte as it is, the engine clears it (the game never frees the hero's resource).
Engine: AnimationManager::getAnimationResource / purgeAnimationSlots, Actor::loadSprite / unloadSprite on real files of A00.PAK.
Run with the project venv:  re/.venv/bin/python gen/gen_slots.py [cases] [seed]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
from input_rig import Rig, DS

CD = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
SL, ACT = 0x3286, 0x2E54


def snapshot(ds):
    parts = []
    for a in range(11):
        base = ACT + 0x34 * a; slot = ds[base + 0xB]; busy = 1 if struct.unpack_from('<H', ds, base + 0x1A)[0] else 0
        if slot < 20 and any(struct.unpack_from('<HH', ds, SL + 6 * slot + 2)):
            parts.append('%d:%d/%d' % (ds[SL + 6 * slot], ds[SL + 6 * slot + 1], busy))
        else:
            parts.append('-/%d' % busy)
    loaded = sorted('%d:%d' % (ds[SL + 6 * i], ds[SL + 6 * i + 1]) for i in range(20) if any(struct.unpack_from('<HH', ds, SL + 6 * i + 2)))
    return ','.join(parts) + '|' + ','.join(loaded)


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 96
    rnd = random.Random(seed); rig = Rig(); rig.unstub_all()
    counter = [0]
    def pak(r, a):
        counter[0] += 1; return (0x0100 + counter[0] % 0xFF00, 0x9000 + counter[0] % 0x1000)
    rig.stub(0x1ECD, 0x000A, 'pak', 3, pak, lambda r, a: None)
    rig.stub(0x238F, 0x0067, 'dosfree', 1, lambda r, a: 0xFFFF, lambda r, a: None)
    for nm, (seg, off, na) in {'msgbox': (0x112A, 0x00C0, 2), 'f1': (0x1B34, 0x077C, 0)}.items(): rig.stub(seg, off, nm, na, None, lambda r, a: None)
    w = CaseWriter('slots'); made = 0; tried = 0
    while made < n:
        tried += 1
        group = rnd.choice(['small', 'small', 'full', 'zero'])
        pool = list(range(1, 7)) if group == 'small' else (list(range(1, 70)) if group == 'full' else list(range(0, 6)))
        d = bytearray(rig.dseg0)
        d[SL:SL + 120] = bytes(120)
        for a in range(11):
            d[ACT + 0x34 * a + 0xB] = 0xFF; struct.pack_into('<H', d, ACT + 0x34 * a + 0x1A, 0)
        for off in (0x609E, 0x4212, 0x421A): struct.pack_into('<HH', d, off, 0x0010, 0x9800 + off % 16)
        struct.pack_into('<HH', d, 0x422E, 0x0100, DS)
        rig.reset(d)
        ops = []; states = []; ok = True
        if group == 'full':                                                   # a crowded scene: several actors busy, so that a full table has slots it must keep
            for actor in rnd.sample(range(1, 11), rnd.randrange(2, 8)):
                rig.uc.mem_write(DS * 16 + ACT + 0x34 * actor + 0x1A, struct.pack('<H', 1)); ops.append('busy %d 1' % actor); states.append(snapshot(rig.ds()))
        for _ in range(rnd.randrange(3, 70 if group == 'full' else 16)):
            r = rnd.random(); ds = rig.ds()
            if r < (0.85 if group == 'full' else 0.55):
                kind = rnd.choice([0, 0, 0, 0, 0, 1, 2]); ident = rnd.choice(pool) if kind == 0 else rnd.choice([0, 0, 0, 1])
                actor = rnd.randrange(0, 11) if kind != 0 else rnd.randrange(1, 11)       # the hero only ever holds the fixed kinds (its sprite is never freed)
                base = ACT + 0x34 * actor
                rig.call(0x168F, 0x0173, (base, DS))
                ax = rig.call(0x168F, 0x0484, (kind, ident)); slot = ax & 0xFF
                if slot == 0xFF: ok = False; break               # the table is full and nothing can be freed (the original overwrites the six bytes in front of slot 0)
                rig.uc.mem_write(DS * 16 + base + 0xB, bytes([slot]))
                ops.append('get %d %d %d' % (kind, ident, actor))
            elif r < (0.9 if group == 'full' else 0.7):
                actor = rnd.randrange(0, 11); rig.call(0x168F, 0x0173, (ACT + 0x34 * actor, DS)); ops.append('rel %d' % actor)
            elif r < (0.96 if group == 'full' else 0.9):
                actor = rnd.randrange(0, 11); b = rnd.choice([0, 1]); rig.uc.mem_write(DS * 16 + ACT + 0x34 * actor + 0x1A, struct.pack('<H', b)); ops.append('busy %d %d' % (actor, b))
            else:
                rig.call(0x168F, 0x0106, ()); ops.append('purge')
            states.append(snapshot(rig.ds()))
        if not ok or not ops: continue
        w.add(f'slots:{made}', 'slots', None, group=group, dir=CD, ops=';'.join(ops), exp=';'.join(states)); made += 1
    p = w.close(); print(f'{w.n} cases written to {p} ({tried} drawn up)')


if __name__ == '__main__':
    main()

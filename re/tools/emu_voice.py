#!/usr/bin/env python3
"""Step 32 (b): the spoken-text routines of module 1F04 and the sound-stop leaves, REAL code in Unicorn vs tools/voice_model.py.
Real: 1f04:00a7 / 00d9 / 0428 / 0204 / 0047 / 04c5 / 0516 / 01d4 / 000b, 1fb1:007c / 00b5 / 0036 (INT F1h hooked: AH, and CX / ES:SI for play), 2238:005b (INT 67h hooked), 2315 file wrappers (tools/dos_vfs.py),
2693:0004 memcpy, 2690:000b strcpy, 112a:00c0 message box, 112a:001c.
Stubs: 238f:000a / 0067 (DOS memory), 23ce:0008 (itoa, writes its text to DS:7C80), 168f:0f68 (actor animation), 168f:0263 (exit), 2216:01b4, drawing.
Data: files shaped like the real D0n.NAR (first dword = table size in bytes, then 32-bit offsets, entries = 0x20-byte Voice header whose first byte is a flag / piece count + data); sizes from tiny to 140 KB (several 64 KB pieces).
Usage: re/.venv/bin/python re/tools/emu_voice.py [rounds] [seed]    MUT=1..n wrong models"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import emu_menus as EM
from emu_menus import run_case, HOOKS, STATE, ES, SC
from input_rig import Rig, DS, W16, U16
import voice_model as VM
from dos_vfs import VDos
import menus_model as MM

MUT = EM.MUT
FRAME = 0x8000; TABLE = 0x6800
S1F = 0x1F04


def install(rig):
    EM.install(rig)
    for sg, of in ((S1F, 0x00D9), (S1F, 0x0428), (S1F, 0x0516), (0x1FB1, 0x0036)): rig.unstub_one(sg, of)
    rets = lambda name: (lambda r, a: (lambda p: (p[1], p[0]))(STATE['rets'][name].pop(0)) if STATE['rets'].get(name) else (0, 0))
    def itoa(r, a):
        v = a[0] - 0x10000 if a[0] & 0x8000 else a[0]; t = str(v).encode() + b'\0'
        r.uc.mem_write(DS * 16 + 0x7C80, t); return (0x7C80, DS)
    rig.stub(0x238F, 0x0067, 'dos_free', 2); rig.stub(0x238F, 0x000A, 'dos_alloc', 2, rets('dos_alloc'))
    rig.stub(0x23CE, 0x0008, 'itoa', 1, itoa); rig.stub(0x168F, 0x0F68, 'set_anim', 3)


def nar(rnd, big=False):
    k = rnd.randrange(2, 40); table = [0] * k; table[0] = 4 * k
    blobs = []; pos = 4 * k
    for i in range(1, k):
        if rnd.random() < .2 and (blobs or i < k - 1): continue          # at least one entry must exist: reading a header past the end leaves the 0x20-byte stack local uninitialised in the original
        r = rnd.random()
        L = rnd.randrange(50, 3000) if r < .8 else rnd.choice([0xFFC0, 0xFFDF, 0xFFE0, 0x10000 - 0x1F, 0x10000 - 0x1E, 0x1FFC0, 0x1FFE1, 0x2FFB0, 0x2FFC0, 0x2FF9F, 0x2FFA0, 0x2FFA1, 0x1FFC1, 0x1FFC0, rnd.randrange(0x10000, 0x23000)]) if big else rnd.randrange(50, 3000)
        h = bytearray(rnd.randrange(256) for _ in range(0x20)); h[0] = rnd.choice([0, 0, 0, 0, 1, 2, 3]); h[0x1B], h[0x1C], h[0x1D] = L & 0xFF, (L >> 8) & 0xFF, (L >> 16) & 0xFF
        e = bytes(h) + bytes(rnd.randrange(256) for _ in range(L + 0x1F - 0x20 + rnd.choice([0, 0, 40])))
        table[i] = pos; pos += len(e); blobs.append(e)
    return struct.pack('<%dI' % k, *table) + b''.join(blobs), table


def base(rnd, rig, mode=None):
    d = EM.base_ds(rnd, rig, 2)
    mode = rnd.randrange(8) if mode is None else mode
    W16(d, 0x2E16, mode); W16(d, 0x5E92, 0); W16(d, 0x5E94, FRAME); W16(d, 0x60A8, 0); W16(d, 0x60AA, TABLE); W16(d, 0x5E10, rnd.randrange(0, 0x800)); W16(d, 0x5E12, 0x7000); W16(d, 0x62A6, rnd.randrange(0, 0x800))
    W16(d, 0x4664, rnd.choice([0, 1, 1])); d[0x568] = rnd.choice([0, 1, 2]); W16(d, 0x3D62, rnd.choice([0, 1])); d[0x3D2A] = 0
    return d, mode


def farinit(rnd, table_bytes=None):
    f = {sg: bytes(rnd.randrange(256) for _ in range(0x1000)) for sg in (0x6000, 0x7000, 0x7100, 0x7200)}
    tb = bytearray(rnd.randrange(256) for _ in range(0x1000)) if table_bytes is None else bytearray(0x1000)      # a table in memory ends with zeros here: an entry past its end is 0 ('no sample'), never a wild offset
    if table_bytes is not None: tb[:len(table_bytes)] = table_bytes[:0x1000]
    f[TABLE] = bytes(tb)
    f[FRAME] = bytes(rnd.randrange(256) for _ in range(0x10100))
    return f


def tests():
    mk = lambda **kw: kw
    def name_key(mode): return 'C:D0%d.NAR' % mode

    def b_init(rnd, rig):
        d, mode = base(rnd, rig); data, table = nar(rnd, rnd.random() < .2)
        fs = {name_key(mode): data, 'C:DUMMY.BIN': b'x'}
        pre = rnd.random() < .4
        if pre: W16(d, 0x427A, 5); W16(d, 0x427C, 0)
        else: W16(d, 0x427A, 0); W16(d, 0x427C, 0)
        if rnd.random() < .1: fs.pop(name_key(mode))
        rets = {'dos_alloc': [(TABLE, 0)] if rnd.random() > .12 else [(0, 0)]}
        def cfg(v, pre=pre):
            if pre: v.open('C:DUMMY.BIN', 0)
        # the disc prompt would repeat for ever when the file is missing: let it appear after a few failed opens
        if name_key(mode) not in fs:
            ap = (rnd.randrange(1, 3), data)
            def cfg(v, pre=pre, ap=ap, nk=name_key(mode)):
                if pre: v.open('C:DUMMY.BIN', 0)
                v.appear[nk] = ap
        return dict(d=d, fs=fs, farinit=farinit(rnd), call=(S1F, 0x00D9, ()), model_fn=lambda m: m.voice_init(), script=ES.make_script(rnd, [], [0x01, 0x1C, 0x14, 0x39]), rets=rets, hooks=HOOKS, vdos_cfg=cfg, playing=[])

    def b_play(rnd, rig):
        d, mode = base(rnd, rig); data, table = nar(rnd, rnd.random() < .35)
        W16(d, 0x427A, 5); W16(d, 0x427C, 0)
        n = rnd.choice([rnd.randrange(1, len(table)), rnd.randrange(1, len(table)), 0, len(table) + 3, rnd.randrange(0, 400)])
        fs = {name_key(mode): data}
        cfg = lambda v: v.open(name_key(mode), 0)
        return dict(d=d, fs=fs, farinit=farinit(rnd, struct.pack('<%dI' % len(table), *table)), call=(S1F, 0x0428, (n,)), model_fn=lambda m: m.voice_play(n), script=ES.make_script(rnd, [], [0x1C, 0x01, 0x14]), rets={}, hooks=HOOKS, vdos_cfg=cfg,
                    playing=[rnd.choice([0, 1]) for _ in range(2)])

    def b_load(rnd, rig):           # 0204 on its own: file positioned at an entry, or a later piece (3D2A != 0)
        d, mode = base(rnd, rig); data, table = nar(rnd, rnd.random() < .5)
        W16(d, 0x427A, 5); W16(d, 0x427C, 0)
        ent = [t for t in table[1:] if t] or [4 * len(table)]
        pos = rnd.choice(ent)
        if rnd.random() < .3: d[0x3D2A] = rnd.randrange(1, 4); d[0x608A] = rnd.randrange(1, 5); W16(d, 0x427E, rnd.choice([0, 1]))
        fs = {name_key(mode): data}
        def cfg(v): v.open(name_key(mode), 0); v.seek(5, 0, pos)
        return dict(d=d, fs=fs, farinit=farinit(rnd), call=(S1F, 0x0204, ()), model_fn=lambda m: m.voice_load(), script=(lambda t: {}), rets={}, hooks=HOOKS, vdos_cfg=cfg, playing=[])

    def b_tick(rnd, rig):
        d, mode = base(rnd, rig); data, table = nar(rnd, rnd.random() < .5)
        W16(d, 0x427A, 5); W16(d, 0x427C, 0)
        d[0x3D2A] = rnd.choice([0, 0, 1, 2, 3]); d[0x608A] = rnd.choice([0, 1, 2, 3, 4]); W16(d, 0x427E, rnd.choice([0, 1]))
        ent = [t for t in table[1:] if t] or [4 * len(table)]; pos = rnd.choice(ent)
        fs = {name_key(mode): data}
        def cfg(v): v.open(name_key(mode), 0); v.seek(5, 0, pos)
        fi = farinit(rnd)
        fi[0x7000] = bytes(rnd.choice([0x7E, 0x7F, 0x80, rnd.randrange(256)]) for _ in range(0x1000))
        return dict(d=d, fs=fs, farinit=fi, call=(S1F, 0x0516, ()), model_fn=lambda m: m.voice_tick(), script=(lambda t: {}), rets={}, hooks=HOOKS, vdos_cfg=cfg, playing=[rnd.choice([0, 1])])

    def b_stop(rnd, rig):           # voice stop 1f04:01d4 and the EMS map 1f04:000b, sound stop 112a:001c
        d, mode = base(rnd, rig)
        which = rnd.choice(['stop', 'ems', 'sound'])
        a = tuple(rnd.randrange(65536) for _ in range(4))
        if which == 'stop': return dict(d=d, fs={}, farinit=farinit(rnd), call=(S1F, 0x01D4, ()), model_fn=lambda m: m.voice_stop(), script=(lambda t: {}), rets={}, hooks=HOOKS, vdos_cfg=None, playing=[])
        if which == 'ems': return dict(d=d, fs={}, farinit=farinit(rnd), call=(S1F, 0x000B, a), model_fn=lambda m: m.ems4(*a), script=(lambda t: {}), rets={}, hooks=HOOKS, vdos_cfg=None, playing=[])
        return dict(d=d, fs={}, farinit=farinit(rnd), call=(0x112A, 0x001C, ()), model_fn=lambda m: m.sound_stop(), script=(lambda t: {}), rets={}, hooks=HOOKS, vdos_cfg=None, playing=[rnd.choice([0, 1]) for _ in range(3)])

    return [('voice init 1f04:00d9 (+ close 00a7)', b_init), ('voice play 1f04:0428', b_play), ('voice loader 1f04:0204 (+ header 0047)', b_load), ('voice tick 1f04:0516 (+ next piece 04c5)', b_tick),
            ('voice stop / EMS pages / sound stop 1f04:01d4 000b 112a:001c', b_stop)]


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 100; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    only = os.environ.get('ONLY'); rnd = random.Random(seed); rig = Rig(); install(rig); fails = 0
    EM.MM.Menus.__bases__  # keep import
    for ti, (name, b) in enumerate(tests()):
        if only and only not in name: continue
        rnd = random.Random(seed * 1000 + ti)                  # every routine has its own stream: reproducible with ONLY=
        res = {'ok': 0, 'diff': 0, 'hang': 0, 'hang-mismatch': 0}; samples = []; logs = {}
        for n in range(rounds):
            kw = b(rnd, rig)
            r, info = run_voice(rig, kw); res[r] += 1
            for l in rig.log: logs[l[0]] = logs.get(l[0], 0) + 1
            if r in ('diff', 'hang-mismatch') and len(samples) < 3: samples.append((n, info))
        fails += res['diff'] + res['hang-mismatch']
        print(f'{name}: {res["ok"]}/{rounds} identical, {res["diff"]} different, {res["hang-mismatch"]} hang mismatch, {res["hang"]} both hang, seed {seed}\n  seen: {dict(sorted(logs.items()))}')
        for s in samples: print('  DIFF', s)
    return fails


def run_voice(rig, kw):
    EM.MM.Menus = EM.MM.Menus
    orig = EM.MM.Menus
    EM.MM.Menus = VM.Voice          # run_case builds the model with MM.Menus
    try: return run_case(rig, kw['d'], kw['fs'], kw['farinit'], kw['call'], kw['model_fn'], kw['script'], kw['rets'], kw['hooks'], vdos_cfg=kw['vdos_cfg'], playing=kw['playing'])
    finally: EM.MM.Menus = orig


if __name__ == '__main__': sys.exit(1 if main() else 0)

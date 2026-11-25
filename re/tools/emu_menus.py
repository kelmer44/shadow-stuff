#!/usr/bin/env python3
"""Step 32: the four main-menu sub-screens and their helpers, REAL routines in Unicorn vs tools/menus_model.py.
Real (not stubbed): 112a:0cac save, 109f load, 17d6 options, 1527 options drawing, 1dbc:0174 quit, 0716 slot scan, 084d slot list, 0979 name editor, 00c0 / 01f5 message boxes, 0329 language select,
 1dbc:0a37 / 08f6 state write / read, 06ab scramble, 05e8 resource reload, 0490 'insert disc' hook, 008d frame box, the file wrappers 2315:0031 / 0006 / 0191 / 0114 / 022d (over tools/dos_vfs.py behind an emulated INT 21h),
 268b:000e, 2690:000b, 2699:000f, 1000:0451, 1f95:000f, 112a:0006 / 001c / 0569, 1f04:01d4 / 000b, 1fb1:007c / 00b5 (INT F1h hooked), 2238:005b (INT 67h hooked).
Stubs (arguments compared, effect scripted): drawing, palette, music command, the scene / resource loaders, 168f:0263 (the game's exit: stops the run), 2216:01b4, 168f:0a35, 1f04:00d9.
Compared after every run: the whole data segment (0xF000 bytes), the ordered log of outside calls AND DOS calls, the DOS state (files, open handles, current drive), the far test buffers, the number of input polls, the return value.
Usage: re/.venv/bin/python re/tools/emu_menus.py [rounds] [seed]    ONLY=name     MUT=1..n wrong models (the test must fail)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import emu_screens as ES
import menus_model as MM
import screens_model as SM
import screens_common as SC
from dos_vfs import VDos
from unicorn.x86_const import *

MUT = int(os.environ.get('MUT', '0'))
STATE = ES.STATE
S, K = 0x112A, 0x1DBC
FARSEG = (0x6000, 0x7000, 0x7100, 0x7200)
HOOKS = [S * 16 + a for a in (0x0006, 0x000D, 0x0014, 0x01E3)] + [K * 16 + a for a in (0x054D, 0x055F)]
SAVE_BASE = 'C:\\INFOGRAM\\SHADOW.CD\\CTU%d.SAV'


class Exited(Exception): pass


def install(rig):
    ES.install(rig)
    for sg, of in ((0x1FB1, 0x007C), (0x1FB1, 0x00B5), (0x1F04, 0x01D4), (0x2238, 0x005B), (S, 0x0CAC), (S, 0x109F), (S, 0x17D6), (K, 0x0174)):
        rig.unstub_one(sg, of)
    def fstr(r, a): return SC.read_far_string(r.uc, a[0], a[1])
    rets = lambda name: (lambda r, a: pair(STATE['rets'][name].pop(0)) if STATE['rets'].get(name) else (0, 0))
    def pair(p): return (p[1], p[0])
    def do_exit(r, a): r.exit_hit = True; r.uc.emu_stop(); return 0
    rig.stub(0x24D5, 0x000A, 'draw_line', 5); rig.stub(0x24FF, 0x002A, 'fill_rect', 5); rig.stub(0x2546, 0x00F9, 'clear_work', 0)
    rig.stub(0x2073, 0x000E, 'scale_palette', 6); rig.stub(0x1D54, 0x0674, 'set_palette', 2); rig.stub(0x1D54, 0x0211, 'red_palette', 1)
    rig.stub(0x234F, 0x0005, 'music_cmd', 3); rig.stub(0x168F, 0x0CB3, 'chapter_files', 2); rig.stub(0x18DD, 0x01F5, 'scene_script', 0)
    rig.stub(0x1B34, 0x159A, 'load_bg_img', 0); rig.stub(0x18DD, 0x0125, 'f18dd_0125', 0); rig.stub(0x168F, 0x0106, 'free_a', 0)
    rig.stub(0x168F, 0x0C66, 'free_b', 0); rig.stub(0x168F, 0x01F2, 'free_c', 0)
    rig.stub(0x168F, 0x0410, 'load_slot_a', 3, rets('load_slot_a')); rig.stub(0x168F, 0x03C6, 'load_slot_b', 1, rets('load_slot_b'))
    rig.stub(0x2216, 0x01B4, 'cd_recheck', 0); rig.stub(0x168F, 0x0263, 'exit', 1, do_exit)
    rig.stub(0x26B1, 0x000C, 'puts', 2, None, lambda r, a: (fstr(r, a),)); rig.stub(0x168F, 0x0A35, 'load_table', 5)
    rig.stub(0x1F04, 0x00D9, 'voice_init', 0)
    rig.vdos = VDos()

    def cb(r, uc, n):
        if n in (0x21, 0x11): return r.vdos.int21(r, uc, n)
        ax = uc.reg_read(UC_X86_REG_AX); ah = ax >> 8
        if n == 0xF1:
            if ah == 6: r.log.append(('int', 0xF1, 6, uc.reg_read(UC_X86_REG_CX), uc.reg_read(UC_X86_REG_ES), uc.reg_read(UC_X86_REG_SI)))
            else: r.log.append(('int', 0xF1, ah))
            if ah == 0x0E: uc.reg_write(UC_X86_REG_AX, STATE['playing'].pop(0) if STATE.get('playing') else 0)
            return
        if n == 0x67:
            r.log.append(('int', 0x67, ah, ax & 0xFF, uc.reg_read(UC_X86_REG_BX), uc.reg_read(UC_X86_REG_DX))); uc.reg_write(UC_X86_REG_AX, ax & 0xFF); return
        raise RuntimeError(f'unexpected int {n:#x}')
    rig.int_cb = cb
    rig.exit_hit = False


def _unstub_one(self, seg, off): self.stubs[seg * 16 + off] = None
Rig.unstub_one = _unstub_one


# ---------------------------------------------------------------- test data
def valid_file(rnd, ln=None):
    name = bytes(rnd.randrange(65, 91) for _ in range(rnd.randrange(1, 20))) + b'\0'
    blk = bytearray(rnd.randrange(256) for _ in range(30))                           # DS:55C..57B; the words the code goes on to use are kept in range (as a real save has them)
    for off, hi in ((4, 9), (8, 4), (10, 2), (12, 2)): blk[off:off + 2] = struct.pack('<H', rnd.randrange(hi + 1))      # DS:560 slot, 564 language, 566 palette state, 568 voice mode
    return MM.SIG + name + bytes(30 - len(name)) + bytes(blk) + bytes(rnd.randrange(256) for _ in range(MM.STATE_LEN if ln is None else ln))


def make_fs(rnd, drive=2, nvalid=None):
    fs = {}; letter = chr(65 + drive)
    for i in range(10):
        r = rnd.random()
        key = (SAVE_BASE % i).replace('C:', letter + ':')
        if r < (0.45 if nvalid is None else 1 - nvalid): continue
        r = rnd.random()
        if r < .72: fs[key] = valid_file(rnd)
        elif r < .8: fs[key] = valid_file(rnd, rnd.choice([0, 5, 1000, MM.STATE_LEN - 1]))
        elif r < .9: fs[key] = bytes(rnd.randrange(256) for _ in range(rnd.randrange(0, 80)))
        else: fs[key] = b'NE' + bytes(rnd.randrange(256) for _ in range(60))
    return fs


def base_ds(rnd, rig, drive=2):
    d = ES.fill_common(rnd, bytearray(rig.dseg0)); d[0xF000:] = bytes(0x1000)       # zero stack: the uninitialised locals of 109f read 0
    for a in range(0x55C, 0x57C, 2): W16(d, a, rnd.randrange(65536))                 # the 30-byte block that the save file carries (DS:55C..579); the fields the code uses are set right after
    for a, v in ((0x60CC, 0), (0x60CE, 0x6000), (0x5D96, 0), (0x5D98, rnd.choice((0x7000, 0x7100, 0x7200))), (0x5E76, 0), (0x5E78, rnd.choice((0x7000, 0x7100, 0x7200))),
                 (0x5E5E, 0), (0x5E60, rnd.choice((0x7000, 0x7100, 0x7200))), (0x5A0, drive), (0x560, rnd.choice([0, 0, 1, 5, 9, 3])), (0x5E16, rnd.randrange(65536)),
                 (0x4664, rnd.choice([0, 1])), (0x3D4A, rnd.choice([0, 0, 1])), (0x566, rnd.choice([0, 1, 2])), (0x461E, rnd.choice([0, 0, 1])), (0x564, rnd.choice([0, 1, 2, 3, 4])),
                 (0x5C4, rnd.randrange(5)), (0x5DA8, 0), (0x3D62, rnd.choice([0, 1])), (0x2E2C, rnd.choice([0, 0, 3])), (0x6FA, rnd.randrange(0, 7))):
        W16(d, a, v)
    d[0x5DA8] = rnd.choice([0, 1, 1]); d[0x568] = rnd.choice([0, 1, 2]); d[0x2E06] = rnd.randrange(256)
    for i in range(10): W16(d, 0x5C6 + i * 30, 0)
    stale = rnd.random() < .12                        # stale slot names (no such file) can only come from a disc change between two scans: rare, they send the load screen into the disc prompt
    for i in range(10):
        if stale and rnd.random() < .5: nm = bytes(rnd.randrange(65, 91) for _ in range(rnd.randrange(1, 29))) + b'\0'; d[0x5C6 + i * 30:0x5C6 + i * 30 + len(nm)] = nm
    W16(d, 0x560, rnd.choice([0, 1, 2, 5, 9]))
    for a in range(0x2DEE, 0x3D2C, 2): W16(d, a, rnd.randrange(65536))
    for i in range(20):                                                            # the 20 resource records at DS:3286
        r = 0x3286 + 6 * i; d[r] = rnd.choice([0, 0, 1, 2]); d[r + 1] = rnd.randrange(256); W16(d, r + 2, rnd.choice([0, rnd.randrange(65536)])); W16(d, r + 4, rnd.choice([0, rnd.randrange(65536)]))
    W16(d, 0x2E0E, rnd.choice([0, 8, 0x7F, 0x78, rnd.randrange(0, 0x80), 0xFFF9])); W16(d, 0x2E10, rnd.choice([0, 8, 0x7F, rnd.randrange(0, 0x80)])); W16(d, 0x2E12, rnd.choice([8, 0, 15, rnd.randrange(0, 20)]))
    W16(d, 0x2E18, rnd.choice([0, 1, 2]))
    return d


def far_init(rnd): return {sg: bytes(rnd.randrange(256) for _ in range(0x1000)) for sg in FARSEG}


def spots_for(rect_base, rows, d):
    return [tuple(U16(d, rect_base + 10 * i + 2 * k) for k in range(4)) for i in range(rows)]


# ---------------------------------------------------------------- the run / compare
def run_case(rig, d, fs, farinit, call, model_fn, script, rets, hooks, vdos_cfg=None, playing=None, max_ins=6_000_000, equip=0x41):
    STATE.update(t=0, script=script, rets={k: list(v) for k, v in rets.items()}, playing=list(playing or []))
    ES.add_poll_hooks(rig, hooks)
    rig.reset(d)
    for sg, b in farinit.items(): rig.uc.mem_write(sg * 16, b)
    rig.uc.ctl_flush_tb()
    rv = VDos(fs); rv.equip = equip; rig.vdos = rv; rig.exit_hit = False
    if vdos_cfg: vdos_cfg(rv)
    rv.log = rig.log
    rig.uc.mem_write(0x410, struct.pack('<H', equip))
    real_hang = model_hang = real_exit = model_exit = False; ax = dx = None
    try:
        ax = rig.call(*call, max_ins=max_ins); dx = rig.regs()['DX']
    except TimeoutError:
        if rig.exit_hit: real_exit = True
        else: real_hang = True
    mv = VDos(fs); mv.equip = equip
    if vdos_cfg: vdos_cfg(mv)
    m = MM.Menus(d, script, mv, {k: list(v) for k, v in rets.items()}, MUT)
    m.loc_ret = {'playing': list(playing or [])}
    for sg, b in farinit.items(): m.far[sg] = bytearray(b)
    m.xbuf = m.far.get(0x6000)
    mr = None
    try: mr = model_fn(m)
    except SM.Hang: model_hang = True
    except MM.Exit: model_exit = True
    if real_hang or model_hang:
        return ('hang' if real_hang == model_hang else 'hang-mismatch'), (real_hang, model_hang)
    if real_exit != model_exit: return 'diff', ('exit', real_exit, model_exit, rig.log[-3:], m.log[-3:])
    got = rig.ds()
    far_ok = all(bytes(rig.uc.mem_read(sg * 16, len(b))) == bytes(m.far[sg][:len(b)]) for sg, b in farinit.items())
    ok = (got == bytearray(m.m[:0xF000]) and rig.log == m.log and STATE['t'] == m.t and far_ok and rv.state() == mv.state()
          and (mr is None or real_exit or (ax & 0xFFFF) == (mr & 0xFFFF)))
    info = None if ok else ([(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:5], rig.log[-4:], m.log[-4:], STATE['t'], m.t, ax, mr, far_ok, rv.state()[1:] , mv.state()[1:],
                            [(i, rig.log[i], m.log[i]) for i, (a, b) in enumerate(zip(rig.log, m.log)) if a != b][:1], len(rig.log), len(m.log))
    return ('ok' if ok else 'diff'), info


def real_only(rig, d, fs, farinit, call, script, rets, hooks=HOOKS, playing=None, max_ins=6_000_000):
    STATE.update(t=0, script=script, rets={k: list(v) for k, v in rets.items()}, playing=list(playing or []))
    ES.add_poll_hooks(rig, hooks); rig.reset(d)
    for sg, b in farinit.items(): rig.uc.mem_write(sg * 16, b)
    rig.uc.ctl_flush_tb(); rv = VDos(fs); rig.vdos = rv; rv.log = rig.log; rig.exit_hit = False; rig.uc.mem_write(0x410, struct.pack('<H', 0x41))
    try: ax = rig.call(*call, max_ins=max_ins)
    except TimeoutError: ax = None
    return ax, rig.ds(), rv


def roundtrip(rig, rnd, tries=60):
    """real save screen writes a file; the real load screen reads it back in a different state: the saved block of the data segment must come back (and the file must have the documented layout)"""
    saved = loaded = layout = same = 0; notes = []
    for k in range(tries):
        d1 = base_ds(rnd, rig, 2); fi = far_init(rnd)
        for i in range(10): d1[0x5C6 + i * 30] = 0
        d1[0x3D2A] = 0                                                              # the voice stop that the save screen runs first clears this byte, which lies inside the saved block
        sc = ES.make_script(rnd, spots_for(0x7E4, 10, d1), keys_for_name())
        ax, ds1, v1 = real_only(rig, d1, {}, fi, (S, 0x0CAC, ()), sc, {}, playing=[0])
        files = {n: b for n, b in v1.state()[0].items() if n.endswith('.SAV')}
        if not files: continue
        saved += 1; (fname, data), = files.items()
        pay = bytearray(data[64:]); v = 5
        for j in range(len(pay)): pay[j] ^= v & 0xFF; v += 5
        okl = len(data) == 3966 and data[:4] == b'NED\0' and (data[34:38] + data[40:64]) == bytes(d1[0x55C:0x560] + d1[0x562:0x57A]) and bytes(pay) == bytes(d1[0x2DEE:0x3D2C]) and data[4:34].split(b'\0')[0] != b''
        layout += okl
        slot = int(fname[-5])
        d2 = base_ds(rnd, rig, 2)
        for i in range(10): d2[0x5C6 + i * 30] = 0
        d2[0x3D4A:0x3D4C] = b'\0\0'
        x1, y1, x2, y2 = spots_for(0x7E4, 10, d2)[slot]
        sc2 = lambda t, x=(x1 + x2) // 2, y=(y1 + y2) // 2: {0x5A14: (x, 2), 0x5A16: (y, 2), 0x5A0C: (2 if t % 2 == 1 else 0, 2)}      # point at the slot, press the left button
        ax, ds2, v2 = real_only(rig, d2, {fname: data}, fi, (S, 0x109F, ()), sc2, {}, playing=[0])
        skip = lambda x: bytes(x[0x2DEE:0x3286]) + bytes(x[0x32FE:0x3D2C])             # the 20 resource records DS:3286.. get fresh far pointers (05e8 reloads them): everything else must be identical
        loaded += int(skip(ds2) == skip(d1))
    return saved, layout, loaded


def keys_for_name(): return [0x10, 0x30, 0x2E, 0x20, 0x12, 0x21, 0x22, 0x23, 0x17, 0x24, 0x0B, 0x02, 0x39, 0x0E, 0x1C, 0x01, 0x15, 0x11, 0x15, 0x11]


def tests():
    def mk(call, model_fn, d, fs, farinit, script, rets, hooks=HOOKS, **kw): return dict(d=d, fs=fs, farinit=farinit, call=call, model_fn=model_fn, script=script, rets=rets, hooks=hooks, **kw)
    def common(rnd, rig, drive=None):
        drive = rnd.choice([2, 2, 2, 2, 0, 1]) if drive is None else drive
        d = base_ds(rnd, rig, drive); fs = make_fs(rnd, drive); return d, fs, far_init(rnd), drive
    def eq(drive): return rnd_equip[0]
    rnd_equip = [0x41]

    def equip_for(rnd, drive): return rnd.choice([0x41, 0x01, 0x81, 0xC1]) if drive == 1 else 0x41

    def slot_script(rnd, d, keys, T=None):
        return ES.make_script(rnd, spots_for(0x7E4, 10, d), keys, T)

    def b_save(rnd, rig):
        d, fs, fi, drive = common(rnd, rig); eqv = equip_for(rnd, drive)
        kw = {'equip': eqv, 'playing': [rnd.choice([0, 1]) for _ in range(3)]}
        cfg = []
        if rnd.random() < .12: cfg.append(lambda v: setattr(v, 'create_fail', True))
        if rnd.random() < .12: lim = rnd.choice([0, 3, 100, 3000, 3950]); cfg.append(lambda v, lim=lim: setattr(v, 'write_limit', lim))
        kw['vdos_cfg'] = (lambda v: [f(v) for f in cfg]) if cfg else None
        return mk((S, 0x0CAC, ()), lambda m: m.save_screen(), d, fs, fi, slot_script(rnd, d, keys_for_name() + [0x10, 0x30, 0x2E, 0x20, 0x12, 0x1C, 0x1C, 0x01]), {}, **kw)

    def b_load(rnd, rig):
        d, fs, fi, drive = common(rnd, rig); eqv = equip_for(rnd, drive)
        script = slot_script(rnd, d, [0x1C, 0x1C, 0x01, 0x14]); cfg = None
        if d[0x3D4A] != 0 and rnd.random() < .6:          # title screen without slot files: the 'init.sav' path
            fs = {}
            if rnd.random() < .8: fs['C:INIT.SAV'] = valid_file(rnd) if rnd.random() < .8 else bytes(rnd.randrange(256) for _ in range(40))
            else: ap = (rnd.randrange(1, 4), valid_file(rnd)); cfg = lambda v, ap=ap: v.appear.update({'C:INIT.SAV': ap})
            base = script
            def script(t, base=base): return {a: v for a, v in base(t).items() if a != 0x5A04}      # direct path: the arrow words are read through an uninitialised local, keep them 0
        if cfg is not None: cfgv = cfg; cfg = None
        else: cfgv = None
        return mk((S, 0x109F, ()), lambda m: m.load_screen(), d, fs, fi, script, {'load_slot_a': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)], 'load_slot_b': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)]},
                  equip=eqv, playing=[rnd.choice([0, 1]) for _ in range(3)], vdos_cfg=cfgv)

    def b_options(rnd, rig):
        d = base_ds(rnd, rig, 2)
        spots = spots_for(0x85C, 13, d)
        if rnd.random() < .15: d[0x6F3 + rnd.randrange(5)] = 0
        return mk((S, 0x17D6, ()), lambda m: m.options_screen(), d, {}, far_init(rnd), ES.make_script(rnd, spots, [0x1C, 0x01, 0x1C]), {})

    def b_quit(rnd, rig):
        d = base_ds(rnd, rig, 2)
        spots = spots_for(0x460A, 2, d)
        return mk((K, 0x0174, ()), lambda m: m.quit_screen(), d, {}, far_init(rnd), ES.make_script(rnd, spots, [0x18, 0x15, 0x1F, 0x24, 0x31, 0x1C, 0x01, 0x0F, 0x14]), {})

    def b_scan(rnd, rig):
        d, fs, fi, drive = common(rnd, rig)
        return mk((S, 0x0716, ()), lambda m: m.slot_scan(), d, fs, fi, (lambda t: {}), {}, equip=equip_for(rnd, drive))

    def b_edit(rnd, rig):
        d, fs, fi, drive = common(rnd, rig); slot = rnd.randrange(10)
        key = rnd.choice(keys_for_name() + [rnd.randrange(256)])
        return mk((S, 0x0979, (key, slot)), lambda m: m.edit_name(key, slot), d, fs, fi, slot_script(rnd, d, keys_for_name() + [0x15, 0x11, 0x1E, 0x39, 0x0E]), {})

    def b_box(rnd, rig):
        d, fs, fi, drive = common(rnd, rig); s = bytes(rnd.randrange(65, 91) for _ in range(rnd.randrange(0, 25))) + b'\0'; d[0x7E00:0x7E00 + len(s)] = s
        which = rnd.choice(['wait', 'nowait'])
        if which == 'wait': return mk((S, 0x00C0, (0x7E00, DS)), lambda m: m.box_wait(s[:-1]), d, fs, fi, ES.make_script(rnd, [], [0x1C, 0x01, 0x14]), {})
        return mk((S, 0x01F5, (0x7E00, DS)), lambda m: m.box_nowait(s[:-1]), d, fs, fi, (lambda t: {}), {})

    def b_lang(rnd, rig):
        d, fs, fi, drive = common(rnd, rig); W16(d, 0x564, rnd.choice([0, 1, 2, 3, 4, 5, 9])); W16(d, 0x423A, 0x42CE); W16(d, 0x423C, DS)
        return mk((S, 0x0329, ()), lambda m: m.language_select(), d, fs, fi, (lambda t: {}), {})

    def b_odraw(rnd, rig):
        d, fs, fi, drive = common(rnd, rig)
        a = [rnd.choice([0, 1, 2, 3, 4, 5, 6, 7, rnd.randrange(65536)]), rnd.choice([0, 1, 7, 8, 15, rnd.randrange(65536)]), rnd.choice([0, 1, 6, 7, 15, rnd.randrange(65536)]), rnd.randrange(65536),
             rnd.choice([0, 4, 5, 9, 10, 15, rnd.randrange(65536)]), 0, rnd.choice([0, 1, 2, 3, 4, rnd.randrange(65536)]), rnd.choice([0, 0xF, 0x10, 0x1F, rnd.randrange(65536)])]
        return mk((S, 0x1527, tuple(a)), lambda m: m.options_draw(*a), d, fs, fi, (lambda t: {}), {})

    def b_statew(rnd, rig):
        d, fs, fi, drive = common(rnd, rig)
        fs = {'C:HANDLE.BIN': b''}
        def setup_call(): pass
        wlim = rnd.choice([None, None, 100, 3000])
        return mk((K, 0x0A37, (5, 0)), lambda m: m.state_write(5), d, fs, fi, (lambda t: {}), {}, vdos_cfg=(lambda v: (setattr(v, 'write_limit', wlim), v.open('C:HANDLE.BIN', 2))) if True else None)

    def b_stater(rnd, rig):
        d, fs, fi, drive = common(rnd, rig)
        data = valid_file(rnd)[4 + 30 + 30:]
        n = rnd.choice([len(data), len(data), len(data) - 1, 100])
        fs = {'C:HANDLE.BIN': data[:n]}
        sc = ES.make_script(rnd, [], [])
        return mk((K, 0x08F6, (5, 0)), lambda m: m.state_read(5), d, fs, fi, sc, {'load_slot_a': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)], 'load_slot_b': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)]},
                  vdos_cfg=lambda v: v.open('C:HANDLE.BIN', 0), playing=[rnd.choice([0, 1])])

    def b_open(rnd, rig):                     # the file-open wrapper with the 'insert disc' hook installed
        d, fs, fi, drive = common(rnd, rig)
        name = b'C:\\INFOGRAM\\SHADOW.CD\\CTU3.SAV\0'; d[0x7E00:0x7E00 + len(name)] = name
        mode = rnd.choice([0x3EE, 0x4D2, 0x3ED, 0])
        hook = rnd.choice([True, True, False])
        W16(d, 0x59F8, 0x490 if hook else 0); W16(d, 0x59FA, 0x1DBC if hook else 0)
        present = rnd.random() < .4; appear = rnd.randrange(0, 3)
        fs = {'C:\\INFOGRAM\\SHADOW.CD\\CTU3.SAV': b'xyz'} if present else {}
        def cfg(v):
            if not present and hook and mode != 0x3EE: v.appear['C:\\INFOGRAM\\SHADOW.CD\\CTU3.SAV'] = (appear + 3, b'hello')
        script = ES.make_script(rnd, [], [0x1C, 0x01, 0x14, 0x39]); sc2 = script
        return mk((0x2315, 0x0031, (0x7E00, DS, mode)), lambda m: m.f_open_entry(0x7E00, mode), d, fs, fi, sc2, {}, vdos_cfg=cfg, equip=rnd.choice([0x41, 0x81]))

    def b_mainmenu(rnd, rig):                  # the Step 31 main menu with the four real sub-screens behind it
        d, fs, fi, drive = common(rnd, rig); W16(d, 0x6FC, rnd.choice([0, 1, 2, 3])); W16(d, 0x5DAE, rnd.choice([0, 1, 2]))
        spots = [(136, 64, 184, 80), (136, 87, 184, 103), (136, 110, 184, 126), (136, 133, 184, 149)] + spots_for(0x7E4, 10, d) + spots_for(0x85C, 13, d) + spots_for(0x460A, 2, d)
        sc = ES.make_script(rnd, spots, [0x1F, 0x26, 0x14, 0x2D, 0x1C, 0x01, 0x18, 0x15, 0x31, 0x10, 0x0F], rnd.randrange(8, 60))
        return mk((S, 0x1E9E, ()), lambda m: m.main_menu(), d, fs, fi, sc, {'load_slot_a': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)], 'load_slot_b': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)]},
                  equip=equip_for(rnd, drive), playing=[rnd.choice([0, 1]) for _ in range(3)])

    def b_initsav(rnd, rig):                   # the real INIT.SAV of the CD through the real loader (title-screen path: no slot files)
        d = base_ds(rnd, rig, 2); d[0x3D4A:0x3D4C] = b'\1\0'
        real = open('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/INIT.SAV', 'rb').read()
        base = ES.make_script(rnd, [], [0x1C, 0x01])
        return mk((S, 0x109F, ()), lambda m: m.load_screen(), d, {'C:INIT.SAV': real}, far_init(rnd), lambda t: {a: v for a, v in base(t).items() if a != 0x5A04},
                  {'load_slot_a': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)], 'load_slot_b': [(rnd.randrange(65536), rnd.randrange(65536)) for _ in range(30)]}, playing=[0])

    def b_initbad(rnd, rig):                   # title-screen load of an init.sav with a wrong signature or a short body: the 'FILE ERROR' box, then the screen closes with result 2
        d = base_ds(rnd, rig, 2); d[0x3D4A:0x3D4C] = b'\1\0'
        bad = rnd.choice([b'NEX\0' + bytes(rnd.randrange(256) for _ in range(40)), b'', b'NE', bytes(rnd.randrange(256) for _ in range(50)), b'NED' + bytes(rnd.randrange(1, 256) for _ in range(40))])
        base = ES.make_script(rnd, [], [0x1C, 0x01])
        return mk((S, 0x109F, ()), lambda m: m.load_screen(), d, {'C:INIT.SAV': bad}, far_init(rnd), lambda t: {a: v for a, v in base(t).items() if a != 0x5A04}, {}, playing=[0])

    def b_quityes(rnd, rig):                   # quit confirmation answered with the pointer on the first button, every language
        d = base_ds(rnd, rig, 2); W16(d, 0x564, rnd.randrange(5)); d[0x5DA8] = 1
        x1, y1, x2, y2 = spots_for(0x460A, 2, d)[0]
        evs = rnd.choice([[(2, 0x5A0C)], [(2, 0x5A0C)], [(0, 0x5A0C), (2, 0x5A0C)]])
        sc = lambda t, x=(x1 + x2) // 2, y=(y1 + y2) // 2: {0x5A14: (x, 2), 0x5A16: (y, 2), 0x5A0C: (2 if t % 2 == 1 else 0, 2)}
        return mk((K, 0x0174, ()), lambda m: m.quit_screen(), d, {}, far_init(rnd), sc, {})

    return [('save 112a:0cac', b_save), ('load 112a:109f', b_load), ('options 112a:17d6', b_options), ('quit 1dbc:0174', b_quit), ('slot scan 112a:0716', b_scan),
            ('name editor 112a:0979', b_edit), ('message boxes 112a:00c0 / 01f5', b_box), ('language select 112a:0329', b_lang), ('options drawing 112a:1527', b_odraw),
            ('state write 1dbc:0a37', b_statew), ('state read 1dbc:08f6', b_stater), ('file open + insert-disc hook 2315:0031 / 1dbc:0490', b_open), ('main menu 112a:1e9e with the real sub-screens', b_mainmenu), ('load of the real INIT.SAV', b_initsav), ('load of a bad init.sav', b_initbad), ('quit by pointer', b_quityes)]


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 200; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    only = os.environ.get('ONLY'); rnd = random.Random(seed); rig = Rig(); install(rig); fails = 0
    for ti, (name, b) in enumerate(tests()):
        if only and only not in name: continue
        rnd = random.Random(seed * 1000 + ti)                  # every routine has its own stream: reproducible with ONLY=
        res = {'ok': 0, 'diff': 0, 'hang': 0, 'hang-mismatch': 0}; samples = []; logs = {}
        for n in range(rounds):
            kw = b(rnd, rig)
            r, info = run_case(rig, kw.pop('d'), kw.pop('fs'), kw.pop('farinit'), kw.pop('call'), kw.pop('model_fn'), kw.pop('script'), kw.pop('rets'), kw.pop('hooks'), **kw); res[r] += 1
            for l in rig.log: logs[l[0]] = logs.get(l[0], 0) + 1
            if r in ('diff', 'hang-mismatch') and len(samples) < 3: samples.append((n, info))
        fails += res['diff'] + res['hang-mismatch']
        print(f'{name}: {res["ok"]}/{rounds} identical, {res["diff"]} different, {res["hang-mismatch"]} hang mismatch, {res["hang"]} both hang, seed {seed}\n  seen: {dict(sorted(logs.items()))}')
        for s in samples: print('  DIFF', s)
    if not only or 'roundtrip' in only:
        rnd = random.Random(seed * 1000 + 99); saved, layout, loaded = roundtrip(rig, rnd, rounds)
        print(f'round trip (real save, then real load in another state): {saved} saves written of {rounds} scripted tries; file layout as documented in {layout}; the saved game block came back identical in {loaded}')
        fails += (saved - loaded) + (saved - layout)
    return fails


if __name__ == '__main__': sys.exit(1 if main() else 0)

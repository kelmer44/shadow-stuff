#!/usr/bin/env python3
"""Step 33: the scene-script loader and its neighbours, REAL in Unicorn vs Python models (contracts/script_commands.md):
  18dd:000b read one record of an indexed container (over the real file wrappers 2315:xxxx and the in-memory DOS tools/dos_vfs.py),  18dd:0125 / 0154 / 01ac  scene script reset,
  18dd:01f5 load scene script (both branches: DS:3D30 == 0 -> fresh start incl. running script 0 through the real interpreter; DS:3D30 != 0 -> 1dbc:056d rebasing),
  18dd:254d run all scripts once per tick,  18dd:2338 the script error screen (nothing in the program calls it).
Compared: whole data segment (0xF000), far record buffer, ordered log of outside calls and DOS calls.
Usage: re/.venv/bin/python re/tools/emu_step33_scene.py [rounds] [seed]     MUT=n"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *
from dos_vfs import VDos
import step33_cmd_model as CM
from step33_cmd_model import Cmd, SC, ACT, REC, START
import emu_script_cmds as EC

MUT = int(os.environ.get('MUT', '0'))
REC_SEG = 0x7100
FILE = 'C:R00.CC4'                                   # DS:4236 holds the name template "R00.CC4"; the current drive is C:


def make_container(rnd, nrec):
    """CC4-style container: dword offsets at 4*i, then the records; record = u16 offset table + scripts; script 0 sets variable 1000 then ends, the others only end"""
    recs = []
    for _ in range(nrec):
        n = rnd.randrange(1, 9); body = bytearray(); offs = []
        base = 2 * n
        for i in range(n):
            offs.append(base + len(body))
            body += (EC.TAIL1 if i == 0 else bytes([0x02]))
        recs.append(struct.pack(f'<{n}H', *offs) + bytes(body))
    head = 4 * nrec; offs = []; blob = b''
    for r in recs: offs.append(head + len(blob)); blob += r
    return struct.pack(f'<{nrec}I', *offs) + blob


class Scene:
    """models of 18dd:000b / 0125 / 0154 / 01ac / 01f5 / 254d"""
    def __init__(self, d, env, vdos, rec_far, prog=None):
        self.m = Mem(d); self.env = env; self.dos = vdos; self.log = []; vdos.log = self.log; self.far = {CM.SC: bytearray(0x400)}
        self.recbuf = rec_far; self.prog = prog
    def read_record(self, name, index, destoff, destseg, count):                  # 18dd:000b
        d = self.dos; c, h, _ = d.open(name, 0)
        assert not c
        d.seek(h, 0, ((index << 2) if MUT != 85 else (index << 1)) & 0xFFFFFFFF)
        c, a, _, data = d.read(h, 4); off = struct.unpack('<I', data + bytes(4 - len(data)))[0] if len(data) == 4 else 0
        d.seek(h, 0, off)
        c, a, _, data = d.read(h, count)
        d.close(h); return data
    def clear_actors(self):                                                         # 18dd:0125: actors 1..10, word +0x1A := 0
        for i in range(1, 11): self.m.sw(ACT + 0x34 * i + 0x1A, 0)
    def reset_flags(self):                                                          # 18dd:0154
        m = self.m; m.sw(0x3D58, 0); m.sb(0x2E06, 0xFF); m.sb(0x2E2A, 0)
        for a in (0x60DA, 0x60E0, 0x60E2, 0x60E4, 0x2DFC, 0x2E26, 0x2E24, 0x2E28): m.sw(a, 0)
        for i in range(20 if MUT != 84 else 19): m.sb(0x32FE + 8 * i + 2, 0)
    def reset(self, n, recbytes):                                                   # 18dd:00be
        m = self.m; off = struct.unpack_from('<H', recbytes, 2 * n)[0]; o = (m.w(0x4216) + off) & 0xFFFF; seg = m.w(0x4218); t = REC + 0x16 * n
        m.sw(t + 6, seg); m.sw(t + 4, o); m.sw(t + 2, seg); m.sw(t, o); m.sb(t + 8, 0); m.sb(t + 9, 0x20); m.sw(t + 0xA, 0); m.sw(t + 0xC, 0)
    def init_scripts(self, recbytes, run0):                                         # 18dd:01ac
        m = self.m
        self.reset_flags(); m.sw(0x2E02, struct.unpack_from('<H', recbytes, 0)[0] >> 1)
        for i in range(m.w(0x2E02)): self.reset(i, recbytes)
        m.sb(0x3119, 0 if MUT != 83 else 0x20)
        if MUT != 86: self.clear_actors()
        run0()
    def rebase(self, recbytes):                                                     # 1dbc:056d
        m = self.m
        for i in range(m.w(0x2E02)):
            r = REC + 0x16 * i; off = struct.unpack_from('<H', recbytes, 2 * i)[0]; new = (m.w(0x4216) + off) & 0xFFFF
            delta = ((m.w(r + 4) - m.w(r)) & 0xFFFF) if MUT != 82 else 0
            m.sw(r + 4, (new + delta) & 0xFFFF); m.sw(r + 6, m.w(0x4218)); m.sw(r + 2, m.w(0x4218)); m.sw(r, new)


def case_load(rnd, rig):
    nrec = rnd.randrange(1, 6); cont = make_container(rnd, nrec); idx = rnd.randrange(0, nrec)
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    W16(d, 0x2DF8, idx); W16(d, 0x4216, START); W16(d, 0x4218, REC_SEG); W16(d, 0x3D30, rnd.choice([0, 1, 1]))
    for a in (0x60C6, 0x3D58, 0x60E2, 0x60E4, 0x2DFC, 0x2E26, 0x2E24, 0x2E28, 0x60DA, 0x60E0): W16(d, a, rnd.randrange(65536))
    for i in range(20): d[0x32FE + 8 * i + 2] = rnd.randrange(256)
    for i in range(11): W16(d, ACT + 0x34 * i + 0x1A, rnd.randrange(65536))
    for n in range(12):
        r = REC + 0x16 * n
        for k in range(0x16): d[r + k] = rnd.randrange(256)
    W16(d, 0x2E02, rnd.randrange(0, 12))
    vd = VDos({FILE: cont}); vd_m = VDos({FILE: cont})
    env = Env(); EC.install(rig, env); rig.vdos = vd
    rig.int_cb = lambda r, uc, n: vd.int21(r, uc, n)
    rig.reset(d); rig.uc.mem_write(REC_SEG * 16, bytes(0x1000))
    res = real_call(rig, 0x18DD, 0x01F5, ())
    if res[0] != 'ok': return False, ('REAL', res)
    recfar = bytes(rig.uc.mem_read(REC_SEG * 16 + START, 3000))
    # model
    off = struct.unpack_from('<I', cont, 4 * idx)[0]; data = cont[off:off + 3000]; data = data + bytes(3000 - len(data))
    sc = Scene(d, Env(), vd_m, data); m = sc.m
    # the real file open goes through the wrapper (2315:0031: DOS open al=0), seek (2315:0006), read (2315:0191), close (2315:022d): same DOS call sequence
    got = sc.read_record(FILE, idx, START, REC_SEG, 3000)
    if m.w(0x3D30) == 0:
        def run0():
            mod = Cmd(m, data, 0, b'', Env(), {}, None); mod.ip = m.w(REC + 4); mod.run()
        sc.init_scripts(data, run0)
    else:
        sc.rebase(data)
    ok = rig.ds() == bytearray(m.b[:0xF000]) and rig.log == [] and vd.log == vd_m.log and recfar[:len(data)] == bytes(data)
    return ok, (None if ok else ('scene load', diff_ds(rig.ds(), m.b), vd.log[:6], vd_m.log[:6], recfar[:12], data[:12]))


def case_run_all(rnd, rig):
    d = EC.prep_ds(rnd, rig, 0, 0)
    n = rnd.randrange(1, 9); W16(d, 0x2E02, n)
    for i in range(12):
        r = REC + 0x16 * i; W16(d, r, START); W16(d, r + 2, SC); W16(d, r + 4, START); W16(d, r + 6, SC); d[r + 8] = rnd.randrange(0, 11); d[r + 9] = rnd.choice([0, 0, 0x20, 0x20, 1, 2, 0x40]) & 0xFF
        W16(d, r + 0xA, rnd.choice([0, 1, 2])); W16(d, r + 0xC, 0)
    prog = bytes(EC.TAIL1 + bytes(0x40)); ea = EC.env_for(rnd); env_r = Env(**ea); env_m = Env(**ea)
    EC.install(rig, env_r); rig.reset(d); rig.uc.mem_write(SC * 16, bytes(0x400)); rig.uc.mem_write(SC * 16 + START, prog)
    res = real_call(rig, 0x18DD, 0x254D, ())
    if res[0] != 'ok': return False, ('REAL', res)
    m = Mem(d); logs = []
    for k in range(1, m.w(0x2E02) if MUT != 81 else max(m.w(0x2E02) - 1, 1)):
        c = Cmd(m, prog, k, b'', env_m, {}, None); c.run(); logs += c.log
    ok = rig.ds() == bytearray(m.b[:0xF000]) and rig.log == logs
    return ok, (None if ok else ('run all', diff_ds(rig.ds(), m.b)))


def case_error_screen(rnd, rig):
    d = EC.prep_ds(rnd, rig, 0, 0)
    which = rnd.choice([0, 1, 2]); W16(d, 0x2DF2, rnd.randrange(65536)); W16(d, 0x2DF8, rnd.randrange(65536)); W16(d, 0x5EEA, rnd.randrange(65536))
    for a in (0x59F0, 0x59F2): W16(d, a, rnd.randrange(65536))
    rig.unstub_all(); rig.exit_hit = False
    for sg, of, nm, n in ((0x2546, 0x00F9, 'clear_work', 0), (0x1B34, 0x0324, 'font_colour', 1), (0x2529, 0x0014, 'font_draw', 6), (0x2546, 0x0109, 'present', 0)):
        rig.stub(sg, of, nm, n)
    ctr = {'n': 0}
    def itoa(r, a): ctr['n'] += 1; return (0x4300 + ctr['n'], DS)
    rig.stub(0x23CE, 0x0008, 'itoa', 1, itoa)
    def do_exit(r, a): r.exit_hit = True; r.uc.emu_stop(); return 0
    rig.stub(0x168F, 0x0263, 'exit', 1, do_exit)
    rig.reset(d)
    hk = [rig.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, u: uc.mem_write(DS * 16 + 0x5A06, b'\0'), begin=0x18DD * 16 + 0x246E, end=0x18DD * 16 + 0x246E),
          rig.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, u: uc.mem_write(DS * 16 + 0x5A06, b'\x1c'), begin=0x18DD * 16 + 0x2475, end=0x18DD * 16 + 0x2475)]
    res = real_call(rig, 0x18DD, 0x2338, (which,))
    for h in hk: rig.uc.hook_del(h)
    if res[0] != 'exit': return False, ('REAL', res)
    m = Mem(d); L = []; x, y = m.w(0x59F0), m.w(0x59F2)
    fd = lambda a, b, off, seg: L.append(('font_draw', a, b, x, y, off, seg))
    L += [('clear_work',), ('font_colour', 0x4D)]; fd(0x64, 0x5A, 0x4592, DS)
    if which == 0: fd(0x64, 0x64, 0x45AE, DS)
    if which == 1: fd(0x64, 0x64, 0x45C6, DS)
    fd(0x64, 0x6E, 0x45D6, DS); L.append(('itoa', m.w(0x2DF2))); fd(0xD2, 0x6E, 0x4301, DS)
    fd(0x64, 0x78, 0x45EB, DS); L.append(('itoa', m.w(0x2DF8))); fd(0x8C, 0x78, 0x4302, DS)
    fd(0x64, 0x82, 0x45F2, DS); L.append(('itoa', m.w(0x5EEA))); fd(0xA0, 0x82, 0x4303, DS)
    L += [('present',), ('exit', 6)]; m.sb(0x5A06, 0x1C)
    ok = rig.ds() == bytearray(m.b[:0xF000]) and rig.log == L
    return ok, (None if ok else ('error screen', diff_ds(rig.ds(), m.b), rig.log, L))


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 200; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 33
    rnd = random.Random(seed); rig = new_rig(); only = os.environ.get('ONLY'); bad = 0
    for name, fn in (('scene load 18dd:01f5 (+000b 0125 0154 01ac 056d)', lambda: case_load(rnd, rig)), ('run all scripts 18dd:254d', lambda: case_run_all(rnd, rig)), ('error screen 18dd:2338', lambda: case_error_screen(rnd, rig))):
        if only and only not in name: continue
        good = 0; samples = []
        for _ in range(rounds):
            ok, info = fn()
            if ok: good += 1
            elif len(samples) < 2: samples.append(info)
        bad += rounds - good; print(f'{name:55s} {good}/{rounds} identical (seed {seed})')
        for s in samples: print('   DIFF', str(s)[:800])
    return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)

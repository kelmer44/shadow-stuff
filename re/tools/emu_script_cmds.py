#!/usr/bin/env python3
"""Step 33 (d): the script commands that call other modules, run REAL in Unicorn through the real interpreter 18dd:2489 and compared with tools/step33_cmd_model.py.
One command per program: [command][1F var1000 := 1; 02] ... [1F var1001 := 1; 02] where every relative jump points at the second block, so 'fell through' and 'jumped' differ in the data.
Real inside the run: 168f:1ef4 (set position, run here for the first time), the interpreter and the six wait routines, every handler, 234a:000e box overlap, 18dd:162e/1b35/1722, 1cc6:0170 clamp, 18dd:1d03/1d49/1e18/0a12, 1b34:077c, the C helpers 1000:0395/0411/0451,
 168f:0762 + 27b5:0011 (random).  Stand-ins (arguments compared, results scripted and shared with the model): the actor routines 168f:108c / 10dc / 0f68 / 0f3a / 11f2 / 0173 / 0fd9 / 0484 and the walk start 1cc6:0250
 (all emu-compared in Step 28), the text loader 168f:0a97, 1b34:0483, voice 1f04:00d9 / 0428, sound and music wrappers (1d54:xxxx, 1fb1:xxxx, 1f04:000b, 2436:000c), palette (2073:000e, 1d54:0674, 2073:0087, 2546:01ad),
 drawing (2529:0014, 1b34:0324), 1b34:078e / 159a / 10d1, 112a:0006.
Compared: whole data segment (0xF000), far text buffer, ordered call log.   Usage: re/.venv/bin/python re/tools/emu_script_cmds.py [rounds] [seed]   ONLY=0x35   MUT=n"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from step33_common import *
import step33_cmd_model as CM
from step33_cmd_model import Cmd, SC, ACT, REC, START

MUT = int(os.environ.get('MUT', '0'))
COV = {}
FAR = 0x7200
STUBS = {
    (0x168F, 0x108C): ('set_dir', 3, None), (0x168F, 0x10DC): ('dir_toward', 4, 'dir'), (0x168F, 0x0F68): ('set_anim', 3, None),
    (0x168F, 0x0F3A): ('floor_line', 0, None), (0x168F, 0x11F2): ('actor_stop', 2, None), (0x168F, 0x0173): ('free_actor_slot', 2, None), (0x168F, 0x0FD9): ('actor_init', 2, None),
    (0x168F, 0x0484): ('slot_get', 2, 'slot'), (0x1CC6, 0x0250): ('walk_to', 3, 'walk'), (0x168F, 0x0A97): ('load_text', 4, 'text'), (0x1B34, 0x0483): ('measure', 2, None),
    (0x1F04, 0x0428): ('voice_play', 1, None), (0x1F04, 0x00D9): ('voice_open', 0, None), (0x112A, 0x0006): ('wait', 0, None), (0x1B34, 0x078E): ('draw_menu', 0, None),
    (0x1B34, 0x159A): ('load_bg', 0, None), (0x1B34, 0x10D1): ('effect', 4, None), (0x1D54, 0x0103): ('jingle', 1, None), (0x1D54, 0x006E): ('music_play', 1, None),
    (0x1D54, 0x002C): ('music_stop', 0, None), (0x1D54, 0x000F): ('music_vol', 1, None), (0x1D54, 0x0211): ('red', 1, None), (0x1D54, 0x01B4): ('white', 1, None),
    (0x1D54, 0x02A1): ('f02a1', 4, None), (0x1B34, 0x0324): ('font_colour', 1, None), (0x2529, 0x0014): ('font_draw', 6, None), (0x2073, 0x000E): ('scale_palette', 6, None),
    (0x1D54, 0x0674): ('set_palette', 2, None), (0x2073, 0x0087): ('vretrace', 0, None), (0x2546, 0x01AD): ('dac', 4, None), (0x1FB1, 0x007C): ('sample_stop', 0, None),
    (0x1FB1, 0x00B5): ('is_playing', 0, 'playing'), (0x1FB1, 0x0036): ('play_once', 2, None), (0x1FB1, 0x0052): ('play_rep', 3, None), (0x1F04, 0x000B): ('ems', 4, None),
    (0x2436, 0x000C): ('load_into', 5, None),
}
WORDS = [0x2E16, 0x2E1E, 0x2E20, 0x2E14, 0x2E22, 0x3D46, 0x3D38, 0x3D44, 0x3D50, 0x3D5A, 0x3D5C, 0x3D5E, 0x3D58, 0x3076, 0x3078, 0x307A, 0x307C, 0x420C, 0x420E, 0x4366, 0x2E10, 0x5E58, 0x5E5A, 0x5E62, 0x5E64,
         0x5E4C, 0x5E4E, 0x5E50, 0x5E52, 0x5E5E, 0x5E60, 0x5E76, 0x5E78, 0x5E7E, 0x5E80, 0x59F0, 0x59F2, 0x59F4, 0x59F6, 0x60B2, 0x60B6, 0x60D4, 0x60D6, 0x60D8, 0x60DC, 0x60DE, 0x60E6, 0x60E8, 0x6084, 0x6096,
         0x609A, 0x609C, 0x463C, 0x5E66, 0x5E74, 0x2E04, 0x6098, 0x2E28, 0x3D56, 0x3D54, 0x3D34, 0x3D60, 0x3D4A, 0x3D3E, 0x3D5E, 0x5D6A, 0x5D6C, 0x41A8, 0x2E26, 0x2E24, 0x3D30]


def new_runner():
    rig = new_rig(); return rig


def install(rig, env):
    rig.unstub_all(); rig.exit_hit = False
    for (sg, of), (nm, n, kind) in STUBS.items():
        rig.stub(sg, of, nm, n, (lambda r, a, k=kind: env.pop(k)) if kind else None)
    rig.unstub_one = lambda s, o: rig.stubs.__setitem__(s * 16 + o, None)


def poll_script(rnd):
    """input words for wait_click (op 0x56): values per poll number and loop; after the script ends the loops are released"""
    n = rnd.randrange(0, 14); seq = [(rnd.choice([0, 0, 0, 1, 3]), rnd.choice([0, 0, 0, 2, 8]), rnd.choice([0, 0, 0, 0x1C, 1])) for _ in range(n)]
    def f(t, pt):
        if t < n: return seq[t]
        return (0, 0, 0) if pt in (1, 2, 3) else (0, 0, 0x1C)
    return f


def add_poll_hooks(rig, f):
    state = {'t': 0}
    def mk(pt):
        def h(uc, a, s, u):
            v = f(state['t'], pt); state['t'] += 1
            uc.mem_write(DS * 16 + 0x5A0C, struct.pack('<H', v[0])); uc.mem_write(DS * 16 + 0x5A04, bytes([v[1]])); uc.mem_write(DS * 16 + 0x5A06, bytes([v[2]]))
        return h
    hks = []
    for pt, ad in ((1, 0x68C), (2, 0x693), (3, 0x69A), (4, 0x6A8)):
        hks.append(rig.uc.hook_add(UC_HOOK_CODE, mk(pt), begin=0x18DD * 16 + ad, end=0x18DD * 16 + ad))
    return hks


# ---------------------------------------------------------------------------------------------- programs
def B(v): return ('b', v & 0xFF)
def W(v): return ('w', v & 0xFFFF)
R = ('rel',)
TAIL1 = bytes([0x1F, 0xE8, 0x03, 0x0C, 0x01, 0x02]); TAIL2 = bytes([0x1F, 0xE9, 0x03, 0x0C, 0x01, 0x02])


def assemble(parts, op=None):
    """parts: list of ('b', v) | ('w', v) | ('raw', bytes) | ('rel',); returns program bytes (command + TAIL1 + TAIL2), relative offsets point at TAIL2"""
    body = bytearray([op]) if op is not None else bytearray(); fix = []
    for p in parts:
        if p[0] == 'b': body.append(p[1])
        elif p[0] == 'w': body += struct.pack('<H', p[1])
        elif p[0] == 'raw': body += p[1]
        else: fix.append(len(body)); body += b'\0\0'
    t2 = len(body) + len(TAIL1)
    for f in fix: struct.pack_into('<h', body, f, t2 - f)
    return bytes(body) + TAIL1 + TAIL2


def rect_near_player(rnd, d):
    px, py, hw, hh = U16(d, ACT), U16(d, ACT + 2), d[ACT + 0x15], d[ACT + 0x16]
    if rnd.random() < .55:
        x1 = max(0, (px - hw) // 2 - rnd.randrange(0, 20)); x2 = min(255, (px + hw) // 2 + rnd.randrange(0, 20)); y1 = max(0, py - hh - rnd.randrange(0, 20)); y2 = min(255, py + rnd.randrange(0, 20))
        return [B(x1), B(y1), B(x2), B(y2)]
    return [B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200)), B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200))]


def actor_near(rnd, d, who):
    """pick actor b; half of the time put it next to actor `who`"""
    b = rnd.randrange(0, 11)
    if rnd.random() < .6:
        W16(d, ACT + 0x34 * b, (U16(d, ACT + 0x34 * who) + rnd.randrange(-30, 31)) & 0xFFFF); W16(d, ACT + 0x34 * b + 2, (U16(d, ACT + 0x34 * who + 2) + rnd.randrange(-30, 31)) & 0xFFFF)
    return b


def ops_table(rnd, d):
    a = rnd.randrange(0, 11); big = rnd.randrange(256)
    own = lambda: rnd.randrange(0, 11)
    owner = d[REC + 0x16 + 8]
    t = {
        0x01: lambda: [B(rnd.randrange(0, 8))], 0x04: lambda: [B(rnd.randrange(0, 160))], 0x05: lambda: [B(rnd.randrange(0, 200))], 0x07: lambda: [B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200))],
        0x0E: lambda: rect_near_player(rnd, d) + [R], 0x0F: lambda: [B(rnd.randrange(0, 256))], 0x10: lambda: [B(rnd.randrange(0, 256))],
        0x11: lambda: [B(rnd.randrange(256)), B(rnd.randrange(256))], 0x12: lambda: [B(rnd.choice([0, 1, 2, 3, 4, 5, rnd.randrange(256)]))], 0x14: lambda: [],
        0x16: lambda: [B(n := rnd.randrange(0, 7))] + [x for _ in range(n) for x in (B(rnd.randrange(160)), B(rnd.randrange(200)))],
        0x1E: lambda: [B(rnd.randrange(256)), B(rnd.randrange(256)), W(rnd.randrange(65536)), B(rnd.randrange(256)), B(n := rnd.randrange(0, 4))] + [B(rnd.randrange(256)) for _ in range(3 * n)],
        0x24: lambda: [B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200))], 0x25: lambda: [], 0x26: lambda: [B(rnd.randrange(256))], 0x27: lambda: [], 0x28: lambda: rect_near_player(rnd, d),
        0x29: lambda: [], 0x2D: lambda: [B(rnd.randrange(256)), B(rnd.randrange(256))], 0x2E: lambda: [B(rnd.randrange(256))], 0x30: lambda: [],
        0x32: lambda: [B(rnd.randrange(0, 4)), B(rnd.randrange(0, 160)), B(rnd.randrange(256))], 0x33: lambda: [B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200)), B(rnd.choice([0, 0, 1, 2, 3]))],
        0x34: lambda: [B(own()), B(rnd.choice([0, 0, 1, 2, 3]))],
        0x35: lambda: [W(rnd.choice([0xFFFF, rnd.randrange(0, 100)])), B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200)), B(n := rnd.randrange(0, 6))] + [x for _ in range(n) for x in (W(rnd.randrange(0, 100)), R)],
        0x36: lambda: [W(rnd.randrange(0, 200)), B(rnd.randrange(256))], 0x3A: lambda: [B(rnd.randrange(0, 40))],
        0x3E: lambda: [B(actor_near(rnd, d, 0)), R], 0x3F: lambda: rect_near_player(rnd, d) + [R],
        0x41: lambda: [B(actor_near(rnd, d, 0)), R], 0x42: lambda: rect_near_player(rnd, d) + [R],
        0x49: lambda: [B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200)), B(rnd.randrange(0, 160)), B(rnd.randrange(0, 200))], 0x4C: lambda: [B(rnd.randrange(256))],
        0x4D: lambda: [B(rnd.choice([0xFF, rnd.randrange(0, 20)]))], 0x4E: lambda: [B(rnd.randrange(256))], 0x4F: lambda: [B(rnd.choice([0, 1, 2, 3, 10, 100, 255, rnd.randrange(256)]))],
        0x51: lambda: [B(rnd.randrange(256)) for _ in range(4)], 0x52: lambda: [B(own()), W(rnd.randrange(0, 200)), B(rnd.choice([0xFF, rnd.randrange(0, 10)]))],
        0x56: lambda: [], 0x57: lambda: [B(rnd.randrange(0, 20))], 0x58: lambda: [B(rnd.randrange(0, 20))],
        0x59: lambda: [B(own()), W(rnd.randrange(0, 200)), B(rnd.choice([0xFF, rnd.randrange(0, 10)])), B(rnd.randrange(0, 20))],
        0x5A: lambda: [B(own())], 0x5B: lambda: [B(rnd.randrange(256))], 0x5D: lambda: [B(rnd.randrange(256))], 0x5E: lambda: [B(rnd.randrange(256))],
        0x5F: lambda: [B(rnd.randrange(0, 16)), B(rnd.randrange(0, 256))], 0x60: lambda: [B(rnd.randrange(0, 12))], 0x61: lambda: [B(actor_near(rnd, d, owner)), B(rnd.randrange(0, 100)), B(rnd.randrange(0, 100)), R],
        0x63: lambda: [B(rnd.choice([0xFF, rnd.randrange(0, 40)]))], 0x64: lambda: [B(rnd.randrange(0, 40)), B(rnd.randrange(0, 5))], 0x65: lambda: [B(rnd.randrange(256))], 0x66: lambda: [B(rnd.randrange(256))],
    }
    return t


def prep_ds(rnd, rig, op, prog_len):
    d = bytearray(rig.dseg0); d[0xF000:] = bytes(0x1000)
    for a in WORDS: W16(d, a, rnd.choice([0, 1, 2, rnd.randrange(65536), rnd.randrange(300)]))
    W16(d, 0x2E02, 6); W16(d, 0x4216, 0); W16(d, 0x4218, 0x7100)
    for i in range(11):                                                      # actor records: positions and box sizes in a range where overlap tests go both ways
        a = ACT + 0x34 * i
        for k in range(0x34): d[a + k] = rnd.randrange(256)
        W16(d, a, rnd.randrange(0, 330)); W16(d, a + 2, rnd.randrange(0, 205)); d[a + 0x15] = rnd.randrange(1, 40); d[a + 0x16] = rnd.randrange(1, 40)
        W16(d, a + 6, rnd.randrange(0, 4)); W16(d, a + 0x22, rnd.choice([0, 0, 3, 8, 0x10, rnd.randrange(65536)])); W16(d, a + 0x1A, rnd.choice([0, 1, 2]))
    if rnd.random() < .4:                                                    # make some pair of actors near each other
        W16(d, ACT + 0x34 * 3, U16(d, ACT)); W16(d, ACT + 0x34 * 3 + 2, U16(d, ACT + 2) + rnd.randrange(-10, 10))
    for k in range(320): d[0x339E + k] = rnd.randrange(0, 200)
    d[0x568] = rnd.choice([0, 1, 2, 3]); d[0x2E06] = rnd.randrange(256); d[0x3D62] = rnd.randrange(256); d[0x2E2A] = rnd.randrange(256); d[0x4626] = rnd.choice([0, 0, 1]); d[0x4366] = rnd.randrange(256)
    W16(d, 0x2E16, rnd.randrange(0, 10)); W16(d, 0x60A2, rnd.randrange(0, 0x300)); W16(d, 0x60A4, FAR)
    W16(d, 0x60D4, rnd.choice([0xA, rnd.randrange(0, 11)])); W16(d, 0x3D34, rnd.choice([0xFFFF, rnd.randrange(0, 11), rnd.randrange(0, 11)]))
    W16(d, 0x3D5E, rnd.randrange(0, 5)); W16(d, 0x2E10, rnd.choice([0, 0, 5, 0x40])); W16(d, 0x3D56, rnd.randrange(0, 4))
    W16(d, 0x60E4, rnd.choice([0, 0, 1])); W16(d, 0x60E2, rnd.choice([0, 0, 1])); W16(d, 0x3D46, rnd.choice([0, 0, 1, 2, 3]))
    for i in range(3 * 10): d[0x5E9A + i] = rnd.randrange(256)
    for n in range(6):                                                       # script records: rec 1 is the one run; the others are other scripts (rendezvous targets)
        r = REC + 0x16 * n
        for k in range(0x16): d[r + k] = rnd.randrange(256)
        d[r + 9] = d[r + 9] & ~0x20
    r = REC + 0x16
    owner = rnd.choice([0, rnd.randrange(0, 11), rnd.randrange(0, 11)])
    W16(d, r, START); W16(d, r + 2, SC); W16(d, r + 4, START); W16(d, r + 6, SC); d[r + 8] = owner; d[r + 9] = 0
    for k in range(0xA, 0x16): d[r + k] = rnd.randrange(256)
    return d


def env_for(rnd):
    n = 14
    return dict(rets={'walk': [(rnd.choice([0, 1]), 0) for _ in range(n)], 'dir': [(rnd.randrange(1, 5), 0) for _ in range(n)], 'slot': [(rnd.randrange(0, 20), 0) for _ in range(n)],
                      'text': [(rnd.randrange(1, 250), 0) for _ in range(n)], 'playing': [(rnd.choice([0, 0, 1]), 0) for _ in range(n)]})


def run_case(rig, rnd, d, prog, poll=None, hang=False, op=None):
    ea = env_for(rnd); env_r = Env(**ea); env_m = Env(**ea)
    install(rig, env_r); rig.reset(d)
    rig.uc.mem_write(SC * 16, bytes(0x400)); rig.uc.mem_write(SC * 16 + START, prog); rig.uc.mem_write(FAR * 16, bytes(0x1000))
    hooks = []
    if poll: hooks = add_poll_hooks(rig, poll)
    res = real_call(rig, 0x18DD, 0x2489, (1,), max_ins=(30000 if hang else 400000))
    for h in hooks: rig.uc.hook_del(h)
    far = {FAR: bytearray(0x1000)}; mm = Mem(d)
    model = Cmd(mm, prog, 1, b'', env_m, far, poll)
    hung = False
    try: model.run()
    except RuntimeError as e:
        if 'hang opcode' in str(e): hung = True
        else: return False, ('MODEL', str(e))
    if hung != hang: return False, ('hang mismatch', res, hung)
    if hang:
        if not (res[0] == 'error' and res[1].startswith('TimeoutError')): return False, ('real code returned although the model says the interpreter loops', res)
        if op == 0x67: mm.sw(0x3D58, 0)
        exp = bytearray(mm.b[:0xF000])
        # state at the time the instruction limit hit: IP unchanged, 60C6 == 0 (the loop never ends)
        ok = rig.ds() == exp and rig.log == []
        return ok, (None if ok else ('hang state', diff_ds(rig.ds(), exp)))
    if res[0] != 'ok': return False, ('REAL', res)
    farr = bytes(rig.uc.mem_read(FAR * 16, 0x1000))
    ok = rig.ds() == bytearray(mm.b[:0xF000]) and rig.log == model.log and farr == bytes(far[FAR])
    if op is not None:                                                       # outcome coverage: fell through / jumped / yielded before reaching either block
        o = 'fell' if mm.w(0x3B2A) == 1 and d[0x3B2A:0x3B2C] != b'\x01\x00' else 'jumped' if mm.w(0x3B2C) == 1 and d[0x3B2C:0x3B2E] != b'\x01\x00' else 'yielded/other'
        COV.setdefault(op, {}); COV[op][o] = COV[op].get(o, 0) + 1
    return ok, (None if ok else ('DIFF', diff_ds(rig.ds(), mm.b), rig.log[:7], model.log[:7], len(rig.log), len(model.log), 'far' if farr != bytes(far[FAR]) else ''))


def case_op(rnd, rig, op):
    d = prep_ds(rnd, rig, op, 0)
    if op in (0x3E, 0x3F, 0x41, 0x42):
        W16(d, 0x60E4, rnd.choice([0, 1, 1, 1])); W16(d, 0x60E2, rnd.choice([0, 1, 1, 1]))
    parts = ops_table(rnd, d)[op]()
    prog = assemble(parts, op)
    poll = poll_script(rnd) if op == 0x56 else None
    if op == 0x28:                                                           # mostly make the wait terminate: player inside the rect half of the time
        pass
    return run_case(rig, rnd, d, prog, poll, op=op)


def case_hang(rnd, rig, op):
    prog = assemble([], op)
    d = prep_ds(rnd, rig, op, len(prog)); return run_case(rig, rnd, d, prog, None, hang=True, op=op)


def case_wait(rnd, rig):
    """the pending waits of the interpreter prelude, random flag combinations; program = one 'set var' + end, so whether the dispatch loop ran shows"""
    prog = bytearray(0x80)
    prog[0:6] = TAIL1; prog[0x40:0x46] = TAIL2
    for k in range(5): struct.pack_into('<h', prog, 0x10 + 2 * k, 0x40 - (0x10 + 2 * k))
    d = prep_ds(rnd, rig, 0, 0x80); r = REC + 0x16
    d[r + 9] = rnd.choice([0, 1, 2, 4, 8, 0x10, 0x40, rnd.randrange(0x80) & ~0x20, rnd.randrange(0x80) & ~0x20])
    W16(d, r + 0xA, rnd.choice([rnd.randrange(0, 6), rnd.randrange(0, 4), rnd.randrange(65536)]) if not (d[r + 9] & 8) else rnd.randrange(0, 6))
    W16(d, 0x5EEA, 1)
    t = REC + 0x16 * rnd.randrange(0, 6)
    if rnd.random() < .5: d[REC + 0x16 * (U16(d, r + 0xA) % 6) + 9] = rnd.choice([8, 8, 0x18, 0x48])       # a rendezvous partner waiting on this script (1)
    if rnd.random() < .6: W16(d, REC + 0x16 * (U16(d, r + 0xA) % 6) + 0xA, 1)
    A = ACT + 0x34 * d[r + 8]
    W16(d, A + 0xE, rnd.randrange(0, 5)); W16(d, A + 0x12, rnd.choice([U16(d, A + 0xE) + 1, rnd.randrange(0, 6)]))
    for k in range(5): W16(d, 0x5E9A + 10 * k + 6, START + 0x10 + 2 * k); W16(d, 0x5E9A + 10 * k + 8, SC)
    W16(d, 0x3D50, rnd.choice([0, 0, 1])); W16(d, 0x3D54, rnd.choice([0, 0, 1])); W16(d, 0x3D56, rnd.randrange(0, 5)); W16(d, 0x60D4, rnd.choice([0xA, rnd.randrange(0, 11)]))
    ea = env_for(rnd); env_r = Env(**ea); env_m = Env(**ea)
    install(rig, env_r); rig.reset(d)
    rig.uc.mem_write(SC * 16, bytes(0x400)); rig.uc.mem_write(SC * 16 + START, bytes(prog)); rig.uc.mem_write(FAR * 16, bytes(0x1000))
    res = real_call(rig, 0x18DD, 0x2489, (1,), max_ins=300000)
    if res[0] != 'ok': return False, ('REAL', res)
    far = {FAR: bytearray(0x1000)}; mm = Mem(d)
    model = Cmd(mm, bytes(prog), 1, b'', env_m, far, None)
    try: model.run()
    except RuntimeError as e: return False, ('MODEL', str(e))
    ok = rig.ds() == bytearray(mm.b[:0xF000]) and rig.log == model.log
    return ok, (None if ok else ('DIFF', diff_ds(rig.ds(), mm.b), rig.log[:6], model.log[:6]))


OPS = [0x01, 0x04, 0x05, 0x07, 0x0E, 0x0F, 0x10, 0x11, 0x12, 0x14, 0x16, 0x1E, 0x24, 0x25, 0x26, 0x27, 0x28, 0x29, 0x2D, 0x2E, 0x30, 0x32, 0x33, 0x34, 0x35, 0x36, 0x3A, 0x3E, 0x3F, 0x41, 0x42, 0x49,
       0x4C, 0x4D, 0x4E, 0x4F, 0x51, 0x52, 0x56, 0x57, 0x58, 0x59, 0x5A, 0x5B, 0x5D, 0x5E, 0x5F, 0x60, 0x61, 0x63, 0x64, 0x65, 0x66]
HANGS = [0x00, 0x0B, 0x0C, 0x0D, 0x18, 0x31, 0x4B, 0x67]


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 200; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 33
    rnd = random.Random(seed); rig = new_rig(); total_bad = 0; only = os.environ.get('ONLY')
    tests = [(f'op {op:02X}', (lambda op=op: case_op(rnd, rig, op))) for op in OPS] + [(f'hang {op:02X}', (lambda op=op: case_hang(rnd, rig, op))) for op in HANGS] + [('waits (prelude)', lambda: case_wait(rnd, rig))]
    for name, fn in tests:
        if only and only.lower() not in name.lower(): continue
        n = rounds if not name.startswith('hang') else max(3, rounds // 40)
        good = 0; samples = []
        for _ in range(n):
            ok, info = fn()
            if ok: good += 1
            elif len(samples) < 2: samples.append(info)
        total_bad += n - good
        cv = COV.get(int(name.split()[1], 16), {}) if name.startswith('op') else {}
        print(f'{name:18s} {good}/{n} identical (seed {seed})' + (f'   outcomes {cv}' if cv else ''))
        for s in samples: print('   DIFF', str(s)[:700])
    return total_bad


if __name__ == '__main__': sys.exit(1 if main() else 0)

#!/usr/bin/env python3
"""Step 31: the full-screen menus the key dispatcher opens, REAL routines in Unicorn vs tools/screens_model.py (whole data segment + the log of every outside call compared).
  168f:05d4 pause   112a:0569 background restore   112a:0475 highlight   112a:31be shadow text   112a:27da inventory list   112a:2998 inventory
  112a:2184 journal page   112a:245b text fade   112a:2399 page turn   112a:24bd journal   112a:1e9e main menu
Real helpers run for real: 112a:0006 (wait), 112a:001c (sound stop), 1f95:000f (hit test), the C helpers (itoa 23ce:0008, strcat 2687:000c, block copy 1000:0550).
Stubs (arguments compared, effect scripted): drawing (207c:0483, 2529:0014 / 018e, 1b34:0324, 2524:000e), 24cb:000e, 1b34:1547, 1062:01a1, 2282:041b, 2546:0109 (applies the scripted mouse / key changes),
112a:03a1 / 04c7, 18dd:1d03, 168f:0a97 (text loader), the sample / voice / EMS leaves, and the four sub-screens of the main menu (112a:0cac, 109f, 17d6, 1dbc:0174: scripted return values).
Usage: re/.venv/bin/python re/tools/emu_screens.py [rounds] [seed]     MUT=1..n wrong models (the test must fail)"""
import os, random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_rig import Rig, DS, W16, U16
import screens_model as SM
import screens_common as SC
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *

MUT = int(os.environ.get('MUT', '0'))
S, P = 0x112A, 0x168F
STATE = {}


def fs(rig, off, seg): return SC.read_far_string(rig.uc, off, seg)


def install(rig):
    rig.unstub_all()
    def present(r, a): poll(r); return 0
    def width(r, a): return SC.width_of(fs(r, a[0], a[1]))
    def load_text(r, a):
        t = SC.gen_text(a[0], a[1]); r.uc.mem_write(a[3] * 16 + a[2], t); return 0
    def menu_text(r, a): return (SC.menu_text_ptr(a[0]), DS)
    def q(name): return lambda r, a: (STATE['rets'][name].pop(0) if STATE['rets'].get(name) else 0)
    rig.stub(0x207C, 0x0483, 'draw_element', 5)
    rig.stub(0x2529, 0x0014, 'draw_string', 6, None, lambda r, a: a[:4] + (fs(r, a[4], a[5]),))
    rig.stub(0x2529, 0x018E, 'string_width', 2, width, lambda r, a: None)
    rig.stub(0x1B34, 0x0324, 'set_colour', 1); rig.stub(0x2524, 0x000E, 'rect_outline', 5)
    rig.stub(0x24CB, 0x000E, 'copy_screen', 4); rig.stub(0x1B34, 0x1547, 'load_bg', 0)
    rig.stub(0x1062, 0x01A1, 'cursor', 2); rig.stub(0x2282, 0x041B, 'cursor_shape', 3)
    rig.stub(0x2546, 0x0109, 'present', 0, present)
    rig.stub(S, 0x03A1, 'verb_item', 6); rig.stub(S, 0x04C7, 'verb_bar', 1)
    rig.stub(0x18DD, 0x1D03, 'menu_text', 3, menu_text)
    rig.stub(P, 0x0A97, 'load_text', 4, load_text, lambda r, a: a[:2])
    rig.stub(0x1FB1, 0x007C, 'sample_stop', 0); rig.stub(0x1FB1, 0x00B5, 'is_playing', 0, lambda r, a: 0); rig.stub(0x1F04, 0x01D4, 'voice_stop', 0)
    rig.stub(0x2238, 0x005B, 'ems', 2)
    rig.stub(0x1F04, 0x00D9, 'voice_init', 0); rig.stub(0x1F04, 0x0428, 'voice_play', 1); rig.stub(0x1F04, 0x0516, 'voice_tick', 0)
    for sg, of, nm in ((S, 0x0CAC, 'f0cac'), (S, 0x109F, 'f109f'), (S, 0x17D6, 'f17d6'), (0x1DBC, 0x0174, 'f1dbc_0174')): rig.stub(sg, of, nm, 0, q(nm))


def poll(r):
    t = STATE['t']; STATE['t'] += 1
    for ad, (v, n) in STATE['script'](t).items(): r.uc.mem_write(DS * 16 + ad, struct.pack('<H', v & 0xFFFF)[:n])


def add_poll_hooks(rig, addrs):
    for hk in STATE.get('hooks', []): rig.uc.hook_del(hk)
    STATE['hooks'] = [rig.uc.hook_add(UC_HOOK_CODE, lambda uc, a, s, u: poll(rig), begin=ad, end=ad) for ad in addrs]


def make_script(rnd, spots, keys, T=None):
    T = T or rnd.randrange(4, 30); ev = {}
    for t in range(T):
        e = {}
        if rnd.random() < .4:
            if spots and rnd.random() < .75:
                x1, y1, x2, y2 = rnd.choice(spots); e[0x5A14] = (rnd.randrange(x1 - 2, x2 + 3), 2); e[0x5A16] = (rnd.randrange(y1 - 2, y2 + 3), 2)
            else: e[0x5A14] = (rnd.randrange(0, 320), 2); e[0x5A16] = (rnd.randrange(0, 200), 2)
        r = rnd.random()
        if r < .25: e[0x5A0C] = (rnd.choice([1, 2, 2, 2, 3, 0]), 2)
        elif r < .45: e[0x5A04] = (rnd.choice([1, 2, 4, 8, 1, 2, 0]), 1)
        elif r < .65: e[0x5A06] = (rnd.choice(keys + [0, rnd.randrange(256)]), 1)
        elif r < .8: e[0x5A0C] = (0, 2); e[0x5A06] = (0, 1); e[0x5A04] = (0, 1)
        ev[t] = e
    def script(t):
        if t in ev: return ev[t]
        if t >= T: return {0x5A0C: (0, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)} if t % 2 == 0 else {0x5A0C: (1, 2), 0x5A06: (0, 1), 0x5A04: (0, 1)}
        return {}
    return script


def fill_common(rnd, d):
    for a in (0x5DB4, 0x5DB6, 0x5DAA, 0x5DAC, 0x59F0, 0x59F4, 0x59F6, 0x5E82, 0x5E84, 0x5E10, 0x5E12, 0x60C8, 0x60CA, 0x4264): W16(d, a, rnd.randrange(65536))
    W16(d, 0x59F2, rnd.randrange(65536)); W16(d, 0x420C, rnd.choice([0, 5, 0xFFFF]))
    for i in range(16):
        s = bytes(rnd.randrange(65, 91) for _ in range(rnd.randrange(0, 20))) + b'\0'; d[SC.MENU_TEXT_BASE + i * 0x40:SC.MENU_TEXT_BASE + i * 0x40 + len(s)] = s
    W16(d, 0x5DAE, rnd.choice([0, 1, 2, 3, 3, 2, 4])); d[0x6F2] = rnd.choice([0x50, 0x5F, 0x60, rnd.randrange(256)])
    for a in (0x5A0C, 0x5A06, 0x5A04): d[a] = 0
    return d


def run_case(rig, d, call, model_fn, script, rets, hooks, max_ins=30_000_000):
    """call = (seg, off, args); returns (ok, info)"""
    STATE.update(t=0, script=script, rets={k: list(v) for k, v in rets.items()}); add_poll_hooks(rig, hooks)
    rig.reset(d); real_hang = model_hang = False; ax = None
    try: ax = rig.call(*call, max_ins=max_ins)
    except TimeoutError: real_hang = True
    m = SM.Screens(d, script, {k: list(v) for k, v in rets.items()}, MUT)
    try: mr = model_fn(m)
    except SM.Hang: model_hang = True
    if real_hang or model_hang:
        return ('hang' if real_hang == model_hang else 'hang-mismatch'), (real_hang, model_hang)
    got = rig.ds(); ok = got == bytearray(m.m[:0xF000]) and rig.log == m.log and STATE['t'] == m.t and (mr is None or (ax & 0xFFFF) == (mr & 0xFFFF))
    info = None if ok else ([(hex(i), got[i], m.m[i]) for i in range(0xF000) if got[i] != m.m[i]][:5], rig.log[-4:], m.log[-4:], STATE['t'], m.t, ax, mr)
    return ('ok' if ok else 'diff'), info


WAIT_HOOKS = [S * 16 + 0x6 - S * 16 + S * 16]   # placeholder replaced below


def hooks_for(*extra): return [S * 16 + a for a in (0x0006, 0x000D, 0x0014)] + list(extra)


def tests():
    out = []
    # name, builder(rnd, rig) -> (d, call, model_fn, script, rets, hooks)
    def b_pause(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); d[0x5A06] = rnd.choice([0x19, 0x19, 0x19, 0x19, 0, 0x14])
        s = bytes(rnd.randrange(65, 91) for _ in range(rnd.randrange(1, 19))) + b'\0'; d[0x4322:0x4322 + 0x14] = s + bytes(0x14 - len(s))
        return d, (P, 0x05D4, ()), (lambda m: m.pause()), make_script(rnd, [], [0x19, 0x14, 0x1C]), {}, [P * 16 + 0x5F6, P * 16 + 0x749]
    def b_restore(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); arg = rnd.choice([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 0xFFFF])
        return d, (S, 0x0569, (arg,)), (lambda m: m.restore_bg(arg)), (lambda t: {}), {}, hooks_for()
    def b_hl(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); sel = rnd.choice([0, 1, 2, 3, rnd.randrange(65536)])
        return d, (S, 0x0475, (sel,)), (lambda m: m.menu_highlight(sel)), (lambda t: {}), {}, hooks_for()
    def b_shadow(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); s = bytes(rnd.randrange(65, 91) for _ in range(rnd.randrange(0, 12))) + b'\0'; d[0x7E00:0x7E00 + len(s)] = s
        x, y, c1, c2 = (rnd.randrange(65536) for _ in range(4))
        return d, (S, 0x31BE, (x, y, 0x7E00, DS, c1, c2)), (lambda m: m.shadow_text(x, y, s[:-1], c1, c2)), (lambda t: {}), {}, hooks_for()
    def b_invlist(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); n = rnd.choice([0, 1, 5, 10, 11, 20, 40]); first = rnd.choice([0, 0, 3, max(n - 10, 0), rnd.randrange(0, 40)]); sel = rnd.randrange(0, 40)
        entries = [(rnd.choice([1, 2]), rnd.randrange(0, 255)) for _ in range(50)]
        for i, (f, ident) in enumerate(entries): W16(d, 0x7E00 + 4 * i, f); W16(d, 0x7E00 + 4 * i + 2, ident)
        anim = rnd.randrange(256)
        return d, (S, 0x27DA, (n, 0x7E00, DS, first, sel, anim)), (lambda m: m.inv_list(n, entries, first, sel, anim)), (lambda t: {}), {}, hooks_for()
    def b_page(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); page, total, col = rnd.choice([0, 1, 7, 100, 0x7FFF, 0x8000, 0xFFFF, rnd.randrange(65536)]), rnd.choice([0, 1, 5, 100, rnd.randrange(65536)]), rnd.randrange(65536)
        return d, (S, 0x2184, (page, total, col)), (lambda m: m.journal_page(page, total, col)), (lambda t: {}), {}, hooks_for()
    def b_fade(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); up, page, total = rnd.choice([0, 1, 2]), rnd.randrange(0, 12), rnd.randrange(0, 12)
        return d, (S, 0x245B, (up, page, total)), (lambda m: m.page_fade(up, page, total)), (lambda t: {}), {}, hooks_for()
    def b_turn(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); fwd = rnd.choice([0, 1, 0xFFFF])
        return d, (S, 0x2399, (fwd,)), (lambda m: m.page_turn(fwd)), (lambda t: {}), {}, hooks_for()
    def b_inventory(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0))
        nitems = rnd.choice([0, 1, 3, 9, 12, 25, 60])
        for i in range(0xFF): W16(d, 0x392A + 2 * i, rnd.choice([0, 1, 1, 2, 0xFFFF]) if i < 255 else 0)
        have = rnd.sample(range(1, 255), nitems)
        for i in range(0xFF): W16(d, 0x392A + 2 * i, 1 if i in have else rnd.choice([0, 0, 0, 0xFFFF]))
        if rnd.random() < .3 and nitems: W16(d, 0x55E, rnd.choice(have))
        else: W16(d, 0x55E, rnd.choice([0, 0xFFFF, rnd.randrange(255)]))
        W16(d, 0x4210, rnd.choice([0, 0, 0, rnd.randrange(0, 255)])); W16(d, 0x5A14, rnd.randrange(60, 270)); W16(d, 0x5A16, rnd.randrange(40, 190))
        spots = [(74, 62, 253, 73), (74, 74, 253, 85), (74, 86, 253, 97), (74, 98, 253, 109), (160, 182, 170, 190), (160, 53, 170, 61), (74, 170, 253, 181)]
        return d, (S, 0x2998, ()), (lambda m: m.inventory()), make_script(rnd, spots, [0x16, 0x1C, 0x01, 0x14, 0x22]), {}, hooks_for(S * 16 + 0x2ACE)
    def b_journal(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); W16(d, 0x4264, rnd.randrange(0, 20)); d[0x568] = rnd.choice([0, 1, 2, 2])
        for i in range(0, 80, 2): W16(d, 0x3B2A + i, rnd.choice([0, 1, 2, 3, 5, 8, 0xFFFF]))
        W16(d, 0x5A14, rnd.randrange(40, 290)); W16(d, 0x5A16, rnd.randrange(30, 200)); W16(d, 0x2E16, rnd.randrange(65536))
        spots = [(54, 46, 166, 189), (167, 46, 279, 189)]
        return d, (S, 0x24BD, ()), (lambda m: m.journal()), make_script(rnd, spots, [0x1C, 0x01, 0x14]), {}, hooks_for(S * 16 + 0x25CB)
    def b_menu(rnd, rig):
        d = fill_common(rnd, bytearray(rig.dseg0)); W16(d, 0x6FC, rnd.choice([0, 1, 2, 3, rnd.randrange(65536)]))
        W16(d, 0x5A14, rnd.randrange(120, 200)); W16(d, 0x5A16, rnd.randrange(50, 160))
        spots = [(136, 64, 184, 80), (136, 87, 184, 103), (136, 110, 184, 126), (136, 133, 184, 149)]
        rets = {k: [rnd.choice([0, 0, 1, 2, 3]) for _ in range(20)] for k in ('f0cac', 'f109f', 'f17d6', 'f1dbc_0174')}
        return d, (S, 0x1E9E, ()), (lambda m: m.main_menu()), make_script(rnd, spots, [0x1F, 0x26, 0x14, 0x2D, 0x1C, 0x01]), rets, hooks_for()
    def b_map(rnd, rig):
        SC.SHORT = True
        d = fill_common(rnd, bytearray(rig.dseg0))
        for i in range(0, 0x80, 2): W16(d, 0x3B2A + i, rnd.choice([0, 1, 2, 3, 0x3FF, 0xFFFF, rnd.randrange(65536)]))
        for a in (0x4266, 0x4268, 0x426A, 0x426C, 0x426E): W16(d, a, rnd.randrange(0, 30))
        if rnd.random() < .5:                          # reach the special-destination branch: hero on scene 7 / 8, two story flags set, every place unlocked
            W16(d, 0x426C, 5); W16(d, 0x426E, 6); W16(d, 0x4266, 7); W16(d, 0x3B2A + 2 * 5, 2); W16(d, 0x3B2A + 2 * 6, 0); W16(d, 0x3B2A + 2 * 7, 0xFFFF)
        W16(d, 0x2DF8, rnd.choice([7, 8, 37, 8 + 0x1E, rnd.randrange(0, 0x5A)])); W16(d, 0x2DF4, rnd.randrange(65536)); W16(d, 0x2DFA, rnd.randrange(65536))
        spots = [(240, 116, 264, 134), (192, 102, 216, 127), (164, 82, 189, 96), (165, 98, 189, 113), (108, 108, 162, 124), (140, 128, 166, 144), (85, 99, 104, 122), (84, 124, 106, 142), (125, 92, 154, 106), (104, 70, 128, 87)]
        return d, (S, 0x32E2, ()), (lambda m: m.map_screen()), make_script(rnd, spots, [0x1C, 0x01]), {}, hooks_for()
    return [('map 112a:32e2', b_map), ('pause 168f:05d4', b_pause), ('background restore 112a:0569', b_restore), ('highlight 112a:0475', b_hl), ('shadow text 112a:31be', b_shadow),
            ('inventory list 112a:27da', b_invlist), ('journal page 112a:2184', b_page), ('page fade 112a:245b', b_fade), ('page turn 112a:2399', b_turn),
            ('inventory 112a:2998', b_inventory), ('journal 112a:24bd', b_journal), ('main menu 112a:1e9e', b_menu)]


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 300; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    only = os.environ.get('ONLY'); rnd = random.Random(seed); rig = Rig(); install(rig); fails = 0
    for name, b in tests():
        if only and only not in name: continue
        res = {'ok': 0, 'diff': 0, 'hang': 0, 'hang-mismatch': 0}; samples = []; logs = {}
        for n in range(rounds):
            d, call, mf, script, rets, hooks = b(rnd, rig)
            r, info = run_case(rig, d, call, mf, script, rets, hooks); res[r] += 1
            for l in rig.log: logs[l[0]] = logs.get(l[0], 0) + 1
            if r in ('diff', 'hang-mismatch') and len(samples) < 3: samples.append((n, info))
        fails += res['diff'] + res['hang-mismatch']
        print(f'{name}: {res["ok"]}/{rounds} identical, {res["diff"]} different, {res["hang-mismatch"]} hang mismatch, {res["hang"]} both hang, seed {seed}\n  outside calls seen: {logs}')
        for s in samples: print('  DIFF', s)
    return fails


if __name__ == '__main__': sys.exit(1 if main() else 0)

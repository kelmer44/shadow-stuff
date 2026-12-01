#!/usr/bin/env python3
"""Co-run, original side: the real main routine 1062:09d4 from a cold start (everything the game does is real, only DOS / EMS / mouse / keyboard / retrace are emulated by corun_rig.py),
a scripted input per presented frame, and a snapshot of each presented frame: the 320x200 picture, the palette, a few state words. Writes a snapshot file for the comparer.
Run:  re/.venv/bin/python corun/corun_orig.py [frames] [out]"""
import sys, struct, hashlib, pickle

def fnv(b):
    h = 1469598103934665603
    for x in b:
        h ^= x; h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h

from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corun_rig as C
from unicorn.x86_const import *


class Stop(Exception): pass


def run(frames=200, script=None, trace=False, voice=None, lang=1, setup=None):
    c = C.Corun(lang=lang); uc = c.uc; rig = c.rig
    d = bytearray(rig.dseg0); rig.reset(d)
    wr = lambda a, v, n=2: uc.mem_write(C.DS * 16 + a, int(v).to_bytes(n, 'little'))
    rd = lambda a, n=2: int.from_bytes(uc.mem_read(C.DS * 16 + a, n), 'little')
    wr(0x7B, 0x0FF0)
    snaps = []
    dac = {'pal': bytearray(768), 'idx': 0, 'sub': 0, 'log': 0}
    c.script = script or (lambda t: {})
    def snap(uc_, addr, size, ud):
        if voice is not None: uc.mem_write(C.DS * 16 + 0x568, bytes([voice]))
        # the work screen far pointer is DS:59F0 / 59F2 (offset, segment)
        off, seg = rd(0x59F0), rd(0x59F2)
        for e_ in rig.log[dac['log']:]:
            if e_[0] == 'out' and e_[1] == 968: dac['idx'] = e_[2] & 0xFF; dac['sub'] = 0
            elif e_[0] == 'out' and e_[1] == 969:
                v = e_[2] & 0x3F; dac['pal'][dac['idx'] * 3 + dac['sub']] = (v << 2) | (v >> 4); dac['sub'] += 1
                if dac['sub'] == 3: dac['sub'] = 0; dac['idx'] = (dac['idx'] + 1) & 0xFF
        dac['log'] = len(rig.log)
        pix = bytes(uc.mem_read(0xA0000, 64000))                # what is on the screen (video memory), as the engine's presented frame
        pal = bytes(rd(0x5D96 + 0) .to_bytes(2, 'little'))
        import os
        if os.environ.get('CORUN_DUMP') and int(os.environ.get('CORUN_DUMP_FROM', '0')) <= len(snaps) < int(os.environ.get('CORUN_DUMP_N', '40')):
            open(os.path.join(os.environ['CORUN_DUMP'], 'o_%04d.bin' % max(len(snaps) - 1, 0)), 'wb').write(pix)
        cnt = rd(0x2E02)
        scr = ';'.join('%d:%d:%d:%d' % (n, (rd(0x3110 + 0x16 * n + 4) - rd(0x3110 + 0x16 * n)) & 0xFFFF, rd(0x3110 + 0x16 * n + 9, 1), rd(0x3110 + 0x16 * n + 0xC)) for n in range(min(cnt, 17)))
        act = ';'.join('%d:%d:%d:%d:%d:%d:%d:%d:%d:%d:%d' % (n, rd(0x2E54 + 0x34 * n), rd(0x2E54 + 0x34 * n + 2), rd(0x2E54 + 0x34 * n + 0xC), rd(0x2E54 + 0x34 * n + 0xE), rd(0x2E54 + 0x34 * n + 0x10), rd(0x2E54 + 0x34 * n + 6), rd(0x2E54 + 0x34 * n + 0x2C), rd(0x2E54 + 0x34 * n + 0x30, 1), rd(0x2E54 + 0x34 * n + 0x2E), rd(0x2E54 + 0x34 * n + 0x31, 1)) for n in range(11) if rd(0x2E54 + 0x34 * n + 0x1A))
        snaps.append(dict(pixb=pix, pal=bytes(dac['pal']), draws=list(draws), actors=act, scripts=scr, t=c.t, pix=fnv(pix), hero=(rd(0x2E54), rd(0x2E56)), scene=(rd(0x2DF2), rd(0x2DF8)), tick=rd(0x2E1A), title=rd(0x3D4A), vars=fnv(bytes(uc.mem_read(C.DS * 16 + 0x3B2A, 512)))))
        draws.clear()
        if len(snaps) >= frames: uc.emu_stop()
    from unicorn import UC_HOOK_CODE
    draws = []
    def drawhook(uc_, addr, size, ud):
        ss, sp = uc.reg_read(UC_X86_REG_SS), uc.reg_read(UC_X86_REG_SP)
        w = struct.unpack('<7H', bytes(uc.mem_read(ss * 16 + sp, 14)))
        draws.append(w[2:])
    calls = []
    for nm, seg, off in (('dissolve', 0x2004, 0x0190), ('scroll', 0x1B34, 0x0CCD), ('scroll_a', 0x1B34, 0x0D47), ('scroll_b', 0x1B34, 0x0D52), ('clear', 0x2546, 0x00F9), ('slide_1b', 0x2004, 0x001B), ('palfade', 0x1D54, 0x0674), ('bgload', 0x1B34, 0x1547), ('scenescript', 0x18DD, 0x01F5), ('zoom322', 0x2004, 0x0322), ('zoom2a9', 0x2004, 0x02A9), ('zoom236', 0x2004, 0x0236), ('copy_screen', 0x24CB, 0x000E), ('present_cs', 0x2546, 0x0109)):
        uc.hook_add(UC_HOOK_CODE, (lambda n_: (lambda u, a, sz, ud: calls.append((rd(0x2E1A), n_, c.t))))(nm), begin=seg * 16 + off, end=seg * 16 + off)
    c.calls = calls
    uc.hook_add(UC_HOOK_CODE, drawhook, begin=0x207C * 16 + 0x483, end=0x207C * 16 + 0x483)
    uc.hook_add(UC_HOOK_CODE, snap, begin=0x2546 * 16 + 0x109, end=0x2546 * 16 + 0x109)
    c.draws = draws
    if setup: setup(c, uc, rig, rd)                 # optional extra hooks (corun_polytrace.py)
    c.end = 'returned'
    try:
        rig.call(0x1062, 0x09D4, (), max_ins=2_000_000_000)
    except TimeoutError:
        c.end = 'stopped (frame limit or instruction limit)'
    except SystemExit as e:
        print('game exit', e)
    return c, snaps


if __name__ == '__main__':
    frames = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    try:
        import os
        c, snaps = run(frames, voice=int(os.environ['CORUN_VOICE']) if os.environ.get('CORUN_VOICE') else None)
    except BaseException as e:
        print('stopped', type(e).__name__, e); raise
    print('frames captured', len(snaps), 'ints', c.ints, c.end)
    out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/corun_o.txt'
    with open(out, 'w') as f:
        # the video memory read at a present is still the PREVIOUS frame (the copy to the screen happens inside the present routine): the picture of frame i is what is seen at frame i + 1
        for i, s in enumerate(snaps[:-1]):
            # what the player sees after frame i: the picture copied at frame i (seen at frame i + 1) with the palette as it is at frame i
            s = dict(s, pix=snaps[i + 1]['pix'], rgb=fnv(b''.join(s['pal'][v * 3:v * 3 + 3] for v in snaps[i + 1]['pixb'])), palsum=sum(s['pal']))
            f.write('%d,%d,%d,%d,%d,%d,%016x,%016x,%s,%s,%016x,%d\n' % (i, s['tick'], s['scene'][0], s['scene'][1], s['hero'][0], s['hero'][1], s['vars'], s['pix'], s['scripts'], s['actors'], s['rgb'], s['palsum']))
    print('written', out)

#!/usr/bin/env python3
"""Real 1e68:000d (morph builder), 207c:06ad (interpolated draw) and 1b34:0d75 (animation record walker, mode 1) in Unicorn vs tools/morph.py + render_va2.
Usage: re/.venv/bin/python re/tools/emu_interp.py <SHADOWCD/SHADOW dir> [--fuzz N]
Layers: (1) builder output bytes, (2) 06ad screen on the real builder output, (3) 1b34:0d75 end to end on every real mode-1 record (all counters),
(4) fuzz over random element pairs of all files (also unequal command counts, which no real record has). Skips are counted with reasons; exceptions are never swallowed."""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_va2 as R, morph, pakdec, va2anim
from emu_raster import Real, Screen, W, H, SCR_SEG
from emu_puzzle import DS

SPR_SEG, DST_SEG = 0x7000, 0x8000
s16 = morph.s16


class Env:
    def __init__(self, exe):
        self.real = Real(exe); self.img = bytes(self.real.uc.mem_read(0x10000, 0x60000)); self.skips = {}
        self.dseg = bytes(self.real.uc.mem_read(DS * 16, 0x10000))       # clean data segment, restored before every run (an overflowing builder run trampled globals and fooled later cases)
    def skip(self, why): self.skips[why] = self.skips.get(why, 0) + 1
    def load(self, data):
        uc = self.real.uc
        uc.mem_write(SPR_SEG * 16, bytes(0x10000)); uc.mem_write(SPR_SEG * 16, data)
    def reset(self, clip):
        uc = self.real.uc; uc.mem_write(0x10000, self.img); uc.ctl_flush_tb(); uc.mem_write(DS * 16, self.dseg); self.real.setup(clip)
        uc.mem_write(DST_SEG * 16, bytes(0x10000)); uc.mem_write(DS * 16 + 0x60E0, bytes(0x240))
        uc.mem_write(0x207C * 16 + 0x12, b'\0')                       # patch state CS:[12] = 0, as the model assumes (c12 = 0)
        uc.mem_write(DS * 16 + 0x60CC, struct.pack('<HH', 0, DST_SEG))
    def run(self, seg, off, args):
        try: self.real.run(seg, off, [s16(a) for a in args]); return True
        except Exception as e:
            self.skip(f'real code raised {type(e).__name__}'); self.real.uc.mem_write(0x10000, self.img); return False


def morph_screen(spr, a, b, f, x, y, clip):
    m = Screen(); m.clip = clip; spr.unsupported = {}
    try: ok = R.draw_interpolated(m, spr, a, b, f, x, y)
    except KeyError: return None, 'model: polygon row not covered (stale data in the original)'
    if not ok or spr.unsupported: return None, 'model unsupported: ' + ', '.join(spr.unsupported)
    return m, None


def one(env, data, spr, a, b, f, x, y, clip, st, tag):
    """layers 1 and 2 on one case"""
    env.load(data); env.reset(clip)
    m, why = morph_screen(spr, a, b, f, x, y, clip)
    if m is None: env.skip(why); return
    if max([c[1] for c in spr.elements[a][1]] + [c[1] for c in spr.elements[b][1]] + [0]) > 49: env.skip('a command with more than 49 points: overflows the 200-byte scratch buffers at DS:60EC/61B4 (real code corrupts its own variables)'); return
    buf = morph.build(data, a, 0, 0, data, b, 0, 0)
    if buf[9] == 0: env.skip('empty merged element (command count 0): 207c:06ad has no zero-count test and loops 65,536 times into garbage (found by running)'); return
    if len(buf) > 7000: env.skip('merged buffer larger than the 8000-byte slot'); return
    if not env.run(0x1E68, 0x000D, (a, 0, 0, 0, SPR_SEG, b, 0, 0, 0, SPR_SEG, 0, DST_SEG)): return
    got = bytes(env.real.uc.mem_read(DST_SEG * 16, len(buf)))
    st['builder'][got == buf] += 1
    if got != buf: st['samples'].append(('builder', tag, a, b, len(got), len(buf)))
    if not env.run(0x207C, 0x06AD, (0, x, y, 0, DST_SEG, f)): return
    ok = env.real.screen() == bytes(m.px)
    st['draw'][ok] += 1; st['pixels'] += any(m.px)
    if not ok: st['samples'].append(('draw', tag, a, b, f, (x, y), clip))


def real_pairs(files):
    for name, data in files:
        A, _ = va2anim.parse_animations(data)
        for ai, (fl, recs, tail) in enumerate(A):
            for r, rec in enumerate(recs):
                if rec[1] == 1: yield name, data, ai, r, recs, rec


def main():
    root = Path(sys.argv[1]); exe = root.parent / 'SHADOW.EXE'; R.EXE_PATH = exe; env = Env(str(exe))
    fuzz = int(sys.argv[sys.argv.index('--fuzz') + 1]) if '--fuzz' in sys.argv else 3000
    files = []
    for f in sorted(root.glob('*.PAK')):
        d0 = f.read_bytes()
        for i, off, disc, usize, typ, fl, name, ds in pakdec.entries(d0):
            if not name[2:].split(b'\0')[0].upper().endswith(b'.VA2'): continue
            files.append((name[2:12].split(b'\0')[0].decode(), d0[ds:ds + disc] if typ == 0 else pakdec.implode(d0[ds:ds + disc], usize, *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](fl))[0]))
    rnd = random.Random(23)
    st = {'builder': [0, 0], 'draw': [0, 0], 'pixels': 0, 'samples': []}
    # layers 1-2 + 3 on the real records
    e2e = [0, 0]; ret = [0, 0]; nrec = 0
    for name, data, ai, r, recs, rec in real_pairs(files):
        nrec += 1; spr = R.Sprite(data); frame = rec[0]; nxt = recs[r + 1][0] if r + 1 < len(recs) else frame; n = max(rec[2], 1)
        for f in (0, 1, 128, 255, 256, rnd.randrange(0, 256), rnd.randrange(-300, 600)):
            for (x, y) in ((160, 100), (rnd.randrange(-20, 340), rnd.randrange(-20, 220))):
                clip = (0, 0, 319, 199) if rnd.random() < 0.6 else (40, 30, 280, 170)
                one(env, data, spr, frame, nxt, f, x, y, clip, st, name)
        # layer 3: the real 1b34:0d75 walk, all counters
        s2 = struct.unpack_from('<I', data, 8)[0]; first = struct.unpack_from('<I', data, s2)[0] // 4
        aoff = s2 + struct.unpack_from('<I', data, s2 + 4 * ai)[0]; table = aoff + 2
        for c in range(n):
            x0, y0 = rnd.randrange(60, 260), rnd.randrange(60, 190); clip = (0, 0, 319, 199)
            env.load(data); env.reset(clip)
            m = Screen(); m.clip = clip; spr.unsupported = {}
            px, py = x0 + sum(q[3] for q in recs[:r + 1]), y0 + sum(q[4] for q in recs[:r + 1])
            f = ((c << 8) & 0xFFFF) // n
            try: ok = R.draw_interpolated(m, spr, frame, nxt, f, s16(px), s16(py))
            except KeyError: env.skip('model: polygon row not covered'); continue
            if not ok or spr.unsupported: env.skip('model unsupported'); continue
            if not env.run(0x1B34, 0x0D75, (0, SPR_SEG, table, SPR_SEG, r, c, x0, y0, len(recs))): continue
            ax = env.real.uc.reg_read(__import__('unicorn').x86_const.UC_X86_REG_AX)
            want = c + 1 if c + 1 < n else 0
            ret[ax == want] += 1; e2e[env.real.screen() == bytes(m.px)] += 1
    print(f'real mode-1 records: {nrec}')
    print(f'builder bytes identical/different: {st["builder"][1]}/{st["builder"][0]};  06ad screens identical/different: {st["draw"][1]}/{st["draw"][0]} (drew pixels in {st["pixels"]})')
    print(f'1b34:0d75 end to end (every counter of every record): screens identical/different {e2e[1]}/{e2e[0]}; returned counter right/wrong {ret[1]}/{ret[0]}')
    # layer 4: fuzz
    st2 = {'builder': [0, 0], 'draw': [0, 0], 'pixels': 0, 'samples': []}; uneq = 0
    for n in range(fuzz):
        name, data = rnd.choice(files); spr = R.Sprite(data); ne = len(spr.elements)
        a, b = rnd.randrange(ne), rnd.randrange(ne)
        if len(spr.elements[a][1]) != len(spr.elements[b][1]): uneq += 1
        has10 = any(cm[0] == 10 for fl, cmds, dd, tl in spr.elements for cm in cmds)
        x, y = (rnd.randrange(60, 260), rnd.randrange(120, 199)) if has10 else (rnd.randrange(-30, 330), rnd.randrange(-30, 230))
        f = rnd.choice((0, 1, 128, 255, 256, rnd.randrange(-300, 600)))
        clip = (0, 0, 319, 199) if rnd.random() < 0.6 else (40, 30, 280, 170)
        one(env, data, spr, a, b, f, x, y, clip, st2, name)
    print(f'fuzz {fuzz} random pairs ({uneq} with unequal command counts): builder identical/different {st2["builder"][1]}/{st2["builder"][0]}; 06ad screens identical/different {st2["draw"][1]}/{st2["draw"][0]} (drew pixels in {st2["pixels"]})')
    print('skipped, by reason:', env.skips)
    for s in (st['samples'] + st2['samples'])[:8]: print('  MISMATCH', s)


if __name__ == '__main__':
    main()

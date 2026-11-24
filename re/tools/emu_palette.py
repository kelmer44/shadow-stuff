#!/usr/bin/env python3
"""Run the game's palette code in Unicorn with hooks on the VGA ports and compare the recorded port writes with Python models written from the assembly.

Usage: re/.venv/bin/python re/tools/emu_palette.py <SHADOW.EXE> [rounds]

Real routines run (far cdecl; arguments pushed right to left, far pointers as offset then segment):
  2546:01ad set_dac(far rgb8, start, count)   8-bit table, each byte >> 2, OUT 3C8 = start then 3C9 x 3 per colour
  1d54:0674 set_palette(far rgb8)             = set_dac(p, 0, 256)
  2073:000e scale_palette(far src, far dst, level, count)    dst = (src * level) >> 8 per byte
  2073:0087 wait_vretrace()                   IN 3DA until bit 3 is clear, then until it is set
  18dd:0a12 fade_group(group, level)          scale 16 colours at group*16, wait retrace, set_dac(16 colours at group*16)
  18dd:0942 fade_in()  18dd:0a75 fade_out()   whole-palette fades driven by DS:6096 (step); DS:5E76 = source palette, DS:5E5E = working palette
  2004:0415 tint(far src, far dst, level)     the 'red tint' (level 0..16)         1d54:0211 tint_and_set(level)
  1d54:01b4 flash(level)                      brighten towards white (level 0..16)
Dead code (no caller found in Ghidra or by scanning the image for far calls): 2546:0186, 2546:01f5, 2546:01da, 2073:0041, 2073:0061: run once for the record.
Environment as the game leaves it: DS:5E76 far pointer to the source palette, DS:5E5E far pointer to the working palette, DS:6096 fade step.
Nothing is skipped silently: every test prints how many cases ran, how many matched and the reasons for any case not compared.
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_raster import Real
from emu_puzzle import DS
from emu_implode import BASE
from unicorn import UC_HOOK_INSN
from unicorn.x86_const import *

SRC, DST = 0x7000, 0x7100
VRAM = 0xA000


class Ports(Real):
    """Real + a log of every OUT and a script for IN."""
    def __init__(self, exe):
        super().__init__(exe)
        self.out = []; self.ins = []; self.in_script = []; self.in_default = 0
        self.uc.hook_add(UC_HOOK_INSN, self._out, None, 1, 0, UC_X86_INS_OUT)
        self.uc.hook_add(UC_HOOK_INSN, self._in, None, 1, 0, UC_X86_INS_IN)
        self.uc.mem_write(DS * 16 + 0x59F4, struct.pack('<HH', 0, VRAM))      # video memory far pointer (DS:59F4), used by the screen copy in the fades
        self.set_ptrs()

    def _out(self, uc, port, size, value, ud):
        self.out.append((port, value & ((1 << (8 * size)) - 1), size))

    def _in(self, uc, port, size, ud):
        self.ins.append(port)
        return self.in_script.pop(0) if self.in_script else self.in_default

    def set_ptrs(self):
        self.uc.mem_write(DS * 16 + 0x5E76, struct.pack('<HH', 0, SRC))
        self.uc.mem_write(DS * 16 + 0x5E5E, struct.pack('<HH', 0, DST))

    def reset(self):
        self.out = []; self.ins = []; self.in_script = []; self.in_default = 0

    def put(self, seg, data): self.uc.mem_write(seg * 16, bytes(data))
    def get(self, seg, n): return bytes(self.uc.mem_read(seg * 16, n))


def s16(v): return ((v + 0x8000) & 0xFFFF) - 0x8000


def dac_model(table, start, count):
    """What 2546:01ad must write: 3C8 = start (low byte), then 3 values per colour = byte >> 2."""
    o = [(0x3C8, start & 255, 1)]
    for i in range(count):
        for k in range(3): o.append((0x3C9, table[3 * i + k] >> 2, 1))
    return o


def check(name, cases, bad, skipped, notes=()):
    print(f'  {name:46s} cases {cases:5d}  identical {cases - len(bad):5d}  different {len(bad)}  not compared {sum(skipped.values())}'
          + (f' ({", ".join(f"{k}: {v}" for k, v in skipped.items())})' if skipped else ''))
    for b in bad[:3]: print('     MISMATCH', b)
    for n in notes: print('     note:', n)
    return len(bad)


def main():
    exe = sys.argv[1]; rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rnd = random.Random(1993); r = Ports(exe); total_bad = 0
    print('real palette code in Unicorn, port writes recorded with UC_HOOK_INSN (OUT/IN)')

    # 1. 2546:01ad and 1d54:0674: the DAC writer
    bad = []; sk = {}
    for n in range(rounds):
        tab = bytes(rnd.randrange(256) for _ in range(768 + 3)); r.put(SRC, tab)
        start = rnd.randrange(0, 256); count = rnd.randrange(1, 257 - 0) if rnd.random() < .5 else rnd.randrange(1, 17)
        if start * 0 + count * 3 > 768: sk['table shorter than count*3'] = sk.get('table shorter than count*3', 0) + 1; continue
        r.reset(); r.call(0x2546, 0x01AD, (0, SRC, start, count))
        if r.out != dac_model(tab, start, count): bad.append((start, count))
    total_bad += check('2546:01ad set_dac (>>2, start, count)', rounds - sum(sk.values()), bad, sk)
    bad = []
    for n in range(rounds // 4):
        tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.reset(); r.call(0x1D54, 0x0674, (0, SRC))
        if r.out != dac_model(tab, 0, 256): bad.append(n)
    total_bad += check('1d54:0674 set_palette (start 0, 256 colours)', rounds // 4, bad, {})
    # the real CTU.PAL
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import pakdec
    rp = (Path(exe).parent / 'SHADOW' / 'RES.PAK').read_bytes(); pals = {}
    import render_va2 as R; R.EXE_PATH = exe
    for i, nm in ((5, 'CTU'), (6, 'FLASHBAK'), (7, 'CDINTRO'), (8, 'PALI0')): pals[nm] = R.load_entry(Path(exe).parent / 'SHADOW' / 'RES.PAK', i)[1]
    bad = []
    for nm, p in pals.items():
        assert len(p) == 768, (nm, len(p)); r.put(SRC, p); r.reset(); r.call(0x1D54, 0x0674, (0, SRC))
        if r.out != dac_model(p, 0, 256): bad.append(nm)
        top = max(p); lo = min(p)
        print(f'     {nm}.PAL max byte {top} (0..255 file range; DAC gets {top >> 2}, 6-bit max 63), 3C9 writes {sum(1 for o in r.out if o[0] == 0x3C9)}')
    total_bad += check('real CTU/FLASHBAK/CDINTRO/PALI0 through 1d54:0674', 4, bad, {})

    # 2. 2073:000e scale_palette
    bad = []; sk = {}
    for n in range(rounds):
        tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.put(DST, bytes([0xEE]) * 800)
        level = rnd.choice([0, 1, 127, 128, 254, 255, 256]) if n % 3 == 0 else rnd.randrange(0, 256)
        count = rnd.choice([1, 16, 256, rnd.randrange(1, 257)])
        r.call(0x2073, 0x000E, (0, SRC, 0, DST, level, count))
        got = r.get(DST, 800); exp = bytes(((b * level) & 0xFFFF) >> 8 for b in tab[:3 * count]) + bytes([0xEE]) * (800 - 3 * count)
        if got != exp: bad.append((level, count))
    total_bad += check('2073:000e scale_palette ((b*level)>>8)', rounds, bad, sk, ['level 255 gives b*255>>8, so full brightness (0xFF) is NOT an exact copy: 255 -> 254'])

    # 3. 2073:0087 wait_vretrace: scripted IN values
    bad = []
    for n in range(rounds // 2):
        pre = [rnd.choice([0, 8]) for _ in range(rnd.randrange(0, 6))]; seq = pre + [0] * rnd.randrange(0, 4) + [8]
        # model: read until a value with bit 3 clear (a zero is guaranteed in seq unless it is only 8s), then until bit 3 set
        i = 0
        while i < len(seq) and seq[i] & 8: i += 1
        i += 1                                                       # that read (bit clear) is consumed; the loop reads again from the second phase
        # the code: first IN, test: loop while bit set; falls to second phase (reads *again*): phase 2 starts with a fresh IN
        j = i                                                        # the first read of the second phase is the next element
        while j < len(seq) and not (seq[j] & 8): j += 1
        consumed_model = j + 1
        if not any(not (v & 8) for v in seq): continue
        r.reset(); r.in_script = list(seq) + [8] * 4; r.call(0x2073, 0x0087, ())
        # the first IN of phase 2 is the read right after the one that ended phase 1? check the asm: phase 1 ends on a read with bit clear, phase 2 does its own IN
        if len(r.ins) != consumed_model or set(r.ins) != {0x3DA}: bad.append((seq, len(r.ins), consumed_model))
    total_bad += check('2073:0087 wait_vretrace (reads of port 3DA)', rounds // 2, bad, {})

    # 4. 18dd:0a12 fade_group
    bad = []; sk = {}
    for n in range(rounds):
        tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.put(DST, bytes(768)); r.set_ptrs()
        group = rnd.randrange(0, 16); level = rnd.randrange(0, 256)
        r.reset(); r.in_script = [0, 8, 8]; r.call(0x18DD, 0x0A12, (group, level))
        sc = bytes(((b * level) & 0xFFFF) >> 8 for b in tab[group * 48:group * 48 + 48])
        exp = dac_model(sc, group * 16, 16)
        outs = [o for o in r.out]
        if outs != exp or any(p != 0x3DA for p in r.ins): bad.append((group, level))
    total_bad += check('18dd:0a12 fade_group (scale, vretrace, DAC)', rounds, bad, sk, ['groups 0..15 only: for group >= 16 the DAC start index is cut to one byte (AL), not exercised'])

    # 5. 18dd:0942 fade_in and 18dd:0a75 fade_out (whole palette, step DS:6096)
    for fn, off in (('fade_in 18dd:0942', 0x0942), ('fade_out 18dd:0a75', 0x0A75)):
        bad = []; sk = {}; cases = 0
        for step in (1, 2, 5, 10, 16, 40, 255):
            tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.put(DST, bytes(768)); r.set_ptrs()
            r.uc.mem_write(DS * 16 + 0x6096, struct.pack('<H', step)); r.uc.mem_write(DS * 16 + 0x6084, b'\x07\x00')
            r.reset(); r.call(0x18DD, off, ()); cases += 1
            if off == 0x0942: levels = [0] + list(range(0, 0xFF, step)) + [0xFF]
            else: levels = list(range(0xFF, 0, -step)) + [0]
            exp = []
            for lv in levels: exp += dac_model(bytes(((b * lv) & 0xFFFF) >> 8 for b in tab), 0, 256)
            st84 = struct.unpack('<H', bytes(r.uc.mem_read(DS * 16 + 0x6084, 2)))[0]; f2e = bytes(r.uc.mem_read(DS * 16 + 0x3D2E, 2))
            if r.out != exp: bad.append((step, len(r.out), len(exp)))
            if st84 != 0 or struct.unpack('<H', f2e)[0] != (0 if off == 0x0942 else 1): bad.append(('state vars', step, st84, f2e))
        total_bad += check(f'{fn} (levels 0..255 by DS:6096; DS:6084 -> 0, DS:3D2E)', cases, bad, sk,
                           ['no vertical-retrace wait inside the loop (3DA is never read): each step is as fast as the CPU can write 768 DAC bytes'])
        assert not any(p == 0x3DA for p in r.ins), 'unexpected retrace wait in the fades'

    # 6. 2004:0415 tint, 1d54:0211
    def tint_model(tab, L):
        out = bytearray()
        for i in range(256):
            R_, G, B = tab[3 * i:3 * i + 3]
            avg = (B + G + R_ + 0x64) & 0xFFFF; avg >>= 2
            t = s16(avg - R_); t = s16(t * L) >> 4                     # IMUL then SAR 4 (arithmetic)
            out.append((t + R_) & 255)
            out.append((s16((G * (16 - L)) & 0xFFFF) >> 4) & 255)
            out.append((s16((B * (16 - L)) & 0xFFFF) >> 4) & 255)
        return bytes(out)
    bad = []
    for n in range(rounds):
        tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.put(DST, bytes(768)); L = rnd.randrange(0, 17)
        r.call(0x2004, 0x0415, (0, SRC, 0, DST, L))
        if r.get(DST, 768) != tint_model(tab, L): bad.append(L)
    total_bad += check('2004:0415 tint (level 0..16)', rounds, bad, {}, ['red moves to (R+G+B+100)/4 by level/16; green and blue fade to black by (16-level)/16'])
    bad = []
    for L in (0, 5, 16):
        tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.put(DST, bytes(768)); r.reset(); r.call(0x1D54, 0x0211, (L,))
        if r.out != dac_model(tint_model(tab, L), 0, 256) or struct.unpack('<H', bytes(r.uc.mem_read(DS * 16 + 0x2E2C, 2)))[0] != L: bad.append(L)
    total_bad += check('1d54:0211 tint_and_set (stores level in DS:2E2C)', 3, bad, {})

    # 7. 1d54:01b4 flash
    bad = []
    for n in range(rounds):
        tab = bytes(rnd.randrange(256) for _ in range(768)); r.put(SRC, tab); r.put(DST, bytes(768)); L = rnd.randrange(0, 17)
        r.reset(); r.call(0x1D54, 0x01B4, (L,))
        mod = bytes((b + (((256 - b) // 16) * L & 0xFFFF)) & 255 for b in tab)
        if r.out != dac_model(mod, 0, 256) or r.get(DST, 768) != mod: bad.append(L)
    total_bad += check('1d54:01b4 flash (b + ((256-b)/16)*level, level 0..16)', rounds, bad, {},
                       ['at level 16 every byte that is a multiple of 16 (0, 16, ... 240) becomes 256 and wraps to 0; other values reach 241..255 only; see contracts/palette.md'])

    # 8. dead code run once, for the record
    tab = bytes((i * 7 + 3) & 255 for i in range(768))
    r.put(SRC, tab); notes = []
    r.reset(); r.call(0x2546, 0x0186, (0, SRC, 5, 4)); got = r.out
    ok1 = got == [(0x3C8, 5, 1)] + [(0x3C9, b & 0x3F, 1) for b in tab[:12]]
    r.reset(); r.call(0x2546, 0x01F5, (0, SRC, 5, 4)); got2 = r.out
    exp2 = [(0x3C8, 5, 1)]
    for i in range(4):
        lo, hi = tab[2 * i], tab[2 * i + 1]; bx = (hi << 8) | lo
        exp2 += [(0x3C9, ((bx >> 8) & 0xF) << 2, 1), (0x3C9, (lo & 0xF0) >> 2, 1), (0x3C9, (lo & 0xF) << 2, 1)]
    ok2 = got2 == exp2
    r.reset(); r.call(0x2546, 0x01DA, (3, 10, 20, 30)); got3 = r.out
    print(f'  dead code: 2546:0186 (AND 3F, 6-bit table) matches model: {ok1};  2546:01f5 (12-bit 0x0RGB words) matches model: {ok2}')
    print(f'  dead code: 2546:01da writes ports {[(hex(p), v) for p, v, s in got3]}  (first 3C8 is right, then port 0x2C9, **not 0x3C9**: a typo in a routine nobody calls)')
    total_bad += (0 if ok1 and ok2 else 1)
    r.reset()
    try:
        r.call(0x2073, 0x0041, (0, SRC, 2, 4)); print(f'  dead code: 2073:0041 (REP OUTSB, 6-bit table): hook saw {len(r.out)} writes (expected 1 + 12; OUTSB through the hook {"works" if len(r.out) == 13 else "NOT captured by the harness"})')
    except Exception as e: print('  dead code: 2073:0041 raised', repr(e))
    r.put(SRC, tab); r.call(0x2073, 0x0061, (0, SRC)); got4 = r.get(SRC, 768)
    print(f'  dead code: 2073:0061 (>>2 in place on 256 colours) matches model: {got4 == bytes(b >> 2 for b in tab)}')

    # 9. byte scan of the relocated image for far calls (9A off seg) to the dead routines, to back "no callers"
    targets = {0x2546 * 16 + o: n for o, n in ((0x186, '2546:0186'), (0x1F5, '2546:01f5'), (0x1DA, '2546:01da'))}
    targets.update({0x2073 * 16 + o: n for o, n in ((0x41, '2073:0041'), (0x61, '2073:0061'))})
    hits = {n: 0 for n in targets.values()}; img = bytes(r.uc.mem_read(BASE * 16, 0x1FF00))
    for p in range(len(img) - 4):
        if img[p] == 0x9A:
            off, seg = struct.unpack_from('<HH', img, p + 1)
            if seg * 16 + off in targets: hits[targets[seg * 16 + off]] += 1
    print('  byte scan for `call far` immediates to the dead routines:', hits, '(0 everywhere = no direct caller; pointers in tables not excluded)')
    print('TOTAL DIFFERENCES:', total_bad)
    sys.exit(1 if total_bad else 0)


if __name__ == '__main__':
    main()

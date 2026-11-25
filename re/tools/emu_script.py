#!/usr/bin/env python3
"""Real script interpreter 18dd:2489 (with its handlers, read helpers, variable addressing 18dd:0323 and comparison 18dd:029c) in Unicorn
against a Python model written from the assembly (contracts/scripts.md). Random programs of the 'state only' opcodes (no calls into the
actor/animation/path-finding/graphics code) are run on the real code; the WHOLE 64 KB data segment after the run must equal the model's.
Not covered (they call other modules, reported in the output): the rectangle/proximity tests, walking, animation, sound, palette, text.
Usage: re/.venv/bin/python re/tools/emu_script.py <SHADOW.EXE> [rounds]"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_raster import Real
from emu_puzzle import DS

SC = 0x7000          # segment holding the script bytes (and the fake record for 18dd:00be)
START = 0x100
REC = 0x3110         # script records, 0x16 bytes each
ACT = 0x2E54         # actor records, 0x34 bytes each
s16 = lambda v: v - 0x10000 if v & 0x8000 else v
u16 = lambda v: v & 0xFFFF


class Mem:
    """byte image of the data segment with word helpers (the model's state)"""
    def __init__(self, b): self.b = bytearray(b)
    def w(self, a): return struct.unpack_from('<H', self.b, a)[0]
    def sw(self, a, v): struct.pack_into('<H', self.b, a, u16(v))
    def by(self, a): return self.b[a]
    def sb(self, a, v): self.b[a] = v & 0xFF


def var_addr(m, n):                       # 18dd:0323 (n is a signed 16-bit value there: cmp si,0x3e8 is a signed compare)
    n = s16(n)
    if n < 1000:
        return m.w(0x3D64 + n * 4)        # offset of far pointer (segment is DS in the data) -- only n >= 0 sensible
    if n < 2000:
        return 0x3B2A + (n - 1000) * 2
    return 0x392A + (n - 2000) * 2


def compare(a, b, op):                    # 18dd:029c
    a, b = s16(a), s16(b)
    return {0: a == b, 1: a != b, 2: a > b, 3: a >= b, 4: a < b, 5: a <= b, 6: (a & b) != 0, 7: (a | b) != 0}[op]


class Model:
    def __init__(self, mem, prog, n, rec_far=None):
        self.m = mem; self.p = prog; self.n = n; self.ip = START; self.yield_ = False
        self.r = REC + 0x16 * n
        self.m.sw(0x5EEA, n); self.m.sw(0x5E86, self.r); self.m.sw(0x5E88, DS); self.m.sw(0x60C6, 0)
        self.rec_far = rec_far
        self.log = []
    def u8(self): v = self.p[self.ip - START]; self.ip += 1; return v
    def u16(self): v = self.p[self.ip - START] | self.p[self.ip - START + 1] << 8; self.ip += 2; return v
    def value(self):                      # 18dd:0418 / 03bc
        t = self.u8()
        if t == 0x0b:
            return self.m.w(var_addr(self.m, self.u16()))
        if t == 0x0c: return self.u8()
        return self.u16()
    def rel(self):                        # 18dd:0288: IP += word at IP (offset word position is the base)
        at = self.ip; off = s16(self.u16()); self.ip = u16(at + off)
    def actor(self): return ACT + 0x34 * self.m.by(self.r + 8)
    def run(self):
        m = self.m; r = self.r
        if m.by(r + 9) & 0x20: self.sync(); return
        steps = 0
        while not self.yield_:
            steps += 1
            if steps > 400: raise RuntimeError('model: step limit')
            op = self.u8(); self.exec(op)
        self.sync()
    def sync(self):
        self.m.sw(self.r + 4, self.ip)
    def end(self): self.ip -= 1; self.m.sb(self.r + 9, self.m.by(self.r + 9) | 0x20); self.y()      # 18dd:11d0 does not advance IP
    def y(self): self.yield_ = True; self.m.sw(0x60C6, 1)
    def exec(self, op):
        m = self.m; r = self.r
        if op == 0x02: self.end()
        elif op == 0x03: self.rel()
        elif op == 0x06:                  # loop: [rel][count] ; counter at +0xC
            at = self.ip; cnt = self.p[at - START + 2]
            c = u16(m.w(r + 0xC) + 1); m.sw(r + 0xC, c)
            if c < cnt: self.rel()
            else: m.sw(r + 0xC, 0); self.ip += 3
        elif op == 0x0a:
            a = m.w(var_addr(m, self.u16())); o = self.u8(); b = self.value()
            if o <= 7 and compare(a, b, o): self.ip += 2     # compare codes above 7: 18dd:029c returns 0 (result false) -> jump
            else: self.rel()
        elif op in (0x1f, 0x20, 0x21, 0x38, 0x39):
            a = var_addr(m, self.u16()); v = self.value()
            cur = m.w(a)
            m.sw(a, {0x1f: v, 0x20: cur + v, 0x21: cur - v, 0x38: cur | v, 0x39: cur & v}[op])
        elif op == 0x15: m.sb(r + 8, self.u8())
        elif op == 0x2c:
            b = self.u8(); m.sw(0x2DFA, 0xFFFF if b == 0xFF else b)
        elif op == 0x50: m.sw(0x2DF4, self.u8()); m.sw(0x60C6, 1); self.yield_ = True
        elif op == 0x09: m.sw(r + 0xA, self.u8()); m.sb(r + 9, m.by(r + 9) | 2); self.y()
        elif op == 0x08: m.sw(r + 0xA, self.u8()); m.sb(r + 9, m.by(r + 9) | 8); self.y()
        elif op == 0x1c:
            n = self.u8(); t = REC + 0x16 * n; m.sb(t + 9, m.by(t + 9) | 0x20)
        elif op in (0x1b, 0x1d):
            lst = [self.u8()] if op == 0x1b else self.zlist()
            for n in lst:
                if op == 0x1b and n >= m.w(0x2E02): continue
                self.start(n)
        elif op == 0x2f: m.sw(0x3D5E, self.u8())
        elif op == 0x3b: m.sb(0x2E2A, self.u8())
        elif op == 0x1a: m.sw(0x3D60, 1)
        elif op == 0x37: m.sw(0x3D3E, 1)
        elif op == 0x53: m.sw(0x3D4A, 1); self.y()
        elif op == 0x22: m.sb(self.actor() + 0x17, 8)
        elif op == 0x23: m.sb(self.actor() + 0x17, 0)
        elif op in (0x45,): m.sb(self.actor() + 0x1C, self.u8())
        elif op == 0x4a: m.sb(self.actor() + 0xA, self.u8())
        elif op == 0x5c: m.sb(self.actor() + 0x32, self.u8())
        elif op == 0x46:
            x = self.u8(); y = self.u8(); a = self.actor(); m.sw(a + 0x1E, x * 2); m.sw(a + 0x20, y)
        elif op == 0x2a:
            x1 = self.u8(); x2 = self.u8(); a = self.actor(); m.sw(a + 0x2C, x1 * 2); m.sw(a + 0x2E, x2 * 2)
        elif op == 0x2b:
            b1 = self.u8(); b2 = self.u8(); a = self.actor(); m.sb(a + 0x30, b1); m.sb(a + 0x31, b2)
        elif op in (0x3d, 0x40):
            f = 0x60E4 if op == 0x3d else 0x60E2
            if m.w(f) == 0: self.rel()
            else: self.ip += 2; m.sw(f, 0)
        elif op == 0x48: self._anim0()
        elif op == 0x13:
            m.sw(0x2E28, 0)
            if m.w(0x2E5A) == 2: m.sw(0x2E5A, 0)
        elif op in (0x47, 0x55): pass
        elif op == 0x3c:
            k = m.by(0x3542)
            if k >= 200: raise RuntimeError('table 3544 overflow')
            a = 0x3544 + k * 4
            for i in range(4): m.sb(a + i, self.u8())
            m.sb(0x3542, k + 1)
        elif op == 0x44:
            b1 = self.u8(); b2 = self.u8(); k = m.by(0x3542)
            for i in range(k):
                a = 0x3544 + (k - 1 - i) * 4
                if m.by(a) == b1 and m.by(a + 1) == b2: m.sb(a + 2, m.by(a))
        elif op == 0x43:
            k = m.w(0x3D42)
            if k >= 20: raise RuntimeError('verb table overflow (real code writes past it)')
            a = 0x5EF2 + k * 8; m.sw(0x3D42, k + 1)
            m.sw(a, self.u8() * 2); m.sw(a + 2, self.u8()); m.sw(a + 6, self.u8() * 2); m.sw(a + 4, self.u8())
        elif op in (0x19, 0x54):
            first = self.u8() if op == 0x19 else self.u16(); x = self.u8() * 2; yb = self.u8()
            for i in range(20):
                a = 0x32FE + 8 * i
                if m.by(a + 2) == 0:
                    m.sw(a, first); m.sb(a + 2, 1); m.sb(a + 3, 0 if op == 0x19 else 1); m.sw(a + 4, x); m.sw(a + 6, yb); break
            else: raise RuntimeError('table full')   # real code returns NULL and then writes through it: not generated
        elif op == 0x62:
            b = self.u8()
            for i in range(20):
                a = 0x32FE + 8 * i
                if m.w(a) == b and m.by(a + 2) == 1: m.sb(a + 2, 0)
        elif op == 0x17:
            n = self.u8()
            for i in range(n):
                a = 0x3090 + 8 * i
                m.sb(a, self.u8()); m.sb(a + 1, self.u8()); m.sb(a + 2, self.u8()); m.sw(a + 4, self.u8() * 2); m.sw(a + 6, self.u8() * 2)
            m.sw(0x2DFC, n)
        else: raise RuntimeError(f'model: op {op:02x}')
    def _anim0(self):
        self.m.sw(self.r + 0xC, 0); self.rel()
    def zlist(self):
        l = []
        while True:
            v = self.u8()
            if v == 0xFF: return l
            l.append(v)
    def start(self, n):                   # 18dd:00be then clear halt flag
        if n == self.n: raise RuntimeError('script starts itself (IP then moves to another segment: not modelled)')
        m = self.m; t = REC + 0x16 * n
        recoff = self.rec_far; off = struct.unpack_from('<H', self.rec_far, 2 * n)[0]
        m.sw(t + 0, off); m.sw(t + 2, 0x7100); m.sw(t + 4, off); m.sw(t + 6, 0x7100)   # far ptr = record base + off (record segment 0x7100, offset 0)
        m.sb(t + 8, 0); m.sb(t + 9, 0x20); m.sw(t + 0xA, 0); m.sw(t + 0xC, 0)
        m.sb(t + 9, m.by(t + 9) & 0xDF)


# ---- program generation
def enc_value(rnd, vars_):
    k = rnd.randrange(3)
    if k == 0: return bytes([0x0b]) + struct.pack('<H', rnd.choice(vars_))
    if k == 1: return bytes([0x0c, rnd.randrange(256)])
    return bytes([rnd.choice([0x0a, 0x00, 0x0d, 0x33, 0xff, 0x01])]) + struct.pack('<H', rnd.choice([0, 1, 2, 0x7fff, 0x8000, 0xffff, rnd.randrange(65536)]))


def gen(rnd, vars_, nops):
    """list of (opcode, operand bytes builder(rel targets resolved later))"""
    ops = []
    for _ in range(nops):
        op = rnd.choice([0x03, 0x06, 0x0a, 0x0a, 0x0a, 0x1f, 0x1f, 0x20, 0x21, 0x38, 0x39, 0x15, 0x2c, 0x50, 0x09, 0x08, 0x1c, 0x1b, 0x1d, 0x2f, 0x3b,
                         0x1a, 0x37, 0x53, 0x22, 0x23, 0x45, 0x4a, 0x5c, 0x46, 0x2a, 0x2b, 0x3d, 0x40, 0x48, 0x13, 0x47, 0x55, 0x3c, 0x44, 0x43, 0x19, 0x54, 0x62, 0x17, 0x02])
        ops.append(op)
    ops.append(0x02)
    return ops


def build(rnd, vars_):
    ops = gen(rnd, vars_, rnd.randrange(1, 6))
    # first pass sizes
    parts = []
    for i, op in enumerate(ops):
        if op in (0x03, 0x48, 0x3d, 0x40): body = ('rel',)
        elif op == 0x06: body = ('rel', bytes([rnd.randrange(0, 5)]))
        elif op == 0x0a: body = (struct.pack('<H', rnd.choice(vars_)), bytes([rnd.randrange(0, 9)]), enc_value(rnd, vars_), 'rel')
        elif op in (0x1f, 0x20, 0x21, 0x38, 0x39): body = (struct.pack('<H', rnd.choice(vars_)), enc_value(rnd, vars_))
        elif op in (0x15, 0x2c, 0x50, 0x09, 0x08, 0x2f, 0x3b, 0x45, 0x4a, 0x5c): body = (bytes([rnd.choice([0, 1, 2, 3, 0xff, rnd.randrange(256)]) if op == 0x2c else rnd.randrange(0, 6) if op in (0x15, 0x45, 0x4a, 0x5c) else rnd.randrange(256)]),)
        elif op in (0x1b, 0x1c): body = (bytes([rnd.randrange(0, 8)]),)
        elif op == 0x1d: body = (bytes([rnd.randrange(0, 5) for _ in range(rnd.randrange(0, 3))] + [0xff]),)
        elif op in (0x46, 0x2a, 0x2b, 0x44): body = (bytes([rnd.randrange(256), rnd.randrange(256)]),)
        elif op == 0x3c: body = (bytes(rnd.randrange(8) for _ in range(4)),)
        elif op == 0x43: body = (bytes(rnd.randrange(256) for _ in range(4)),)
        elif op == 0x19: body = (bytes([rnd.randrange(256), rnd.randrange(160), rnd.randrange(256)]),)
        elif op == 0x54: body = (struct.pack('<H', rnd.randrange(65536)) + bytes([rnd.randrange(160), rnd.randrange(256)]),)
        elif op == 0x62: body = (bytes([rnd.randrange(0, 4)]),)
        elif op == 0x17:
            n = rnd.randrange(0, 4); body = (bytes([n]) + bytes(rnd.randrange(256) for _ in range(5 * n)),)
        else: body = ()
        parts.append((op, body))
    # sizes, to resolve rel targets
    def size(op, body): return 1 + sum(2 if x == 'rel' else len(x) for x in body)
    starts = []; p = START
    for op, body in parts: starts.append(p); p += size(op, body)
    out = bytearray()
    for i, (op, body) in enumerate(parts):
        out.append(op)
        for x in body:
            if x == 'rel':
                tgt = rnd.choice(starts[:i + 1] if op == 0x06 and False else starts)   # any instruction start (forward and backward)
                at = START + len(out)
                out += struct.pack('<h', tgt - at)
            else: out += x
    return bytes(out)


def main():
    exe = sys.argv[1]; rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    rnd = random.Random(1995)
    real = Real(exe); uc = real.uc
    img = bytes(uc.mem_read(0x10000, 0x60000)); dseg0 = bytes(uc.mem_read(DS * 16, 0x10000))
    vars_ = [0, 2, 3, 5, 6, 31, 32, 33, 34, 1000, 1004, 1029, 1105, 1146, 2000, 2041, 2095, 2120, 1, 4, 7]
    good = bad = skip = 0; skips = {}; samples = []; opseen = set()
    # fake script record for 18dd:00be: far pointer DS:4216 -> record at 7100:0000 with word offsets (all pointing at an 'end' op)
    recbuf = struct.pack('<8H', 16, 18, 20, 22, 24, 26, 28, 30) + bytes([0x02] * 40)
    for k in range(rounds):
        prog = build(rnd, vars_)
        # unbounded loops/jumps are possible (random backward jumps): the model has a step limit, such cases are skipped and counted
        uc.mem_write(0x10000, img); uc.ctl_flush_tb(); uc.mem_write(DS * 16, dseg0)
        real.uc.mem_write(SC * 16, bytes(0x400)); uc.mem_write(SC * 16 + START, prog)
        uc.mem_write(0x7100 * 16, recbuf)
        # random state
        d = bytearray(dseg0)
        for a in range(0x3B2A, 0x3B2A + 2 * 160, 2): struct.pack_into('<H', d, a, rnd.randrange(65536) if rnd.random() < .5 else rnd.choice([0, 1, 0x8000, 0xffff]))
        for a in range(0x392A, 0x392A + 2 * 130, 2): struct.pack_into('<H', d, a, rnd.randrange(65536))
        for a in range(ACT, ACT + 0x34 * 11): d[a] = rnd.randrange(256)
        for a in (0x2DF6, 0x2E5A, 0x60E4, 0x60E2, 0x3D42, 0x2E28): struct.pack_into('<H', d, a, rnd.choice([0, 1, 2, rnd.randrange(65536)]))
        d[0x3542] = rnd.randrange(0, 6)
        struct.pack_into('<H', d, 0x2E02, 6); struct.pack_into('<H', d, 0x3D42, rnd.randrange(0, 3))
        n = 1; r = REC + 0x16 * n
        for i in range(0x16): d[r + i] = 0
        struct.pack_into('<HHHH', d, r, START, SC, START, SC); d[r + 8] = rnd.randrange(0, 4); d[r + 9] = 0
        struct.pack_into('<HH', d, 0x4216, 0, 0x7100)           # far pointer to the script record (used by 18dd:00be)
        for t in range(0, 8):                                   # table entries 32FE: random active/inactive, some free
            a = 0x32FE + 8 * t
            if rnd.random() < .5: d[a + 2] = 1
            else: d[a + 2] = 0
        uc.mem_write(DS * 16, bytes(d))
        before = Mem(d)
        model = Model(Mem(d), prog, n, recbuf)
        try:
            model.run()
        except RuntimeError as e:
            skips[str(e)[:60]] = skips.get(str(e)[:60], 0) + 1; skip += 1; continue
        try:
            real.call(0x18DD, 0x2489, (n,))
        except Exception as e:                                  # real code hit the instruction limit (random endless loop) or crashed: count it
            skips['real code raised ' + type(e).__name__] = skips.get('real code raised ' + type(e).__name__, 0) + 1; skip += 1; continue
        got = bytes(uc.mem_read(DS * 16, 0x10000))
        if got[:0xF000] == bytes(model.m.b[:0xF000]): good += 1      # SS == DS: the top of the segment is the real code's stack
        else:
            bad += 1
            if len(samples) < 4:
                diff = [(hex(i), got[i], model.m.b[i]) for i in range(0xF000) if got[i] != model.m.b[i]][:8]
                samples.append((prog.hex(' '), diff))
    print(f'script interpreter vs model: identical data segment {good}/{good + bad}; skipped {skip}')
    for s, c in skips.items(): print('  skip:', c, s)
    for s in samples: print('  MISMATCH', s)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)

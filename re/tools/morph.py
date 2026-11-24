#!/usr/bin/env python3
"""Models of the morph builder 1e68:000d and the interpolated draw 207c:06ad, transliterated from the assembly (contracts/207c_drawing.md, Step 23).
Memory model: a sprite is a bytes object read modulo 64 KB (zero beyond its end, like a cleared segment); the DS scratch buffers (60EC / 61B4 / 60EA)
are a real bytearray, so stale data and overflows behave as in the original."""
import struct


def s16(v): return ((v + 0x8000) & 0xFFFF) - 0x8000


class Mem:
    def __init__(self, data): self.d = data
    def b(self, o): o &= 0xFFFF; return self.d[o] if o < len(self.d) else 0
    def w(self, o): return self.b(o) | (self.b(o + 1) << 8)


def build(dA, idxA, xa, ya, dB, idxB, xb, yb):
    """1e68:000d. Returns the bytes written at the destination buffer."""
    A, B = Mem(dA), Mem(dB); ds = bytearray(0x10000); out = bytearray()
    out += struct.pack('<IIH', 4, 4, 0)                                   # buf+0 u32 4, buf+4 u32 4, buf+8 header word
    pA = (A.w(0)) & 0xFFFF; pA = (pA + A.w(pA + ((idxA << 2) & 0xFFFF))) & 0xFFFF
    pB = (B.w(0)) & 0xFFFF; pB = (pB + B.w(pB + ((idxB << 2) & 0xFFFF))) & 0xFFFF
    fA = A.b(pA) & 1; pA += 1; fB = B.b(pB) & 1; pB += 1
    cA = A.b(pA); pA += 1; cB = B.b(pB); pB += 1
    mn, mx = (cA, cB) if cA < cB else (cB, cA)
    count = 0; i = 0
    def put(o, bs): ds[o:o + len(bs)] = bs
    def get(o, n): return bytes(ds[o:o + n])
    while i < mx:
        count = (count + 1) & 0xFF
        qa, qb = 0x60EC, 0x61B4
        put(qa, bytes(A.b(pA + k) for k in range(4))); qa += 4
        put(qb, bytes(B.b(pB + k) for k in range(4))); qb += 4
        ds[0x60EA] = A.b(pA); pA += 1; ds[0x60EB] = B.b(pB); pB += 1
        nA = A.b(pA); pA += 3; nB = B.b(pB); pB += 3
        pA += 1; pB += 1                                                  # the 4-byte header is 1 + 1 + 2 bytes: type, npts, p1, p2
        pA -= 1; pB -= 1
        def pts(M, p, n, f, ox, oy, q):
            for _ in range(n):
                if f: x = ((M.b(p) ^ 0x80) - 0x80) + ox; p += 1; y = ((M.b(p) ^ 0x80) - 0x80) + oy; p += 1
                else: x = M.w(p) + ox; p += 2; y = M.w(p) + oy; p += 2
                put(q, struct.pack('<HH', x & 0xFFFF, y & 0xFFFF)); q += 4
            return p
        # (the assembly stores x and y as two words at consecutive 2-byte slots; same bytes as one 4-byte record)
        if i < cA: pA = pts(A, pA, nA, fA, xa, ya, qa)
        if i < cB: pB = pts(B, pB, nB, fB, xb, yb, qb)
        qa, qb = 0x60EC, 0x61B4
        nmn, nmx = (nB, nA) if nA >= nB else (nA, nB)
        d4 = lambda o: get(o, 4)
        if i >= mn:
            if cA == mn:                                                   # A is exhausted: B's command alone
                out += d4(qb); qb += 4; out += get(qb - 2, 2); q0 = qb
                for _ in range(nB): out += d4(q0); out += d4(qb); qb += 4
            else:
                out += d4(qa); qa += 4; out += get(qa - 2, 2); q0 = qa
                for _ in range(nA): out += d4(qa); qa += 4; out += d4(q0)
        elif ds[0x60EA] == ds[0x60EB]:
            out += d4(qa); qa += 4; qb += 4
            out[len(out) - 3] = nmx; out += get(qb - 2, 2)
            for k in range(nmx):
                if k < nmn: out += d4(qa); qa += 4
                elif nA == nmn: out += d4(qa - 4)
                else: out += d4(qa); qa += 4; out += d4(qb - 4); continue
                out += d4(qb); qb += 4
        else:
            out += d4(qa); qa += 4; out += get(qa - 2, 2); q0 = qa
            for _ in range(nA): out += d4(qa); qa += 4; out += d4(qb + 4)
            out += d4(qb); qb += 4; out += get(qb - 2, 2)
            for _ in range(nB): out += d4(q0); out += d4(qb); qb += 4
            count = (count + 1) & 0xFF
        i += 1
    out[9] = count
    return bytes(out)


def parse_draw(buf, factor):
    """207c:06ad: yields (type, p1, p2, [(x, y)] before the position offset is added) per command ... the caller adds X, Y.
    Returns a list of (type, p1, p2, points) with the factor applied; unsupported = True if a type 2/3 command is met."""
    M = Mem(buf); pos = 8
    cnt = M.w(pos) >> 8; pos += 2
    thr = ((factor & 0xFFFF) * cnt >> 8) & 0xFFFF
    res = []; unsupported = False; sf = s16(factor)
    for cx in range(cnt, 0, -1):
        w1 = M.w(pos); w2 = M.w(pos + 2); w3 = M.w(pos + 4); pos += 6
        t, n = w1 & 0xFF, w1 >> 8
        ax = w3 if cx < s16(thr) else w2
        p1, p2 = ax & 0xFF, ax >> 8
        P = []
        for _ in range(n):
            x1, y1, x2, y2 = (s16(M.w(pos + 2 * k)) for k in range(4)); pos += 8
            P.append((s16(x1 + ((s16(x2 - x1) * sf) >> 8)), s16(y1 + ((s16(y2 - y1) * sf) >> 8))))
        if t in (2, 3): unsupported = True
        res.append((t, p1, p2, P))
    return res, unsupported

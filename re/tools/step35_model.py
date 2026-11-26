#!/usr/bin/env python3
"""Step 35: Python models written from the assembly (read with tools/disasm.py and Ghidra), no emulation, of
  2546:0109  present_frame   (hook 1, wait for vertical retrace, copy the work screen to the display, hook 2, frame counter)
  2004:04e8  dotted clipped line (Cohen-Sutherland clip with integer maths, then a Bresenham line that plots two pixels on, two off)
MUT=n (environment) switches on one deliberate fault each, so the test must fail: the numbers are listed next to each fault."""
import os

MUT = int(os.environ.get('MUT', '0'))
s16 = lambda v: ((v & 0xFFFF) ^ 0x8000) - 0x8000
u16 = lambda v: v & 0xFFFF


class ModelLoop(Exception):
    """the (wrong) model's clipping loop did not terminate: only a deliberately faulty model can do this"""


class DivideError(Exception):
    """idiv with a zero divisor or a quotient that does not fit 16 bits: the CPU raises INT 0 (the real code has no handler for it)"""


# ------------------------------------------------------------------------------------------------------------------------------------------
# 2546:0109 present frame
#   push ds; callf [5a22]  (hook 1, one argument: DS)
#   les di,[59f4]; lds si,[59f0]            destination = display far pointer, source = work screen far pointer
#   callf 2546:00e0                          wait for the vertical retrace: in al,3DA; if bit 3 set { do in al until bit 3 clear };  do in al until bit 3 set
#   rep movsw (CX = 0x7d00 words, direction flag as it comes)
#   pop ds; push ds; callf [5a26]            (hook 2, one argument: DS)
#   inc word [5a1e]
def present_model(mem, ds, hook1, hook2, ports, df=0):
    """mem: bytearray with the 1 MB address space (linear), ds: dict-like accessor of DS words via ds_get/ds_set (object with .w(off), .setw(off, v)).
    Returns the ordered list of outside events: ('hook1', ds_value), ('in', 0x3da) per port read, ('hook2', ds_value)."""
    log = []
    DSV = 0x27C4
    log.append(('hook1', DSV))
    dst_off, dst_seg = ds.w(0x59F4), ds.w(0x59F6)
    src_off, src_seg = ds.w(0x59F0), ds.w(0x59F2)
    # wait for vertical retrace
    def rd():
        log.append(('in', 0x3DA)); return ports.next()
    last = DSV & 255
    if MUT == 5:
        pass                                          # wrong: no wait at all
    else:
        a = rd()
        if a & 8:
            while True:
                a = rd()
                if not (a & 8): break
        while True:
            a = rd()
            if a & 8: break
        last = a
    n = 0x7D00 if MUT != 1 else 0x7CFF
    si, di = src_off, dst_off
    step = -2 if df else 2
    if MUT == 6: step = -step                         # wrong: copies backwards
    for _ in range(n):
        w = mem[src_seg * 16 + si] | (mem[src_seg * 16 + ((si + 1) & 0xFFFF)] << 8)
        mem[dst_seg * 16 + di] = w & 255; mem[dst_seg * 16 + ((di + 1) & 0xFFFF)] = w >> 8
        si = (si + step) & 0xFFFF if MUT != 7 else min(si + step, 0xFFFF)     # MUT 7: wrong: no 64K wrap of the offset
        di = (di + step) & 0xFFFF
    if MUT == 3: log.append(('hook2', DSV + 1))       # wrong argument
    elif MUT == 4: log.insert(0, ('hook2', DSV))      # wrong order
    else: log.append(('hook2', DSV))
    if MUT == 2: pass                                 # wrong: counter not incremented
    else: ds.setw(0x5A1E, ds.w(0x5A1E) + (2 if MUT == 8 else 1))
    if MUT == 9: ds.setw(0x59F0, 0)                   # wrong: forgets that the source pointer is a variable
    return log, dict(AX=(DSV & 0xFF00) | last, CX=0, DX=0x3DA, SI=src_off if not df else src_off, DI=dst_off)


# ------------------------------------------------------------------------------------------------------------------------------------------
# 2004:04e8 line(x1, y1, x2, y2, colour)  far cdecl, args at [bp+6..] x1 y1 x2 y2 colour; clip window in DS: 0192 ymin, 0194 ymax, 0196 xmin, 0198 xmax
# faults (MUT): 11 pattern starts at 0, 12 starts at 3, 13 period 8, 14 first pixel not drawn, 15 endpoints not swapped, 16 inclusive outcode limits,
# 17 edge order reversed, 18 floor division, 19 error term test uses > instead of >=, 20 error term starts 0, 21 error term not reduced after a step, 22 scratch word 4B28 not written,
# 23 downward step not negated, 24 clipped point always replaces the first end, 25 x-edge numerator uses x2, 26 no trivial reject, 27 colour taken from the high byte
def outcode(x, y, c):
    ymin, ymax, xmin, xmax = c
    o = 0
    if MUT == 16:
        if x <= xmin: o |= 1
        if x >= xmax: o |= 2
        if y <= ymin: o |= 4
        if y >= ymax: o |= 8
        return o
    if x < xmin: o |= 1
    if x > xmax: o |= 2
    if y < ymin: o |= 4
    if y > ymax: o |= 8
    return o


def idiv32(num, den):
    """32/16 signed divide as the CPU does it: quotient truncated toward zero, #DE if den == 0 or the quotient does not fit 16 bits"""
    den = s16(den)
    if den == 0: raise DivideError('divide by zero')
    q = abs(num) // abs(den)
    if (num < 0) != (den < 0): q = -q
    if MUT == 18: q = num // den
    if not -32768 <= q <= 32767: raise DivideError('quotient overflow')
    return q


def line_model(rowtab, clip, x1, y1, x2, y2, colour, scr_off, mem_writes, ds_writes):
    """rowtab(y) -> word at DS:2*y.  mem_writes: list of (offset in the screen segment, byte) in order.  ds_writes: dict DS offset -> word (scratch variables).
    Returns 'rejected' | 'point' | 'drawn'; raises DivideError where the CPU would."""
    ymin, ymax, xmin, xmax = clip
    col = (colour >> 8) & 255 if MUT == 27 else colour & 255
    ax, bx, cx, dx = x1, y1, x2, y2
    if MUT != 15 and s16(ax) > s16(cx):
        ax, cx = cx, ax; bx, dx = dx, bx
    si = outcode(s16(ax), s16(bx), clip); di = outcode(s16(cx), s16(dx), clip)
    if (si | di) != 0:
        guard = 0
        while True:
            guard += 1
            if guard > 200: raise ModelLoop()
            if MUT != 26 and (si & di): return 'rejected'
            bp = si if si else di
            sv_cx, sv_dx, sv_si, sv_di = cx, dx, si, di
            order = [(8, ymax), (4, ymin), (2, xmax), (1, xmin)] if MUT != 17 else [(1, xmin), (2, xmax), (4, ymin), (8, ymax)]
            for m, edge in order:
                if m & bp: break
            if MUT != 22: ds_writes[0x4B28] = m
            cxd = u16(cx - ax); dxd = u16(dx - bx)
            if m & 0xC:
                ds_writes[0x4B2E] = u16(edge)
                q = idiv32(s16(u16(edge - bx)) * s16(cxd), dxd)
                ds_writes[0x4B2C] = u16(q + ax)
            else:
                ds_writes[0x4B2C] = u16(edge)
                q = idiv32(s16(u16(edge - (ax if MUT != 25 else sv_cx))) * s16(dxd), cxd)
                ds_writes[0x4B2E] = u16(q + bx)
            ds_writes[0x4B2A] = outcode(s16(ds_writes[0x4B2C]), s16(ds_writes[0x4B2E]), clip)
            cx, dx, si, di = sv_cx, sv_dx, sv_si, sv_di
            if MUT != 24 and si != bp:
                cx, dx, di = ds_writes[0x4B2C], ds_writes[0x4B2E], ds_writes[0x4B2A]
            else:
                ax, bx, si = ds_writes[0x4B2C], ds_writes[0x4B2E], ds_writes[0x4B2A]
            if (si | di) == 0: break
    cx = u16(cx - ax); dx = u16(dx - bx)
    if dx == 0 and cx == 0: return 'point'
    si = u16(scr_off + u16(ax + rowtab(bx)))
    if MUT != 14: mem_writes.append((si, col))
    step = 0x140; dxs = s16(dx)
    if dxs < 0:
        dxs = -dxs
        if MUT != 23: step = -0x140
    cxs = s16(cx)
    bh = {11: 0, 12: 1}.get(MUT, 2)
    mask = 4 if MUT == 13 else 2
    period3 = False

    def pick():
        nonlocal bh
        bh = (bh + 1) & 0xFF
        return (bh & mask) != 0
    lt = (lambda a, b: s16(a) <= s16(b)) if MUT == 19 else (lambda a, b: s16(a) < s16(b))
    if cxs <= dxs:
        bp = 0 if MUT == 20 else dxs >> 1; di = dxs
        while True:
            si = u16(si + step); bp = u16(bp + cxs)
            if not lt(bp, dxs):
                if MUT != 21: bp = u16(bp - dxs)
                si = u16(si + 1)
            if pick(): mem_writes.append((si, col))
            di = u16(di - 1)
            if di == 0: break
    else:
        bp = 0 if MUT == 20 else cxs >> 1; di = cxs
        while True:
            si = u16(si + 1); bp = u16(bp + dxs)
            if not lt(bp, cxs):
                if MUT != 21: bp = u16(bp - cxs)
                si = u16(si + step)
            if pick(): mem_writes.append((si, col))
            di = u16(di - 1)
            if di == 0: break
    return 'drawn'

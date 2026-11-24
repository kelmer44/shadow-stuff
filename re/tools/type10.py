#!/usr/bin/env python3
"""Decoder for the "type 10" bitmaps (routine 210c:0678), written from the assembly of the routine and its 26 code fragments.

Model: a table of per-row write cursors C[k] = x + y*320 + k*320 (k = 0..199, built at CS:03E8; NO clipping anywhere). The data is a list of groups:
  hdr (u8), n (u8), [row (u8) if hdr & 0x80], colour (u8), then n command bytes; a 0 byte after a group ends the bitmap.
  A 128-entry call table at 210c:0578 is indexed by (command byte & 0xC0) | (hdr & 0x3E): 13 families, each in two copies:
  hdr bit 1 = 0 -> the copy that DRAWS a run (colour bytes), 1 -> the copy that only ADVANCES the cursor (transparent run).
  State: dh = current run length (reset to 1 at the start of each group), dl = the command byte (consumed bit by bit), row = current row.
Families (draw copy start): 0 74E, 1 7C0, 2 832, 3 8AE, 4 92A, 5 979, 6 9C8, 7 A1D, 8 A53, 9 A89, 10 AD0, 11 B17, 12 B66 (skip copy: +0x42E ...).
"""
import struct

A_STARTS = [0x74E, 0x7C0, 0x832, 0x8AE, 0x92A, 0x979, 0x9C8, 0xA1D, 0xA53, 0xA89, 0xAD0, 0xB17, 0xB66]
B_STARTS = [0xB7C, 0xBEE, 0xC60, 0xCDC, 0xD58, 0xDA7, 0xDF6, 0xE4B, 0xE81, 0xEB7, 0xEFE, 0xF45, 0xF94]


def load_table(exe_image):
    base = (0x210C - 0x1000) * 16
    tab = [struct.unpack_from('<H', exe_image, base + 0x578 + 2 * i)[0] for i in range(128)]
    fam = {}
    for s in A_STARTS: fam[s] = (A_STARTS.index(s), False)
    for s in B_STARTS: fam[s] = (B_STARTS.index(s), True)
    return [fam[t] for t in tab]                      # index = ((cmd & 0xC0) | (hdr & 0x3E)) // 2  ->  (family, skip)


def decode(data, x, y, table, emit):
    """Interpret `data` (the bytes after the 2-byte width/height header). emit(cursor_row_index, dest_offset_start, length, colour, skip)."""
    cur = [x + y * 320 + k * 320 for k in range(200)]
    pos = 0; row = None

    def put(r, n, colour, skip):
        emit(cur[r], n, colour, skip); cur[r] += n

    while True:
        hdr = data[pos]; cnt = data[pos + 1]; pos += 2
        if hdr & 0x80: row = data[pos]; pos += 1
        if row is None: raise ValueError('first group has no explicit row (the original would use a stack address)')
        colour = data[pos]; pos += 1
        dh = 1; patch = hdr & 0x3E
        while cnt:
            cmd = data[pos]; pos += 1
            fam, skip = table[((cmd & 0xC0) | patch) // 2]
            dl = cmd
            def bit():
                nonlocal dl
                b = dl & 1; dl >>= 1; return b
            def bits(k):
                nonlocal dl
                v = dl & ((1 << k) - 1); dl >>= k; return v
            sign = -1 if fam in (1, 3, 5, 8, 10) else 1
            if fam in (0, 1):                       # 6 rows, each dh +/- one bit; dh updated after the 6th
                for k in range(6):
                    n = (dh + sign * bit()) & 0xFF
                    if k == 5: dh = n
                    put(row + k, n, colour, skip)
                row += 6
            elif fam in (2, 3):                     # 6 rows, cumulative +/- one bit
                n = dh
                for k in range(6):
                    n = (n + sign * bit()) & 0xFF; put(row + k, n, colour, skip)
                dh = n; row += 6
            elif fam in (4, 5, 6):                  # 3 rows, 2-bit fields (family 6: minus 1 as well)
                n = dh
                for k in range(3):
                    f = bits(2) if k < 2 else (dl & 3)
                    n = (n + sign * f - (1 if fam == 6 else 0)) & 0xFF
                    dh = n; put(row + k, n, colour, skip)
                row += 3
            elif fam in (7, 8):                     # 2 rows, 3-bit fields
                n = dh
                for k in range(2):
                    f = bits(3) if k < 1 else (dl & 7)
                    n = (n + sign * f) & 0xFF; dh = n; put(row + k, n, colour, skip)
                row += 2
            elif fam in (9, 10):                    # three lengths relative to dh, repeated (count+1) times on successive row triples
                b0, b1, b2 = bit(), bit(), bit()
                lens = tuple((dh + sign * b) & 0xFF for b in (b0, b1, b2))
                dh = lens[2]
                rep = (dl & 7)
                for _ in range(rep + 1):
                    for k in range(3): put(row + k, lens[k], colour, skip)
                    row += 3
            elif fam == 11:                         # the count byte holds three 3-bit lengths; the command byte is not consumed
                pos -= 1
                a = cnt
                put(row, a & 7, colour, skip); row += 1; a >>= 3
                if (a & 7) != 0:
                    put(row, a & 7, colour, skip); row += 1; a >>= 3
                    if a != 0: put(row, a, colour, skip); row += 1
                cnt = 1
            elif fam == 12:                         # one row, absolute 6-bit length
                n = dl & 0x3F; dh = n; put(row, n, colour, skip); row += 1
            cnt -= 1
        if data[pos] == 0: return

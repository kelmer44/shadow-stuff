#!/usr/bin/env python3
"""Structural triage of a Shadow of the Comet install (read-only).

Usage:  python3 -I re/tools/triage.py mz   <EXE>
        python3 -I re/tools/triage.py pak  <DIR>
        python3 -I re/tools/triage.py cc4  <DIR>
        python3 -I re/tools/triage.py nar  <DIR>

Reports what the bytes say. Container layouts are first checked against the
layout used by the reference engine (reference/comet-sev/resourcemgr.cpp); any
file that does not fit is reported as MISMATCH, never silently accepted.
"""
import struct, sys, re
from collections import Counter
from pathlib import Path


def u16(d, o): return struct.unpack_from('<H', d, o)[0]
def u32(d, o): return struct.unpack_from('<I', d, o)[0]


# ---------------------------------------------------------------- MZ
DOS_AH = {0x09: 'print $', 0x0e: 'select drive', 0x19: 'get drive', 0x1a: 'set DTA', 0x25: 'set vector',
          0x2a: 'get date', 0x2c: 'get time', 0x30: 'DOS version', 0x31: 'TSR', 0x35: 'get vector',
          0x36: 'disk free', 0x3b: 'chdir', 0x3c: 'create', 0x3d: 'open', 0x3e: 'close', 0x3f: 'read',
          0x40: 'write', 0x41: 'delete', 0x42: 'lseek', 0x43: 'chmod', 0x44: 'ioctl', 0x47: 'getcwd',
          0x48: 'alloc', 0x49: 'free', 0x4a: 'resize', 0x4b: 'exec', 0x4c: 'exit', 0x4e: 'findfirst',
          0x4f: 'findnext', 0x62: 'get PSP'}
INT_NAMES = {0x10: 'video BIOS', 0x11: 'equipment', 0x13: 'disk BIOS', 0x15: 'system/XMS-ish', 0x16: 'keyboard BIOS',
             0x1a: 'timer/RTC BIOS', 0x21: 'DOS', 0x27: 'TSR', 0x2f: 'multiplex', 0x33: 'mouse', 0x67: 'EMS'}


def mz(path):
    d = Path(path).read_bytes()
    (sig, last, pages, nrel, hdr, minalloc, maxalloc, ss, sp, csum, ip, cs, reloff, ovl) = struct.unpack_from('<2s13H', d, 0)
    assert sig == b'MZ'
    hsz = hdr * 16
    declared = (pages - 1) * 512 + (last or 512)
    print(f'file {len(d)} declared {declared} header {hsz} image {declared - hsz} overlay {len(d) - declared}')
    print(f'entry {cs:04x}:{ip:04x}  stack {ss:04x}:{sp:04x}  minalloc {minalloc:#x} maxalloc {maxalloc:#x} relocs {nrel}')
    img = d[hsz:declared]
    rel = [struct.unpack_from('<HH', d, reloff + 4 * i) for i in range(nrel)]
    # relocation targets = words holding a segment value (file-relative); distinct values ~= segments used
    segs = Counter()
    for off, seg in rel:
        lin = seg * 16 + off
        if lin + 2 <= len(img): segs[u16(img, lin)] += 1
    print('distinct segment values referenced by relocations:', len(segs))
    print('  code/data segment bases (value:count):', ' '.join(f'{s:04x}:{c}' for s, c in sorted(segs.items())[:40]))
    for pat in (b'Turbo-C', b'Borland', b'Divide error', b'NULL'):
        i = img.find(pat)
        if i >= 0: print(f'  string {pat!r} at image+{i:#x}')
    # anchors: mov ah,imm8 ; int 21h  (b4 xx cd 21) and plain int n counts
    ints = Counter(img[i + 1] for i in range(len(img) - 1) if img[i] == 0xCD and img[i + 1] in INT_NAMES)
    print('int n byte pairs (upper bound, may include data):')
    for n, c in sorted(ints.items()): print(f'  int {n:02x} ({INT_NAMES[n]}): {c}')
    dos = Counter()
    sites = {}
    for m in re.finditer(rb'\xb4([\x00-\xff])\xcd\x21', img):
        dos[m.group(1)[0]] += 1; sites.setdefault(m.group(1)[0], []).append(m.start())
    print('DOS calls with immediate AH (mov ah,xx; int 21h):')
    for ah, c in sorted(dos.items()):
        print(f'  ah={ah:02x} {DOS_AH.get(ah, "?"):12s} x{c}  first at image+{sites[ah][0]:#x}')
    for pat, name in ((rb'\xb8\x13\x00\xcd\x10', 'mov ax,13h; int 10h (VGA mode 13h)'),
                      (rb'\xb8\x03\x00\xcd\x10', 'mov ax,3; int 10h (text mode)'),
                      (rb'\xb8\x00\x00\xcd\x33', 'mov ax,0; int 33h (mouse reset)')):
        print(f'  {name}: {[hex(m.start()) for m in re.finditer(pat, img)]}')


# ---------------------------------------------------------------- PAK
def pak_entries(d):
    first = u32(d, 4)
    if first % 4 or first < 8 or first > len(d): return None
    n = first // 4 - 1
    ents = []
    for i in range(n):
        off = u32(d, 4 * (i + 1))
        if off + 14 > len(d): return None
        ents.append((off, u32(d, off + 4), u32(d, off + 8), d[off + 12], d[off + 13], u16(d, off + 14)))
    return ents


def pak(dirpath):
    for f in sorted(Path(dirpath).glob('*.PAK')) + sorted(Path(dirpath).glob('*.pak')):
        d = f.read_bytes()
        ents = pak_entries(d)
        if ents is None:
            print(f'{f.name:14s} {len(d):9d}  MISMATCH with comet PAK layout'); continue
        types = Counter(e[3] for e in ents)
        named = sum(1 for e in ents if e[5])
        bad = sum(1 for e in ents if e[0] + 16 + e[5] + e[1] > len(d))
        print(f'{f.name:14s} {len(d):9d}  entries {len(ents):4d}  types {dict(types)}  named {named}  out-of-bounds {bad}  '
              f'unpacked total {sum(e[2] for e in ents)}')


# ---------------------------------------------------------------- CC4
def cc4(dirpath):
    for f in sorted(Path(dirpath).glob('*.CC4')):
        d = f.read_bytes()
        first = u32(d, 0)
        if first % 4 or first == 0 or first > len(d):
            print(f'{f.name:10s} {len(d):8d}  MISMATCH (first dword {first:#x})'); continue
        offs = [u32(d, 4 * i) for i in range(first // 4)]
        mono = all(a <= b for a, b in zip(offs, offs[1:]))
        print(f'{f.name:10s} {len(d):8d}  table {len(offs):4d} entries, first data at {first:#x}, '
              f'monotonic {mono}, last offset {offs[-1]:#x} <= size {offs[-1] <= len(d)}')


# ---------------------------------------------------------------- NAR
def nar(dirpath):
    for f in sorted(Path(dirpath).glob('*.NAR')):
        with open(f, 'rb') as fh:
            head = fh.read(64)
        size = f.stat().st_size
        words = struct.unpack_from('<16I', head)
        print(f'{f.name:10s} {size:10d}  first dwords {" ".join(f"{w:x}" for w in words[:8])}')


if __name__ == '__main__':
    {'mz': mz, 'pak': pak, 'cc4': cc4, 'nar': nar}[sys.argv[1]](sys.argv[2])

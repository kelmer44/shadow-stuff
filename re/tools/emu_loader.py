#!/usr/bin/env python3
"""Run the game's PAK loader 1ecd:000a (name far ptr, index) -> far ptr, on real PAK files, with a tiny DOS layer.

Usage: re/.venv/bin/python re/tools/emu_loader.py <SHADOW.EXE> <PAK DIR> [max_entries]

INT 21h is emulated only for: AH=3D open, 3E close, 3F read, 42 lseek, 48 alloc, 49 free, 4A resize
(the only DOS calls the loader and its wrappers make). Memory arena: paragraphs 0x3000-0x9eff.
For every entry it checks, against tools/pakdec.py and against the layout claims in contracts/1ecd_000a.md:
  - result pointer = segment of the first allocated block (offset 0), contents == decoded entry
  - the implode call receives src = buf + unpacked + 0x12c - disc, scratch = buf + unpacked + 0x12c (type 1)
  - block is resized to the unpacked size; the largest free block is what was requested first
"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec
from emu_implode import load_image, BASE
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_CODE, UC_HOOK_INTR, UcError
from unicorn.x86_const import *

ARENA_LO, ARENA_HI = 0x3000, 0x9F00
STK_SEG, STUB_SEG, NAME_SEG = 0xA000, 0x9F80, 0x2FA0
LOADER = (0x1ECD, 0x000A)
IMPLODE_LIN = 0x23DC * 16 + 0x0318


class Dos:
    def __init__(self, root):
        self.root = Path(root); self.files = {}; self.next = 5
        self.blocks = []            # (start_seg, paragraphs), sorted
        self.log = []

    def free_runs(self):
        runs, cur = [], ARENA_LO
        for s, n in sorted(self.blocks):
            if s > cur: runs.append((cur, s - cur))
            cur = s + n
        if cur < ARENA_HI: runs.append((cur, ARENA_HI - cur))
        return runs

    def handle(self, uc, intno):
        if intno != 0x21: raise RuntimeError(f'unexpected int {intno:#x}')
        ax = uc.reg_read(UC_X86_REG_AX); ah = ax >> 8; al = ax & 0xFF
        bx = uc.reg_read(UC_X86_REG_BX); cx = uc.reg_read(UC_X86_REG_CX); dx = uc.reg_read(UC_X86_REG_DX)
        ds = uc.reg_read(UC_X86_REG_DS); es = uc.reg_read(UC_X86_REG_ES)
        fl = uc.reg_read(UC_X86_REG_EFLAGS)

        def ok(r=None):
            for k, v in (r or {}).items(): uc.reg_write(k, v)
            uc.reg_write(UC_X86_REG_EFLAGS, fl & ~1)

        def err(code, r=None):
            for k, v in (r or {}).items(): uc.reg_write(k, v)
            uc.reg_write(UC_X86_REG_AX, code); uc.reg_write(UC_X86_REG_EFLAGS, fl | 1)

        if ah == 0x3D:
            raw = bytes(uc.mem_read(ds * 16 + dx, 80)).split(b'\0')[0].decode('ascii')
            name = raw.replace('\\', '/').split('/')[-1].upper()
            p = next((q for q in self.root.iterdir() if q.name.upper() == name), None)
            if p is None: self.log.append(('open-miss', raw)); return err(2)
            h = self.next; self.next += 1
            self.files[h] = [p.read_bytes(), 0]; self.log.append(('open', raw, h)); return ok({UC_X86_REG_AX: h})
        if ah == 0x3E:
            self.files.pop(bx, None); return ok({UC_X86_REG_AX: 0})
        if ah == 0x3F:
            data, pos = self.files[bx]; n = cx
            chunk = data[pos:pos + n]; self.files[bx][1] = pos + len(chunk)
            uc.mem_write(ds * 16 + dx, chunk); self.log.append(('read', bx, n, len(chunk), ds * 16 + dx))
            return ok({UC_X86_REG_AX: len(chunk)})
        if ah == 0x42:
            data, pos = self.files[bx]; off = (cx << 16) | dx
            newpos = off if al == 0 else pos + off if al == 1 else len(data) + off
            self.files[bx][1] = newpos & 0xFFFFFFFF
            return ok({UC_X86_REG_AX: newpos & 0xFFFF, UC_X86_REG_DX: (newpos >> 16) & 0xFFFF})
        if ah == 0x48:
            runs = self.free_runs(); largest = max((n for _, n in runs), default=0)
            if bx > largest: return err(8, {UC_X86_REG_BX: largest})
            s = next(s for s, n in runs if n >= bx)
            self.blocks.append((s, bx)); self.log.append(('alloc', bx, s)); return ok({UC_X86_REG_AX: s})
        if ah == 0x49:
            self.blocks = [(s, n) for s, n in self.blocks if s != es]; self.log.append(('free', es)); return ok()
        if ah == 0x4A:
            self.blocks = [(s, bx if s == es else n) for s, n in self.blocks]; self.log.append(('resize', es, bx)); return ok()
        raise RuntimeError(f'unsupported DOS call ah={ah:#x}')


class Machine:
    def __init__(self, exe, pakdir):
        self.image = load_image(exe)
        self.uc = Uc(UC_ARCH_X86, UC_MODE_16)
        self.uc.mem_map(0, 0x100000)
        self.uc.mem_write(BASE * 16, self.image)
        self.uc.mem_write(STUB_SEG * 16, b'\xf4')
        self.pakdir = pakdir
        self.cur = None
        self.uc.hook_add(UC_HOOK_INTR, lambda uc, n, ud: self.cur.handle(uc, n))
        self.implode_args = None
        self.uc.hook_add(UC_HOOK_CODE, self._code_hook, begin=IMPLODE_LIN, end=IMPLODE_LIN)

    def _code_hook(self, uc, addr, size, ud):
        ss = uc.reg_read(UC_X86_REG_SS); sp = uc.reg_read(UC_X86_REG_SP)
        w = struct.unpack('<11H', bytes(uc.mem_read(ss * 16 + sp, 22)))     # retIP, retCS, then 9 argument words
        self.implode_args = dict(flags=w[2], src=(w[4], w[3]), dst=(w[6], w[5]), size=w[8] << 16 | w[7],
                                 scratch=(w[10], w[9]))

    def load(self, name, index):
        uc = self.uc
        self.cur = Dos(self.pakdir); self.implode_args = None
        uc.mem_write(NAME_SEG * 16, name.encode() + b'\0')
        uc.mem_write(0x2F200 + 0x100, b'\0')       # no-op, keeps DGROUP tail untouched
        # clear the "insert disc" handler pointer so a failed open returns 0 instead of calling anything
        uc.mem_write((0x27C4) * 16 + 0x59F8, b'\0\0\0\0')
        sp = 0xFFF0
        stack = struct.pack('<HH', 0, STUB_SEG) + struct.pack('<HHH', 0, NAME_SEG, index)   # name far (off,seg), index
        sp -= len(stack); uc.mem_write(STK_SEG * 16 + sp, stack)
        for r, v in ((UC_X86_REG_SS, STK_SEG), (UC_X86_REG_SP, sp), (UC_X86_REG_DS, 0x27C4), (UC_X86_REG_ES, 0x27C4),
                     (UC_X86_REG_CS, LOADER[0]), (UC_X86_REG_IP, LOADER[1]), (UC_X86_REG_BP, 0), (UC_X86_REG_EFLAGS, 2)):
            uc.reg_write(r, v)
        uc.emu_start(LOADER[0] * 16 + LOADER[1], STUB_SEG * 16, count=300_000_000)
        dx, ax = uc.reg_read(UC_X86_REG_DX), uc.reg_read(UC_X86_REG_AX)
        return (dx, ax), self.cur


def main():
    exe, pakdir = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    only = None
    import os
    if os.environ.get('ONLY'): a, b = os.environ['ONLY'].split(':'); only = (a, int(b))
    m = Machine(exe, pakdir)
    n = good = 0; problems = []; seen_ext = []
    for f in sorted(Path(pakdir).glob('*.PAK')):
        d = f.read_bytes()
        for i, off, disc, usize, typ, flags, name, ds in pakdec.entries(d):
            if n >= limit: break
            if only and (f.name, i) != only: continue
            if usize + 0x10CC > (ARENA_HI - ARENA_LO) * 16: continue
            ext = struct.unpack_from('<I', d, off)[0]
            if typ == 1:
                lit, big = pakdec.MAPS['zip(bit2=lit,bit1=8K)'](flags)
                want, _ = pakdec.implode(d[ds:ds + disc], usize, lit, big)
            else:
                want = d[ds:ds + disc]
            n += 1
            try:
                (seg, offp), dos = m.load(f.name[:-4], i)        # no extension: the loader appends .PAK
            except UcError as e:
                problems.append((f.name, i, f'emulation error {e}')); continue
            got = bytes(m.uc.mem_read(seg * 16 + offp, usize)) if seg else b''
            if ext: seen_ext.append((f.name, i, ext, usize))
            checks = []
            if ext == 0: checks.append(('contents', got == want))
            else:
                # extension header: the leading offset table (count = first dword / 4) becomes far pointers buf+offset
                # (16-bit segment arithmetic wraps at 1 MB); the rest of the data is untouched
                cnt = struct.unpack_from('<I', want, 0)[0] // 4
                fixed = all(((struct.unpack_from('<HH', got, 4 * j)[1] * 16 + struct.unpack_from('<HH', got, 4 * j)[0]) & 0xFFFFF)
                            == ((seg * 16 + struct.unpack_from('<I', want, 4 * j)[0]) & 0xFFFFF) for j in range(cnt))
                checks.append((f'table of {cnt} dwords became far pointers', fixed))
                checks.append(('data after the table unchanged', got[4 * cnt:] == want[4 * cnt:]))
            if typ == 1 and m.implode_args:
                a = m.implode_args
                buf = seg * 16
                checks += [('src=buf+unp+0x12c-disc', a['src'][0] * 16 + a['src'][1] == buf + usize + 0x12C - disc),
                           ('scratch=buf+unp+0x12c', a['scratch'][0] * 16 + a['scratch'][1] == buf + usize + 0x12C),
                           ('dst=buf', a['dst'][0] * 16 + a['dst'][1] == buf), ('size', a['size'] == usize),
                           ('flags', a['flags'] == flags)]
            if typ == 0 and m.implode_args is not None: checks.append(('no implode call for type 0', False))
            rs = [x for x in dos.log if x[0] == 'resize']
            checks.append(('resized to unpacked size', bool(rs) and rs[-1][2] == (usize + 15) // 16 and rs[-1][1] == seg))
            checks.append(('first alloc = largest free block', dos.log and next(x for x in dos.log if x[0] == 'alloc')[1] == ARENA_HI - ARENA_LO))
            bad = [c for c, ok in checks if not ok]
            if bad: problems.append((f.name, i, typ, 'FAILED', bad))
            else: good += 1
    print(f'entries run {n}: all checks passed {good}, with a failed check {len(problems)}')
    for p in problems[:8]: print('  ', p)
    print('entries with a non-zero first dword (extension header):', seen_ext)


if __name__ == '__main__':
    main()

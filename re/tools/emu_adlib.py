#!/usr/bin/env python3
"""Runs the REAL ADLIBM.COM (the game's AdLib music driver, a TSR) in Unicorn 16-bit and compares it with tools/adlm.py.

What is run for real: the driver's load-song handler (AH=6), reset (AH=4), start/volume command (AH=0Ah), and its per-tick routine (AH=0, 0xA4E)
for N ticks, with every OPL2 register write (OUT to ports 0x388/0x389) recorded. The driver's own TSR start-up (vector hooks, card detection) is not run:
its data area is used as it sits in the file.
Checks (per song of every MUS.PAK, both releases and the museum one):
  1. event stream: every call of an event handler (hooked at its address) = (tick, track, op, arg) must equal the Python model's list;
  2. loop mode (AH=0Ah DX=0xA0): same, over a longer run, so the restart path is exercised;
  3. the OPL frequency writes (registers A0..A8, B0..B8) after each note event must equal the model of routine 0x843 (fnum table at CS:0x44B).
Usage: python3 -I re/tools/emu_adlib.py [TICKS]      (needs re/.venv for unicorn: re/.venv/bin/python re/tools/emu_adlib.py)
Skipped cases are counted and listed, nothing is swallowed.
"""
import os, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import adlm, pakdec
from voc import load_pak
from unicorn import Uc, UC_ARCH_X86, UC_MODE_16, UC_HOOK_INSN, UC_HOOK_CODE
from unicorn.x86_const import *

COM = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/ADLIBM.COM')
SEG = 0x2000; SONG = 0x4000
HANDLERS = {0x0a08: 0, 0x0a45: 1, 0x0a2b: 2, 0x0a4a: 3, 0x0a46: 4, 0x0a27: 5, 0x09f7: 6}   # event handler entry -> op
SENT = 0xFFF0


class Real:
    def __init__(self):
        self.uc = Uc(UC_ARCH_X86, UC_MODE_16); self.uc.mem_map(0, 0x100000)
        self.com = COM.read_bytes()
        self.uc.mem_write(SEG * 16 + 0x100, self.com)
        self.uc.mem_write(SEG * 16 + SENT, b'\xf4')
        self.writes = []; self.events = []; self.tick = 0; self.regsel = 0
        self.uc.hook_add(UC_HOOK_INSN, self._out, None, 1, 0, UC_X86_INS_OUT)
        self.uc.hook_add(UC_HOOK_INSN, self._in, None, 1, 0, UC_X86_INS_IN)
        for a in HANDLERS: self.uc.hook_add(UC_HOOK_CODE, self._ev, None, SEG * 16 + a, SEG * 16 + a)
        # the four values the TSR start-up stores (0xFFF at 0x1006/0x100B): voice table and music-track table pointers
        self.w16(0x706, 0x3ad); self.w16(0x708, SEG); self.w16(0x6f2, 0x258); self.w16(0x6f4, SEG)

    def w16(self, off, v): self.uc.mem_write(SEG * 16 + off, struct.pack('<H', v))
    def r16(self, off): return struct.unpack('<H', bytes(self.uc.mem_read(SEG * 16 + off, 2)))[0]

    def _out(self, uc, port, size, val, ud):
        if port == 0x388: self.regsel = val & 0xFF
        elif port == 0x389: self.writes.append((self.tick, self.regsel, val & 0xFF))

    def _in(self, uc, port, size, ud): return 0

    def _ev(self, uc, addr, size, ud):
        op = HANDLERS[addr - SEG * 16]
        bx = uc.reg_read(UC_X86_REG_BX); cx = uc.reg_read(UC_X86_REG_CX)
        idx, rem = divmod(bx - 0x258, 0x1f)
        if rem or not 0 <= idx < 11: return   # SFX-set records (0x103...) are not used here
        # delay is hooked at its RET (0xA45): [bx+0x10] now holds (third byte << 8 | arg) + tempo offset; the others at entry, where cl = arg
        arg = self.r16(bx + 0x10) if op == 1 else cx & 0xFF
        self.events.append((self.tick, idx, op, arg))

    def call(self, addr, **regs):
        uc = self.uc
        for r in ('AX', 'BX', 'CX', 'DX', 'SI', 'DI', 'BP'): uc.reg_write(getattr(__import__('unicorn.x86_const', fromlist=['x']), 'UC_X86_REG_' + r), regs.get(r, 0))
        for r in ('CS', 'DS', 'ES', 'SS'): uc.reg_write(getattr(__import__('unicorn.x86_const', fromlist=['x']), 'UC_X86_REG_' + r), SEG)
        uc.reg_write(UC_X86_REG_SP, 0xFF00)
        uc.mem_write(SEG * 16 + 0xFF00, struct.pack('<H', SENT))
        uc.emu_start(SEG * 16 + addr, SEG * 16 + SENT, count=2000000)

    # handler numbers from the dispatch table at CS:0xF03 (index = AH/2)
    def api(self, ah, **regs):
        tab = self.r16(0xF03 + ah)
        self.call(tab, AX=ah << 8, **regs)
        return self.uc.reg_read(UC_X86_REG_AX)


def load_song(real, data):
    real.uc.mem_write(SONG * 16, data)
    real.api(0x06, SI=0, DX=SONG)       # AH=6: song at ES:SI (ES = DX)
    real.api(0x04)                       # AH=4: reset the chip


def fnum_model(com, note, detune):
    """Routine 0x843: the table at CS:0x44B holds 12 row pointers (one per semitone); the row has one 16-bit word per detune index.
    A0 = low byte of the word, B0 = high byte + octave bits ((note & 0x70) >> 2) + key-on bit 0x20 unless the note has bit 7 set."""
    rd = lambda a: struct.unpack_from('<H', com, a - 0x100)[0]
    w = rd(rd(0x44b + 2 * (note & 0xF)) + 2 * detune)
    if os.environ.get('BREAK') == '1': w += 1       # self-test: a wrong model must be noticed
    return w & 0xFF, ((w >> 8) + ((note & 0x70) >> 2)) | (0 if note & 0x80 else 0x20)


def main():
    ticks = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    real = Real(); com = real.com
    paks = [('CD', '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW/MUS.PAK'), ('floppy', '/Users/gabriel/Desktop/ags/SHADOW/MUS.PAK'),
            ('museum', '/Users/gabriel/Desktop/ags/SHADOWCD/MUSEE/MUS.PAK')]
    total = ok_ev = bad_ev = ok_loop = bad_loop = ok_f = bad_f = ok_i = bad_i = inst_checked = 0; notes_checked = 0; skipped = []
    for label, p in paks:
        for i, name, typ, data in load_pak(p):
            total += 1
            for mode, flag, T in (('once', 0x80, ticks), ('loop', 0xA0, ticks * 2)):
                real.writes.clear(); real.events.clear(); real.tick = 0
                load_song(real, data)
                real.writes.clear()
                real.api(0x0A, CX=0, SI=0, DX=flag)                      # start all 11 tracks (+ loop flag for 0xA0)
                real.api(0x0A, CX=127, SI=0, DX=0x2000)                  # volume 127 as the game does
                for t in range(T):
                    real.tick = t; real.api(0x00)
                model = adlm.run_model(data, T, loop=(flag == 0xA0), tempo=1 if os.environ.get('BREAK') == '2' else 0)
                norm = lambda L: [(t, i, o, None if o == 0 else a) for (t, i, o, a) in L]   # the end event's arg byte is a stray fetch of the next track's first byte
                if norm(model) == norm(real.events):
                    if mode == 'once': ok_ev += 1
                    else: ok_loop += 1
                else:
                    if mode == 'once': bad_ev += 1
                    else: bad_loop += 1
                    n = next((k for k, (a, b) in enumerate(zip(norm(model), norm(real.events))) if a != b), min(len(model), len(real.events)))
                    print(f'  MISMATCH {label}[{i}] {mode}: first difference at event {n}: model {model[n:n+2]} real {real.events[n:n+2]} (lens {len(model)}/{len(real.events)})')
                if mode == 'once':
                    # frequency registers: for every note event the real driver must write A0/B0 for that voice with the modelled values
                    tracks = adlm.parse_song(data)['tracks']
                    last_det = {}; fine = True; seen = 0
                    by_tick = {}
                    for (t, r, v) in real.writes: by_tick.setdefault(t, []).append((r, v))
                    for (t, idx, op, arg) in model:
                        if op == 5: last_det[idx] = arg
                        if op == 2 and idx < 6:
                            a0, b0 = fnum_model(com, arg, last_det.get(idx, 0))
                            w = dict(by_tick.get(t, []))
                            seen += 1
                            if w.get(0xA0 + idx) != a0 or w.get(0xB0 + idx) != b0:
                                fine = False
                                if bad_f < 3: print(f'  freq mismatch {label}[{i}] tick {t} voice {idx}: model A0={a0:02x} B0={b0:02x}  real A0={w.get(0xA0+idx)} B0={w.get(0xB0+idx)}')
                                break
                    notes_checked += seen
                    # instrument registers: every instrument event on voices 0..5 must write the operator registers of that bank entry
                    # (13-byte entry: header, modulator 6 bytes, carrier 6 bytes; byte order level/KSL, reg 0x20, 0xC0 (modulator only), 0xE0, 0x60, 0x80)
                    bank = adlm.parse_song(data)['bank']; rd = lambda a: struct.unpack_from('<H', com, a - 0x100)[0]
                    ifine = True
                    for (t, idx, op, arg) in model:
                        if op == 3 and idx < 6 and arg < 5:
                            ins = data[bank + 13 * arg: bank + 13 * arg + 13]
                            modoff, caroff = rd(0x41d + 2 * idx) & 0xFF, rd(0x41d + 2 * idx) >> 8
                            exp = {0xC0 + idx: ins[3], 0x20 + modoff: ins[2], 0xE0 + modoff: ins[4], 0x60 + modoff: ins[5], 0x80 + modoff: ins[6],
                                   0x20 + caroff: ins[8], 0xE0 + caroff: ins[10], 0x60 + caroff: ins[11], 0x80 + caroff: ins[12]}
                            w = dict(by_tick.get(t, []))
                            inst_checked += 1
                            if any(w.get(r) != v for r, v in exp.items()):
                                ifine = False
                                if bad_i < 3: print(f'  instrument mismatch {label}[{i}] tick {t} voice {idx} inst {arg}: expected {{ {", ".join(f"{r:02x}:{v:02x}" for r, v in exp.items() if w.get(r) != v)} }} real {{ {", ".join(f"{r:02x}:{w.get(r)}" for r, v in exp.items() if w.get(r) != v)} }}')
                                break
                    if ifine: ok_i += 1
                    else: bad_i += 1
                    if fine: ok_f += 1
                    else: bad_f += 1
    # the 'is music playing?' query the game uses before starting a new song (1d54:006e): AH=0Ah, CX=0, SI=0, DX=0x10 -> DX:AX = -1 when no track runs
    q = lambda: (lambda ax: ax)(real.api(0x0A, CX=0, SI=0, DX=0x10)) & 0xFFFF
    qdx = lambda: real.uc.reg_read(UC_X86_REG_DX)
    qok = qbad = 0
    for label, p in paks:
        for i, name, typ, data in load_pak(p):
            load_song(real, data)
            a0 = q(); d0 = qdx()
            real.api(0x0A, CX=0, SI=0, DX=0x80)
            for t in range(5): real.tick = t; real.api(0x00)
            a1 = q(); d1 = qdx()
            real.api(0x0A, CX=0, SI=0, DX=0x40)                      # the 'stop music' command 1d54:002c sends
            a2 = q(); d2 = qdx()
            good = (a0, d0) == (0xFFFF, 0xFFFF) and (a1, d1) != (0xFFFF, 0xFFFF) and (a2, d2) == (0xFFFF, 0xFFFF)
            qok += good; qbad += (not good)
            if not good: print(f'  query mismatch {label}[{i}]: loaded {(a0, d0)} playing {(a1, d1)} stopped {(a2, d2)}')
    print(f'is-playing query (-1:-1 when stopped, otherwise a note count): {qok} ok / {qbad} bad')
    print(f'songs {total}: event streams once {ok_ev} ok / {bad_ev} bad; loop mode {ok_loop} ok / {bad_loop} bad; note->A0/B0 registers (voices 0-5) {ok_f} ok / {bad_f} bad ({notes_checked} notes checked); instrument registers {ok_i} ok / {bad_i} bad ({inst_checked} instrument events checked); skipped {skipped}')


if __name__ == '__main__':
    main()

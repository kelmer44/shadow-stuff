#!/usr/bin/env python3
"""Model of the ADLM music format and of the ADLIBM.COM sequencer, written from reading the driver (see re/contracts/sound.md).

Song file (an entry of MUS.PAK after unpacking):
  +0   'ADLM'
  +4   u32 0
  +8   11 x u32 track offsets (0 = track unused), one per OPL voice slot 0..10
  +0x34 u32 offset of the instrument bank (always 0x3E in the game files)
  +0x38 u32 offset of a sound-effect bank for AH=8 (0 in every game file)
  +0x3C u8  value kept for OPL register 0xBD (rhythm/depth bits)
  +0x3D u8  0 = percussion mode (6 melodic voices + 5 drums), non-zero = 9 melodic voices
  bank: 13-byte instruments (1 header byte + modulator 6 bytes + carrier 6 bytes), see instrument_regs()
Track: a stream of events. Each event is 2 bytes: op, arg. op bit 7 = 'stop processing this track until the next tick';
op & 0x7F: 0 end (loop if flag 0x20, otherwise stop), 1 delay (arg + next byte * 256 ticks, +tempo offset), 2 note, 3 instrument number,
4 attenuation, 5 detune row, 6 callback to the game (far pointer at ADLIBM CS:0x6EA), 7..9 nothing.
Delay event is 3 bytes long (op, lo, hi). The end event is a single byte: the driver fetches a 16-bit word per event, so after op 0 it has read one byte of the next track, unused.
"""
import struct


def parse_song(d):
    if d[:4] != b'ADLM': raise ValueError('bad magic')
    tr = list(struct.unpack_from('<11I', d, 8))
    bank = struct.unpack_from('<I', d, 0x34)[0]
    return {'tracks': tr, 'bank': bank, 'sfx': struct.unpack_from('<I', d, 0x38)[0], 'bd': d[0x3C], 'melodic': d[0x3D]}


def decode_track(d, start, limit=None):
    """List of (op, arg, extra) up to and including the first end event (op & 0x7F == 0). Raises on running off the data."""
    ev = []; o = start
    while True:
        if o + 1 > len(d): raise ValueError('track runs off the file')
        op = d[o]
        if op & 0x7F == 0:                      # the end event is ONE byte (0x80 in every game track); the driver's 16-bit fetch reads one byte more, never used
            ev.append((op, None, None)); return ev, o + 1
        if o + 2 > len(d): raise ValueError('track runs off the file')
        arg = d[o + 1]; o += 2; extra = None
        if op & 0x7F == 1:
            extra = d[o]; o += 1
        ev.append((op, arg, extra))
        if op & 0x7F == 0: return ev, o


class Track:
    """One music track as the tick routine 0x979 treats it (flags: 0x40 stopped, 0x20 loop at end, 2 restart pending)."""
    def __init__(self, d, start, tempo=0):
        self.d = d; self.start = start; self.ptr = start; self.flags = 0x40; self.dc = 0; self.rl = 0; self.tempo = tempo
        self.notes = 0; self.note = 0; self.inst = 0; self.atten = 0; self.detune = 0

    def play(self, loop=False):
        # AH=0Ah, DX=0x80 (start) sets flags to 0x40 then 2; DX=0x20 adds the loop flag
        self.flags = 2 | (0x20 if loop else 0)

    def tick(self, log, t, idx):
        if self.flags & 0x40: return
        if self.flags & 2:
            self.ptr = self.start; self.flags &= ~2; self.notes = 0
        else:
            self.dc = (self.dc - 1) & 0xFFFF
            if self.dc != 0: return
            self.dc = self.rl
        while True:
            op = self.d[self.ptr]; arg = self.d[self.ptr + 1] if self.ptr + 1 < len(self.d) else 0; self.ptr += 2
            k = op & 0x7F
            if k == 0:
                self.flags |= 2
                if not self.flags & 0x20: self.flags |= 0x40
                log.append((t, idx, 0, arg))
            elif k == 1:
                hi = self.d[self.ptr]; self.ptr += 1
                self.rl = self.dc = ((hi << 8 | arg) + self.tempo) & 0xFFFF
                log.append((t, idx, 1, arg | hi << 8))
            elif k == 2: self.notes += 1; self.note = arg; log.append((t, idx, 2, arg))
            elif k == 3: self.inst = arg; log.append((t, idx, 3, arg))
            elif k == 4: self.atten = arg; log.append((t, idx, 4, arg))
            elif k == 5: self.detune = arg; log.append((t, idx, 5, arg))
            elif k == 6: log.append((t, idx, 6, arg))
            else: log.append((t, idx, k, arg))
            if op & 0x80: return


def run_model(d, ticks, loop=False, tempo=0):
    song = parse_song(d)
    trs = [Track(d, o, tempo) if o else None for o in song['tracks']]
    for t in trs:
        if t: t.play(loop)
    log = []
    for t in range(ticks):
        for i, tr in enumerate(trs):
            if tr: tr.tick(log, t, i)
    return log

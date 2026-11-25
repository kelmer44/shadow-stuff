# Sound and music: drivers, wrappers and data formats   (read and run 24 Nov 2026; real mode, CD release)

**Short version.** SHADOW.EXE contains no sound code. It talks to **two external driver programs (TSRs)** through software interrupts:
**INT F0h = music** (`ADLIBM.COM`, an AdLib/OPL2 *sequencer*: it plays the song files itself) and **INT F1h = digital samples** (one of `DRV_BZ/SS/SB/SBD/SMP/LP/LP1/LP2/VM.COM`, which play Creative Voice data). The game only finds the driver by a signature, loads data into memory and sends commands. The game itself **ticks the music driver 60 times a second** from its own timer interrupt. The driver programs are started *before* the game (by something outside SHADOW.EXE); SHADOW.EXE never executes them.

Evidence level for each claim is in square brackets: **[run]** = the original code ran in Unicorn and was compared; **[read]** = from the assembly only; **[data]** = verified on every game file.

## 1. How the game finds and talks to the drivers

* A driver installs itself on an interrupt vector (ADLIBM on 0xF0, the sample drivers on 0xF1: `ES:[0x3C0]` / `ES:[0x3C4]` in the vector table) and points it at a small block whose bytes at +2..+5 are the ASCII signature `IFGM` ("IF" 0x4649, "GM" 0x4D47). The next bytes are the driver name ("IFGM ADLIB", "IFGM BUZZER", "IFGM BLASTER", "IFGM NON DMA BLASTER", "IFGM SMASTER+", "IFGM SSOURCE", "IFGM VMASTER", "IFGM DAC") [read, all 10 files]. A driver run a second time sees the signature and exits with code 0xFF (already installed) [read].
* The game checks the signature itself: music `234f:00b3`, samples `1fb1:0000`. The result is kept in **CS:[0] of module 234f** (music present, byte) and **DS:4664** (samples present, word = the driver's answer to AH=0). Every wrapper first tests its flag and, if the driver is absent, **does nothing and returns 0** (samples) or **DX:AX = FFFF:FFFF** (music) [run: wrappers with the flag cleared record no INT].
* **Calling convention of a driver call:** `AH` = function number, always **even**; the driver's dispatcher does `xor bx,bx; mov bl,ah; call [bx+table]`, so AH is a byte offset into a table of 16-bit handler pointers (function number = AH/2). Parameters in `CX`, `DX`, `SI`, `ES:SI`; result in `AX` (and `DX`). All registers except AX/DX preserved [read, ADLIBM 0xF2F, DRV_BZ 0x36C].
* At exit `2307:0002` (called from `15d7:0034`) checks both signatures and sends **INT F0h AX=0E00h** (music unload) and **INT F1h AX=0200h** (sample driver unload: both restore the vectors and free the TSR's memory) [read].

## 2. Music driver (INT F0h, ADLIBM.COM): function table

Handler table at CS:0xF03 in the file (14 entries, AH = 0x00..0x1A) [read; table dumped from the file]:

| AH | handler | what it does [read unless stated] | game wrapper |
|---|---|---|---|
| 00h | 0xA4E | **tick**: advance every track by one step (60 Hz) and update the chip [run] | tick hook `234f:0108` (not a ledger function: `push ax,dx; xor ax,ax; int F0h; pop; retf`) |
| 02h | 0xE7E | reset all 11 tracks (stopped), reset the chip | `234f:00b3` right after detection |
| 04h | 0x8FE | **reset the OPL chip** (registers 0xBD, 0x08, all voices off, default drum frequencies) and **clear the melodic-mode flag CS:[0x711]** [run] | after every song load; `234f:0111` at shutdown |
| 06h | 0xD9D | **load a song**: ES:SI = song file (DX = segment); sets the 11 track start pointers from the file header, the instrument bank pointer and the mode bytes (see section 4) [run] | `234f:019a` (then AH=4) |
| 08h | 0xE1D | load a sound-effect bank (file at ES:SI, bank pointer at +[0xA]); marks all SFX tracks stopped | `234f:0170` (never called by the game's code I found) |
| 0Ah | 0xBCA | **command to the 11 music tracks**: `CX` = value, `SI` = track mask (0 = all 11), `DX` = flags (table below); returns `DX:AX` | `234f:0005` |
| 0Ch | 0xCC6 | same command on the 11 **SFX tracks** (record set at CS:0x103); with flag 0x80 it starts SFX number CX from the loaded SFX bank | `234f:0033`, `234f:0061` |
| 0Eh | 0xE56 | unload (restore vector 0xF0, free memory) | `2307:0002` |
| 10h | 0xE4F | identification: returns `AX=0x414D ('MA')`, `DX=1` | `234f:00b3` (result unused) |
| 12h | 0xBC4 | returns `DX:AX` = address of the **callback pointer** CS:0x6EA (op 6 events call it) | none |
| 14h | 0xBBE | set the OPL base port (CS:0x41B, default 0x388) | none |
| 16h | 0xEA1 | direct note on a voice (internal call 0x7B4) | none |
| 18h | 0xECD | write an instrument/level to a voice | none |
| 1Ah | 0xEA9 | select melodic table 0x41D and set the melodic flag CS:[0x711] = CL | none (see the finding in 2.3) |

### 2.1 AH=0Ah command flags (DX), per selected track [read; the ones the game uses are in bold and were run]
| flag | effect |
|---|---|
| 0x100 | CX=0: disable the whole driver (tick does nothing, chip reset); CX!=0: enable |
| 0x400 | tempo offset: track field +0x13 = CX (added to every delay) |
| **0x40** | stop the track (sets flag 0x40) |
| **0x80** | **start**: flags = 0x40, volume = target = 0x7F, attenuation 0, voice reset, then flags = 2 (restart pending) |
| 0x20 | set the **loop** flag (the track restarts at its end instead of stopping); the game sends 0xA0 = start + loop only in the unreferenced twin `1d54:0153` |
| **0x2000** | set the track volume (current and target) = CX & 0x7F, unless flag 0x10 is also set |
| 0x8000 | set the **fade target** volume = CX & 0x7F |
| 0x1000 | fade speed (ticks per volume step) = CX |
| **0x10** | **query**: result `SI` = the highest note counter among tracks that are not stopped, or **-1 when every track is stopped** (returned as DX:AX = FFFF:FFFF, so the game tests both words) |
| 0x200 | return the callback-pointer address instead of the count |

The volume moves one step toward the target every `fade speed + 1` ticks (0x979..0x9B7); the effective OPL output level of an operator is `0x3F - ((level & 0x3F) * volume * 2 + 0x7F) / 0xFE` (with the KSL bits kept) [read; the same formula is in comet].

### 2.2 The tick and the song event stream [run, compared with `tools/adlm.py`; see section 4]
60 times per second the game's timer hook calls AH=0. For every track (11 of them) the driver executes the event handlers below. `emu_adlib.py` hooks each handler of the real driver and the Python model reproduces **every event (tick, track, op, argument) of all 24 songs of the three MUS.PAK files, for 4,000 ticks played once and for 8,000 ticks in loop mode**: 24/24 and 24/24.

### 2.3 Finding: what the game's call sequence does to voices 6, 7, 8 of melodic songs  *(not observed in the running original)*
The driver has two modes, selected by the song's byte +0x3D: melodic (9 voices) or percussion (6 melodic voices + 5 drum voices on hardware voices 6..8 plus 9, 10 via the BD register). `AH=6` stores the song's mode in CS:[0x711] (non-zero = melodic), **but `AH=4`, which the game's load wrapper `234f:019a` always sends right after, clears CS:[0x711] to 0** (checked in the emulator: 01 after AH=6, 00 after AH=4). With the flag at 0 the note routine 0x7B4 sends hardware voices 6, 7, 8 down the *drum path* (key-off frequency write, then a bit of the BD register). The game never sends AH=0x1A (which would set the flag again). **Run exactly as the game does, in all 13 melodic songs no key-on write is ever made for hardware voices 6, 7, 8** (0 of 3,000 ticks, voices 0..5 get 11 to 250 each) and the BD register never gets the rhythm-enable bit 0x20; in the two percussion songs (MUS.PAK 3 and 11) BD gets 0x20.. as expected. So the three tracks in slots 6..8 of most melodic songs are **silent in the original, if nothing outside this reading changes the picture** (a driver call I did not see, or a different driver version). To confirm: record the OPL writes of the real game under DOSBox-X (section 2.4: the first capture did not reach a moment where those voices play). `comet` plays them as melodic voices (section 6).

### 2.4 Observation in the running original (DOSBox-X OPL capture, 24 Nov, recorded by the user; `captures/sound/out/shadow_000.dro`, `tools/dro_compare.py`)
The capture (13.7 s of the intro, started 7.67 s into the song) is `MUS.PAK` entry 8 (`ISHAD9B`): its 20 note-on writes (voice, B0 value) coincide with the real driver run in Unicorn (the same song, the game's call sequence), **20 of 20, largest time difference 1 ms**. This confirms, in the running game: the song/entry, the event handling, the frequency table, and the **tempo of 60.0011 ticks per second** (a wrong rate would drift: 1 ms over 13 s is under 0.01 %). **On its own it did not decide the silent voices 6..8 (the third capture below did):** in this song slots 6, 7, 8 first play at 61.0 s and 66.7 s, outside the window; only voices 0, 1, 3 keyed on (as in the driver run). The capture's start-of-file register dump shows B6..B8 without key-on, consistent but no proof. **A new capture is needed**: the same intro music from the start for about 80 s (or ask for a song whose slots 6..8 play early: CD entries 2, 4, 6, 9 start them at 0 s). The audio WAV (a different recording) was not analysed. **Second capture** (`shadow_001.dro`, first interactive scene, 43.0 s): the same song (entry 8), song position 7.67 s again, **62 of 62 key-ons match within 40 ms**, only voices 0, 1, 3, 4 key on, in the driver run as well; still before voices 6..8 start (61 s), so it settles nothing new about them (the other songs match 1 to 11 of 62).

**Third capture (`shadow_002.dro`, 87.6 s of the first interactive scene) settles it: the finding is CONFIRMED in the running original.** Aligned in 5 s windows against every CD song run through the real driver (all 450 key-ons match the driver run, windows of 5 s with 10 to 51 key-ons each matched 100 %, or 95 % in two windows spanning an alignment jump): the first ~40 s are the **end of `ISHADOW1` (entry 0)** (song position 220.7 s of 259 s), then a **new song, `ISHADOW2` (entry 1)** starts at capture time ~39 s (offset -39.27 s). In those windows the song data requests **notes on slots 6..8 about 10 to 15 times per 5 s** (about 600 in total over the 87 s), yet **the capture contains no key-on write for hardware voices 6, 7, 8 at all (0 of 450 key-ons are on voices 6-8)**, and the BD register is written with the drum bits only (values 0x00, 0x04, 0x08, 0x0C, 0x10, 0x14, never 0x20 = rhythm enable), 405 writes to B6..B8 are all key-off pitch settings (0x00, 0x01, 0x0A, 0x0D, 0x0E, 0x11, 0x12, 0x15): exactly the signature of the drum path running in melodic songs that the driver run predicted (section 2.3). **So in the original the tracks in slots 6..8 of melodic songs are silent.** (Capture tool: `tools/dro_compare.py`, which also prints this summary; the song change and the alignment jumps in the second half are from my window analysis, not from the tool's single offset.) The user also reports the DOSBox-X output sounds "a bit distorted"; the WAV files show no clipping (peak 31,354 / 27,686 of 32,767, 0 clipped samples), so it is not output overload: possible causes are the OPL emulator used (compat) or the instruments themselves; not investigated.

**Decision (user, 25 Nov): the engine is FAITHFUL**: music reproduces the driver exactly, so hardware voices 6..8 of melodic songs stay silent (the AH=6/AH=4 sequence clears the melodic flag as in the original). An optional 'complete' switch (play them as melodic voices, as `comet` does) may be added later but is off by default. Implementation note for the engine: port the driver's per-voice drum path rather than special-casing the three voices, and test against `tools/emu_adlib.py` / `adlm.py`.

## 3. Game side of the music

| addr | name | what |
|---|---|---|
| `234f:00b3` | `inferred_music_driver_init` | reads the vector F0h; if the block has the `IFGM` signature sets CS:[0]=1, registers the tick hook `234f:0108` with `236a:016f` (list B of the timer module), AH=2 then AH=0x10 [read] |
| `234f:0111` | `inferred_music_driver_shutdown` | removes the hook (`236a:01c0`), AH=4 |
| `234f:0005` | `inferred_music_command` | `(cx, si, dx)` -> AH=0Ah, returns the driver's DX:AX [run] |
| `234f:0033` | `inferred_music_sfx_command` | `(cx, si, dx)` -> AH=0Ch [run] |
| `234f:0061` | `inferred_music_sfx_start` | `(n, _, _)`: looks up SFX n in the bank pointed to by CS:[1..4] (offset table at bank+[+0x0E]), for each of its 11 flag bits sends AH=0Ch DX=0x4D2 with that track's byte [read] |
| `234f:0170` | `inferred_music_load_sfx_bank` | `(_, off, seg)` -> stores the pointer in CS:[1..4], AH=8 [run] |
| `234f:019a` | `inferred_music_load_song` | `(_, off, seg)` -> AH=6 (ES:SI, DX=seg) then AH=4 [run] |
| `1d54:000f` | `inferred_music_set_volume` | `(v)`: DS:2E0E = v; command (v, 0, 0x2000) [run] |
| `1d54:002c` | `inferred_music_stop` | command (0, 0, 0x40) [run] |
| `1d54:006e` | `inferred_music_play` | `(n)`: **only if nothing is playing** (query 0x10 returns -1:-1): stop, load `MUS.PAK` entry n (name pointer DS:423E, buffer DS:421E, 13,000 bytes allocated at start-up by `168f:0ccd`), on failure the 'insert disc' path `168f:0263(9,0)`; then DS:2E0C = n, load song, start all (0, 0, 0x80), set the volume (DS:2E0E, 0, 0x2000) [read; the query and the commands run] |
| `1d54:0103` | `inferred_music_jingle` | `(n)`: if volume DS:2E0E > 50: volume 50 now and fade target = old volume (a duck-and-recover); then stop all SFX (`0061(0,..)`) and start SFX n. Script opcode 0x2E [read] |
| `1d54:0153` | `inferred_music_jingle_loop` | the same with flag 0xA0 in the (unused) third argument; no callers [read] |

**Script opcodes** (interpreter table, handler addresses from `tools/dump_opcodes.py`): `0x4D` = `18dd:084e` play music N (one byte; **0xFF stops** with `1d54:002c`), `0x4E` = `18dd:0879` music volume (one byte), `0x2E` = `18dd:0718` jingle N.
Music files: `MUS.PAK` entries (15 on the CD: `ISHADOW1.ADD` .. `ISHAD12C.ADD`; floppy 7, museum disc 2). DS:2E0E (music volume) and DS:2E10 (digital-sound enable, also 127) start at 127 in the data.

## 4. Song file format (`.ADD`, entries of MUS.PAK) [data: 195 tracks, 24 songs, all three PAKs; driver run for events and registers]
```
+0x00  'ADLM'
+0x04  u32 0
+0x08  11 x u32  track start offsets (0 = slot unused); slot k plays on hardware voice k
+0x34  u32  offset of the instrument bank (0x3E in every file)
+0x38  u32  offset of an SFX bank for AH=8 (0 in every file)
+0x3C  u8   value for OPL register 0xBD (0 in every file; the driver ORs 0x20 for percussion songs)
+0x3D  u8   1 = melodic song, 0 = percussion song (MUS.PAK entries 3 and 11, the ones with a track in slot 10)
+0x3E  bank: n x 13-byte instruments, n = (first track offset - 0x3E) / 13 (1..12), then the tracks back to back, the last ends at the end of the file
```
**Instrument (13 bytes)** [run: registers match on 110 instrument events]: byte 0 unused/header; then modulator 6 bytes and carrier 6 bytes, each `level|KSL, reg 0x20, reg 0xC0 (feedback: written for the modulator only), reg 0xE0, reg 0x60, reg 0x80`. Operator offsets per voice come from the driver's table (`CS:0x41D`, melodic): voice 0 = (0, 3), 1 = (1, 4), 2 = (2, 5), 3 = (8, 0xB), 4 = (9, 0xC), 5 = (0xA, 0xD), 6 = (0x10, 0x13), 7 = (0x11, 0x14), 8 = (0x12, 0x15).
**Track**: events; every event begins with `op` (bit 7 = "stop reading events until the next tick") and `arg`:
| op | meaning | length |
|---|---|---|
| 0 | **end** (always written 0x80: the last byte of the track; with the loop flag the track restarts, otherwise it stops) | **1 byte** (the driver's 16-bit fetch reads one byte of the next track, unused) |
| 1 | **delay**: wait `arg + 256*next byte` ticks (60 Hz) (+ tempo offset); the delay is also the reload value for the following events: a note event with bit 7 set and no new delay waits the same time again | 3 bytes (always written 0x81) |
| 2 | **note**: `arg` bit 7 = key off, bits 4-6 octave 0..7, bits 0-3 semitone 0..11; frequency word = `CS:0x44B` row pointer for the semitone, indexed by the detune row; A0 = low byte, B0 = high byte + (octave*4) + 0x20 key-on | 2 |
| 3 | **instrument** number (index into the bank) | 2 |
| 4 | **attenuation** (subtracted from the volume) | 2 |
| 5 | **detune row** (index into the frequency table row, 0..24) | 2 |
| 6 | callback to the game via the pointer at CS:0x6EA (unused by the game and by all data) | 2 |
| 7-9 | nothing | 2 |
Histogram over all files: ops 0, 1, 2, 3, 4, 5 only (195 end, 14,737 delay, 32,666 note, 282 instrument, 371 attenuation, 192 detune). **All 11 tracks of a song have the same length** (sum of the delays): the 15 CD songs last 26 s .. 259 s (MUS.PAK entries 0 and 8 are the longest: 259 s, 181 s). The songs are never longer than the 13,000-byte buffer (largest 12,082).
Copies and differences: CD entries 10 and 12 (`ISHAD12`, `12B`) are byte-identical, 14 (`12C`, same size) differs in a few bytes; of the 7 floppy songs, 6 equal CD entries (floppy 0, 1, 2, 3, 6 = CD 0, 1, 2, 3, 6; floppy 5 = CD 13) and floppy entry 4 (`ISHAD5.ADD`, 2,216 bytes) has no CD counterpart (CD entry 4 is 1,090 bytes).

**Verified by running the real driver (`tools/emu_adlib.py`, 24 songs, ticks as above):** event streams equal the model (once and loop); for every note on hardware voices 0..5 (11,465 notes) registers A0/B0 equal the model; for every instrument event on voices 0..5 the nine operator registers equal the bank bytes; the 'is anything playing' query is -1:-1 when loaded, a count when playing, -1:-1 after the stop command (24/24). `BREAK=1` (wrong frequency) and `BREAK=2` (tempo offset) make it fail, so the test does notice. **Not covered:** hardware voices 6..10 (drum path), the level registers 0x40+ (the formula is read, and equals comet's), the volume fade, `AH=0x0C` SFX tracks and banks (no data uses them), the OPL timing waits.

## 5. Digital sound (INT F1h) and the `SMP.PAK` samples

| AH | what (BZ/SB/SS.. drivers, same table layout: 9 entries) [read] | game wrapper |
|---|---|---|
| 00h | attach: initialise, hook the driver's IRQ/timer vector, return AX=1 (stored in DS:4664) | `1fb1:0000` (`inferred_sample_driver_detect`, caller `168f:0ccd`) |
| 02h | unload the TSR | `2307:0002` |
| 04h | detach: stop and restore the hooked vector | `1fb1:006e` (at exit, `168f:0263`) |
| 06h | **play**: ES:SI = a complete Creative Voice file in memory, CX = repeat count, returns AX | `1fb1:0036` (once, CX=1), `1fb1:0052` (CX = count) [run] |
| 08h | **stop** the sample | `1fb1:007c` [run] |
| 0Ah | set a driver option (CL stored: BZ CS:[0x158], SB CS:[0x152]) | none |
| 0Ch | (BZ: current sample byte, SB: returns 0) | none |
| 0Eh | **is a sample playing?** returns the playing flag | `1fb1:00b5` [run] |
| 10h | returns DX:AX = far pointer to the driver's status block | none |
The play call hands over **the whole VOC image**: the driver itself reads the header (`+0x14` = header size, block type at that offset must be 1, block size, rate divisor, codec byte 0 = 8-bit unsigned PCM). `emu_voc_driver.py` runs the **real BZ play routine** over every SMP.PAK sample of both releases (124 samples x 2 repeat counts = 248 runs): the data pointer it derives is header+6, its remaining-sample counter equals `block size - 3 = data bytes - 1`, the repeat counter equals CX and the rate byte equals `rate*256 // 0x469E` (248/248 equal to my parser). DRV_SB's AH=6 reads the same header fields (size from `[si+1..3]`, codec from `[si+5]` through a translation table, DMA setup) [read].
**Samples** (`tools/voc.py`, `python3 -I re/tools/voc.py test <dir>...`) [data]: every entry of `SMP.PAK` is a standard **Creative Voice File**: 26-byte header (`Creative Voice File\x1A`, size 0x1A, version 0x010A, check 0x1129), **one** block type 1 (8-bit unsigned PCM, codec 0), then the type-0 terminator; no other block type occurs. CD 94 entries (92 packed, 2 stored), floppy 30 (27 packed, 3 stored), museum 1: **0 exceptions**. Rates: 8,000 Hz in 83 of the 94 CD entries (26 of 30 floppy), the others 4,587, 4,901, 5,025, 6,329, 7,194, 7,299, 8,403, 11,904, 12,048 (x2), 15,384 Hz. The longest sample is 63,685 bytes (so a sample always fits one 64 KB block, which is the size of the shared buffer). WAV conversions of the 94 CD samples are in `re/renders/audio/cd/` (ignored by git).
**Playing a sample (script opcodes)** [read]: `0x63` = `18dd:0737` (one byte N): N = 0xFF -> stop (`1fb1:007c`, DS:420C = FFFF); otherwise **only if nothing plays** (`1fb1:00b5` == 0) **and DS:4626 == 0**: load `SMP.PAK` entry N into the shared buffer (EMS page frame, far pointer DS:5E7E) unless DS:420C == N already, and **only if DS:2E10 != 0** (digital sound enabled) set DS:4366 = 1 and play once. `0x64` = `18dd:07c9` (bytes N, count): the same with the repeat count in CX (`1fb1:0052`); there is no stop value. The puzzle plays entry 0x4B the same way (contracts/14ce_puzzle.md). Other callers of the play wrapper: `1062:0587` (a buffer DS:5E92, probably the intro), `112a:0569`, `112a:38f4`, `1b34:1143`, `1f04:0204` (SMP.PAK entry loaded into DS:5E92/DS:5E94) [read, callers only].

## 6. The 60 Hz timer (what ticks the music) [read; the rate from the data]
`236a:004b` (`inferred_timer_install`, caller `2569:0003`) measures the display (port 0x3DA) and installs **INT 08h** (`236a:00DE` is the ISR: increments DS:0190 each interrupt, then calls up to **six hooks** from a table at CS:0x16.. unless DS:5A1C is non-zero (a pause flag), then the far hook `[DS:59AC]` (value in the image: `236a:0030`, a bare `retf`), and chains to the old BIOS handler on every 4th interrupt). The PIT is programmed in mode 3 with the divisor **DS:59AA = 0x4DAE** (a constant in the image) = **60.0011 Hz**. The music tick hook is added to this table with `236a:016f`; the mouse code uses `236a:0158` (same table). `230e:0004(0x3C)` installs another INT 08h on top that copies the frame counter DS:5A1E to DS:59A6 every `DS:59A8` interrupts (a frames-per-second counter, not sound).
**Consequence: the music tempo base is 60.0011 ticks per second**; a delay of 70 (`81 46 00`) is 1.17 s. (The same constant gives the game's tick rate, see SUBSYSTEMS.md: this replaces the earlier "if the timer runs at 60 Hz" caveat for the static value; not observed in DOSBox-X.)

## 7. Start-up, configuration, the insert-disc handler (reading results)
* `1062:01c2` (called from `1062:09d4` main) is **start-up checks**, not a sound loader: a memory-size check (a value from `15ef:0125` compared with 0x7A120 = 500,000) and the EMS check (`2238:0039`, `15ef:011b`), each with a language-specific message chosen by the language index DS:0564 (e.g. "Hallado driver EMS pero NOEMS especifica", "Trovato driver di EMS, ma NOEMS specific"), an existence test for **`C:\INFOGRAM\SHADOW.CD\SHADO_CD.CFG`** (`1f9e:000b` returns 0 -> message and exit), then `234f:00b3` (music driver) and `230e:0004(60)`. **It never reads the file's contents.** `SHADO_CD.CFG` (88 bytes: `"100"`, bytes 01 04 03 06 00, the path `\SHADO_CD\FILES`, `SHADOW`) is written by `INSTALL.EXE` (`INSTALL.OPT` names it) and is probably read by the batch/launcher that loads the driver TSRs. **The game does not choose the sound card and never executes a driver program**: the strings `drv_bz.com`.. `adlibm.com`.. and the card names ("Sound Blaster", "Sound Master II", "Voice Master" ...) at DS:0x2BEB.. (the card/driver table, with eight flag words before it) belong to the setup tables inside SHADOW.EXE; I found no code that uses them (open).
* `1dbc:0490` (`inferred_insert_disc_handler`) is the **critical-error / file-open-failure handler** installed at DS:59F8 (`1062:05ef`, `112a:0716`, `168f:0ccd` set or clear it; `2315:0031` calls it). First call (DS:461E == 0): set 461E = 1, `2216:01b4` (MSCDEX via INT 2Fh, checks the disc: DS:512A = 0x0D, DS:512C = 0x85), DS:4280 = 0xFF, return 1. Second call: clear 461E, save and restore the work-screen pointers, draw a message box (`1dbc:008d`, two strings via `2529:0014`, one from the argument), loop in the input handler `1dbc:0174` until a key. Not sound; read only.
* `MUS0.SAV` (museum disc) and `INIT.SAV` (game) are **not music**: 3,966-byte save-game images (header `NED\0INIT\0VOICE\0`...). `MUS0.SAV` has the same size and layout but different contents (the museum's start state). Open: what exactly the museum disc stores (not needed for sound).

## 8. Comparison with `comet` (reference only, done last)  — see the Step in the guide
Agrees: the driver is transcribed almost literally (`music.cpp` has the same 11-track records, the same event cases 0..9, `fadeMusic` = the AH=0Ah handler with the same flag values, the same instrument byte order (C0 <- byte 2, 60 <- 4, 80 <- 5, 20 <- 1, E0 <- 3, level from byte 0/1), the same output-level formula, `playMusic` = `1d54:006e` including the "only when the query returns -1" test, volume 0x7F at start, loop flag 0x20, the 13-byte bank, the track pointer table at +8, bank offset at +0x34, delay arithmetic `(arg + 256*next) + var13`). `playSample` follows the script opcodes 0x63/0x64 (stop at 0xFF, load when the index changes, loop count) and decodes the VOC as a ScummVM stream.
Differences (**findings, to resolve with the original**): (1) **tick rate**: comet advances the song every `1500/4` output *samples* of the mixer (about 59 Hz only at 22,050 Hz; the number depends on the mixer rate), the original 60.0011 Hz; (2) **melodic songs**: comet keeps the song's melodic flag (all 9 voices sound), the original's call sequence clears it (section 2.3: voices 6..8 silent): faithful behaviour is a decision for the user, the evidence is in section 2.3; (3) comet's volume-fade branch is `exit(1)` (unimplemented, the original fades) and the `0x2000`, `0x20`, `0x1000`, `0x100` command flags are `exit(1)` too; the game uses 0x2000 (set volume) after every song start; (4) comet masks the BD byte with 0xC0 (no difference with the data: all zero); (5) the sample gate: the original also tests DS:4626 and the enable word DS:2E10, comet has the speech flag and the mixer handle instead; (6) comet leaves the puzzle sample as a TODO (original: entry 0x4B, `1fb1:0036`).

## 9. Not done / open
* Observed in DOSBox-X (section 2.4): the 60 Hz tempo, three songs' notes on voices 0..5, and the silence of voices 6..8 in melodic songs. Not yet observed: the sound card selection and the digital samples.
* The sample drivers other than BZ were read, not run; the SB DMA path (timing, the time-constant translation table at CS:0x159) was not run.
* `234f:0061`/SFX banks, AH=0Ch tracks, `1d54:0103` effect: read only (no data in MUS.PAK uses the SFX bank offset +0x38: it is 0 everywhere).
* What starts the driver programs (a launcher outside SHADOW.EXE) and how `SHADO_CD.CFG` selects them: the CD batch/launcher is not in the files I was given besides `INSTALL.EXE`.
* The data at DS:0x2BEB.. (card and driver names) has no reader in the code I found.
* The `0x97` interrupt vector read by the video init (`2546:0006`) is **not** the sound driver (F0h/F1h are): it points at a different structure (its +9, +0xA, +0x16 fields set DS:5A20, DS:5A12); its owner is still unknown.

Tools: `tools/voc.py`, `tools/adlm.py` (model), `tools/emu_adlib.py` (real ADLIBM.COM vs model), `tools/emu_voc_driver.py` (real DRV_BZ.COM play routine vs the VOC parser), `tools/emu_sound_api.py` (the game's wrappers with an INT hook).

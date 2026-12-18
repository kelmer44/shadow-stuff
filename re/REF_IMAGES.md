# Two reference disc images (refs/, 18 Dec 2026)

Both are BIN/CUE rips of the CD release, volume label SHADOWCD. Extracted to scratch (user data of each sector), file trees compared by SHA-256 with `ags/SHADOWCD`.

| image | track | extras vs known CD |
|---|---|---|
| `shadow-infogrames` | MODE1/2352, 73143 sectors | none (same 200 files minus `.DS_Store`) |
| `shadow-dice-multi` | MODE2/2352 (CD-ROM XA layout, all Form 1), 73864 sectors, system id CD-RTOS CD-BRIDGE | `SHACOMET.EXE` (Win16/32 launcher), `CDSTART.EXE/INI`, `AUTORUN.INF`, `XTRAS/POMLITE.*`; no `OUTLINE/` |

Both have the same 56 files in `SHADOW/` as the known CD.

## Files that differ from `ags/SHADOWCD`
| file | known | infogrames | dice |
|---|---|---|---|
| `SHADOW.EXE`, `MUSEUM.EXE` | same size | differ (same size, same strings, same header; ~half the bytes differ; 848 relocation entries differ in each) | identical |
| `SHADOW/S.CC4` | 130816 | 128092 | identical to known |
| `SHADOW/A02.PAK` | 253840 | identical | 254662 (different directory offsets) |
| `SHADOW/R02.CC4` | 12737 | identical | 12733 (29 small runs) |
| `SHADOW/D02.NAR` | | identical | 1 byte differs at 0x4F7FE (0xB8 vs 0x58) |

All other files (197 of 200 on infogrames, 159 of 168 on dice) are byte-identical.

## Reading
- The known tree is a mixture: executables and `S.CC4` match Dice, `A02.PAK`, `R02.CC4`, `D02.NAR` match Infogrames.
- Dice carries the newest file dates (`R02.CC4` Jul 1994, `SHACOMET.EXE` May 1994).
- Infogrames `SHADOW.EXE` has the same timestamp and size as the known one but different bytes: a relink or a patched build. Cause not determined.
- Not yet done: which side matches what the user played; decode what changed in `S.CC4`, `A02.PAK`, `R02.CC4`; compare the Infogrames EXE function by function.

## Why the Infogrames `SHADOW.EXE` differs (18 Dec 2026, follow-up)
Method: parse MZ headers (identical), align image bytes in 16-byte windows to find shifts, disassemble both with Capstone and diff the instruction streams with all immediates and far-call operands masked.

**Real code edits (1 source change, 2 visible effects):**
1. `168f:0000` (`inferred_frame_pace_wait`, `35 / (DS:2E12 + 8)` then wait on `DS:0190` via pointer `DS:4320`):
   ours `xor dx,dx; div bx; ... ja` (unsigned), Infogrames `cwd; idiv bx; ... jg` (signed). Code is 1 byte shorter.
   The same edit is in `MUSEUM.EXE` (linear 0x52ba / 0x52c4).
2. At linear 0xFB0F the 1-byte alignment pad before the INT 8 hook (`push es; push di; push si`) disappears, because the first edit moved the code to an even address. Total code shift: -1 after 0x68FA, -2 after 0xFB0F, back to 0 at 0x17C40 (absorbed in the segment's paragraph padding, so the file size is unchanged).

**Knock-on differences (not edits):** 1773 words are code/pointer offsets lowered by 1 or 2; 848 relocation entries moved by 1 or 2; far calls into the shifted segment carry offsets lowered by 1 or 2 (a few re-normalised seg:off pairs, e.g. 1769:0001 vs 1768:000F).

**Residual, not yet explained:** about 590 bytes concentrated in segments 210C (313, bitmap blit), 2282, 27C4, 256F, 21EE, 234F, 230E, 2362. In 210C the blit routines address a scratch area through `cs:[bp+0x3E8]` in ours and `cs:[bp+0x3F6]` in Infogrames (+14), and the matching jump table holds entries +14. The scratch area is all zero bytes, so only its label moved. Looks like a layout change of data in hand-written assembly; no instruction changed in the masked diff, but this was not checked function by function.

**Behavioural meaning of edit 1:** the quotient is 35/(speed+8) with speed 0..15, so signed and unsigned divide agree. The compare differs only when the tick counter `DS:0190` reaches 0x8000 (about 9 minutes of 60 Hz ticks without a pace wait): unsigned keeps going, signed would treat it as negative and wait until it wraps. Never reached in normal play, since the wait runs every frame and clears the counter. Reads as `unsigned` changed to `int` in the C source (counter and/or speed), i.e. a later or earlier source revision of the same program, not a different game version.

**Which is newer is not established.** Dice `SHADOW.EXE` is byte-identical to ours; the ISO timestamps of both are 7 Apr 1994.

## What the Windows files on the Dice disc are
- `SHACOMET.EXE` (2 MB, Win16 NE): a Macromedia Director projector ("Projector for Windows Release 5.0", authored with Director 6 per the embedded path `...\dice\shadow\shacomet.dir`; strings "1999 Dice Multi Media Europe B.V.", "Copyright INFOGRAMES 1993"). It is a multilingual (EN/FR/DE/ES) help and menu front end: how to edit `CONFIG.SYS`/`AUTOEXEC.BAT` (HIMEM, EMM386, MSCDEX, KEYB, mouse) for the DOS game, and a button to start `INSTALL.EXE`. It contains no game code.
- `CDSTART.EXE` + `CDSTART.INI` + `AUTORUN.INF`: a small ASI launcher; Autorun starts `CDSTART.EXE`, which shows "Loading..." and runs `SHACOMET.EXE` (16- or 32-bit section, same program).
- `XTRAS/POMLITE.X16/X32`: Director "PrintOMatic Lite" Xtra, used by the projector to print the help text.
The DOS game files on the disc are untouched by these; the disc is a 1999 budget repack of the 1994 DOS CD.

## Why Dice data files differ (18 Dec 2026, evidence so far)
- `A02.PAK`: the 50 entries after the first each end with 16 extra bytes that start `50 4B 03 04` (a ZIP local-file-header start: version 1.0, method 6, then date and CRC fragment, different per entry). The directory offsets include them (each entry grows by exactly 16), the entry bodies are otherwise identical, except entry 27 (22 bytes longer, first difference at byte 4) and the last big entries, which carry the same 16-byte tail. Reads as an artefact of the pressing's packing step, not content. Not checked: that the engine ignores the tail.
- `R02.CC4`: 29 small runs inside six script-sized entries (25, 57, 123, 138, 165, 188): bytes lowered by 4 after a 4-byte deletion at 11067, and a 6-byte insert near 10460. Looks like a patched script; newest date of any copy (Jul 1994). Contents not decoded.
- `D02.NAR`: one byte (0xB8 vs 0x58 at 0x4F7FE) in a 33 MB file; likely a rip or mastering bit error, not decoded.
- `S.CC4`: Dice equals ours; the Infogrames copy is 2724 bytes smaller (older build, not decoded).
- Windows projector: Wine 9 (arm64, experimental wow64) cannot start Win16 programs (`krnl386.exe16` fails to initialise), so `SHACOMET.EXE` was not run.

## Running `SHACOMET.EXE` in DOSBox-X + Windows 3.11 (18 Dec 2026)
Setup (scratch copy, the user's DS2 folder untouched): copy of `ds2-stuff/DS2/C` (Windows 3.11), `SHACOMET.EXE` in `C:\SHADOW`, the Dice disc as `D:`, autoexec `win C:\SHADOW\SHACOMET.EXE`. Result: Windows booted, the projector started and unpacked its runtime into `C:\WINDOWS` (`MACROMIX.DLL`, `DIRDIB.DRV`, `TTY.DAT`, ini edits); the process stayed up and DOSBox-X switched to 640x480. Not seen: the window itself (no screen-capture permission for Claude here), so what it displays is unverified.

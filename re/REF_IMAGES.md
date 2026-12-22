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

## Spanish on the Infogrames CD (18 Dec 2026)
Yes: it has `S.CC4` (and D/E/I/T), decoded with `tools/text_cc4.py`. D, E, I, T are byte-identical to ours. Its `S.CC4` is an earlier text revision: same 11 tables and 2360 lines, but the diary pages (table 2) are wrapped differently, one string is still English (`[0:19]` "Game Saved", ours "Juego memorizado") and "J. HAMBLETON" is spelled out in two diary entries where ours says "JONAS H.". Ours and the Dice disc carry the revised file (`S.CC4` dated Jun 1994 on our CD vs Apr 1994).

## Detection of the new images (18 Dec 2026)
`scummvm --detect` (build of `shadow-adapt-gpl3-rebased`): Dice `SHADOW/` is recognised in all five languages; Infogrames `SHADOW/` only in four (English, German, Italian, French). Spanish is missing because the table's Spanish CD entry wants `s.cc4` md5 93d93611d46a1b199f79b0a615aaf51d / 130816 bytes and the Infogrames file is 95d64f493878dd222864371f16d29ca7 / 128092 (`r00.cc4` is the same as the known CD). Patch adding the entry: `re/pending_engine/infogrames_spanish_detection.patch` (applies cleanly, not applied, not built, so detection and play of that entry are untested).
Update 18 Dec 2026: the patch was applied to the working tree of `scummvm-shadow` (branch `shadow-adapt-gpl3-rebased`, uncommitted, `engines/comet/detection_tables.h`), the binary rebuilt, and `--detect` on the Infogrames `SHADOW/` now lists Spanish too. Starting and playing from that disc is still untested.
Update 18 Dec 2026 (point and click): the entry added in Step 328 was written against `shadow-adapt-gpl3-rebased`, whose CD entries have no point-and-click option. The three point-and-click branches (v2, hotspots, review, all `-gpl3-rebased`, identical `detection_tables.h`) give every CD entry `GUIO3(..., GAMEOPTION_POINT_AND_CLICK)`. Matching patch: `re/pending_engine/infogrames_spanish_detection_point_and_click.patch` (dry-run applies to those branches, not applied, no branch switched).
Update 18 Dec 2026: the user committed the Infogrames Spanish entry as dae2d4ebef8 on `shadow-adapt-gpl3-rebased`. `point-and-click-review-gpl3-rebased` was rebased onto it (14 commits, no conflicts, old tip f3195f51eed, new tip 5d1be414e06) and the entry's options changed to `GUIO3(..., GAMEOPTION_POINT_AND_CLICK)` as an uncommitted edit in `detection_tables.h`. Rebuilt; `--detect` lists Spanish for the Infogrames folder. The v2 and hotspots point-and-click branches were not touched and still lack the entry.

## Autoplay on the two new Spanish CDs (18 Dec 2026)
Route `day2_28_maze` (includes all of Day 1 and Day 2 to the cemetery with the four statues, 1314 commands) run from fresh, fast mode, `random_seed=1`, in a private harness copy built from `point-and-click-review-gpl3-rebased` (working tree with the uncommitted GUIO3 edit) plus `hooks.patch` (2 of 8 hunks re-applied by hand: `comet_gui.cpp` use hook, `shadow.cpp` tick hook). Both passed: Infogrames Spanish CD (`SHADOW/` of the first image) and Dice Spanish CD, 1313 of 1313 commands ok, ending with `quit`. The Infogrames `S.CC4` text differences and the Dice data differences (`A02.PAK` tails, `R02.CC4` edits) did not stop any command. Not covered: anything after the maze, point-and-click mode, speech and text content, checks of the changed R02 scripts.

## `R02.CC4` Dice script diff (21 Dec 2026)
**Correction to the earlier section:** "six entries (25, 57, 123, 138, 165, 188)" was an artefact of splitting the file with the wrong table. `R02.CC4` has 27 records; only **record 25** differs.

Method: `tools/script_parse.py` (`records`, `scripts_of`, `disasm`) on both files, command by command with jump targets left out (every jump in the record is just moved by -4 bytes after the edit).

**The one change, record 25 = chapter 2, room 25, script 2.** It is the branch run when item 15 (Lantern) is used (`if item[15] == 2`, with `v1119 == 15`): Parker walks to (85,197), then two other actors play animations 6 to 11 in sequence. In the last step:

| | ours (= Infogrames) | Dice |
|---|---|---|
| actor 6 `set_pos` | (0, 0) | (0, 199) |
| after `anim_wait 10` | `sleep 20`, `anim_wait 11` | removed (goes straight to `set_owner 7`) |

So Dice moves the placement of actor 6 from the top-left corner to the bottom edge (y=199) and drops a 20-tick pause plus one animation (11). The two edits shorten the record by 4 bytes, which also shifts every later jump.

**Reading:** a later fix of one cutscene (file date Jul 1994 vs Feb 1994). Which actor 6 is, what animations 10 and 11 show, and whether (0,0) is visibly wrong (an actor drawn in the corner) are not determined; only a run of the room on both discs shows it.
**Coverage:** no autoplay route enters room 2/25, so the earlier passes say nothing about this change.
**Our port:** it reads the script as data, so it plays whichever file is on the disc. Whether the engine's copy of the commands used here matches the original is covered by the existing script verification.

## Room 2/25 Lantern scene, seen in the game (21 Dec 2026)
Route `re/autoplay/routes/room225_lantern.route` (cheats: `goto 2/25`, `cheatvar 1119 15`, `cheatitem 15 2`; a frame every 12 ticks) run on the Infogrames Spanish CD (old script, same as ours) and the Dice Spanish CD (changed script), harness copy built from `point-and-click-review-gpl3-rebased`. Pictures: `re/captures/ref_images/room225_lantern_infogrames_vs_dice.png` (zoomed, differences in red) and `room225_lantern_frames_7_12.png`.
- The scene is a surveying scene in the stone circle: Parker sets up a tripod instrument and thin sight lines run from it to the stones.
- Frames 0 to 7 are pixel-identical on both discs. At frames 8 to 10 (about 24 to 36 ticks, the length of the removed 20-tick pause plus animation) they differ: on the old script Parker still stands at the tripod with the sight lines drawn; on Dice he has already let go and the instrument and lines are gone.
- From frame 11 both show Parker alone, walking on. The small remaining differences are blinking lights on a few stones, which are out of step in time (the old one stops blinking from frame 11, the Dice one keeps cycling through six states to the end of the capture); the cause is not determined.
**Not determined:** which actor is 6, whether the old script's (0,0) is visibly wrong, whether the Dice ending is a fix or a cut. Forced state with cheats, so not a played route.
Update 21 Dec 2026: the same route on the user's own CD (`SHADOWCD`, target `comet-cd-es`) gives frames pixel-identical to the Infogrames disc for all 31 frames (`R02.CC4` has the same MD5 on both), and the same differences from Dice (24, 671, 683, ... pixels from frame 8). So the old behaviour is on the user's CD and the Infogrames CD; only the Dice disc has the changed scene.

## Offline checks of the remaining differences (21 Dec 2026)
**1. Executable, segment 210C (the bitmap blit code).** Explained, and checked by running it. In the Infogrames build the segment starts one paragraph earlier in the file (selector 210B instead of 210C) and begins with a 13-byte helper (`sub dx,100h; neg dx; shl dx,2; add si,dx; ret`) plus one pad byte; in ours those bytes are zero. Nothing in the segment calls it (no near call or jump to offset 0, no table entry), so it is unreferenced code. Everything after it sits 14 bytes later inside the segment (the row-cursor scratch table at CS:03E8 becomes 03F6, the 128-entry call table 0578 becomes 0586, its entries and every fragment address +14), which is the whole of the 313 differing bytes seen earlier: displacements, call-table words and relative offsets, no changed instruction. Test: the project's emulation of the real routine (`tools/emu_type10.py`, a scratch copy with those 14 added to the addresses and the segment set to 210B) draws all 763 type-10 bitmaps of the CD identically to the model and passes the 2680 fuzz streams, the same totals as our `SHADOW.EXE`. The other small residue (segments 2282, 27C4, 256F, 21EE, 234F, 230E, 2362) was not looked at one by one; the instruction-level diff shows only data regions read as code there.
**2. `A02.PAK` (Dice).** Decoded entry by entry: 50 of 51 are identical once decompressed; the one that differs is entry 26 (0-based), `CERCPHOT.VA2` ("cercle photo"), 9577 vs 9585 bytes. Its elements 19 to 27 (the sight lines of the Lantern scene) have every point's y lowered by 199 (ours (79,126) becomes (79,-73)). The script change places that actor's owner at (0,199) instead of (0,0), so the lines land on the same screen positions: the two edits belong together. The other 8 bytes are a section index one entry longer (+4) and 4 zero bytes at the end. Why the authors re-based the sprite is not known. Also: the 16-byte tails after every entry are outside the data the directory reads; the engine seeks by directory offset and reads the entry's own size, and the original loader (real code under emulation, `tools/emu_loader.py`) loads all 51 entries of the Dice file correctly.
**3. `D02.NAR` (Dice).** The differing byte is one sample (0x58 instead of 0xB8) inside the voice entry 1 (215132 bytes into a 226368-byte entry, near its end), between samples 0xB9 and 0xAE: an isolated spike in unsigned 8-bit audio, i.e. a one-sample click on the Dice disc. A data fault in that pressing or rip; ours is smooth.
**4. Other rooms.** Every data difference between the three discs is now listed: one script record (room 2/25), one sprite file (used by that scene), one audio sample, and the executables. Nothing else in `R0n`/`A0n`/`D0n`/`S.CC4` differs, so no other room can behave differently.
Audio for the D02.NAR click (21 Dec 2026): `re/captures/audio/d02_entry1_{ours,dice}_{full,clip3s,click_x4}.wav` (voice entry 1 of `D02.NAR`, 16129 Hz 8-bit mono, 14.03 s; the one differing sample is #215100, at 13.34 s; 0xB8 in ours, 0x58 on Dice, a drop of 96 out of ±128 for one sample).
`re/captures/audio/d02_entry1_waveforms.png`: both whole samples one above the other plus a sample-level zoom (the Dice sample drops from 184 to 88 for one sample); `d02_entry1_stereo_ours_left_dice_right.wav`: both in one stereo file (ours left, Dice right; the click is only in the right ear).

## Room 2/25 draw-order test (21 Dec 2026)
Hypothesis: the actor's y sets its draw depth (`scene_layers.md`: depth list keyed on y&0xFF), so y=0 (old) draws the sight-line sprite behind the scenery pieces and y=199 (Dice) in front. Test with a third disc folder (scratch only): the Infogrames `SHADOW/` with the Dice `A02.PAK` and a one-byte patch of the old `R02.CC4` (`set_pos 0,0` to `0,199`, nothing else, same pause and animation 11), so it differs from the old disc in depth alone and from Dice in timing alone. Route `re/autoplay/routes/room225_dense.route` (frame every 4 ticks, 70 frames), three discs in the harness copy.
- Old vs depth-only variant: 24 to 34 pixels differ in frames 20 to 25 and a steady 29 pixels from frame 26 to the end. All lie on two spots: around (259..263, 140..144) and (85..88, 148..151), the two **blue lights** on the stones. In the old scene those lights are hidden behind the stone drawn in front of them; with y=199 they show on top of the stone, as in Dice. (Frame pairs at t=92 and t=164 in `re/captures/ref_images/room225_depth_order_old_vs_variant_vs_dice.png`.)
- The "blinking lights on some stones" seen before are this sprite's own single-point commands (type 1, elements 19 to 27 of `CERCPHOT.VA2`), the coloured lights on the stones. So the depth edit is what makes two of them visible; the rest of the earlier difference is timing: the old scene ends with the pause and animation 11 and the lights then stand still; the Dice script lacks that and the lights keep cycling (state counts differ every frame in Dice, constant in the old disc and the variant).
- Not determined: what the authors meant the lights to do after the scene, i.e. whether freezing (old) or cycling (Dice) is the intended end state.

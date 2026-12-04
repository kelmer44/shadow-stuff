# Floppy version against the CD version (Step 56, 27 Nov 2026)

**What this is, and is not.** A map of where the floppy differs from the CD, built by comparing it with the CD work that is already understood (matching instruction patterns, comparing data files). It is **not** an understanding of the floppy program: only the player controller and key table were read, and nothing floppy was run beyond the unpacker. The code classes below say 'the same as a CD function we verified' or 'no CD match found'; they do not say what the unmatched code does.

Purpose: know before porting what the Spanish floppy install does differently from the CD. Every number below comes from a tool in `re/tools/` that can be re-run (names in each section). **Measured** = a tool compared the two installs; **read** = looked at in Ghidra / disassembly, not run; **inferred** = my reasoning, to be checked.

## 1. Bottom line
The floppy game is the **same engine, an earlier build**: same modules, same script language, same sprite and archive formats. The CD is a later revision with **one extra chapter, five languages, spoken dialogue, more music and samples, and hardware setup code** (CD audio, EMS, video-card and joystick detection, mouse) that the floppy does not have. The two builds also differ in many smaller ways (rewritten menus, a different puzzle, a different save file, a different player controller that has no mouse).

## 2. Data (measured: `tools/floppy_compare_data.py`, result `floppy_compare_data.txt`)

| | CD | Floppy |
|---|---|---|
| Chapters | 10 (0 to 9) | **9 (0 to 8)**: no `A09.PAK`, `D09.PAK`, `R09.CC4` |
| Scenes, chapters 0 to 8 | 84, 115, 26, 1, 50, 6, 23, 5, 4 | **the same counts** |
| Chapter 9 | 10 scenes, 9 sprite entries, 18 background entries (beach `PLAGE`, `CDPORTE`, `BOLESKIN`, `DOSSIER`, `MERINTRO`, `STAND0`, `AVOUE`, `CHUT`, `MAIN`; palettes `CDINTRO`, `PALI0` seen at chapter 9 scenes 0 and 1) | none. Chapter 9 is probably the CD's added intro and ending (inferred from names and from the palettes) |
| Languages | 5 files: D, E, I, S, T (German, English, Italian, Spanish, French) | **Spanish only** (`S.CC4`) |
| Text layout | 11 tables, 2,338 strings (Spanish) | **8 tables, 3,484 strings**: an older layout. Table 5 has 1,007 strings against 750, table 7 has 996 against 14. 3,147 of the floppy's strings appear unchanged somewhere in the CD Spanish file |
| Spoken dialogue | `D00` to `D07.NAR` (voice) | none |
| Music (`MUS.PAK`) | 15 songs | **7** (6 identical to the CD's; one floppy-only, `SHADOW5.AD`; the CD adds 9: `SHAD5`, 6, 8, 9B, 11, 12, 12B, 12C, 13) |
| Samples (`SMP.PAK`) | 94 | **30** (27 identical; floppy-only `C41.VOC`, `DUMMY.VOC`) |
| `RES.PAK` | 10 entries (fonts, palettes, cursor, icons ...) | **1 entry** (`TMP3.$$$`, a bundle): resources live in a different structure |
| Sprites (`A0n.PAK`) | | over all archives 677 entries are identical and 16 differ; in the sprite archives the changed ones are `CREDITS.VA`, `MUTAZA.VA2`, `GILCAVE.VA`, `DUMMY.VA2`; CD adds `FIG1.VA2` three times; **floppy-only `PRO.TEK`** in `A05` (name suggests copy protection: look at it) |
| Backgrounds (`D0n.PAK`) | | 12 entries differ in content: `BUREAU.RAW`, seven `F..NIGHT` night variants in `D06`, `EYE.RAW`, `HEAD.RAW`, `PRIEST03.R`, `I77.RAW` |
| Saved games | `CTUn.SAV`, 3,966 bytes, header `NED\0`; `INIT.SAV` same layout | `INIT.SAV` 3,960 bytes, header `INIT`; the program writes `c:ctu0.sav` (hard-coded drive) |
| Install tree | `SHADOW`, plus `MUSEE` (museum), `DEMO`, `INSTALL.EXE`, `SHADO_CD.CFG` | files only; launcher chain `SHADOW.COM` -> `TATOU.COM` -> `INFO.CC1` (menu) / `CTUS.CC1` (game) |

### Scenes that exist in both (measured, `R0n.CC4` parsed with the CD parser, which reads every floppy script without error)
- Only **72 of 314** scene scripts are identical (R00 10 of 84, R01 48 of 115, R02 4 of 26, R04 6 of 50, R05 3 of 6, R08 1 of 4, R03, R06 and R07 none).
- What the CD scripts have extra (counts of instructions present only in the CD, over all chapters): **872 sample plays** (op 0x63; the floppy has almost none), **566 music commands** (op 0x4D; floppy 39), **560 sleeps** (op 0x09; floppy 90), plus extra start-script and random ops. That is the spoken dialogue and the added music and sound effects, with timing around them. Floppy-only instructions are mostly noise from moved jump targets.
- So the floppy's scene logic is the same game with less sound; whether the puzzle logic, walk areas, exits and hotspots differ in places was not separated out yet (the diff mixes them). **To do**: compare walk areas, exits and hotspots with `scene_geom.py` on both installs.

## 3. Code (measured: `tools/floppy_compare_code.py`, `tools/floppy_match.py`; results `floppy_compare_code.txt`, `floppy_match.txt`)
- Functions: CD ledger 736, floppy (Ghidra, `floppy_functions.json`) 418. The floppy is 96 KB against 135 KB.
- **Compiler note (Step 61):** the floppy was built for the 80186 (`push imm`, `leave`, `imul r,r,imm`, shifts by a count) and the CD for the 8086, so the same C code has different instruction forms. `tools/skel.py` rewrites those forms to the 8086 ones before comparing; the first version of this comparison (Step 56) did not and showed 229 / 150 / 85 / 167. The numbers above are the corrected ones.
- Each CD function was compared with the floppy by its instruction skeleton (numbers ignored): **game code (631 functions): 360 same, 72 tweaked (>= 0.9), 59 changed (0.6 to 0.9), 140 absent** (no match above 0.6 anywhere in the floppy). Runtime library code: 41 same, 2 changed, 62 absent (CD-only library pieces). 34 floppy functions have no CD counterpart (`floppy_compare_code.json`, `floppy_only`).
- Caveat: 'absent' means missing **or** rewritten beyond recognition; Ghidra's function list for the floppy is auto-analysis only (script opcode handlers are not separate functions), so each absent function needs a look before it is called CD-only.
- Absent from the floppy, by area (CD names from the ledger):
  - **Voice and memory**: all of the voice player (`1f04:*`, EMS paging `1f04:000b`, `2238`), the NAR file handling and the 'No Sample for the following Text' box.
  - **CD hardware**: MSCDEX and CD audio (`2216:*`).
  - **Setup / hardware detection**: start-up checks and resource initialisation (`1062:01c2`, `1062:05ef`), the main loop (`1062:09d4`), sound-card choice, video-card detection (CGA, EGA, Hercules, MCGA, Tandy, VGA strings exist only in the CD), memory checks in four languages, EMS messages, joystick calibration.
  - **Menus and screens**: main menu, save, load, options, inventory, journal, verb popup, map gate, in-game key dispatch (`112a:*`) did not match: the floppy has these screens but built differently. The puzzle screen (`14ce:0524`) and the frame flip (`1b34:0003`) also did not match.
  - **Mouse**: mouse polling, mouse cursor timer draw, `mouse_direction` (`168f:2031`) and the CD player controller.
  - **Timer module** pieces (`236a:*`), jingle / music-play (`1d54`), the exit-with-thanks routine (`168f:0263`).
- Same or nearly the same (so the verified CD work carries over): sprite drawing and all rasterisers, the type-10 bitmaps, the animation and actor code, collisions, walking, depth list, scene change, the game tick (same order), keyboard ISR and key-table code, pointer drawing, PAK loader and decoder, text drawing.

## 4. Behaviour already established for the floppy (read)
- **Player controller** (`13f2:1e9c`): no mouse at all. Keys -> direction table as on the CD. Script click flag (variable 32) = last key was Enter **or** the 0x80 key bit; arrows never count. The engine's floppy arrow clause in `isButtonPressed` is wrong (Step 55).
- **Keys**: the floppy's key table was never cleared, so these are live: arrows, numpad Home / PgUp / End / PgDn as diagonals (two direction bits), space = the 0x80 action bit, Ctrl / Shift / Alt modifiers, numpad Ins / Del as button keys.
- **Strings only in the floppy**: `Init.sav`, `c:ctu0.sav`, debug text (`Perso:%d Life:%d`, `NO MEMORY FREE !!`, a path `..\freg\vardef.txt`).

## 5. What this means for the port (inferred)
1. **Engine data tables**: detection must know the floppy files; chapter 9 and four languages must not be assumed on the floppy; `MUS.PAK`, `SMP.PAK` and `RES.PAK` have fewer or differently packed entries; the text file has 8 tables, not 11.
2. **Scripts**: the same interpreter works; sound and music ops simply refer to samples and songs that exist only on the CD, so a floppy run must tolerate missing ones.
3. **Features to switch off on the floppy**: voice, voice-mode option, CD audio, mouse, language choice, joystick, hardware setup.
4. **Features to read before porting (floppy-specific)**: the menu screens (main, save, load, options, inventory, journal), the puzzle, the frame flip / transition code, music start and jingle, save file format and the exit.
5. **Floppy-only content to look at**: `PRO.TEK` (A05), the floppy-only song and sample, the 12 changed backgrounds and 4 changed sprites (are they older art or different scenes?).

## 6. Reading status (updated in Step 67)
Read (sections 8 to 17): player controller and keys, key dispatcher, map gate, main menu, options, pacing, save and load and the save file, puzzle and the copy protection, frame flip, music and sound, start-up and main loop, verb popup, script commands, dialogue and choice menu, scene data, the 34 floppy-only functions, inventory, journal and the quit question.
Not read: the options screen's 3-position row (what the value 0 to 2 changes), the installer program `INFO.CC1` (language and sound card choice; out of scope for ScummVM), and the CD-only chapter 9 content (not on the floppy).

## 8. Read so far (Steps 57, 58, 61; all READ in Ghidra / disassembly, none run except the pacing routine)
Floppy menu module is `108b` (CD `112a`); its functions line up with the CD's one to one, in the same order.
| Floppy | CD | Finding |
|---|---|---|
| `108b:2977` key dispatcher (158 B, CD 336 B) | `112a:38f4` | Same keys and same actions: Tab = verb popup, T = talk, U = use item, I = journal, O = inventory, P = pause, Enter = dismiss text, D = main menu, G = take, L = look, M = map. **Missing on the floppy: the code word ("Test OK") and the right-button-as-Tab translation.** It ends with the same wait for all keys released. |
| `108b:2547` map gate | `112a:37bf` | **Same scene ranges** (chapter 0: scenes 0 to 0x16, 0x1E to 0x34, 0x3C to 0x52; chapter 6: 0 to 0x16) and the same story-variable tests. Missing: the stop-sample call and the speech-playing test (no voice). |
| `108b:13f5` main menu (377 B, CD 741 B) | `112a:1e9e` | Same four entries and keys: S save, L load, T options, X quit (`1a52:015e`); arrows move the selection with wrap, Esc cancels, Enter selects; the selection is remembered. No mouse movement, no sound stop. |
| `108b:113f` options (694 B, CD 1,735 B) | `112a:17d6` | **Six rows, different from the CD's five:** music volume, sample volume (both 0 to 15, stored x8), a **3-position row** (stored as 2 minus value), a **0 to 15 "speed" row** (default 13), a **save drive letter A to Z** (default = the drive the game runs from, used by the save and load screens), and a **5-way language row** using availability flags. **No voice-mode row.** Initial values: music 127, sample 127, speed 13, language 2 (Spanish). |
| `13f2:1fa3` frame pacing (CD `168f:0000`) | | **Different mechanism, RUN and settled (Step 58, corrected in Step 61; `tools/emu_floppy_pace.py`, `emu_floppy_pace_result.txt`).** The CD waits a fixed number of timer interrupts per tick. The floppy regulates a **target frame rate**: the present routine (`2071:0111`, used by menus, the puzzle and the title) waits for one vertical retrace and counts a frame (the game tick's own present `1bc4:0159` counts a frame but does not wait: see section 11); a timer hook installed with period 60 copies the count once a second (so `DS:4180` = frames in the last second); the pacing routine compares it with the speed row (`DS:23D6`, 0 to 15, default 13) and, when they differ by more than 1 and the measurement changed, lengthens or shortens a delay by one retrace (`DS:32F8`, starts at 5), then waits that many retraces. Timer 60.0011 Hz (same divisor 19,886 as the CD), retrace 70.086 Hz in mode 13h. The real routine equals the model on 3,000 of 3,000 states (a wrong model differs on 532 of 1,500). |
| `13f2:1e9c` controller | `168f:2100` | No mouse; click flag = Enter or the 0x80 key bit (Step 55). |

Consequences for the port (inferred):
- **Game speed (rows P007, P008, decision D11) cannot be taken from the CD's table**, but the result lands in the same place. On a machine fast enough that only the waits count, the floppy's ticks per second for speed row 0 to 15 are 2.0, 2.8, 3.9, 4.7, 5.8, 6.4, 7.0, 7.8, 8.8, 10.0, 10.0, 11.7, 11.7, 13.8, 14.0, 14.0 (closed-loop simulation with the real regulator logic). **The default (13) gives about 14 ticks a second (13.8)**, the same as the roughly 14 a second measured in the CD capture and close to the CD's speed 0 (15). The floppy cannot go faster than about 14 because the delay stops shrinking once it is within one frame of the target. On a slow 1992 PC the regulator adapts to what the machine manages.
- For the engine on the floppy: a game tick every `delay` retraces, i.e. delay / 70.086 s (Step 61 correction: Step 58 had counted one retrace more); the simple option is a fixed rate from the table above for the chosen speed row.
- The options screen of a floppy build needs its own rows (3-position row, drive letter, no voice mode); the engine's drive-letter row has no equivalent in ScummVM and can be dropped or hidden.
- The code word and right-click-as-Tab belong to the CD only.
- The map gate fix (chapter and scene ranges) is common to both.

## 9. Saved games on the floppy (Step 59; read in Ghidra + the real `INIT.SAV` decoded with `tools/floppy_sav.py`)
| | CD | Floppy |
|---|---|---|
| File | `CTU<n>.SAV`, n = 0 to 9, in `C:\INFOGRAM\SHADOW.CD\` (drive letter from the options) | `<drive>:ctu<n>.sav`, **n = 0 to 9, drive letter chosen in the options row (default: the drive the game runs from), current directory** |
| Size and layout | 3,966 bytes: signature `NED\0` (4), name (30), block of 15 words from `DS:055C` (30), state 3,902 bytes `DS:2DEE..3D2B` | **3,960 bytes: name (30), block of 15 words from `DS:0094` (30), state 3,900 bytes `DS:23B2..32ED`; no signature** |
| Scrambling | state byte i XOR `(5 * (i + 1)) & 0xFF` | **the same** |
| What counts as a save | first 4 bytes are `NED\0` | **any existing file**: the slot scan just reads 30 bytes as the name; slot scan returns "no drive" when the drive letter is B and the BIOS reports no second floppy |
| Starting game | `init.sav` (same layout) | `Init.sav` (path at `DS:0304`), name `INIT`. Opened by the load screen when no save exists and the title flag `DS:330C` is set |
| Language | stored in the block (`DS:0564`) and restored on load | stored in the block (`DS:009C`), restored on load; the UI texts are reloaded if it changed (`108b:0191`) |
| Name entry | typed by the player | typed by the player with **26 letter keys** only (key table `DS:00B4`, AZERTY scan codes) |
| Screens | 10 slots, Up / Down with wrap, Enter saves or loads, Esc cancels | **the same** |

- **Verified by decoding the floppy `INIT.SAV`**: name `INIT`, block words (0, -1, 0 ...), state: chapter 0, scene 0, music volume 127, sample volume 127, speed row 13 (the default), 3-position row 1. The same fields sit at the same offsets as in the CD's state (chapter at +4, scene at +10, volumes at +0x20 and +0x22, speed row at +0x24).
- **How alike are the states?** Decoding the CD's and the floppy's `INIT.SAV`: 3,651 of the floppy's 3,900 bytes equal the CD's at the same offsets; 166 words differ; a few blocks are shifted by 6 to 45 bytes (at state offsets about `0x239`, `0x701`, `0xD55`, `0xEA6`). **A floppy save is not a CD save**: importing original saves (row P059) needs one field map per version.
- **For the engine**: ScummVM keeps its own save slots, so none of this changes the engine's own format. It matters for (a) the floppy options screen (no drive-letter row needed), (b) loading `Init.sav` as the starting state (the engine has its own start), (c) a possible importer for original floppy saves.
- Not run: the floppy save and load routines were read, not executed in Unicorn.

## 10. The puzzle and a copy protection (Step 60; read in Ghidra, not run)
**The sliding puzzle (`132c:0566`, 389 bytes; CD `14ce:0524`, 1,426 bytes).** Same puzzle, keyboard-only and simpler:
| | CD | Floppy |
|---|---|---|
| Start board | data board `DS:09EC` | data board `DS:0334`: **identical 6 x 6 board** |
| Input | mouse (clamped to the grid, hit test over 21 rectangles, the finger follows the mouse) and keys | **keys only**: arrows move the selection (0 to 5, no wrap, one step per press), Enter slides, Esc gives up; the finger sits on the selected cell |
| Slide mapping | selection on the left / right border slides the row left / right; top / bottom border slides the column up / down | **the same** |
| When the win is noticed | **at the next input** after the solving slide (the solved picture stays until a key is pressed) | **at once**: the solved test runs every frame (draw, test, then read keys), so the puzzle ends in the frame after the last slide |
| Esc | result 1, returns 0 (also turns a pending 2 into 0) | the same (result 1, returns 0; solved and Esc in the same frame gives 0) |
| Slide sound | sample `SMP.PAK` 0x4B before each slide if the sample volume is not 0 | **none** |
| Slide animation | 12 steps of 2 pixels with clip windows, present once per step | **the same** (12 steps of 2 pixels, one present per step) |
| Result | stored into the story variable (2 solved, 0 given up) | stored the same way (`DS:30EE[DS:3832]`), then the background is reloaded |
So **the engine's current behaviour (ends right after the slide) is the floppy's, not the CD's**; row P055 (win noticed at the next input) is a CD rule only.

**The copy protection (`139a:0284`; CD `14ce:0aed`, dead there).** The floppy main loop (`1052:01a8`) runs it after the title loop and before play: "ENCUENTRA LA PLAZA: <letter> <number>" (find the square) with a 3 x 3 grid of star pictures from the floppy-only sprite `PRO.TEK` (`A05.PAK`); the two rounds are called "Primera Constelacion" and "Segunda Constelacion". The player has to pick the constellation printed at that map reference in the **paper manual**; the program checks the chosen cell, allows three wrong tries in a row per round, and if the third fails it calls `13f2:0240` (a clean shutdown: the program ends). (Decision D-F1, 27 Nov 2026: the port implements it with a GUI option to disable; the full algorithm is section 23.)
- **Correction to an earlier note**: Step 35 called `14ce:0aed` / `14ce:0d6a` on the CD a "second puzzle, dead code". It is this protection screen, which the CD keeps but never calls (the CD is its own protection).
- The map reference shown is a letter 'A' + (0 to 10) and a number 1 to 16 (`DS:4988`, `DS:498A`), the symbol sheet is 11 x 16 cells (`DS:03CC` per row, 44 bytes a cell); the other eight cells get random other symbols.

## 11. The frame flip (Step 61; read, not run)
Floppy `1829:0006` (220 bytes) against the CD's `1b34:0003` (800 bytes). Called at the end of every game tick, after the place caption and before the energy counter, as on the CD.
| Step | CD | Floppy |
|---|---|---|
| spark fade counter (`DS:3318`, counter `DS:4BE4`) -> sparks tick | yes | **same** (`19f0:02a8`, skeleton 0.91) |
| lightning (`DS:3304`) | yes | **same** (`19f0:044f`) |
| noise rectangle (`DS:4C12`) | yes | **same** (`19f0:0589`, identical) |
| clear the work screen to black (`DS:3300`) | yes | **same** (`1829:0ba3`) |
| **special palettes** for chapters 9, 5 and 0 (the CD's intro / flash-back palette swaps) | yes | **absent**: the floppy has no palette section in the flip |
| dissolve transition (`DS:331C`, no zoom, no fade) | with the cursor hidden and shown around it | **same dissolve** (`1bc4:0190`, identical), **no cursor handling** |
| pacing | `168f:0000` | `13f2:1fa3` (the regulator, section 8) |
| fade in / out (`DS:4BC2` = 1 / 2) | `18dd:0942` / `18dd:0A75` with cursor hidden | `15fe:08a1` / `15fe:09c4` (same job; instruction forms differ) |
| zoom 2x / 3x / 4x (`DS:3308` = 1 / 2 / 3, centre `DS:23E2`, `DS:23E4`) | `2004:0322` / `02A9` / `0236` | **same** (`1bc4:0322` / `02A9` / `0236`, identical) |
| plain present (zoom mode 0) | `2546:0109`: waits for a retrace, copies, counts a frame | `1bc4:0159`: **copies the screen and counts a frame, no retrace wait**; the pacing routine has already done all the waiting |
- **The floppy tick therefore waits `delay` retraces, not `delay + 1`** (the Step 58 simulation was corrected; the table in section 8 changed in the 9 and 10 rows and 13).
- Palette swaps for the CD's chapters 9, 5 and 0 do not exist on the floppy: the floppy has no chapter 9, and needs no chapter 5 / 0 swap (it has one game palette from start-up; section 22).
- The instruction-form differences (80186 against 8086) explain why fades and some effects looked "changed" in the first comparison.

## 12. Music and sound (Step 62; code read, data measured)
**Same machinery.** The drivers are byte-identical (`ADLIBM.COM` and the eight sample drivers), the game's wrappers are identical (CD `234f` = floppy `1e07`, CD `1fb1` = floppy `1b71`), and the commands are the same: set volume (store, then command 0x2000), stop (0x40), play (check nothing plays with 0x10, stop, load the song from `MUS.PAK`, start with 0x80, set the volume), jingle (duck the volume to 0x32, play the effect). The music tick is the same 60.0011 Hz timer hook; the floppy writes the hook straight into the timer interrupt's slot (`DS:418A`), the CD registers it through the timer module: same effect. A failed song load ends the program on both (floppy `13f2:0240`, CD exit code 9). Because `ADLIBM.COM` is identical, **the "hardware voices 6 to 8 stay silent in melodic songs" limit applies to the floppy too** (the faithful-music decision covers both).
**Different content (measured, `MUS.PAK`, `SMP.PAK`, `R0n.CC4`):**
| | CD | Floppy |
|---|---|---|
| Songs | 15 (indices 0 to 14) | **7 (indices 0 to 6)** |
| Identical songs | | indices 0, 1, 2, 3 and 6 equal the CD's 0, 1, 2, 3 and 6 |
| **Different meaning of a number** | index 4 = `SHAD5.ADD` (1,090 B), index 5 = `SHAD6.ADD` (5,450 B) | **index 4 = `SHADOW5.AD` (2,216 B, floppy only), index 5 = `SHADOW6.AD` (1,331 B), which is the CD's index 13**: song numbers 4 and 5 are not the same music on the two versions |
| Music commands in scripts | 641 in 218 scenes | **105 in 81 scenes** |
| Songs the scripts use | 0 (92 times), 1 (134), 2 (120), 3 (13), 4 (2), 5 (7), **6 (130), 7 (6), 8 (105)**, 11, 13, stop 255 (30) | 0 (21), 1 (16), 2 (40), 3 (11), 4 (1), 5 (6), 6 (1), stop 255 (9) |
| Scenes with music in both | 78 | identical command lists in only 41; in the others the CD script issues several commands in a row (for example 0, 1, 2, 6) where the floppy plays one (1) |
| Samples (`SMP.PAK`) | 94 | 30: **27 sit at the same index with identical content**; floppy 19, 20 and 28 are different samples |
| Sample plays in scripts | 1,005 (repeat: 17) | 141 (repeat: 11) |
| Jingle op (0x2E) | not used | not used |
- The CD uses songs 6, 7 and 8 and many more scenes: the extra music is ambience added for the CD (inferred). The several music commands in a row in CD scripts are probably conditional on story state; not decoded.
- Sample plays: the CD's sample op has extra code around it (a flag test and an extra call), probably voice-over handling; the floppy's is the plain play.
- **For the engine**: both versions use their own `MUS.PAK` and scripts, so loading songs by index from the version's own archive is correct as it is; nothing has to be remapped unless files of the two versions are mixed. The floppy simply has fewer songs and samples (a script that asks for a missing one must not crash).
- Not done: which of the 7 floppy songs are melodic (affected by the silent voices) was not checked; the floppy's chapter-wise song plan was not tabulated.

## 13. Start-up and the main loop (Step 63; read, not run)
Floppy `1052:000d` (init), `1052:00b2` (resident resources), `1052:01a8` (main loop); CD `1062:01c2` (checks), `1062:05ef` (resources), `1062:09d4` (main).
**Start-up, floppy:**
1. **Configuration comes from the launcher, not from the game.** `TATOU.COM` leaves a pointer to a configuration block (the image of `CONFIG.TAT`) in interrupt vector 0x97 (`0000:025C`). The game reads from it the **language** (byte +10 into `DS:009C`; the shipped value 2 = Spanish), a byte at +9 into `DS:23CE` (never read afterwards) and a **sound flag** at +0x24: if zero the sample volume is set to 0. The language and sound card are therefore chosen in the installer's configuration menu (`INFO.CC1`) and stored in `CONFIG.TAT`.
2. Subsystems, in order: video (`2094:000b`: 64,320-byte work screen, display at `A000:0000`, VGA mode, **timer installed at 60 Hz** `1e62:0043`, screen cleared and presented), keyboard (`1e23:02ed`), music driver (`1e07:00bd`), frame-rate hook (`1dc6:000e(60)`).
3. **Save drive = the DOS drive the game runs from** (`INT 21h AH=19h` into `DS:00DA`), not a fixed C.
4. Resident resources: the first entry of `RES.PAK` (the one bundle) gives seven far pointers (fonts, sprite sheets, palette ...); a 768-byte palette buffer is copied; **the first scene is set to chapter 5, scene 0** (`DS:4936` = 5, `DS:4934` = 0) and the UI texts are loaded for the language.
**Not on the floppy (the CD's 964-byte check routine does these):** CD-drive detection and `cd shadow` directory change, video-card detection (CGA, EGA, Hercules, MCGA, Tandy, VGA), EMS and memory checks (256 / 560 KB messages in four languages), joystick calibration, the sound-card menu, the `SHADO_CD.CFG` file, the voice-mode setup (`DS:0568 := 1`), the key table clear and install (so the floppy's static key table stays live, section 4).
**Main routine, floppy:**
| | CD | Floppy |
|---|---|---|
| First scene | chapter 9, scene 0 (the CD intro `CDINTRO`) | **chapter 5, scene 0** |
| Intro loop | until `DS:3D60`: Esc sets it, Enter dismisses text, P pauses, **or the game reaches chapter 0 scene 0**; one tick per pass | until `DS:3320`: Esc sets it, Enter dismisses text, P pauses; one tick per pass. **No "chapter 0 scene 0" exit rule**; the only other writer of the flag was not found (probably a script op, as on the CD) |
| After the intro | if chapter 5: next scene := 2; if chapter 9: next scene := 9 | **copy protection (section 10)**; on failure the program shuts down cleanly (`13f2:0240`: frees memory, removes the timer, keyboard and music hooks, restores the video mode); then **next scene := 2** |
| Main loop | forever: palette swaps at chapter 7 scene 1 and chapter 2 scene 0x16; puzzle when the story variable is 1; key dispatch when no menu, no text, chapter != 3 and the two flags are clear (else Enter dismisses text); tick; "open menu" flag runs the load screen until it returns non-zero, stops the music; fix selected item | **the same, step for step** (the palette swaps are done here, not in the flip) |
- So after the intro the **floppy game starts at chapter 5, scene 2** (as the CD does through its rule for chapter 5), with no CD intro and no chapter 9.
- The "open the main menu" flag (`DS:330C`) makes the main loop run the **load screen** repeatedly until a game is loaded, as on the CD; the save and load screens test it to decide whether `Init.sav` is the fallback (section 9).
- **What the engine needs for the floppy:** language fixed to the installed one (Spanish on the shipped data), no voice, no CD, no mouse, no hardware menus, the first scene chapter 5 scene 0, the protection skipped, save drive irrelevant.

## 14. The verb popup (Step 64; read, not run)
Floppy `108b:1e74` (521 bytes) against the CD's `112a:2e01` (956 bytes); the verb bar redraw is `108b:0303` (CD `112a:04c7`).
| | CD | Floppy |
|---|---|---|
| Opened by | Tab or the right mouse button | **Tab** (no mouse) |
| The seven verbs, in order | T talk, G take, U use item, L look, O inventory, **M map**, D main menu | T talk, G take, U use item, L look, O inventory, **I journal**, D main menu |
| Left / right arrow | previous / next verb, wrapping 0 <-> 6 | **the same** (no mouse pointer to move along) |
| Enter | the highlighted verb | **the same** |
| Direct keys | T, G, L set the talk / take / look flag, select the verb, redraw, close; U uses the item (always closes); O, M, D open their screen and **the popup closes when the screen returns non-zero** | T, G, L the same; U the same; **O, I, D** open their screen (inventory `1bb5`, journal `18b9`, main menu `13f5`) and the popup closes when the screen returns non-zero. **No M key in the popup** |
| Leaving | Esc, Tab or the right button | **Esc only** (Tab pressed again does nothing) |
| Mouse | hover selects a verb, left click on a verb acts | none |
| Opening / closing | stop sample, hide / show cursor, saves the screen twice, background reloaded at the end | saves the screen twice and reloads the background at the end (`1829:1002`); no sample stop, no cursor |
| Drawing | verb bar element 0, then element verb + 1, then the highlighted item | **the same** (`1c3c:0483` elements 0 and verb + 1, then the highlighted item at the same place, `0xC4, 0x0E`) |
| Item no longer present | the CD reselects item 0, or hangs forever if item 0 is also gone (never reached in play) | **the floppy drops the selection** (selected item := none) |
| Quirk kept | the redraws in the key branches pass one argument to a two-argument routine (stale value) | **the same quirk** |
- Selected verb is `DS:009A`, selected item `DS:0096`, the item flags start at `DS:2EEE`; they correspond to the CD's `DS:0562`, `DS:055E` and `DS:392A` (the saved-game block word order is the same, section 9).
- **Consequence for the engine:** the verb popup of a floppy build has the journal as verb 5 where the CD has the map; the map is reachable by the M key only (and the journal by the I key as well). The CD popup's mouse handling does not exist on the floppy.

## 15. Script commands, dialogue and choice menu (Step 65; handlers compared by code, menu and text read, not run; `tools/floppy_opcodes.py`, `floppy_opcodes.txt`)
**The interpreter and its 104 command slots.** Floppy `15fe:21df` (CD `18dd:2489`): same design, a table of 104 far pointers at `DS:38A6` (CD `DS:43B8`), script records of 0x16 bytes, and the same prelude: the six wait flags are tested in the order 8, 2, 1, 4, 0x10, 0x40 (rendezvous, sleep, animation, walk, menu, speech), then the command loop.
Slot by slot, handler skeletons (with the 80186 / 8086 forms normalised): **73 identical, 11 and 12 different only in instruction forms (`mul` against `imul`, `xor ax,ax` against `mov ax,0`), 7 dead "hang" slots that are the same slots on both versions (0x00, 0x0B, 0x0C, 0x0D, 0x18, 0x31, 0x4B), 1 apparent difference (slot 0x05) that is a function boundary artefact.** Real logic differences, all small:
| Slot | Command | Floppy difference |
|---|---|---|
| 0x63, 0x64 | sample play, sample play with repeat | the CD's versions are 146 and 133 bytes (flag test for a playing sample or voice, extra call); the floppy's are 103 bytes and plain |
| 0x35 | choice menu | no voice bookkeeping and no calls to the wait-for-release and menu-drawing routines inside the handler |
| 0x36 | say | one extra store (a variable set) |
| 0x60 | set text table | one call fewer (the CD's extra call is probably the language / voice setup) |
| 0x3E, 0x41 | actor near the hero tests | one extra constant load (not a logic change we can see) |
So **the floppy scripts run on the same command set with the same operand layouts**, which is why the CD's parser reads every floppy script; what differs is the scenes' content (section 2) and the voice code. The speech, walk, animation and actor helpers the commands call also match (ratios 0.9 to 0.99).

**Dialogue text.** Floppy tick routine `1829:07c5` (CD `1b34:0caf` with its voice-mode switch): **no voice-mode byte**. If text is up (`DS:3312`) it runs the speech tick `1829:06f6`, if a choice menu is up (`DS:3316`) the menu update `1829:06a5`. The speech tick is the CD's without voice: same bubble position (`+0x1E/+0x20`, else x and y minus the text height minus 0x32), same frame and text drawing, duration counter `DS:4BFE` counted down, then "more text follows" (`DS:3314`) or the text state reset. No "keep the text alive while a sample plays".
**Dismiss text / accept choice** `13f2:1de3` (CD has two routines, `168f:1f9f` and `168f:1fc8`): Enter shortens the remaining duration to 1 **only after the first three ticks** (a small debounce, the CD sets it at once); if a choice menu is up it is closed with the highlighted entry and the key release is awaited. No right-click.
**Choice menu (script command 0x35):** handler `15fe:0b52` builds the same entry table (text id, text pointer, jump pointer, 10 bytes an entry), sets the menu flag and yields. Update `1829:06a5`: **keys only**: up (bit 1) moves the highlight up, down (bit 2) moves it down (not past the last entry), each move waits for key release and restarts the colour animation (`DS:330E := 0x4F`). Drawing `1829:0522`: the title text above, then each row with a frame and text, **the highlighted row's colour bounces between 0x16 and 0x19 (when the menu colour byte is 0x19) or alternates between the colour and 0x9F every other tick**, exactly as on the CD. **Not on the floppy:** the mouse (pointer warp to the new row, hit boxes `DS:4368`, click to accept), the voice-only lettered buttons (voice mode 2), the voice sample on choosing (voice mode 1).
- **Engine consequence:** the floppy build needs the CD's text and menu behaviour with voice and mouse switched off, plus the debounce on Enter in text.

## 16. Scene data: geometry and script logic (Step 66; measured, `tools/floppy_compare_scenes.py` and the script scan; not run)
**Geometry** (walk areas, exit tables, zone rectangles, blocking rectangles, hot spots, from the static script scan, `floppy_compare_scenes.txt`): the CD has 324 scenes and the floppy 314 (the CD's extra 10 are all chapter 9). **In 312 of the 314 shared scenes the geometry is identical**: same walk areas, same exits (to the same scenes), same blocking rectangles and hot spots. The two exceptions are three click rectangles that exist only on the floppy: scene (1, 7) has two extra "if the player clicks inside this rectangle" tests at (85, 158, 118, 191), and scene (2, 18) one at (14, 172, 156, 199). **So the rooms, walking and exits are the same game.**
**Script logic.** Comparing the command sequences scene by scene, once the sound commands (samples, music, jingle) and the flow and timing commands (random, sleep, if, jump, end, start / stop script, set owner) are removed:
- **249 of the 314 shared scenes are identical**, so the game logic there is the same.
- **65 scenes differ** (listed below). What the CD adds in them is mostly actor housekeeping and presentation: releases and animation waits (41 and 39), set position (23), fades out (21), loops, variable sets. What the floppy has that the CD does not is small: walk commands (36), exit tables (10), player free / control (9), a few "say actor" lines (6).
- The 65 scenes with a logic difference, and the commands that differ in each, are listed in `re/floppy_scene_logic_diff.txt` (generated by `tools/floppy_compare_scenes.py`).
**What the CD adds everywhere (seen in scene (0,13))**: (1) **sound-effect plays** before animations (`63(255) 63(73)`: stop, then play sample 73), and (2) **a random music selector script per scene**: the scene's first script starts one more script (`1b(12)`) that sleeps, draws a random number (`4f(10)`) and picks one of several tracks with a chain of ifs (`4d(0)`, `4d(1)`, `4d(2)`, `4d(6)`). The floppy plays one fixed track from one of its scripts (`4d(1)`). That is the source of the CD's extra random, if, sleep and start-script commands counted in section 2, and of the several music commands in a row in section 12.
- **For the engine**: the floppy build can use the CD's scene logic unchanged: only the sound and music commands and a few dozen scenes differ. The CD's random music is faithful CD behaviour; the floppy has none.
- **Not done**: the 65 differing scenes were not read one by one; the three floppy-only click rectangles were not looked at in context.

## 17. The floppy-only functions and the remaining screens (Step 67; read, not run)
Of the 34 floppy functions with no CD counterpart (`floppy_compare_code.json`, `floppy_only`): **22 are the floppy's own versions of routines already read** (start-up and main loop `1052:*`, the menu module `108b:*` save / load / options / main menu / key dispatcher / verb popup / name editor, the puzzle `132c:*`, the controller, pacing and dismiss routines `13f2:*`, the flip and the text / menu routines `1829:*`, the jingle `19f0:00dc`). The rest:
| Routine | What it is |
|---|---|
| `108b:1bb5` inventory (703 B, CD 1,128 B) | **Same screen without the mouse**: the list is built from the item flags (`DS:2EEE`, entries with a flag of 1 or more); up / down move the selection with scrolling after the first 5 rows (10 rows visible); **U** marks the item "in use" (flag 2, any other flag 2 returns to 1) and closes; **Enter** chooses it without marking; **Esc** cancels; an empty list shows the empty page and any key closes it. **The same 400,000-iteration busy loop as the CD** paces the arrow-key repeat (CPU-speed dependent; the engine should use a fixed time, row P010). Returns 1 if an item was chosen. |
| `108b:18b9` journal (253 B, CD 714 B) | **Same screen without the mouse**: the number of unlocked pages is the story variable at `DS:30EE + 2 * DS:3822`; left / right turn the page (with the page-turn and text-fade routines), Enter or Esc close; opened from the key I and from verb 5 of the popup. |
| `1a52:015e` "return to DOS" question (281 B, CD `1dbc:0174` 795 B) | Draws a framed box with text table 0 entry 0 ("¿VOLVER A DOS (S/N)?" in Spanish) and waits for one key. **The yes key depends on the language `DS:009C`: 0 = O, 1 = Y, 2 = S, 3 = J, 4 = O** (scan codes 0x18, 0x15, 0x1F, 0x24, 0x18); **any other key cancels**. Yes calls the clean shutdown `13f2:0240`: the random exit wipe (`1a52:048b`, same as the CD's `1dbc:06e0`), hooks removed, video mode restored. **No "thank you" text**: the CD's exit routine (`168f:0263`, "Thank You for playing ...") has no floppy counterpart and the floppy has no such string. The floppy was built for five languages even though only Spanish ships. |
| `108b:2754` + `108b:266a`, `1e85:0005`, `1e76:0002` | **A variable editor, dead code**: it loads `..\freg\vardef.txt` (variable names, up to 12 characters each), shows the story variables `DS:30EE...` in three pages of 60 with their values, lets a button press add or subtract 1 from the variable under the cursor, Esc leaves. **Nothing calls it**; the CD does not have it (a development tool left in the floppy). |
| `19f0:0122` | the jingle with repeat (the CD's `1d54:0153`): no caller. |
| `1b83:036d` | a polygon edge clipper (library code, drawing helper). |
| strings `Perso:%d Life:%d`, `.Life1=%d`, `NO MEMORY FREE !!` | debug text with no code referring to it. |
**The CD functions with no floppy match** (140 game functions in section 3) are now accounted for: hardware and memory set-up, CD audio, EMS, voice, the mouse and its cursor timer, the code word, the CD intro palettes (all CD-only), plus the screens whose floppy versions are different routines described in sections 8 to 15 (menus, puzzle, controller, flip, popup, quit question). The pause screen, the exit wipe, the file-error hook, the slot loader and the resource reload match the CD's (ratios 0.94 to 1.0).
- **For the engine**: nothing to port from the dead code; the quit question's yes key is language-dependent (a Spanish floppy build uses S); the inventory's key-repeat time and the journal behave as on the CD.

## 18. Not yet done
- **Run, not just read**: only the launcher's unpacking and the pacing routine were run in Unicorn. The rest of sections 8 to 17 comes from the disassembly and from comparisons; the controller, key table, menus, save routines and puzzle could each be run against a model the way the CD's were.
- The 65 scenes whose logic differs (`floppy_scene_logic_diff.txt`) and the three floppy-only click rectangles were not read in context.
- The options screen was read in Step 73 (section 19: the 3-position row is the text speed); `DS:23CE` (written once at start-up, never read) and the installer `INFO.CC1` / `TATOU.COM` configuration and disc-change behaviour are unread.

## 19. The options screen (Step 73, row F018; read from the disassembly, nothing run)
**Routine** `108b:113f` (called from the main menu's T), drawing `108b:0e2f`, language apply `108b:0191`, key release wait `108b:0003`. Working copies of the six values are edited in the loop and written to the game's variables only when Enter ends the screen.

| Row | Shown value | Stored in | Notes |
|---|---|---|---|
| 0 music volume | 0 to 15 | `DS:23D2` = value x 8 | the music volume routine `1e07:000f` is called every frame with value x 8 (live), and again on accept |
| 1 sample volume | 0 to 15 | `DS:23D4` = value x 8 | |
| 2 **text speed** (the "3-position row") | 0 to 2, gauge 30 pixels per step | `DS:23DC` = 2 - shown | read by `1829:023b`: stored 0 halves the text time, 1 leaves it, 2 adds half; so the LEFT position is the slow one |
| 3 speed | 0 to 15, gauge 4 pixels per step | `DS:23D6` | the frame-rate target of the pacing routine (default 13) |
| 4 drive letter | A to Z (0 to 25) | `DS:00DA` | changing it makes the routine show message 9 and return "not accepted" |
| 5 language | 0 to 4, only languages whose flag `DS:0219+n` is non-zero | `DS:009C` | applied by `108b:0191` (falls back to the default `DS:00EA` when unavailable, else loads the language texts); moving right stops at 4 and skips unavailable ones, moving left stops at 0 (no wrap) |

Keys (from the key-state byte `DS:41C4`, bits 1 up, 2 down, 4 left, 8 right, and the last key `DS:41C8`): Up / Down change the row with wrap (0 to 5); Left / Right change the selected row's value, clamped; Enter (scan 0x1C) accepts, Esc (scan 1) cancels. The selected row is kept in `DS:0220` between visits. After every frame the routine waits until the key state, last key and button word are all zero (`108b:0003`), so a held key moves one step only.

**Text time** (same finding, `1829:023b`, the floppy's `measure text block`): per line add width / 4 to a total, and the total is at least **50** (the CD: 100); then the speed rule above. The text speed does not change anything else.

**Differences to the engine (read):** (1) text-speed direction mirrored, a CD finding too (P089); (2) one step per key press on every row (the engine repeats on four rows); (3) language row rules; (4) drive row hidden; (5) the 50 versus 100 minimum (F039); (6) a plain engine bug in the same routine, the game speed written to the text speed key (P090). The row set and order, the wrap of Up / Down, Enter and Esc match.

## 20. The map screen (Step 74, row F024; read from the disassembly and the data tables, nothing run)
**Routine** `108b:21a1` (CD `112a:32e2`), opened by the map gate `108b:2547`. Local copies of three tables are taken from the data segment: 23 pointer positions (`DS:0230`, x y words), 10 place rectangles (`DS:028C`, x1 y1 x2 y2) and 10 exits (`DS:02DC`, module and scene); the 10 place names are strings 40 to 49 of text table 2 (`13f2:09a6`). All three tables equal the engine's. The statuses come from story variables whose numbers are stored at `DS:3824` (2: unlocked places, one bit per place), `DS:3826` (3), `DS:3828` (4), `DS:382A` (5), `DS:382C` (6): the CD's variables; the story variables start at `DS:30EE`.

Per frame: copy the saved background, then the held direction bits `DS:41C4` move the cursor 8 pixels each (diagonals move both axes), with the limits tested before the step: right while x < 268 (`0x10C`), left while x > 82, up while y > 68, down while y < 186. The place rectangles are tested with strict inequalities and only for unlocked bits. The cursor is the icon 0x33; over an unlocked place the name is drawn instead, 6 pixels above the cursor with the outline colours 0x77 / 0x78, pushed left so it ends at x 283. Esc (last key scan 1) leaves; Enter (scan 0x1C) over a place stores module and scene into `DS:23B8` / `DS:23BE`: module + 6 when variable 3 is 1, otherwise scene + 30 x (variable 4 - 1) when variable 4 >= 2; scene 36 when the start place is 7 or 8, variable 5 is 2, variable 6 is 0 and the place is not 4, 6 or 7. Either way the routine returns 1 after waiting for the keys to be released (`108b:0003`). The start position is the point of `scene % 30`.

**Differences to the engine (read):** the floppy branch of `GuiTownMap::run` uses the wrong story variables (89, 114, 61, 92 for 3 to 6); once per key event instead of per frame, no diagonals; hard clamps instead of test-then-step limits; inclusive rectangles (P052); entries 23 to 29 of the point table read past the end in the engine, and on into the rectangle table in the original (P006). The map gate's scene ranges were already checked (section 8).

## 21. The choice menu (Step 75, row F026; read from the disassembly and a scan of the scripts, nothing run)
**Start** `15fe:0b52` (script command 0x35): reads the intro text id, the position (x byte, doubled; y byte) and the entry count (at most 5 occur), builds a 10-byte entry per option (text id, text pointer, jump pointer) from text table `DS:23DA` + 3, sets the menu flag `DS:3316` and the selection `DS:4BEC` to 0, and does not wait for any key. The intro text id is cleared when it equals the first entry's id; this is the case in all 201 floppy menus (CD: 199 of 199), so the intro bubble code (`1829:0522` when `DS:4BF0` is not -1) never runs.

**Each tick** `1829:06a5` (called from `1829:07c5` while the menu flag is set): Up (arrow word `DS:4BF6` bit 1) moves the selection up when above 0, Down (bit 2) moves it down when below the last entry, each followed by the wait for all keys released (`108b:0003`); a change sets the colour counter `DS:330E` to 0x4F; then `1829:0522` draws every entry (a bubble of padding 4 around it, the text, a line step of 8). The base colour is `DS:2434` (0x16 when that is 0x19). The selected entry: when `DS:2434` is 0x19 the colour is `DS:330E`, which then moves by `DS:3310` between 0x16 and 0x19 (the data starts at 0x4F and -1, and keeps its values from one menu to the next); otherwise the colour is `DS:2434` on the ticks where the text colour flag `DS:330A` bit 0 is set, else 0x9F.

**Accepting:** not in the menu code. The play loop (`1052:01a8` area) tests the last key for Enter (scan 0x1C, space does not count) and calls `13f2:1de3`, which also does the text shortening of F027; there, when the menu flag is set it is cleared and the routine waits until the last key is 0 (released). The script resumes and jumps through the selected entry.

**Not on the floppy:** the mouse (hit boxes, pointer warp, click), the lettered voice menu, the voice sample on choosing.

**Differences to the engine (read):** the wait for Enter's release after accepting is missing in the engine's floppy path; everything listed above under layout, colours and Up / Down matches the engine.

## 22. Palettes and the palette swaps (Step 76, row F031; disassembly, measured data, nothing run)
**Resident palettes.** The floppy's resource bundle (the single `RES.PAK` entry) starts with seven offsets; start-up (`1052:00b2`) makes far pointers from them in this order: 0 font, 1, 2, 3 (icons), 4, **5 game palette (`DS:49CC`)**, **6 flash-back palette (`DS:4930`)**, and allocates a 768-byte backup buffer (`DS:492C`). Entry 5 and entry 6 (768 bytes each) are **byte-identical** to the CD's `RES.PAK` entries 5 and 6. The CD's entries 7 and 8 (the two intro palettes of chapter 9) have no floppy counterpart. The CD's entry 0 to 4 and 9 are the same kinds of resources (font, sprites, cursors) but the bundle layout differs; they are outside this row.

**The swaps** are in the main loop, not in the frame flip: (a) chapter (`DS:23B6`) 7, scene (`DS:23BC`) 1, status byte `DS:009E` = 0: backup := game palette; game palette := screen palette := flash-back palette; set the 256 colours (`19f0:0611` calls `2071:01b5`); status := 1; (b) chapter 2, scene 22 (0x16), status 1: game palette := screen palette := backup; set the palette; status := 0. `DS:009E` starts at 0. The CD does the same two swaps with its status byte (`DS:0566`) and, before setting the palette, clears the work screen and presents (`2546:00f9`, `2546:0109`); the floppy does neither. The CD's chapter 9, chapter 5 and chapter 0 swaps do not exist on the floppy: the first scene (chapter 5, scene 0) just uses the game palette loaded at start-up, which is the palette the CD returns to after its intro.

**Engine (read):** `initAndLoadGlobalData` loads entries 5 and 6 from the bundle for the floppy; `handleKeyInput`'s caller `cometMainLoop` has the flash-back swap for both versions; the intro swaps in `updateGame` (the flip) are inside `!isFloppy()`. All as the floppy does, except that the engine's swap clears the screen first (a one-frame difference at those two scenes).

## 23. The copy protection in full (Step 79, row F010; read completely, then run against a model)
**When it runs.** `1052:01a8` (the program's main routine): start at chapter 5 scene 0 (the intro scene), run the intro loop until the intro ends or Esc is pressed (`DS:3320`), then call `139a:0284`; if it returns 0 the program ends through `13f2:0240`. So it runs once per program start, after the intro and before the first playable scene (chapter 5 scene 2). It is not run when a saved game is loaded later.

**Data.** `A05.PAK` entry 18 (`PRO.TEK`, 7,744 bytes) is the symbol sheet and entry 19 (`STAR.VA2`, 3,572 bytes) is the sprite of the star pieces (element 0 is the background picture). The sheet is 11 letters x 16 numbers = 176 cells of 22 words: the first word is the number of pieces (3 to 7 in the data), then that many triples (x, y, element) in a 40 x 40 area (cell 0: 3 pieces, (25, 8, element 6), (29, 32, 8), (16, 13, 5)). Cell index = number x 11 + letter. Texts (table 2 of the language file): entry 37 "Primera Constelación", 38 "Segunda Constelación", 39 "ENCUENTRA LA PLAZA:".

**Algorithm** (run against the real routine in Unicorn, see below). Two rounds, wrong counter starting at 0. Repeat while round < 2 and wrong counter != 3:
1. letter = rand(11), number = rand(16), answer column = rand(3), answer row = rand(3). (`rand(n)` is `13f2:0681`: 0 when n < 2, otherwise the original generator's 15-bit value mod n.)
2. For column 0 to 2, row 0 to 2: draw rl = rand(11), rn = rand(16) and re-draw both while (rl, rn) == (letter, number) (this also costs the answer cell random numbers); the answer cell takes the sheet cell (letter, number), every other cell takes the sheet cell (rl, rn).
3. Fade in (speed 10) and show the screen: background element 0, the round title (text 37 + round) centred at y 160, the line "ENCUENTRA LA PLAZA:" followed by the letter ('A' + letter) and the number (number + 1) at y 180 (letter at x + width + 10, number at x + width + 20, with x = (320 - width - 20) / 2), all in the outlined style with colours 0xC1 / 0x5D; the 3 x 3 grid with the cell (column, row) clipped to x 0x58 + 48 column .. 0x80 + 48 column and y 0x0C + 48 row .. 0x34 + 48 row, each piece drawn at (x + 0x58 + 48 column, y + 0x0C + 48 row); the selection frame (rectangle from (0x56 + 48 column, 0x0A + 48 row) to (0x82 + 48 column, 0x36 + 48 row)) in a colour that runs 0x38 up to 0x3F and back, one step a frame.
4. Every frame redraws all of this and presents. Selection starts at column 0, row 0. Per frame: Up / Down change the row and Left / Right the column, clamped 0 to 2, one step per press (each waits for the keys to be released); Enter (last key scan 0x1C) confirms.
5. Selection equals the answer cell: wrong counter := 0, next round; otherwise wrong counter + 1 and a new grid is generated (new letter, number and cells, same round title).
Result: 1 when the wrong counter is 0 at the end (both rounds passed), 0 after the third wrong answer (the caller then exits the program). A wrong answer is not announced in any other way.

**What the player needs:** the paper manual, which gives for each reference (letter, number) the symbol (the cell's picture); the program holds the same sheet, so the check needs no manual.

**Run, not only read (`tools/protection_model.py`).** The real `139a:0284` in Unicorn (drawing, text, loader, wait, present and fade callees stubbed; the sheet loaded as the resource; the random generator and the key state scripted per frame) against a Python model of steps 1 to 5: 200 of 200 random games identical (the result and every generated grid with its reference; players that are always right, sometimes wrong and always wrong). The model was first written without the re-draw rule for the answer cell and the real routine rejected it (the random streams went out of step), which is how that rule was found. Not run: the drawing itself (positions and colours above are read), the text widths, the fade, and the exit routine.

## 24. Captures of the real floppy game (Step 80, row F038; recorded by the user in DOSBox-X, 70.086 Hz video)
Files in `dosbox/capture/`: `tatou_003.avi` the intro (181 s), `tatou_004.avi` the first scenes (64 s), `tatou_000` / `001.png` the protection screen, `tatou_002` / `003` / `004.png` a choice menu, `tatou_005` the bedroom, `tatou_006` / `007.png` the options screen. (`tatou_000` to `002.avi` are older tests.) What was compared with the analysis:
- **Intro flow:** Infogrames logo, the credits over the "Call of Cthulhu" frame, the intro scenes, then the "Shadow of the Comet" title for about 14 seconds, then the protection screen (as read in section 23).
- **Tick rate (`tools/video_ticks.py`):** a changed frame every 5 retraces in 670 of 886 updates of the walk video, and in every long steady stretch (43 to 126 updates) 13.82 to 14.14 ticks a second: the default speed row 13 gives 5 retraces = 14.02 ticks a second, as the analysis said. After pauses and scene changes there are bursts of gaps of 1 to 4 retraces (15 to 18 ticks a second for tens of ticks), the frame-rate regulator catching up; the fixed rate of D-F2 has no such bursts. The intro's cut scenes use their own frame times (gaps of 1, 4, 5, 6, 10 and 15 retraces).
- **Protection screen (section 23):** the selection frame is exactly the rectangle read from the code, (86, 10) to (130, 54) in the first column and 48 pixels further right in the next; its colour is one of 0x38 to 0x3F (0x3D and 0x38 seen); the 3 x 3 grid, the round title and the line "ENCUENTRA LA PLAZA: H 9" (letter H, number 9) are where the reading puts them. One step of the selection per key press.
- **Choice menu (section 21):** the unselected entry has the actor colour (palette 0x15, orange) and the selected one alternates between that colour and 0x9F (the three screenshots show both phases), as read; the 0x16 to 0x19 bounce is not used when the actor colour is not 0x19.
- **Options screen (section 19):** six rows in the order read: music, sample, text speed (the speech-bubble icon appears only in some frames, the animation), speed, drive letter (the screenshots show C and B), language (globe and the Spanish flag, as D-F5 keeps it).
Not captured: the map and the puzzle (late in the game), the engine's own output for any of these.
- **Open question (27 Nov 2026): the protection did not stop the user.** The user chose random squares, was asked three times and was let in. The code we read says otherwise: three wrong answers return 0 and the caller ends the program (`1052:0208` calls `13f2:0240`, which runs the C exit, a DOS terminate with function 0x4C; the failure path returned 0 in all 47 of the model's always-wrong games). Possible explanations: (1) luck: three asks that end in entry need two right squares among three random picks, about 2 % per attempt; (2) this copy is modified at run time (the game program we read is our own decoding of `CTUS.CC1`, checked against the real loader only for `INFO.CC1`, so a patch applied by `TATOU.COM` or a resident program would not show in it); (3) our reading of the loop is wrong in a way the Unicorn run does not show (the run used stubs for the screen, the loader and the random generator). To tell them apart the user is asked to try the same wrong square on every ask several times and report after how many asks the game let them in and whether the title changed from "Primera" to "Segunda Constelación".
- **Update (27 Nov 2026, same day):** the user confirms that with random squares the game always lets them in after three attempts. File dates in the install: `CTUS.CC1` (the game program) and `INFO.TAT` are dated 7 Feb 2021, while `TATOU.COM` (Aug 1992), `INFO.CC1` (Dec 1992) and `SHADOW.COM` (Jul 1993) are original, so the game file has been replaced or patched since release. Everything we could check in the decoded game program is intact and original-looking: the call site (`1052:01ff` to `020d`), the protection routine (the same logic as the CD's unused copy `14ce:0aed`, same return rule) and the exit chain (`13f2:0240`, the C exit `20d3:000e` and the DOS terminate `1000:010d`, the last two identical to the CD's runtime). So the change that lets the player in is not in any place we read, or the program ends and the launcher (`TATOU.COM` reads the child's exit code, `08e7`) starts something again; neither is shown yet. Not resolved. For the port this changes nothing about what the original code does: the algorithm of this section stays the specification.

## Save and load failures on the floppy (3 Dec 2026, read with `tools/dis_exe.py`, not run)
Save screen at `108b:093f`: when the slot file cannot be created it shows message 8 ("error while saving") through the box at
`108b:0075`, which waits for a key; no "game saved" message after a successful save. Load screen at `108b:0b48`: no signature
check and **no message 1**; a file that cannot be opened is ignored silently (the screen closes as after a load). Message 7 is
shown when there is no save.

## Five 3.5" disk images compared (4 Dec 2026)
Images `Comet1.img` to `Comet5.img` (from the user's Downloads; image SHA-1 prefixes 03b7544b9653, f37f357964fb, 7cd298db7507,
16bffdcc433a, 2269e155675e). Plain FAT12, no installer archive: 36 files, all **byte-identical** to the same files in
`ags/SHADOW`, including `CTUS.CC1`, `TATOU.COM` and `INFO.TAT`. Only `SHADOW.COM` and `CONFIG.TAT` are not on the disks. So the
analysis made on that copy applies to the disks. This corrects the section 10 note: the 2021 file dates in the install do not
show a changed content relative to these images, which date `CTUS.CC1` 7 June 1993. It does not show that the images are an
untouched release (their origin is unknown; two image files are dated 2020 and disk 5 has a different boot record maker).
`INFO.TAT` carries "(c)Infogrames 1993".

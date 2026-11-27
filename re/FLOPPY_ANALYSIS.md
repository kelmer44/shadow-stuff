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
- Each CD function was compared with the floppy by its instruction skeleton (numbers ignored): **game code: 229 same, 150 tweaked (>= 0.9), 85 changed (0.6 to 0.9), 167 absent** (no match above 0.6 anywhere in the floppy). Runtime library code: 41 same, 1 tweaked, 2 changed, 61 absent (CD-only library pieces). 41 floppy functions have no CD counterpart (`floppy_compare_code.json`, `floppy_only`).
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

## 6. Suggested order of the floppy reading
1. Menus and the in-game key dispatch (everything the player touches), then the save file (`INIT` / `ctu0.sav`).
2. The puzzle screen and the frame flip.
3. Music and sound start (what the floppy plays and when), the timer module.
4. Scene data differences beyond sound (walk areas, exits, hotspots) and the changed art.
5. Start-up and the main loop (what a floppy start does in order, without detection).

## 8. Read so far (Step 57; all READ in Ghidra / disassembly, none run)
Floppy menu module is `108b` (CD `112a`); its functions line up with the CD's one to one, in the same order.
| Floppy | CD | Finding |
|---|---|---|
| `108b:2977` key dispatcher (158 B, CD 336 B) | `112a:38f4` | Same keys and same actions: Tab = verb popup, T = talk, U = use item, I = journal, O = inventory, P = pause, Enter = dismiss text, D = main menu, G = take, L = look, M = map. **Missing on the floppy: the code word ("Test OK") and the right-button-as-Tab translation.** It ends with the same wait for all keys released. |
| `108b:2547` map gate | `112a:37bf` | **Same scene ranges** (chapter 0: scenes 0 to 0x16, 0x1E to 0x34, 0x3C to 0x52; chapter 6: 0 to 0x16) and the same story-variable tests. Missing: the stop-sample call and the speech-playing test (no voice). |
| `108b:13f5` main menu (377 B, CD 741 B) | `112a:1e9e` | Same four entries and keys: S save, L load, T options, X quit (`1a52:015e`); arrows move the selection with wrap, Esc cancels, Enter selects; the selection is remembered. No mouse movement, no sound stop. |
| `108b:113f` options (694 B, CD 1,735 B) | `112a:17d6` | **Six rows, different from the CD's five:** music volume, sample volume (both 0 to 15, stored x8), a **3-position row** (stored as 2 minus value), a **0 to 15 "speed" row** (default 13), a **save drive letter A to Z** (default C, used by the save and load screens, written at start-up), and a **5-way language row** using availability flags. **No voice-mode row.** Initial values: music 127, sample 127, speed 13, language 2 (Spanish). |
| `13f2:1fa3` frame pacing (CD `168f:0000`) | | **Different mechanism, now RUN and settled (Step 58, `tools/emu_floppy_pace.py`, `emu_floppy_pace_result.txt`).** The CD waits a fixed number of timer interrupts per tick. The floppy regulates a **target frame rate**: the present routine (`2071:0111`) waits for one vertical retrace and counts a frame; a timer hook installed with period 60 copies the count once a second (so `DS:4180` = frames in the last second); the pacing routine compares it with the speed row (`DS:23D6`, 0 to 15, default 13) and, when they differ by more than 1 and the measurement changed, lengthens or shortens a delay by one retrace (`DS:32F8`, starts at 5), then waits that many retraces. Timer 60.0011 Hz (same divisor 19,886 as the CD), retrace 70.086 Hz in mode 13h. The real routine equals the model on 3,000 of 3,000 states (a wrong model differs on 532 of 1,500). |
| `13f2:1e9c` controller | `168f:2100` | No mouse; click flag = Enter or the 0x80 key bit (Step 55). |

Consequences for the port (inferred):
- **Game speed (rows P007, P008, decision D11) cannot be taken from the CD's table**, but the result lands in the same place. On a machine fast enough that only the waits count, the floppy's ticks per second for speed row 0 to 15 are 2.0, 2.8, 3.9, 4.7, 5.8, 6.4, 7.0, 7.8, 8.8, 8.8, 10.0, 11.7, 11.7, 13.9, 14.0, 14.0 (closed-loop simulation with the real regulator logic). **The default (13) gives about 14 ticks a second**, the same as the roughly 14 a second measured in the CD capture and close to the CD's speed 0 (15). The floppy cannot go faster than about 14 because the delay stops shrinking once it is within one frame of the target. On a slow 1992 PC the regulator adapts to what the machine manages.
- For the engine on the floppy: a game tick every 1 / 70.086 s times (1 + delay), where the delay follows the rule above; the simple option is a fixed rate from the table above for the chosen speed row.
- The options screen of a floppy build needs its own rows (3-position row, drive letter, no voice mode); the engine's drive-letter row has no equivalent in ScummVM and can be dropped or hidden.
- The code word and right-click-as-Tab belong to the CD only.
- The map gate fix (chapter and scene ranges) is common to both.
- Not read yet: the frame flip, the verb popup, inventory and journal (these matched the CD's well, ratios 0.7 to 0.95, so they are probably small changes), music start, start-up.

## 9. Saved games on the floppy (Step 59; read in Ghidra + the real `INIT.SAV` decoded with `tools/floppy_sav.py`)
| | CD | Floppy |
|---|---|---|
| File | `CTU<n>.SAV`, n = 0 to 9, in `C:\INFOGRAM\SHADOW.CD\` (drive letter from the options) | `<drive>:ctu<n>.sav`, **n = 0 to 9, drive letter chosen in the options row (default C), current directory** |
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

**The copy protection (`139a:0284`; CD `14ce:0aed`, dead there).** The floppy main loop (`1052:01a8`) runs it after the title loop and before play: "ENCUENTRA LA PLAZA: <letter> <number>" (find the square) with a 3 x 3 grid of star pictures from the floppy-only sprite `PRO.TEK` (`A05.PAK`); the two rounds are called "Primera Constelacion" and "Segunda Constelacion". The player has to pick the constellation printed at that map reference in the **paper manual**; the program checks the chosen cell, allows three wrong tries in a row per round, and if the third fails it calls `13f2:0240` (the program ends). **A ScummVM floppy build should skip it** (nobody has the manual; ScummVM does this for other games too).
- **Correction to an earlier note**: Step 35 called `14ce:0aed` / `14ce:0d6a` on the CD a "second puzzle, dead code". It is this protection screen, which the CD keeps but never calls (the CD is its own protection).
- The map reference shown is a letter 'A' + (0 to 10) and a number 1 to 16 (`DS:4988`, `DS:498A`), the symbol sheet is 11 x 16 cells (`DS:03CC` per row, 44 bytes a cell); the other eight cells get random other symbols.

## 7. Not yet done
- No floppy routine has been run in Unicorn yet (the decoder `tools/cc1.py` and the loader emulation `tools/emu_tatou.py` are the only things run).
- The 41 floppy-only functions and the 'absent' list have not been looked at one by one.
- Floppy `TATOU.COM` install and disc-change behaviour (`CONFIG.TAT`: five disc prompts, `ctus.cc1`) is out of scope for ScummVM but unread.

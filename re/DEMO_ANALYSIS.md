# The two demos (4 Dec 2026): first look

Inputs: `sotcdemo1/`, `sotcdemo2/` (untracked). Programs for Ghidra: `re/demo/` (untracked). Nothing was run, neither the
original nor the port; no engine file changed.

| | demo 1 ("Playable demo" menu) | demo 2 (BA.EXE) |
|---|---|---|
| Program | packed: BA.CC1 entry 0 -> `re/demo/DEMO1.EXE` (93,196 B; floppy is 96,828) | not packed: BA.EXE 73,652 B; BA2.EXE = same load image except 5 bytes + Borland debug table |
| File dates | Dec 1992 | Aug-Sep 1992 |
| Languages | E.CC4, T.CC4 | A.CC4 (English), T.CC4 |
| Scripts R00.CC4 | 18 scenes, 48 scripts, all parse | 18 scenes, 79 scripts, all parse |
| Data | A00, D00, MUS (1 song), SMP (1 voice sample), RES | A00, D00, MUS (1 song), RES; no SMP.PAK, no E.CC4 |
| RES.PAK | one packed blob, floppy-like; 7 parts as the floppy | one packed blob; 6 parts (no second palette) |

- All PAK type-1 entries decode with `re/tools/pakdec.py`.
- "All scripts parse" with the CD disassembler says the operand sizes fit; it does not say each opcode means the same.
- `re/tools/tds_symbols.py` -> `re/demo/BA2_symbols.txt`: 723 global symbols with segment:offset (segments relative to the
  load image). Function names for an early build of the engine; they may help name the CD and floppy functions too.
- DEMOA.BAT cannot be read (macOS quarantine/permission), so how demo 2 is started is unknown. BA.EXE holds the strings
  "Press SPACE to play" and "Press SPACE to return to the demo": expected to be an attract mode that can be played.

## What the engine lacks (read from the source, not run)
1. No detection entries. R00.CC4 md5: demo1 `a46311d277bcc44015686f725901ce1b` (4108), demo2 `1b37d3e411ead9831bea1f43b5f86f86`
   (5681, md5 of the first 5000 bytes). E.CC4 `4b8efe65c99522569aeed4661c16fe08` (4630), T.CC4 demo1 `c7f2405131bc4b6c77960371fb4de5ea`
   (5942), A.CC4 `adf29138836b33fbb914beb7f6ce59d3` (6503), T.CC4 demo2 `357609013918baf4b35a45db79867def` (7013).
2. `GF_DEMO` exists but nothing sets or reads it.
3. Language letter 'a' (demo 2 English) is not handled.
4. Start scene: without a CD flag the engine starts at module 5; the demos only have module 0.
5. RES.PAK of demo 2 has one part fewer than the floppy loader reads.
6. Unknown until the programs are read: start scene, intro/main loop, the SPACE switch, which interface (keyboard
   floppy-style or mouse), pacing, copy protection, end of demo.

## Demo 1 program (4 Dec 2026, read in Ghidra and disassembly; nothing run)

**It is the floppy engine.** Of 426 functions, 364 have an identical instruction skeleton in the floppy program, 13 are close
(>= 0.9), 16 changed, 33 not found (`tools/demo_match.py` -> `demo1_match.txt`; the same file gives demo 2 symbol names).
Not found includes artefacts of the method (tiny stubs, bad function sizes), so it is not a list of real differences.

- **Start** (`1376:0bb4`): chapter 0, scene 0, hero at (160, 190). No other chapter exists. No separate intro loop and no
  protection call seen in `main` (`1052:01a0`).
- **Demo / play is script driven.** Script variable 1000 (`DS:3118`): 0 = demo, 1 = play. Scene 0 is the slide show;
  the click flag (variable 32: Space or Enter) fades to scene 13, which sets variable 1000 to 1. Scripts in scenes 13-16
  return to scene 0 on the click flag, or after 1000 ticks without the player moving
  (variables 1007-1009).
- **Banner**: every tick `main` draws, centred at y = 10, text colour 0x77 with an 8-way outline 0x78 (`108f:199b`):
  "Press SPACE to play" (variable 1000 = 0) or "Press SPACE to return to demo". Strings are in the program (`DS:0094`,
  `DS:00BC`), English even in the French run.
- **Keys**: demo mode: only Esc (quit question), Enter (cut text), P (pause). Play mode: `108f:21c5`, scancodes Tab, T, U, I,
  O, P, Enter, D, G, L, plus Esc. Same letters as the floppy as far as read.
- **No save, no load**: both routines are stubs returning 0 (`108f:08a4`, `108f:08b3`). The disk menu itself remains.
- **Death** (`DS:3334` set): `main` loops calling the load stub until it returns non-zero, i.e. forever. Whether any demo
  script can set it is not checked.
- `main` keeps the floppy's palette swaps for chapters 7 and 2; unreachable here.

## Engine support for demo 1 (4 Dec 2026, uncommitted on `shadow-adapt`)
Done: detection (English, French; `GF_DEMO | GF_FLOPPY`), start at 0/0 with no intro or protection, banner, slide-show keys,
Esc quit question, no save or load, no caption / puzzle / map key (the demo's tick `1376:202c` has none; its scripts use
variable 1009 as the idle counter, which opened the puzzle and crashed on the missing `A07.PAK`).
Run in the port (autoplay harness, English and French): slide show with banner, Space to the playable scene, inventory,
disk menu with a dead Save, quit question and "N", Space back, an exit to room 0/14, return to the slide show when idle.
Not done / not checked: nothing compared with the original running; sound not heard; rooms 0/15 and 0/16, talking and using
items; one banner frame after a script background change; Pause. Seen, not changed: Esc in play does nothing in the
floppy game in the port, though its main loop appears to test for it (`1052:01c9`) — check separately.

## Demo 2 program (4 Dec 2026, disassembled with its symbols: `tools/dis_demo2.py`; nothing run)

- **Languages**: `ba` reads `T.CC4` (`DEMOF.BAT` is `adlibm` + `ba`); with any argument, and always in BA2.EXE (one filename
  byte differs from BA.EXE), `A.CC4` (`_main`, pointer at `DS:16AE`).
- **Same as demo 1**: start 0/0, hero (160, 190); mode = script variable 1000; key table (`_TestKey`, same scancodes);
  Esc / Enter / P only in the slide show; `_Save` / `_Load` are empty; tick (`_EngineLoop`) without puzzle or caption;
  RES bundle read as font, bubble, hero, icons, items, palette (no flash-back palette).
- **Scripts**: handler table `DS:172E` (demo 1 `DS:38B6`), compared by instruction skeleton (`tools/demo_opcodes.py`; numbers
  ignored). Only 0x1A, 0x52, 0x59, 0x63-0x67 differ; demo 2's scripts use none of them but 0x52 (speech), where demo 1 only
  clears one extra word.
- **Differences from demo 1 that the port would need**:
  1. Banner: one plain print at (0, 0), colour 0x77, no outline or centring; the second text is
     "Press SPACE to return to the demo " (`DS:009D`, `DS:00B1`).
  2. No chapter 7 / 2 palette swaps in `_main`.
  3. Death does nothing: `_CallTracy` returns at once.
  4. Quit question (`_ExitToDos`) takes the O or Y key in either language.
  5. The controller lacks demo 1's wait for the action key's release.
- **Port work expected**: detection (R00 with `A.CC4` / `T.CC4`), language letter A, a 6-part RES bundle, a way to tell the
  two demos apart, items 1 to 5 (4 and 5 to be checked against the port's code).
- **Not read**: menus, inventory, journal and speech windows (the matcher puts several below 0.9: earlier layouts possible),
  sprite loading (0.89), music start-up. MUS.PAK holds an `ADLM` song like the others.

## Demo 2 in the port (4 Dec 2026, uncommitted on `shadow-adapt`)
Added: detection (English, French; `GF_DEMO_EARLY`), `A.CC4`, 6-part RES, banner, action key value 128 (its scripts test the
bit; Space did nothing with 1), speech bubble (flat fill, centred padding; its sprite has 8 pieces, not 9), inventory
layout and no U, notebook screen, options layout and its up-from-top jump, quit box.
**Corrections to demo 1** (read now, were wrong or missed): action key is Space only, not Enter, and it holds the game until
released (`1376:1f13`); the quit question takes O or Y; the quit box is at x 100..220.
Run in the port by script: slide show end to end, Space, inventory, notebook, disk menu, options, quit question, an exit;
demo 1's route again. Screenshots only; nothing compared with the original running.
**Not read / not done**: choice menu drawing (`_AffQcm`; demo 2's scripts open none that was seen), command bar logic,
text timing. Seen in the constant comparison and not handled: demo 1 has no 50-tick minimum for text duration (floppy has,
`1829:023b`), its journal (`108f:10b6`) and options (`108f:0bd2`) differ from the floppy's in some constants and calls.

Regression: floppy route `day1_01_arrival` passes with the unsupported-game warning switched off in a copy of `test.ini`
(with the file as it is, the harness stops at that warning dialog since the entries are marked unstable).

## Demo 1 against the floppy: what still differs (4 Dec 2026, read; not run, no engine change)
`tools/demo1_diff.py` (immediates not masked). "Demo 2" says whether it was also seen there.

| # | demo | floppy / port today | demo 2 |
|---|---|---|---|
| 1 | keys are handled every tick of play, also during speech and fades (`1052:034e`) | gated (port: `isKeyInputEnabled`) | same as demo 1 (`_main`) |
| 2 | Get with nothing in front says text 5, "There's nothing to take !" (`1937:0323`) | silent | same (`_WantObject`) |
| 3 | text duration has no 50-tick minimum (`17cf:0405`) | minimum 50 | no such compare in `_InitDisplayText` |
| 4 | the taken item is not made the inventory selection (no `DS:37CE`) | it is | not stored by `_WantObject` |
| 5 | options change the music volume only on accept (`108f:0bd2`) | live (port: live except demo 2) | same, done |
| 6 | notebook: Esc runs the text effect once more before leaving (`108f:1248`) | no | not applicable (own screen) |

Looked at and not counted: page-turn busy loops (CPU-speed delays) and that sound ignoring volume 0; choice menu not waiting
for key release (demo 1's scripts open no menu); debug drawing in zone tests (`DS:332E`); noise and look "differences" that
were the matcher pairing the wrong function. Not diffed: `108f:030b`, `0454`, `1792`, `1abf`, `17cf:0a0e`..`0ad7`, `14bd`,
`19f6:0060`, `05fb`.

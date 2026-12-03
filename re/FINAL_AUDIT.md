# Last pass: engine against the decompiled original (3 Dec 2026, Step 212)

Engine `scummvm-shadow` at `c2409d798c7`, **not changed**. Original side: CD `SHADOW.EXE` disassembled with `tools/disasm.py`
(Ghidra held another program that day), floppy with `tools/dis_exe.py` where said.
Evidence: **run** = both sides executed; **read** = disassembly against engine source.

## New differences
| Row | Weight | What happens | Original | Engine | Evidence |
|---|---|---|---|---|---|
| P110 | high | A used-up or given-away item stays selected: its icon stays in the verb bar and `U` does nothing. The scripts remove items with **-1** (252 `set` commands) far more often than 0 (10, any variable class) | `112a:3873`: status **below 1** means gone; step to the previous owned item. Selected index 1 or lower: no selection. Floppy `12e9:000d` identical | `inventory.cpp` `testSelectedItemRemoved` and `testSelectFirstItem` test `== 0`; the first also scans from index 1 down to 0 | **run** (`112a:3873` in Unicorn; `inventory.cpp` compiled): selected 5 set to -1: original 3, engine 5. Selected 1 set to 0: original none, engine 0 |
| P111 | low | CD, voice-only mode: **Left arrow** in a choice menu replays the highlighted line | `1b34:0ae6`: direction bit 4 sets DS:463C = FFFF, so the next draw plays the voice again | `Dialog::update` handles up and down only | read |
| P112 | low | CD, text-only and voice-only: the accepting click or Return is not waited for, so it may also act on the scene | `168f:1fc8` waits for key and mouse release in **every** voice mode | waits only in mode 1 (this settles the "unproven" K8 / D5 of `LOOP_GAPS.md`) | read; effect in play not seen |
| P113 | low | A scene change ends a scripted animation state of the hero that the original keeps | `18dd:0154` only writes the input lock word (DS:2E28 = 0); floppy `1611:000a` likewise | `resetVars` calls `unblockInput`, which also sets hero status 2 to 0 | read; no scene found where it shows |
| P114 | trivial | Script command 0x2D leaves the animation's frame count; command 0x44 disables one matching box | 0x2D sets count 0; 0x44 disables **all** matching rows | `setupActorAnim` keeps the count; `removeBlockingRect` removes the last match | read + data: held frames only for 0x2D; the doubled boxes of 0x44 are in exclusive or alternating branches, so neither should be visible |

## Already open, confirmed still in the code
P106, P107, P108 (walking detours and walk-to flags; run earlier, Step 202).

## Checked and not a difference
Opcode registration against the 104-slot table (the commands the engine leaves empty are never used by either release, except 0x1A, which it implements);
walk-target clamping; exit entry placement and exit walk-off; direction-toward and face-target; animation stepping and the portrait step;
talk start / restore and the dialogue line; hover / take text rule; map gate; U key; zoom windows; white tint; health regeneration;
cut-scene sample retrigger (sample 0.13 s, shorter than a repetition).

## What this pass did not do
Read against the original: `script.cpp`, `actor.cpp`, `scene.cpp`, `shadow.cpp`, `talktext.cpp`, `dialog.cpp`, `inventory.cpp`, parts of `screen.cpp`.
`saveload.cpp` and `animationmgr.cpp` were read but not compared field by field. **Not re-read**: `comet_gui.cpp`, `graphics.cpp`, `resource*.cpp`,
`unpack.cpp`, `music.cpp`, `input.cpp` comparisons (they rest on the earlier run tests). Floppy only for P110 and P113. Museum not looked at.
Nothing was seen in a running game.

## Note, 3 Dec 2026: the user's DOSBox observations
- P110: the user reports that the original does this too. Re-checked with the whole original running in the emulator (past the intro, item flags and selection
  written by the test, not by a script): selected item 5 set to -1 or 0 gives selection 3 within 5 frames; selected item 1 set to 0 gives none.
  This disagrees with the report. What the user did is not yet known. P110 is open, not to be fixed until settled.
- P111: the user reports that Left does nothing in DOSBox. The claim is for voice-only mode and rests on reading alone; the voice mode used is not yet known.
- Second P110 check (same day): the user used the telegram and the diary in the first room and reports both stayed in the verb bar. Emulator, whole original, chapter 1
  scene 2, the room's own scripts 8 / 16 (started by the test) removing the item: the flag becomes -1 and on the next frame the selection goes from the telegram (2)
  to the diary (1), or from the diary (1) to none. The verb popup itself was not drawn. Needs a DOSBox screenshot to settle.
- **P110 settled and fixed (3 Dec 2026):** the user checked again: the icon seen in DOSBox is the notebook, as the original code predicts. Fixed in the working tree
  (`inventory.cpp`, `inventory.h`, `comet_gui.cpp`), uncommitted. Also found while fixing: with nothing selected the CD verb bar picks the first owned item,
  the floppy verb bar shows none (`10bb:0003`).
- **P111 confirmed and fixed (3 Dec 2026):** the user checked in voice-only mode: Left plays the line again. Fixed in `dialog.cpp`, uncommitted. CD only
  (the floppy menu update `1893:0005` tests only the up and down bits).
- **P112 confirmed and fixed (3 Dec 2026):** the user saw it in text-only mode (one Enter skipping several lines). The accept now waits for the release in every
  voice mode (`dialog.cpp`). This also closes K8 / D5 of `LOOP_GAPS.md`.

# The game tick, scene / chapter change, the animation step and the main routine (Step 35)

Read from the machine code and run in Unicorn: `tools/emu_step35_tick.py` (tick, scene change, chapter change, step-all-animations; 3 seeds x 3000 runs each, all identical, `re/emu_step35_tick_result.txt`; 7 of 7 wrong models caught)
and `tools/emu_step35_main.py` (the whole main routine; 3 seeds x 2000 runs, all identical, `re/emu_step35_main_result.txt`; 9 of 9 wrong models caught). Models: `tools/step35_tick_model.py`, `tools/step35_main_model.py`.
Every routine they call is a stand-in that logs its name and arguments (all verified in earlier steps, except the two start-up routines and the puzzle, see below). Compared: whole data segment and the ordered call log.

## `168f:23cf` game tick (far, no arguments) - the order that matters
1. DS:2E1A/2E1C (32-bit tick counter) += 1; DS:3D48 += 1.
2. If DS:2DF4 != DS:2DF2 (next chapter != current): chapter change. If DS:2DFA != DS:2DF8 (next scene != current): scene change.
3. Copy background to the work screen `2004:0126`; if DS:60E2: look-hotspot `1c9c:029b`; if DS:60DA: take-hotspot `1c9c:01f5`; player controller `168f:2100`; run all scripts `18dd:254d`.
4. **If DS:3D4A != 0: return here** (nothing is drawn, the per-tick flags DS:60E4 / 60DA / 60E0 / 60E2 are **not** cleared, and DS:3D4A is not cleared by the tick; the main routine reacts to it, see below).
5. Otherwise: exit-box outlines `1b34:15f4`, step animations `168f:1438`, move actors `168f:1e9e`, depth list seed `168f:0939` and insert `168f:1f2e`, hover hotspot `1c9c:0130(0)`, draw layers `1b34:13e5`.
6. By the mode byte DS:0568: 0 -> frame housekeeping `1b34:0caf`; 1 -> speech tick `1b34:0b52` if DS:3D50 != 0 or byte DS:3D62 != 0, menu update `1b34:0966` if DS:3D54 != 0, voice tick `1f04:0516`; 2 -> same but the speech tick only for byte DS:3D62 != 0. (Mode 1 is set by the main routine at start: text and voice.)
7. Place caption `112a:005a` if story variable [DS:3B2A + 2*DS:4278] < 100 (signed) and [DS:3B2A + 2*DS:4276] == 1; end of tick `1b34:0003`; counter `1d54:0614`; DS:3D4A := 0 (when it was non-zero: unreachable after step 4, kept in the code); the four click flags DS:60E4, 60DA, 60E0, 60E2 := 0.

## `168f:179a` scene change
Show/hide cursor `1062:01a1(0, 0x40)`. If DS:2E76 != 0 and (the player's mode DS:2E5C == 2 and x (DS:2E54, signed) < 0x13F, or DS:2E5C == 4 and x > 0): the change is **refused** and only DS:2E56 := DS:2E7A (the player's y gets its "stay" value); return.
Otherwise: free the slot file if set `168f:0c7b`; previous scene DS:2DF6 := DS:2DF8, current DS:2DF8 := DS:2DFA (next); previous chapter DS:2DF0 := DS:2DF2, current DS:2DF2 := DS:2DF4; stop the player `168f:11f2(DS:2E54)`; bytes DS:2E86 := 1, 2E6B := 0, 2E6D := 0, 2E84 := 0, word DS:2E80 := 0, DS:2E82 := 0x13F, byte DS:2E85 := 0xC7 (the clip window / zoom limits), DS:3D2E := 0; load the scene script `18dd:01f5`; find entry / exit `168f:1559(DS:2DF6, DS:2DF0)`; cursor `1062:01a1(0, 0)`.

## `168f:1849` chapter change
If DS:2DF4 != 0xFFFF: free unused slots `168f:0106`, free slots and vector file `168f:0c66`, set the chapter file names `168f:0cb3(DS:2DF4, DS:2DFA)`, then scene change.

## `168f:1438` step all animations
For the ten actor records (0x34 bytes from DS:2E54): if the word at +0x1A (in use) is non-zero call `168f:120d(record)`; then `168f:12f1(record 10)` (talk portrait, with its pacing).

## `1062:09d4` main routine
Start: DS:4284 := 1, byte DS:0568 := 1; CD drive from `2216:006f` into DS:42A6; select that drive `2769:0026` (0xFFFF = failure: message `26b1:000c(DS:0520)` and exit `25a8:0006(0xFFFF)`, then the code carries on if the exit returns); copy "\SHADOW" into a local buffer; `15d7:003f("cd shadow")`; start-up checks; DS:5DA4 := 9, DS:5DA2 := 0; resident resources; cursor `(0, 0)`; DS:5D90 := byte DS:5DA8, DS:5DA8 := 0; cursor show/hide `(0, 0x40)`.
**Intro loop** while DS:3D60 == 0: key byte DS:5A06 == 1 (Esc) -> DS:3D60 := 1; == 0x1C (Return) -> dismiss text; == 0x19 (P) -> pause screen; DS:2DF8 == 0 and DS:2DF2 == 0 (scene 0 of chapter 0) -> DS:3D60 := 1; then one tick.
After it: wait for inputs released `112a:0006`; if chapter DS:2DF2 == 5 then next scene DS:2DFA := 2; if == 9 then DS:2DFA := 9; clear work screen, present; DS:5DA8 := byte DS:5D90; cursor `(0, 0)`.
**Main loop**, forever: (a) chapter 7 scene 1 and DS:0566 == 0: three palette copies `2699:000f` (0x300 bytes), clear, present, set palette, DS:0566 := 1; (b) chapter 2 scene 0x16 and DS:0566 == 1: two copies, set palette, DS:0566 := 0; (c) if the story variable [DS:3B2A + 2*DS:4274] == 1: copy screen `24cb:000e`, run the **puzzle** `14ce:0524` and store its result in that variable, reload the background `1b34:1547`; (d) if DS:3D54 == 0 (no menu) and chapter != 3 and byte DS:2E6D != 4 and DS:3D2E == 0 and DS:3D50 == 0 (no text): key dispatch `112a:38f4`, else if key == 0x1C or (DS:5A0C bit 0 and DS:3D50 != 0): dismiss text `168f:1f9f`; (e) tick; (f) if DS:3D4A != 0: repeat `112a:109f` (menu / load-screen) until it returns non-zero, music stop, DS:3D4A := 0; (g) fix selected item `112a:3873`.
So the **only way out of the game is inside the called routines** (the quit question / exit routine `168f:0263`), and **DS:3D4A is "open the main menu"**: it makes the tick skip its drawing, then the main routine runs the menu screen.

## Not covered
Start-up checks `1062:01c2`, resident resources `1062:05ef` and the puzzle screen were stand-ins in the main-routine test (the first two are start-up, the puzzle's board logic ran in Step 18). The stack offset of the local buffer (0xFF9A) is the harness's.

## Small routines run in the same harness (same method, `emu_step35_tick.py`)
- `168f:0c0b(ch)` patch chapter digits: signed `idiv` by 10 of the chapter number; byte +1 of each of the three file-name templates (far pointers DS:422E, 4232, 4236: the `A0n.PAK`, `D0n.PAK` and `R0n.CC4` names) := tens digit + '0', byte +2 := units digit + '0' (low bytes: a chapter number of 100 or more or a negative one writes odd characters; the game uses 0..9).
- `168f:0cb3(ch, scene)` sets the next chapter DS:2DF4 and next scene DS:2DFA, then calls the digit patch.
- `168f:09a9` clears the two story-variable tables (DS:3B2A and DS:392A, 0x100 bytes each) through `2695:000a(ptr, 0x100, 0)`.
- `168f:1f9f` dismiss text: DS:60C4 := 1, DS:3D50 := 0 (no text on screen), voice stop `1f04:01d4`, then **waits until the key is up** (byte DS:5A06 == 0) or, when byte DS:5DA8 is non-zero, until the mouse button word DS:5A0C is 0 (busy loops: an engine waits for the release event instead).
Results in `re/emu_step35_tick_result.txt`, wrong models in `re/emu_step35_tick_mutation_result.txt`.

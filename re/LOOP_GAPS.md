# Loop gaps: what the loop driver found, what it could not reach (30 Nov 2026, Step 128)

Scope: every screen loop of `comet_gui.cpp`, run against the original. The engine was **not changed**; every difference below is the engine as it stands. Evidence files: `port_saveui_result.txt`, `port_mainmenu_result.txt`, `port_inventory_result.txt` (scenarios, generators and comparers in `port_tests/gen/gen_*.py`, `compare_*.py`; engine kinds `kind_saveui.cpp`, `kind_mainmenu.cpp`, `kind_inventory.cpp`).

## Summary (all screen loops driven so far; the engine is unchanged)
| Screen | Original routine | Scenarios agreeing | Real gaps (worklist row) |
|---|---|---|---|
| Save screen | `112a:0cac` | 8 of 48 (**after the P097 fix, Step 146: 180 of 180**) | empty name saved, typed names lost, packed rows (P097, fixed) |
| Load screen | `112a:109f` | 22 of 34 (**after the P097 fix: 121 of 121 compared**) | wrong game loaded (P097, S3 / L1, fixed) |
| Main menu | `112a:1e9e` | 16 of 41 (**after the P098 fix, Step 147: 221 of 221**) | returns 0, hotkeys keep selection, uninitialised selection (P098, fixed) |
| Options, CD | `112a:17d6` | 23 of 52 | returns 0 after OK (P100) |
| Inventory | `112a:2998` | 47 of 48 | original click-after-arrow quirk (P099) |
| Verb bar | `112a:2e01` | 52 of 52 | none (depends on P098 / P100) |
| Journal, CD | `112a:24bd` | 32 of 32 (Step 152; was 14) | voice in text-only mode fixed (P101) |
| Town map, CD | `112a:32e2` | 35 of 40 | pointer clamp only (T1, no row) |
| Choice menu | `1b34:0966`, `168f:1fc8` | read only | accept waits for release (D5, row P046) |
| Game tick / main loop, intro | `168f:23cf`, `1062:09d4` | co-run, 718 ticks, 704 pixel-identical | text speed never initialised (C1, P103); history-dependent polygon draws in a scripted reveal (G2, P102) |
Not driven: floppy options and map, copy protection, puzzle loop, speech bubble run, music player. The co-run covers the CD intro (chapter 9, scenes 0-2) only, with no input.

## How a scenario is checked
- Original: the real routine in Unicorn, fed a script of semantic steps (move to a row, click, press a key, hold 4 polls then release 4).
- Engine: the real loop (`GuiSaveLoadMenu::run`, `Gui::run(kGuiMainMenu)`, `Gui::run(kGuiInventory)`) on ScummVM's null backend, the same steps as key and mouse events on a virtual clock, real RES.PAK / text data, save files in a sandbox folder. Sub-screens of the main menu are replaced by stubs on both sides (they log the call and return scripted values).
- Compared: return value; for the save screen the files written and the name stored; for the main menu the order of sub-screens entered and the selection kept; for the inventory the item selected and the 'to be used' mark.
- Comparer self-check: results built from the original's own answers agree 48 of 48 (the comparer does not invent differences). The engine runs differ in 40 of 48 (save screen), 25 of 41 (main menu), 1 of 48 (inventory), so the comparers do tell engines apart.

## A. Confirmed by running (original answer versus engine answer)

### Save screen (8 of 48 scenarios agreed; **fixed in Step 146, now 180 of 180**; the table is what was found)
| # | Finding | Evidence |
|---|---|---|
| S1 | Click or Enter on an empty slot saves a file with an **empty name** and returns 'saved'. Original: beep, nothing saved, screen stays. | cases 0, 2, random 0, 5, 8, 11, 15, 20: `ret 1 vs 0` |
| S2 | **Typed names do not work.** The first letter only opens the editor and is not added; the letters after it are swallowed; Enter then never ends the screen (17 of 48 scenarios never end). Cause: the frame wait (`syncUpdate`) reads and discards pending key events before the editor's own loop sees them. | cases 3, 5, 7-12, 14-17, 22, 43, 45: `engine never ended`; case 13 (36 letters typed) saved 'QR' |
| S3 | **Slot numbers.** The engine packs the existing files into rows 0..n by sorted name; the original's row is the file number. A click on row 3 when only file 3 exists: original saves over it with the same name; engine puts that file in row 0 and saves **an empty name over file 3**, destroying its name. | case 1 (`saved [''] vs ['OLD']`), 18, 21 |
| S4 | Click or Enter on a **named** slot: the original re-saves it under its name; the engine has no such mapping when the slot holds a packed file of another number (see S3). | cases 18, 21, random 2, 3 |

Hidden behind S2 (found by reading `handleEditSavegameDescription` next to the original's `0979`, **not run** because S2 stops the typing; to be run after S2 is fixed): the engine keeps the old name and appends to it (the original clears it when the editor opens); it takes any key from Space to z, lowercase and punctuation included (the original: letters A-Z stored in capitals, digits, Space only; German Z/Y swap); the width limit is 130 for every key (original 128 for letters, 130 for Space); Backspace deletes any character; no beep on refusals.

Agree: Esc and right click leave the screen without saving (cases 19, 20), arrow keys move between rows with wrap when used before typing is involved.

### Main menu (16 of 41 scenarios agreed; **fixed in Step 147, now 221 of 221**; the table is what was found)
| # | Finding | Evidence |
|---|---|---|
| M1 | **The return value is always 0.** Original: `2 - result of the sub-screen` (1 when a save / load / options finished, 0 on Esc, -1 for a result of 3). Consequence read in `contracts/input_layer.md`: the verb popup that opened the menu **closes when the menu returns non-zero**; the engine's popup stays open after a finished save or load. | 19 of 41 scenarios `ret 0 vs 1` |
| M2 | **The hotkeys S, L, T, X do not move the highlight or the remembered selection.** Original: the key sets the selection to that entry before the sub-screen opens, so the next Return acts on it and the menu reopens on it. Engine: selection stays where it was. | cases 4, 5, 6, 19, 20, random 11 (`order 'TL' vs 'TT'`), 14, 16 |
| M3 | **The remembered selection is never initialised** (`GuiMainMenu` constructor body is empty): filled with 0xAA bytes, the member reads -1431655766, and the first highlight is drawn from it. The original starts at the data segment's value. | `freshsel` in the results |
Agree: Esc, right click, Enter, arrow keys with wrap (4 downs back to start), click and hover on an entry, hover then arrow, Quit answered No, which sub-screen opens for each key and click.

### Inventory (47 of 48 agree)
- Agree: empty list (any key, Esc, click, right click), Return selects, U uses and marks the item, Esc, right click, click on a row, click beyond the list, hover then Return, preselected current item (near and far), scrolling down and back, clicking the scroll arrows, exactly 10 and 11 items, one item, item number 0, random sequences.
- One difference: the first **click after an arrow key acts twice** in the original (the key-repeat counter stays high until the next non-arrow input, so the click is not waited for and is read again). This is an original quirk that depends on how long a click is held (4 polls in the script); the engine acts once. Related row: P010 (key repeat). Not certain whether to copy it: a real click is held for many polls, so it probably shows in play, but the test does not prove the hold time.
- Observed in passing: holding an arrow for 4 polls moves the original 4 rows (repeat while held); the engine moves one row per press (`waitForKeys`). Same area as P010.

### Verb bar (52 of 52 agree)
Kind `verbbar`, original `112a:2e01`. All 52 scenarios agree: keys T G L U O D, Return on every verb, Tab, Esc, right click, click and hover on a verb, left / right arrows with wrap (incl. after hover), selection kept after a verb key, sub-page results 0 and 1 (stub pages; map verb not run). The loop itself is correct; its one outside weakness is that it relies on the main menu's return value (M1): the engine menu returns 0, so the bar stays open after a finished save / load where the original closes it. Result file `port_verbbar_result.txt`; the comparer was checked by shifting every expected value (52 of 52 then differ).

### Options screen, CD (23 of 52 agree)
Kind `optloop`, original `112a:17d6`. Sliders (keys, click, default buttons), voice mode (live, kept after Esc as in the original), language (wrap, ends, unavailable skipped), game speed, Esc / right click leaving the old values, row kept: all agree. Differences:
- **O1 (fixed in the working tree, Step 151: 50 of 52 agree): `run()` returned 0 even after OK** (28 scenarios `ret 0 vs 1`); the original returns 1 when the screen is accepted. The main menu closes when the options screen returns non-zero, so after OK the engine's main menu stays open (same cause as M1; together they decide what the player sees after Save / Load / Options).
- Two random scenarios (random 6, random 19) differ by one row or one slider step; they depend on how long a key is held (the engine repeats the held key every frame, the original every loop pass); not resolved, listed as unexplained. Keys held a fraction of a frame are lost by the engine (a key down and up between two event reads), which a real key press (50 ms or more) does not do.
Result file `port_optloop_result.txt`.

### Journal (CD) (32 of 32 agree after P101, Step 152; was 14)
Kind `journal`, original `112a:24bd`. Return value (Return 1, Esc / right click 0), the pointer after Left / Right (shifted by 0x72 only when it was on the page being left), click on a page, hover, and keys at the first and last page all agree. **J1: the engine starts the page voice in every voice mode** (`handleReadBook` calls `playVoice` for every page above 0); the original plays it only when the voice mode is 1 or 2 (text only = 0 stays silent). 18 scenarios with mode 0 differ only in this. The page reached after a turn is not observable in this run (neither side exposes it), so page limits are covered by the earlier helper tests only. Result file `port_journal_result.txt`.

### Town map, CD (35 of 40 agree)
Kind `maploop`, original `112a:32e2`. Which place a click or Return chooses and the module / scene it writes agree in every scenario: all ten places, locked places, empty spots, chapter change, scene shift, the special scenes 7 and 8, arrows with clamping at the edges, Esc and right click. Differences: 3 are a test artifact (a scripted right click moves the engine's pointer to 0,0, not the original's). **T1 (tiny): the pointer is pinned inside the map box (y 186) by the engine; the original draws the cursor clamped but leaves the real pointer where it was (y 190)**, 2 scenarios. Result file `port_maploop_result.txt`.

### Load screen (22 of 34 compared scenarios agree; 3 not compared)
Kind `saveui` with `save=0` (cases from `gen_loadui.py`), original `112a:109f`; the engine's game restore is refused by the test save manager so the run ends at the point where the real game would reload (the file it asks for is logged). Agree: Esc, right click, click or Return on a named row when file numbers are 0..n-1, rows skipped when empty, wrap, no files, title mode with no files (engine returns 3, original takes the INIT.SAV path).
- **L1: the wrong game is loaded.** Same cause as S3: the engine lists the existing files packed into rows 0..n by name, the original's row is the file number. With files 1 and 4, clicking row 1 loads file 4 in the engine and file 1 in the original; Return on an empty first row **loads** a game in the engine and does nothing in the original; a click on the row of file 8 (files 0, 3, 8) does nothing in the engine. 12 scenarios, including a title-mode click.
- Three scenarios are not compared: the original's title-mode Esc ends in its quit question and the game exit.
Result file `port_loadui_result.txt`.

### Choice menu (read only, NOT run)
`Dialog::start / update / drawTextBubbles` read against `step34_menu_model.py` (original `1b34:078e`, `0966`, `168f:1fc8`). Not run: it needs the script stream, actor 0 and the speech state, which the driver does not build yet. What reading shows: selection by keys and mouse, pointer centring after an arrow key and the accept keys (Return or left button) agree in structure. **D5 (unproven): after accepting, the original always waits until the keys and buttons are released (two loops in `168f:1fc8`); the engine waits only in voice-plus-text mode (mode 1) and, on the floppy, for the key. On the CD in mode 0 or 2 the accepting click may still be held when the game reads the mouse again, so the same click could also act on the scene.** Colours, bounce range and rectangle sizes are the open part of P046. Prove or drop D5 by running a choice menu with a click.

## B. Screens the driver has not run yet (so no claim either way)
floppy options loop, protection loop, puzzle `runPuzzle`, speech bubble (P045), the choice menu run (read only above), pause screen, message boxes, exit wipe. Each has a model of the original except the last four rows of `GUI_AUDIT.md`.

## C. Outside the screens
**Game tick and main loop: now RUN (Steps 136-137, the co-run; see `corun/README.md`, `corun_result.txt`).** The real original main routine (Unicorn, only DOS / EMS / CD / mouse / keyboard / timer emulated, no game routine stubbed) and the real engine (start-up written out, own intro and game loop) were run from a cold start with no input and compared per tick over the CD intro (719 ticks). Result:
- **Agree, every tick:** chapter, scene, hero position, all 256 story variables, and the instruction pointer, status and loop counter of every script (once the engine's text speed is set to the original's default; see C1). The picture is pixel-identical on 704 of 718 ticks (the 14 others are scene transitions, G1 and G2).
- **C1 (diagnosed): the intro's speech wait is a different length because the engine's text speed is never initialised.** `TalkText::_textSpeed` has no initial value (its constructor leaves it unset; a poisoned-memory run reads 0xAAAAAAAA, a fresh heap gave 0) and is set only when the options screen is accepted; the configured value (default 1) is never applied at start-up. With 0 the text duration is halved: the line in scene (9,2) lasts 50 ticks in the engine and 100 in the original, so the engine moves to scene (9,3) at tick 369 instead of 420, and every later text is half as long. Setting it to 1 makes scene changes, scripts and variables identical at every tick. (My first 'the engine stays in scene 2 for 2000 ticks' was a test artefact: the null mixer never finished the speech sample; the mixer is now pumped by the virtual clock.) Row P103.
- **C2 and C3 were test artefacts (Step 138).** The 'ripple band every third tick' and the 'sprite area' were my original-side picture snapshot being one frame late (the video memory is read before the present routine copies the new frame) and the original running in French (its language byte comes from the configuration file the game reads at start; I had written 0). With the snapshot taken one present later and the language set to English, **704 of 718 ticks are pixel-identical** and no ordinary tick differs.
- **G1 reduced to almost nothing (Step 139):** compared through the palette (rgb), the scene entries line up: the original also shows nothing at tick 1 / 52 (palette faded to black while the new picture is already in video memory; the dissolve runs one tick later on both sides) and the palette is identical at every tick (fade-outs start on the same tick). What is left: tick 1 (the original's very first frame is partly faded in, palette brightness 101,223 against the engine's black) and the 6 pixels at the bottom right that the engine's dissolve leaves unset for one more tick (also the 7 dissolve phases as separate frames).
- **G2 narrowed (Step 139): the differences in ticks 115, 117-121 and 130 are in the drawing of single sprite frames, not in timing, state or effect routines.** In the original none of the screen-effect routines (dissolve, scroll, zoom, slide, screen copy) is called in ticks 108-130; the reveal is the scripted animation of actor 2 (animation 1, frames 1-19, one frame per tick), and its state (position, animation, frame, status, clip window) is identical on both sides at every tick. Only the frames showing elements 2, 4, 5, 6, 7, 8 (filled-polygon commands of 13 to 23 points) and 17 (a bitmap command) of that animation differ; elements 1, 3, 9-16 and 18 are pixel-identical. At tick 115 the original shows a band of the previous scene (lake and shore, 20,709 pixels) in the lower half where the engine shows flat grey (`corun/g2_ticks_115_117_120_original_engine_diff.png`: original, engine, difference for ticks 115, 117, 120; the difference has shrunk to 71 pixels by tick 120). The same elements drawn alone on an empty screen are identical to the original (`kind elemdraw`, 7,848 of 7,848), so the difference depends on what was on the screen or in the drawing routine's tables before: the likeliest cause is the original's polygon fill reading edge-table rows left over from earlier draws (P093 found the same family: stale values), which the engine cannot reproduce by construction. Not proven (needs the polygon routine's table reads logged on both sides). Row P102.
- Voice: with the voice on (mode 1) the engine waits for the real length of the voice sample (110 ticks for the same line), the original rig has no voice device so it cannot show that part; not compared.

**Other loops** (actor walking `updateMovement`, cut-scene player, scene start, slot manager P096, music player): each was compared helper by helper in earlier steps and by contracts; none has been driven end to end here. Rows without a test against the original: P005 (parked), P010 / P011, P045 / P046 (another session is building the bubble and choice-menu tests), P047 (lip sync), P048 (spoken text), P058 / P059, P063 / P064 / P069, P067 / P070 / P071, P096.

## D. Test-harness faults found on the way (fixed, none touched the engine)
Object files did not rebuild when a shared test header changed (a stale kind crashed with a null item-name table: now tracked); the null backend ignored mouse warps (a warp is now a mouse-move event, as on a real backend); a test run that waits for input forever now ends with a 'hang' result 8 s after its last scripted event instead of waiting for the 60 s timeout.

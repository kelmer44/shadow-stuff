
**Step 86 correction (28 Nov 2026):** CD default game speed restored to 8: INIT.SAV decoded (speed word DS:2E12 = 8, music and sample 127) and the options capture tatou_007.png (knob in the middle) agree; 0 put the slider at the far left, which the original never shows. Engine `pacing.h`, test `gen_pace.py` (default cases) and mutant `pace_default` updated; kind pace 774/774, mutant caught.

**Pacing parked (28 Nov 2026, user):** the CD start position (files say speed 8, the user saw the rabbit picture, which needs 10 or more) and the perceived speed of both versions do not agree with the rule; no further pacing work until new evidence (CD fresh-game options capture, CD walking recordings at several speeds). Slice-6 code stays provisional in the engine working tree.

**Pacing stashed (28 Nov 2026, user):** `git stash push -u` of engines/comet in the engine checkout: stash@{0} 'pacing slice 6 ...' (comet.cpp/h, comet_gui.cpp, music.cpp/h, shadow.cpp, pacing.h). Nothing committed; the pace tests are skipped by the harness while pacing.h is absent.

## Step 87 (28 Nov 2026): slice 7, the floppy copy-protection screen (row F010)
Applied in the engine working tree (not committed; the pacing slice is stashed): `GuiProtection` (`comet_gui.h/.cpp`): the rules as static helpers (`makeGrid`: letter, number, answer cell, nine cells with the re-draw rule that also costs the answer cell its random numbers; `applyDirectionBits`: clamp 0..2; `answered`; `playing`: two rounds, three wrong answers) and `run()` (symbol sheet = `A05.PAK` entry 18, star sprite = entry 19, texts 37 to 39, background element 0, title at y 160, the line at y 180, the 3 x 3 grid with the clip windows, the selection frame cycling 0x38..0x3F, fade in at speed 10; Enter confirms, a direction press waits for the release). `comet.cpp`: after `introMainLoop()` on the floppy, when `copy_protection` is on, a failed protection quits (the original ends the program). The option: launcher game option "Copy protection" on the two floppy entries (`GAMEOPTION_COPY_PROTECTION`, `metaengine.cpp`), default ON (the user's answer to D-F1's open default). Tests: kind `protection` (`gen/gen_protection.py`, `src/h2/kind_protection.cpp`, judge in `compare.py`): 200 games (right, mixed, wrong and random-walk players) against the REAL routine `139a:0284` run in Unicorn through `tools/protection_model.py` (each cell's 22 words mapped back to its sheet reference): 200 of 200 identical (`port_protection_result.txt`); 6 mutants caught (`protection_reroll`, `_answercell`, `_clamp`, `_wrong`, `_count`, `_left`; the first clamp mutant was missed until random-walk players that reach the grid edges were added). The full ScummVM binary builds. NOT run: `run()` itself (drawing positions, colours 0xC1 / 0x5D, fade, palette) and the launcher option; they need a play test with a floppy game and a comparison with `tatou_000.png`.

## Step 88 (28 Nov 2026): row F015, the floppy key dispatcher, read
Jump table of `108b:2977` read from the real image (`tools/floppy_rig.py` loader): key codes 0x0F Tab (verb popup), 0x14 T (talk flag), 0x16 U (use), 0x17 I (journal), 0x18 O (inventory), 0x19 P (pause), 0x1C Enter (dismiss text), 0x20 D (main menu), 0x22 G (take flag), 0x26 L (look flag), 0x27 map gate; everything else returns at once. The keyboard interrupt (run in the rig) stores the raw scan code as the last key, so the codes are scan codes and the table is AZERTY: the map key is the one labelled M on a French keyboard (scan 0x27, which is `;` on a US one); the key at scan 0x32 does nothing. The CD dispatcher uses the same codes (its run coverage lists key 27). The engine's key list is the same set. Every handler of the floppy, Enter and Tab included, jumps to the common tail that waits for all keys released; the engine waits after T G L O U D M I P but not after Enter or Tab. Not established: whether the CD's tail does the same for those two (the CD export decompile is unclear there), so no engine change and no claim of a difference yet. Nothing run beyond the interrupt probe; no engine edit.

## Step 89 (28 Nov 2026): row F021, the floppy inventory and journal, read
Floppy `108b:1bb5` and `108b:18b9` decompiled and compared with the engine's `GuiInventory::run` and `GuiJournal::handleReadBook` (no floppy branches in the inventory; the journal's only floppy branches are mouse and cursor). Inventory: Esc ends with 0, Enter and U choose (U also sets flag 2), down and up use the same scroll rules as the engine (worked through case by case: down moves the selection while it is above the tenth row and not last, else scrolls when more than ten remain; up mirrors it). Initial selection and first row as the engine's `buildItems`. Key repeat: the 400,000-count busy loop, then no further wait (decision D2, unchanged). Two differences found, both also true for the CD by `contracts/screens.md`: the journal returns 1 on Enter and 0 on Esc (the popup caller leaves on non-zero; engine returns 0 for both) = P091; an empty inventory closes on any key (engine does not, and Enter or U would index an empty list) = P092. Journal page count: variable at `DS:30EE + 2*DS:3822`; DS:3822 is 1 in the initial data, the engine uses variable 1. Read only; nothing run, no engine edit.

## Step 90 (28 Nov 2026): P091 and P092 applied (committed by the user as fc2e87f)
`comet_gui.cpp`: the journal gets a separate Enter result (`kBAConfirm`: status 1, so it returns 1 and the command bar closes; Esc, right button and quit stay 2 = return 0); the inventory closes on any key when its list is empty (the right button keeps closing it; the original's behaviour for the CD mouse on an empty page is not established). The full ScummVM build links. No test written (the harness has no inventory or journal kind) and the screens were not run.

Note to Step 90 (user, 28 Nov 2026): the inventory is never empty in play (the journal is always in it), so P092 is unreachable; the change stays as a guard that matches the original and avoids indexing an empty list.

Numbering note (28 Nov 2026): the worklists also cite a 'Step 88' for the simplified pacing (committed as 40ffc43); this log's Step 88 is the F015 key-dispatcher read. Cite them by row and commit, not by step number, until the log is renumbered.

## Step 91 (28 Nov 2026): P061 / F028, the silent hardware voices 6 to 8, applied and tested (working tree, not committed)
Read from `ADLIBM.COM` (disassembly with capstone): the reset handler (AH=4) clears the melodic flag first, then sets the BD register, resets voices 6, 7, 8 and gives voice 8 the default frequency of note 0 and voice 7 that of note 7, **unconditionally**; the note routine at 0x7B4 sends every voice from 6 up down the drum path when the flag is 0, and for voice 8 it also plays voice 7 at the note plus 7 semitones **with the octave bits** (`or cl, al`). The engine (`music.cpp`) took the drum path only for percussion songs, set the default frequency of voice 6 as well, and dropped the octave bits of the second drum voice. New test kind `music` (H2): the engine's player vs the real driver, 22 songs x 3,600 ticks, observed at the chip (recorder with renamed OPL entry points, see the README). Before the fix 3 of 22 songs were identical (the differences: voices 6 to 8 sounding in melodic songs, the voice-7 octave bits); after the fix (`applyDirectFrequency` always takes the drum path; `musicStart` resets voices 6 to 8 and sets voices 8 and 7 as the driver does; `param1 |= al`) 22 of 22 are identical, also with the register state after the load compared; 4 mutants (`music_drumflag`, `music_octave`, `music_startdrum`, `music_startvoice6`) all caught. Results: `re/port_music_result.txt`. Full ScummVM build links. Nothing was heard; the 'complete' switch (play the silent voices) is not built. Not compared: instrument and level registers, fades. One extra finding while reading: the engine's `musicLoad` still keeps the song's mode in `_musicParam1` (channel table and BD bit 0x20), which is what the driver does at AH=6.

Addition to Step 91 (28 Nov 2026, user request): a launcher option 'Play the music's silent voices' (`music_all_voices`, default off = faithful) on every game entry: `detection.h` / `detection_tables.h` (`GAMEOPTION_MUSIC_ALL_VOICES`), `metaengine.cpp`, default registered in `comet.cpp`, read once by `MusicPlayer` (`_allVoices`, `melodicVoices()` = option and the song's own melodic mode). With it on, a melodic song's voices 6 to 8 are played as melodic voices, which is what the driver does when it is sent AH=1Ah after the reset; the test kind `music` now runs each song both ways (44 cases, 44 identical to the real driver; 5 mutants caught: `music_optionon`, `music_optionoff`, `music_octave`, `music_startdrum`, `music_startvoice6`). `musicStart` now sets the default drum frequencies for every song in both modes (the driver's reset does, before AH=1Ah). The launcher dialog itself was not opened; nothing was heard. The engine file `music.cpp` was restored to the checkout's and re-edited minimally (the diff is 12 lines).

Music slice stashed (28 Nov 2026, user): `git stash push` of engines/comet = stash@{0} 'music slice: silent voices 6-8 (P061/F028), option music_all_voices (default off)'. Not committed. The H2 music kind and its mutants stay in the harness and will fail against the committed engine until the stash is applied (the engine as committed plays voices 6 to 8 of melodic songs).

## Step 92 (28 Nov 2026): row F031, palette swaps without a screen clear on the floppy (working tree, not committed)
`shadow.cpp`, `cometMainLoop`: the flash-back palette swap (chapter 7 scene 1 in, chapter 2 scene 22 out) calls `_screen->clear()` only when not floppy; the floppy routine (section 22 of FLOPPY_ANALYSIS.md) sets the palette without clearing. The CD's extra present after the clear is not in the engine and is not touched here (CD row, not compared). Full ScummVM build links. No test (the main loop is outside the harness's kinds); not run.

## Step 93 (28 Nov 2026): F015 settled, Enter waits for the key release (working tree, not committed)
CD dispatcher `112a:38f4` read from the loaded image (jump table at `112a:396f`, handlers disassembled): key 0x0F (Tab) calls the verb popup and key 0x1C (Enter) calls `168f:1f9f`, and both jump to the common end that calls `112a:0006`, the wait until all keys are released: the same as the floppy's. The engine's Tab path already ends with that wait inside the command bar; its Enter case did not, now `shadow.cpp:handleKeyInput` waits after `stopText()`. Only the dispatcher's Enter case changes: the main loop's separate branch that stops a running text on Enter is not the dispatcher and keeps no wait. Effect: Enter pressed with no text running blocks the game until the key is released, as in the original; no visible change while a text runs. No test (the dispatcher is outside the harness's kinds; the CD one was run in Step 36 for its key map only); not played. Full ScummVM build links.

## Step 94 (28 Nov 2026): P041 and P042, cut scenes keep the screen and play their sample (working tree, not committed)
`shadow.cpp:playCutscene`: background word 0x7D00 (61 of 74 uses) now copies the displayed frame into the work screen (`Screen::copyFromDisplayedScreen`, new, reads the system screen like `screenScrollEffect` and `screenTransitionEffect` do) instead of leaving the TODO; the sound record's sample (always the first record's byte 0, by contracts/clip_player.md) plays at its trigger frame after the present, once per repetition, only when the effects volume is above 0. The CD's separate 'load once before the loop' is covered by `playSample` loading on first use (same sample, same result). P043 (Esc asks the quit question) needs the CD quit question P066 first (decision D9: faithful), so it is next. No harness kind covers `playCutscene` (it needs a screen to read, and the null backend has none; a test would have to stand in for the system screen and the sample player), so nothing was run; full ScummVM build links.

## Step 95 (28 Nov 2026): P066, P053, P043: the CD's quit question (working tree, not committed)
Read from `1dbc:0174` (assembly, `export/1dbc_0174.asm`) and its model `tools/menus_model.py` (checked against the real routine in Step 36). The routine draws, every frame: element 0x5E + language of the icon sprite at (0, 0) (rendered with `tools/render_va2.py`: a boxed picture with YES at the bottom left and NO at the top right), text 0 centred in the box (0x57, 0x52)-(0xE5, 0x7E) in colour 0x78 at (+1, +1) and 0x77, and an outline in 0x77 around the selected button; the buttons are the rectangles at DS:460A: yes (68, 132)-(114, 145), no (201, 63)-(247, 76), edges included. The selection starts on no; the pointer, when enabled, selects the button under it; a left click is the yes key of the language (O, Y, S, J, S; **Italian S**, unlike the floppy's O) on yes and N on no, a right click is Esc; Enter answers the selected button; N and Esc answer no; direction keys and Tab switch the button, wait for the keys to be released, and move the pointer to the centre of the new button when it was on a button. Engine: new `GuiQuitQuestion` (`comet_gui.h/.cpp`), `GuiMainMenu::askQuit()` now public and chooses the question of the version being played (the floppy's box unchanged), the main menu asks on the CD too (P053), Esc in `playCutscene` asks and quits on yes (P043, both versions: the floppy's clip player matched the CD's at 0.93). New test kind `quitcd` (H2): the pure functions against the real routine, 300 of 300 identical; 5 mutants caught (`quitcd_italian`, `quitcd_strict`, `quitcd_tab`, `quitcd_enterno`, `quitcd_bothbuttons`; the Italian one differs in only 1 case). Not compared: the drawing (positions of the picture and the text, colours), the screen restore, and the frame loop in `ask()` itself (the kind repeats it). Full ScummVM build links; nothing was played. P038 (the engine's hit tests are exclusive, the original's inclusive) is untouched; the question uses its own inclusive test.

## Step 96 (28 Nov 2026): P018, P019, P038 applied; P040 found fixed; P017 left (working tree, not committed)
Two new test kinds (H2), each against the REAL routines in Unicorn. `palette`: red tint, brightness scale and the DAC conversion: the engine's red tint divided with truncation, the original shifts (548 of 942 red cases differed), fixed in `Screen::buildRedPalette`; the engine gave the 8-bit palette values straight to the screen while the VGA DAC keeps the top 6 bits and expands them, so `Screen::vgaPalette` (new, `(v << 2) | (v >> 4)` of `byte >> 2`) is now applied in `setPartialPalette` for every palette the engine sets (fades, tints and flashes included): after the fix 1,344 of 1,344 identical, 4 mutants caught; the brightness scale was already right. `hit`: `CometEngine::findRect` against `1f95:000f`: the engine's strict compare lost 7,832 of 26,417 probes on edges; now inclusive (`shadow.cpp`) and the choice menu's own mouse loop (`dialog.cpp`) is inclusive and keeps the first match, as the original: 26,417 of 26,417 identical, 3 mutants caught. P040 (map gate) was fixed with the map slice (the ranges in `handleMap` are right), not tested. P017 (mirror flags of type-1 bitmaps) left as todo: needs a drawing test of whole elements with flips against the original, which the harness does not have. Full ScummVM build links; nothing was looked at on screen (the palette change shifts every colour by up to 3 of 255 towards what the original DAC shows).

## Step 97 (28 Nov 2026): P020 zoom effects and P021 entry dissolve (working tree, not committed)
New test kind `screenfx` (H2) against the real routines `2004:0322 / 02a9 / 0236` (zoom) and `2004:0190` (dissolve). Zoom (`screen.cpp`, the three effects are now static functions): the window starts at the centre minus half of it (2x: 80 / 80, 3x: 53 / 50, 4x: 40 / 44 pixels), clamped to 0..159 / 0..99, 0..213 / 0..133, 0..239 / 0..149, in 16-bit arithmetic, and the picture is written from row 0 (the engine clamped the centre without the half window and wrote from row y): 225 of 225 identical to the original; 3x keeps its two spare columns and two black rows. Dissolve: `Screen::dissolvePhase`: phase p copies bytes p, p + 7, ... (9,142 of them; the last 6 bytes of the screen are not reached), the engine had a stride of 6 over 10,666 bytes; the effect now waits two retraces before each phase as the original does (the old code presented first and waited once): 12 of 12 dissolves identical after every phase. Not tested: the retrace waits and the screen presentation around the effects; nothing seen on screen. Mutants: `screenfx_zoomstart` (the engine's old window), `screenfx_zoomrow`, `screenfx_black`, `screenfx_dissolve6` (the old stride), `screenfx_dissolvecount`: all caught. Full ScummVM build links.

## Step 98 (28 Nov 2026): P030 closed, P023 lightning jitter (working tree, not committed)
P030: scanned every script of the CD (R00..R09, 42,061 ops), the Museum disc (1,267) and the floppy (38,059) with `tools/script_parse.py` for the 12 opcodes the engine leaves as `nop` and the original implements (0x25, 0x2E, 0x32, 0x36, 0x3B, 0x49, 0x4A, 0x4C, 0x4E, 0x51, 0x5F, 0x67): none occurs, so nothing to implement. P023: `CometEngine::drawBeam` (`shadow.cpp`) used a jitter of `random(8) - 2` on each axis of each bolt point; the original adds `(random & 3) - 2`, so `random(4) - 2` (the colour `random(7) + 0x90` already matched). No test (the engine's random numbers are not the original's, so only the range can be compared, which the arithmetic already shows); full ScummVM build links; not seen.

## Step 99 (28 Nov 2026): P017 mirror XOR, P016 scaled draw, a type-10 index crash; new finding P093 (working tree, not committed)
New test kind `elemdraw` (H2): whole-element drawing of real sprites against the real `207c:0483` / `207c:050b`. First run on the engine as it was: 7,506 of 7,848 plain draws identical; 191 of the 342 differences were type-1 bitmaps with the 0x80 bit in their own parameter byte under a mirrored X parent: the engine ORed the command's mirror request with the inherited flags where the original XORs it (`resource.cpp`, `kActCelSprite`: `parentFlags ^ (_arg2 & 0xA0)`; the offsets keep using the inherited flags, nested elements keep adding theirs): P017 fixed, 7,697 identical. P016: animation mode 2 now draws (`Screen::drawAnimation`, `AnimationElement::draw` / `AnimationCommand::draw` with `scaled` and `scale`): the points are mirrored, then multiplied by the signed 8.8 factor, bitmaps and nested elements get no inherited flags (the original reads whatever flag word the last plain draw left in its code segment; the port defines it as none); 5,598 of 5,683 scaled draws identical. The scaled run also exposed a crash: a type-10 command's index was not masked to 14 bits (`getCel(getArgAsInt16())`), fixed (`& 0x3FFF`). The remaining differences (151 plain, 85 scaled) are all elements with polygons and are 1 to 2 pixels at the window edge: new row P093, not investigated further. Mutants `elemdraw_or`, `elemdraw_scale7`, `elemdraw_keepflags`, `elemdraw_unmasked` caught. Not done: mode 3 (rotated, 0 records in the data), morph (P015, the interpolated draw, next to it). Full ScummVM build links; not seen on screen.

## Step 100 (28 Nov 2026): P015 morph draw (working tree, not committed)
New test kind `morph` (H2): every real morph record at every counter value against the real `1b34:0d75`. First run: 178 of 223 screens identical (the returned step was right in all). Fixes: `Screen::drawAnimation` passed the morph's length as the blend where the original passes `((step << 8) & 0xFFFF) / n`; `InterpolatedAnimationCommand::draw` divided the point offsets (truncation) where the original shifts (`>> 8`, rounding down); the colours of the element morphed to were never used (`InterpolatedAnimationElement::draw` now picks them for the commands counted from the last up to `(blend * count) >> 8`); the first of the two commands built for commands of different types took colours A,B where the original has A,A; `InterpolatedAnimationElement::build` skipped every command past the end of the shorter element (the branches for that case were unreachable) where the original lets the longer element's commands morph alone from their first point. Result: 219 of 223 identical; the 4 left differ by 1 to 3 pixels at the screen edge, the polygon difference of P093. Mutants `morph_factor`, `morph_trunc`, `morph_colors`, `morph_threshold` caught. The unequal-command-count path is not covered by real data (no real pair has it) and was fixed from the contract only. Full ScummVM build links; image `commit-images/pending_morph.png` (waits for its commit).

## Step 101 (29 Nov 2026): P093 polygons flattened by clipping (working tree, not committed)
Cause of the 1-to-3-pixel differences left by Steps 99 and 100, found by bisecting a failing draw (`elem:plain:359`: one pixel at (50, 70), engine colour 70, original 24): cutting the element's command count one command at a time and running the engine showed the pixel changing at command 57, a polygon whose points are all at x <= 0 and the pixel is 50 pixels away from any of them. Clipping it to x >= 0 leaves points that are all on the same row; the original (`1fc3:000a`, as the Python model `tools/emu_raster.py` reads it: `if miny == maxy: return` after the clip) draws nothing, while `CometSurface::drawFilledPolygonBody` recalculated min y and max y after clipping and went on, filling that row from edge-table entries nothing wrote (stale stack values: a stray hline, usually 1 to 3 pixels, 241 in one case). Fix: return when the clipped polygon is flat (5 lines, `graphics.cpp`). Results: `elemdraw` 7,848 of 7,848 plain (before 7,697), `elemdraw` scaled 5,683 of 5,683 (before 5,598), `morph` 223 of 223 (before 219), `draw` (H1) 4,189 of 4,322 with the remaining 133 being the known `poly_big` group (128 crashes, P005, parked) and 5 of its pixel differences (the old windowed-polygon difference `poly_convex:win:269`, 25 stray pixels, is gone, the same cause). New group `small` in `gen_draw.py` (1,500 small polygons at the window edges against the real routine): 1,500 of 1,500 identical, 55 differed before. Mutants `elemdraw_flatclip` (157 / 90 / 4 draws fail on elemdraw / scaled / morph) and `draw_flatclip` (55 more `draw` cases fail), result `port_p093_mutant_result.txt`; the mutant fails 157 and not 151 plain draws because the stale values depend on the build. A second change I tried first (give up when a clipping stage leaves exactly 2 points, as the model reads the original) is not in: the model never reaches that state in 200,000 random polygons and a mutant of it was not caught by anything, so it is unobservable. Not done: the floppy engine's polygon routine (not compared), game polygons that are not in sprites. Not seen on screen.


**Step 102 (29 Nov 2026): progress table.** Added a "Progress" table to section 1 of `PORT_WORKLIST.md` that sorts all 93 rows by what happened to them (13 verified, 21 fixed in the engine, 3 arithmetic only, 2 stashed or parked, 15 already matched, 6 discarded or closed, 33 open: 11 change, 3 missing, 6 decision, 13 check first). Counted from the rows' own status and last-column text; no engine change, nothing run. P060 was being read when this was asked: only one script uses op 0x53 (chapter 3 scene 0, `R03.CC4` record 0 script 1, after a click), found with `tools/script_parse.py`; no engine edit made yet.


**Step 103 (29 Nov 2026): P060, load screen after script op 0x53 (engine change, compiled only).** Only `R03.CC4` record 0 script 1 uses op 0x53 (after a click in chapter 3 scene 0). Engine: `CometEngine::runLoadScreenRequest` (both main loops) repeats `Gui::runTitleLoadMenu()` until it returns non-zero, then stops the music and clears `_loadgameRequested`; `GuiSaveLoadMenu` has a title mode in which Esc opens the quit question (the original cannot leave that menu otherwise) and which returns 3 when no save exists; 3 calls `restartGame()`, which reloads the engine's own start state captured by `captureStartState()` right after the global data is loaded (stand-in for `INIT.SAV`, whose import is P059). `build_h2.sh` compiles and links the engine with it; **no test was written** (the H2 fixture only runs the constructor, and the original load screen was only modelled in `emu_menus`), nothing compared with the original, not seen on screen. Differences kept in the P060 row. Progress table updated (56 dealt with, 32 open).


**Step 104 (29 Nov 2026): P059, import of `INIT.SAV` for both versions (engine change, tested for the field map).** The start-state snapshot of Step 103 was not what the original loads, so it is gone (`captureStartState`, `_startState`) and `restartGame` now imports the game folder's `INIT.SAV`. `CometEngine::importOriginalSave` reads the CD layout (`NED\0`, 30 + 30, 3,902 bytes) and the floppy layout (30 + 30, 3,900 bytes, no signature); both keep the mapped fields at the same state offsets (checked by decoding both files). It fills actors, sprite slots, scripts, exit / blocking rectangle / floor tables, item flags, story variables and the chapter / scene words (field maps from `contracts/actors.md`, `scripts.md`, `menus.md`, `slots_exit.md`); `finishLoadedState` is the part of `loadgame` that reloads files, script code pointers, background, sprites and palette, now shared. The first version also read other saves and hot spots; trimmed at the user's request to what the two `INIT.SAV` files hold. The floppy scripts were scanned for op 0x53: the same single use as on the CD (`R03.CC4` record 0 script 1), so P060 applies to both versions. Found on the way: (1) the CD file holds a blocking rectangle `(255, 109, 9, 113)` (a piece left of the screen wrapped in unsigned bytes) that `Common::Rect` cannot hold, stored as a disabled row; the engine's own loader keeps such pieces signed, so they block where the original's do not (new row P094). (2) the floppy `INIT.SAV` was saved from another revision of the scene 0 script than the shipped `R00.CC4` (14 scripts against 13; scripts 0 and 5 have other lengths); the original's rebasing keeps the position inside each script, the engine does the same and drops the surplus halted 14th script. New kind `initsav` (H2): both real files identical to an independent decode; CD script start offsets equal the offset table of `R00.CC4` scene 0; 5 mutants killed (`initsav_ip`, `_rectx`, `_slotfree`, `_inverted`, `_floppyhead`). The real ScummVM build links. Not done: language / voice block, volumes and speed, `CTUn.SAV` through the load menu, walk polygon and talk text; the restart flow itself (load screen, restart, scene reload) and the script-count clamp were not run or seen on screen.


**Step 105 (29 Nov 2026): start-up traced, is `INIT.SAV` loaded when a game starts? No.** Floppy executable in Ghidra: main `1052:01a8` runs the configuration setup (`1052:000d`), the start-place map (chapter 5 / scene 0 data; Enter stores the chosen module and scene in `DS:23B8` / `DS:23BE`), the protection puzzle (`139a:0284`), sets the next scene to 2 and loops; the string `Init.sav` (`DS:0304`) is opened only in `108b:0b48` (load screen), in the branch where no save exists and the title-mode flag `DS:330C` is set; `DS:330C` is written only by the script op (a handler reached through the opcode table, so no direct reference) and cleared in the tick `13f2:2003` and in the main loop after the load screen returns. Every other caller of the open routine is a resource or slot loader. CD: `contracts/1062_09d4.md` (read, not re-traced): the first loop runs the intro as normal scenes until chapter and scene are both 0, then the game loop; the load screen is the only user of `init.sav` (`contracts/menus.md`). So a new game starts from the program's own initial data and the intro scripts; `INIT.SAV` is the restart state after the game-over scene, which is what P060 / P059 implement. Corrected `contracts/pacing.md`, which said a new game loads `INIT.SAV`. Not checked: whether the engine's initial data (`initData`, script variables, speed) equals the program's initial data segment; the CD start was not re-traced in Ghidra (this program is the floppy).


**Step 106 (29 Nov 2026): P026, floor line ends on a vertical segment (engine change, tested against the real routine).** New kind `floor` (H2): the engine's `Scene::initBoundsMap` against the REAL `2004:047e` in Unicorn (`tools/emu_actor.py` rig) on all 257 real walk areas and 300 random polylines with stale table bytes. Before the fix 11 of 557 differed, exactly the 11 real areas whose polyline ends vertically, in one byte, `floor[318]`: the original's final write is the low byte of that segment's x (`AX` still holds x1), the engine wrote the previous y. Fix: a vertical segment sets the carried value to its x. After: 557 of 557 identical; mutants `floor_lasty` (the old behaviour) and `floor_xhigh` fail 11 each. Worklist: P026 moves to fixed (24 fixed, 58 dealt with, 31 open). Not seen on screen; the byte is the floor line at the right edge of 11 scenes.


**Step 107 (29 Nov 2026): P056, puzzle slide clipping (engine change, windows tested).** The engine passed the original's inclusive clip numbers (x 0x78..0xD7, reset 0..0x13F; y 0x3C..0x9C, reset 0..0x140) to a clip whose right / bottom limit is exclusive, so row slides lost column x = 215, column slides lost row y = 156 and the reset lost y = 199. `GuiPuzzle::slideClip` now gives both slide routines their windows (rows 120..216 / 0..320, columns 60..157 / 0..200). Kind `puzzleclip` (H2): the model's recorded clip calls (the model equals the real routines on the whole data segment) in the engine's convention: 8 of 8 identical; mutants `puzzleclip_rowend` and `_colend` fail 4 each. Not done: a draw-by-draw comparison of the slide frames, not seen on screen. Found: the floppy protection grid clips its cells with the same inclusive numbers (`comet_gui.cpp` near line 1714), not changed. Worklist: P056 fixed (25 fixed, 59 dealt with, 30 open).


**Step 108 (29 Nov 2026): P050, journal arrow keys move the pointer (engine change, shift tested against the real routine).** The original's journal (`112a:24bd`) moves the pointer 0x72 pixels with the arrow keys: Right with the pointer on the left page jumps it to the right page, Left with it on the right page back; the engine only turned the page. `GuiJournal::arrowPointerShift` computes the shift and `warpMouseByArrow` applies it for the CD (the floppy has no pointer); `mouseSelectedRect` is now initialised (it was read uninitialised on the floppy). Kind `journalarrow` (H2): 288 cases, the pointer x after the key from the REAL routine in Unicorn (arrow held at entry, preset pointer), 288 of 288 identical; mutants `journalarrow_none`, `_wrongpage`, `_distance` fail 24 / 48 / 24. Not tested: the `warpMouse` call and the input layer's reaction; not seen on screen. Worklist: P050 fixed (26 fixed, 60 dealt with, 29 open).


**Step 109 (29 Nov 2026): P054 (a), the voice-mode row (engine change, tested against the real routine).** The CD options screen's voice-mode row never changed the mode (the engine only wrapped the value). `GuiOptionsMenu::nextVoiceMode` now gives 0 -> 1 -> 2 -> 0. Kind `voicemode` (H2): the REAL `112a:17d6` in Unicorn (`emu_menus` rig) with the mode at 0, 1, 2 and a click on the row, Right and Left, then Esc: the mode cycles every time and the cancel keeps it; 9 of 9 identical, mutants `voicemode_stay` / `_nowrap` fail 9 / 3 (the first version of the key script pressed during the screen's initial wait for release and read as 'no change': fixed in the script, not the engine). Not tested: the click / key wiring in `run()`; not seen on screen. P054 stays open for (d), the language row (decision D6), and the listed agreed items. Counts unchanged (26 fixed, 60 dealt with, 29 open).


**Step 110 (29 Nov 2026): D6 decided (implement) and P054 (d), the in-game language switch (engine change, the row tested).** Decision by the fidelity rule: the original switches language in the options screen and when a save with another language is loaded, so the engine does too. Found in the CD executable (a byte search for the table address): the letter table `DS:6F3` (`T E S D I`) is only ever read, never written, so on the original CD all five languages are always selectable. Reconciling that with ScummVM (the user's question, same day): a CD detection entry fixes one language by checking one language file, so the target's language is the language the game starts in (the role of the installer's configuration), an in-game change is not written back to the target (the original keeps nothing between sessions), and since the install may lack some of the five files, a language is available when its `.CC4` is in the game folder (`GuiOptionsMenu::languagesAvailable`), which is what the original's 'next available' loop is for; the row's loops go round as the original's do (Right can end on a lower language); loading a save whose language file is missing keeps the current language. Engine: `CometEngine::_language` (from the detection entry at the start), `setLanguage` (text file + the two global tables, what `112a:0329` loads), `languageLetter`; the options row starts at the language in play (it was hard-coded English), click, Right and Left go to the next available language as the original's loops do, OK applies, cancel keeps; the quit question and every other user follow `getLanguage()`; `languageIndexOf` (was `floppyLanguageIndex`) and `languageOfIndex` map to the original's numbering 0 French, 1 English, 2 Spanish, 3 German, 4 Italian; saves write the language as index + 1 into the header's reserved `flags` (0 in older saves) and loading applies it. Kind `language` (H2): the real options screen with the language at 0..4, 24 sets of available languages (zero letters in the table) and click / Right / Left then OK, 183 of 183 identical, and the five letters from the real data segment, 5 of 5; mutants `language_anyavail`, `_leftwrap`, `_clickstay`, `_letter` fail 75 / 10 / 28 / 1. Not tested: `setLanguage` itself, the saved language and its loading, anything on screen. P054 moves to fixed (27 fixed, 61 dealt with, 28 open).


**Step 111 (29 Nov 2026): P039, the pointer after an arrow key in the CD menus (engine change, the row tested).** The engine warped the pointer to the centre of the new rectangle; the original moves it by a distance. Measured by running the REAL routines in Unicorn with the pointer put at many places: verb popup `112a:2e01` Left / Right: x moves by the difference of the verbs' left edges, 45 a step and 270 across the wrap (6 to 0 and back); main menu `112a:1e9e` Down / Up: y by the difference of the entries' tops, 23 a step, 69 across the wrap; inventory `112a:2998`: y by the distance of the two rows after the pointer's row for BOTH keys (`y1[row+3] - y1[row+2]`), so Up from the tenth slot of a page moves the pointer 108 pixels down (y 181 to 289, clamped by the next tick) and the original table's two extra rows (`DS:76C + 120`, the narrower copies of the first two slots) are read; no move when the list scrolls instead. In every case the pointer only moves when it was on the selected verb / entry / slot. A first test run held the arrow for three polls and saw 36 instead of 12: the inventory keeps repeating a held arrow (its counter skips the wait for release), so the script holds one poll. A second mismatch (128 of 5,644) came from the generator: the screens take the verb or entry under the pointer as the selection before the key arrives. Engine: `GuiCommandBar::arrowPointer`, `GuiMainMenu::arrowPointer`, `GuiInventory::arrowPointer` / `canStepSelection` (the tables moved to file scope; the inventory's gained the two extra rows), `CometEngine::warpMouseTo` (clamps to the screen). Kind `menuarrow` (H2) 5,644 of 5,644 identical; six mutants fail (336 / 40 / 24 / 240 / 83 / 285). While reading the options screen for the same rule the CD engine's row selection turned out to hold rectangle ids instead of rows (new row P095, not run, nothing changed there). P039 moves to fixed (28 fixed, 62 dealt with, 28 open of 95).


**Step 112 (29 Nov 2026): P095, the CD options screen's rows and arrow keys (engine change, the row tested).** Reading the options screen for P039's pointer rule showed that the CD engine kept the rectangle id as the selected row: the ids were the floppy's (language 5, voice 7, default buttons 8..10), so hovering the language row drew the OK outline, the OK button drew its bar under the screen, and after hovering the voice or default rectangles Down / Up went to a wrong row. The original (model `tools/menus_model.py`, proven against the real routine) numbers the rows 0 to 6 (music, sample, voice, speed, language, OK row, OK button), puts the second column's rectangles at id 30 + row and turns them back into rows (`sel - 0x1E`); Down and Up wrap 5 <-> 0 from either end; Left and Right only act on rows 0 to 4; Enter closes on rows 5 and 6; the pointer moves by the row distance only when it was on the row (control or default button), and its x is pulled into the next row's rectangle and then into rectangles read at fixed table positions (Up from row 1 raises x to the OK button's left edge, 172, which the engine now reproduces too). Engine: `GuiOptionsMenu::applyCdInput` takes one input and returns the screen's state change; the loop draws, calls it and warps. Test: the REAL screen in Unicorn, one input per run, the state read from the last frame it drew (slider knobs, language and voice pictures) and from the row it stores on leaving; 1,600 of 1,600 identical, seven mutants fail. A first run showed 11 differences: all on Enter when the language in play had no letter in the table; the original's OK then calls the language selector `112a:0329`, which moves on to the next available language. The original's letters are never zero and the engine's language in play always has its file, so the generator keeps the language in play available. P095 moves to fixed (29 fixed, 63 dealt with, 27 open of 95). Not run: the loop around the function and the drawing on screen.


**Step 113 (29 Nov 2026): P009 and P051, how many presents each screen effect takes (one engine change, the rows tested).** The frame counts were taken from the original instead of the contracts: the present calls (every one waits for a retrace) in the call logs of the real routines run in Unicorn. Scroll transition `1b34:0d47 / 0d52` (rig `tools/emu_scenestart.py`): 8. Dissolve `2004:0190`: 14 retrace waits (7 phases of two). Puzzle slides (rig `tools/emu_step36_puzzle.py`, 150 scripted screens): 12 presents in every one of 127 slides. Journal page turn `112a:2399` (rig `tools/emu_screens.py`): 11 each way, elements 38 to 48 forward and 49 to 39 back. Text fade `112a:245b`: 4 presents, the text colour 64, 66, 68, 70 going in and 72, 70, 68, 66 going out. The engine side is new: kind `effectframes` (H2) builds the screen, resources and icon sprite from the CD files, runs `screenScrollEffect`, `screenTransitionEffect`, `moveTileRow / moveTileColumn`, `bookTurnPage` and `bookTurnPageTextEffect` from a moment just after a retrace and counts the retraces of the 70 Hz clock that passed on the virtual clock; the fade is also checked by redrawing the page in the original's last colour over the last frame (it must not change). To let the scroll and dissolve run, the H2 fixture's null backend got a real 320 x 200 screen buffer (its `lockScreen()` returned nothing); the other twenty kinds were re-run and are unchanged. First run: scroll, dissolve, slides and page turns already agreed (21 of 21); only the fade differed (8 frames, colour step 1 where the original steps 2). Engine: `bookTurnPageTextEffect` steps the colour by 2. Then 33 of 33 identical; seven mutants fail (scroll strip width 2, dissolve one wait 1, row slide 4, column slide 4, page turn one short 1, fade step 1 12, fade colour off by one 12). The 'Game saved' delay of P009 has nothing to compare (the original's is a 5,000-iteration busy loop of a few milliseconds, the engine uses ScummVM's save dialog); cut-scene frames are P008's. P009 and P051 move to fixed (31 fixed, 65 dealt with, 25 open of 95). Not run: the effects on screen.

Step 113 addendum (29 Nov 2026): to show the fade, the H2 fixture can now record every picture the engine presents (`fixtureCaptureFrames`), and kind `effectframes` has a demo sub `fadedump` that writes those frames and the game palette to a folder; `commit-images/cd71139c657.png` is built from them (real engine frames, the old behaviour from the `effframes_fadeone` mutant; no mock-up). Named after the engine commit cd71139c657.

**Step 114 (29 Nov 2026): P029, the script command 0x56 (wait for a click): the row's premise was wrong, no engine change.** The row said the original handler yields every tick while it waits and the engine blocks. Reading the model of the real routine (`tools/step33_cmd_model.py` `wait_click`, which Step 33 ran against `18dd:0688`) shows the opposite: it polls the mouse word DS:5A0C, the direction byte DS:5A04 and the key byte DS:5A06 in three release loops, then in an idle loop until any one is set, with a `rand()` per idle pass and no present, yield or other script in between. The engine's `Input::waitForKeyPress` does the same (wait until everything is released, then until a key, direction, space or button) without drawing frames. So the engine matches; the only differences are the `rand()` calls (D4, accepted) and that the original redraws its pointer only at a present while the system cursor keeps moving (not looked at, 1 use in the data). Not run: no H2 case was written, since nothing was changed (the comparison is of the two codes read side by side). P029 moves to already matched (66 dealt with, 24 open of 95).

**Step 115 (29 Nov 2026): P055, the CD puzzle's win rule and input order (engine change, the row tested).** The CD loop tested the win right after any Enter / click and left at once; the original (contract `puzzle_screen.md`, model `tools/step36_puzzle_model.py`, proven against the real routine `14ce:0524`) notices it at the first input AFTER the solving slide, so the solved picture stays up until the player presses something, and that input still acts first (it can slide again; Esc or the right button turns the 2 into 0). Reading the model against the engine loop showed the other input rules differed too: the original takes the mouse buttons, the scancode and all held direction bits together in one frame (the engine looked at one key code at a time), a left click slides only when the pointer is over one of the 16 arrows, and Enter or a click that slides goes straight to the next frame while every other action waits for the release. Engine: the loop's rules are now two functions, `GuiPuzzle::cdPuzzleSelectAtPointer` (pointer clamp, hit test, selection) and `GuiPuzzle::cdPuzzleApplyInput` (win test, action key, direction bits, pointer placement, Esc, slide), the tables moved to file scope, the unused `testIsSolved` removed. Test (kind `puzzlecd`, H2): 6,000 runs of the REAL screen in Unicorn from `gen/gen_puzzlecd.py` (the rig's own run generator with the game's hot-spot table and only inputs the engine's input layer can give: buttons 0 to 3, direction bits 0 to 15, scancodes none / Esc / Enter / other) against the engine's functions replayed frame by frame (the kind reproduces the rig's script: one input per presented frame, the board slides from the engine's own rules): end of run, return value, board, selection, pointer and number of presents, plus one case comparing the rectangle id at every pointer position of the board (16,512 positions). First run with the new functions: 6,001 of 6,001 identical. Nine mutants fail (win test removed 1,250, Esc not overriding a win 945, left click anywhere 282, no move into column 5 242, pointer one pixel off after a key 334, pointer clamp 11, grid column 98, any key slides 1,358, direction bits alone not an input 618). Other kinds re-run unchanged (floppy puzzle 403, puzzle clip 8, effect frames 33, menu arrows 5,644, options 800); the real ScummVM build compiles. Demo image `commit-images/3a4a1b95322.png`: the real engine drawing of a board one slide from solved, the solving slide and the next frame (the "old closes at once" behaviour is described in the caption, not drawn). Not run: the loop on screen with a real mouse, the slide sound before a slide (the engine plays it always on the CD; the original only when DS:2E10 is set). P055 moves to fixed (32 fixed, 67 dealt with, 23 open of 95).

**Step 116 (29 Nov 2026): P068, detection of the Spanish floppy: already in the checkout, row closed.** The row said the table only had the English floppy. The table already holds the Spanish floppy entry (`r00.cc4` b773649e..., `s.cc4` 27cde492..., Floppy, `GF_FLOPPY`, copy-protection option); the hashes are the md5 of the first 5,000 bytes of the files in `ags/SHADOW` (what ScummVM's detection reads; recomputed here and equal), not of the whole files, which is why they differ from a plain md5 of the file. The built ScummVM, run with `--detect` on both game folders (a scratch config), lists the floppy folder as 'Shadow of the Comet (Floppy/DOS/Spanish)' and the CD folder as every language the CD holds. Nothing changed. P068 moves to closed (68 dealt with, 22 open of 95).

**Step 117 (29 Nov 2026): P053 (the CD's quit question from the main menu) closed as fixed; the engine's own drawing looked at.** The change was made in Step 95 and its logic compared with the real routine `1dbc:0174` (kind `quitcd`, 300 of 300 identical, 5 mutants); the row stayed open because nothing had been seen. Now the real `GuiQuitQuestion::ask()` is run on the CD data (kind `effectframes`, demo sub `quitdump`: the engine built from the real files, a scripted Esc answers no, the presented frames recorded) in English, Spanish, German, Italian and French: the box (element 0x5E plus the language), the text of the language centred in it with its shadow, YES at the bottom left, NO at the top right and the outline on NO (the selection at the start). That is the engine drawing, not a comparison with the original's pixels. Image `commit-images/09b080fa522.png`. A first attempt hung: the demo's key events were timed at absolute 200 and 260 ms, the virtual clock was already past both, so key down and key up were read in the same call and the question never saw the key; the events are now timed from the present moment. P053 moves to fixed (33 fixed, 69 dealt with, 21 open of 95; no row is left under 'needs a change').

**Step 118 (29 Nov 2026): P022, the dotted pointing line (engine change, the row tested).** The solid line was made like the original in P012, but the dotted line (hero to the item in sight) still used ScummVM's Bresenham with a dot counter. New cases for kind `draw` (primitive `dotted`, `gen/gen_dotted.py`): the REAL routine `2004:04e8` in Unicorn (the `tools/emu_raster.py` rig, as the other primitives) on 2,085 lines: the whole screen and random windows, the short lengths the game draws, ends on and one pixel outside the window edges, equal x or y, equal |dx| and |dy|, one-pixel lines (no original run failed to end). Measured on the engine as it was: 579 of 2,085 identical, 1,506 different. Reading the contract and the failing cases: the original puts the ends in order of x only, clips like the solid line, never special-cases a horizontal line, then walks max(|dx|, |dy|) steps drawing the first pixel and every step with (step & 3) < 2 (two on, two off), the pattern restarting at the clipped start; the old code drew from the end it was given, rounded its error term differently and counted dots across the clip. Engine: `drawDottedLine` now orders the ends, clips with its own copy of the loop (the original has one in each routine) and hands the clipped ends to `DottedLinePrimitives::drawLine`, a new override of the existing helper class with the original's walk (its `drawPoint` and dot counter are unchanged); `DottedLineData` and `drawLine` (the solid line) are untouched, the change is additions only. A first version had moved the clipping into a shared helper and removed the ScummVM helper class; that changed code that was already right and was undone at the user's request (keep the original structures). After: 2,085 of 2,085 identical; five mutants fail (three on and one off 1,432, dot counter one late 1,493, horizontal drawn solid 66, ends not ordered 708, error term from zero 677); the older line mutants work unchanged; all draw groups other than `poly_big` (the parked P005 bounds case, 128 crashes and 5 differences as before) are identical. The real ScummVM build compiles. Image `commit-images/pending_dotted_line.png`: the original against a reconstruction of the old engine (448 of the 449 differing cases of the `full` group agree with the measured run), which shows that lines starting on the right were drawn from the wrong end. Not run: the pointing line on screen. P022 moves to fixed (34 fixed, 70 dealt with, 20 open of 95).

**Step 118 addendum (29 Nov 2026): P022 set aside.** The user did not like the amount of engine code the dotted line needs (about 45 lines are the clip loop copied from `drawLine`, about 30 the override of the walk) and wants the item last. The change is saved as `re/pending_engine/dotted_line_P022.patch` (apply with `git apply` in the engine checkout) and removed from the working tree (`graphics.cpp` is as committed). Kept: the generator `gen/gen_dotted.py`, the primitive `dotted` of kind `draw` and the cases (without the patch the engine fails 1,506 of 2,085, with it none), and the image `commit-images/pending_dotted_line.png` (it shows the old engine against the original). The five `dotted_*` mutants now skip while the patch is not applied. P022 moves from fixed to written but set aside (33 fixed, 69 dealt with, 6 written but not final, 20 open of 95). When it is taken up again, the open question is whether to share the clip loop with `drawLine` (smaller, edits `drawLine`) or keep the copy (as the original has one in each routine).

**Step 119 (29 Nov 2026): P024, the 'ILLSMOUTH 1910' caption on the CD (engine change, the row tested).** The row's unknowns were settled by running the REAL routine `112a:005a` in Unicorn (the `tools/input_rig.py` rig over the real EXE; only the loader `168f:0a97` is replaced by a stand-in that writes the real decoded string from `tools/text_cc4.py` into DS:5DB8; the width routine, the shadow text `112a:31be`, the colour setter and the string drawing run for real with the real font, which has to be set up first by `2529:011f` as the game does long before the caption: without it the width routine reads unpatched code and gave x 137). Findings: the shadow is the eight one-pixel neighbours in colour 0, colour 7, y 180: all as the engine; DS:4276 and DS:4278 hold 10 and 11, the engine's `_scriptVars[10]` and `[11]`, so the counter is the same variable; the entry is 'ILLSMOUTH 1910' in all five CD languages; and the one real difference: the original measures the string from its leading `*` marker (the engine's text reader returns the text after it) and draws from the next byte, so the width is 86 (the star is 6 wide) and the caption starts at x 117, the engine at 120. Test: kind `caption` (H2), `gen/gen_caption.py`, the whole screen hashed for the five languages and the story counter at 0 (the original loads the string), 1 and 50: 15 of 15 different before, 15 of 15 identical after `drawTextIllsmouth` adds the width of `*` on the CD (the floppy is left as it was: its own caption routine was not analysed); five mutants fail (star width, colour, shadow colour, row, counter step). The real ScummVM build compiles. Image `commit-images/bd686e173a5.png`: engine before, original and engine now. Not run: the caption in the running game. P024 moves to fixed (34 fixed, 70 dealt with, 19 open of 95).

**Step 120 (29 Nov 2026): P025, the walking blocking boxes built from the overlay pieces (engine change, the row tested).** Expected boxes: `zone_table` of `tools/emu_step34_loader.py`, the model of `168f:077e` already compared with the real loader on all 155 scenes (Step 34); input: the paired overlay (.VA2) of every scene of the CD's `D0n.PAK` files (155), two copies of each with random odd, negative and large piece positions, and a third with the piece records' sizes changed (width 0, 1, 2, 3, 5, 7, 8, 15, 33, 255, any height). Engine: `Scene::initBlockingRectsFromAnimation` on the overlay read by `AnimationResource`, reported as the original's four bytes (x halved, modulo 256). First run: 360 of 465 identical on the real and position-perturbed groups; on the real overlays 32 of 155 differed. (1) Rounding: the original halves the position and the half width separately (`x/2 - w/2`, `x/2 + w/2`), the engine halved the sum or difference: 30 real scenes, 45 boxes, one half-pixel unit (2 screen pixels) off on one edge. (2) Piece types: 6 cases (2 real scenes, three copies each) had a box the original does not: the pieces of type 1 (bitmaps), whose record the original reads from its own section, where the two bytes in front of it are 0 in all three such pieces of the data, so they are dropped; the engine took an element of the same index. Engine: `AnimationCommand::getBlockingRect` halves separately and gives only element pieces (type 0) a size; the structure of the function is kept. After: 465 of 465, then 620 of 620 with the size-changed group added (needed: the first five mutants left one alive, `blk_narrow`, because no real overlay has a piece one pixel wide). Five mutants fail (left rounding 75, right rounding 121, type guard 8, one-pixel pieces 15, height 327). Elements, other kinds and the real ScummVM build checked: unchanged / compiles. Image `commit-images/1097cf7a40b.png`: red = engine before, green = original on three real scenes, drawn on a plain grid (no scene picture). Not run: walking against the boxes in the running game; the original's behaviour for a piece type whose bytes in front of the record are not 0 (none exists in the data). P025 moves to fixed (35 fixed, 71 dealt with, 18 open of 95).

**Step 121 (29 Nov 2026): P031, the operand layouts of the engine's script handlers: they agree, row closed.** The row asked for a dry run of the interpreter over every script; instead the layouts were compared directly. New tool `tools/script_layouts_check.py` (result `port_script_layouts_result.txt`): for each of the 103 handlers in the engine's `RegisterOpcode` list the operand reads of the body are extracted in text order (`ARG_BYTE` b, `ARG_BYTEX` x, `ARG_INT16` w, `ARG_VAR` I, `ARG_VALUE` V, and the same through `readByte` / `readInt16` / `loadVarValue` / `loadValue`) and compared with `OPS` of `tools/script_parse.py`, the verified layouts of the original (all 1,835 CD scripts parse exactly to their slot there). 64 agree by text. 28 handlers cannot be judged by text (they read through `jump()` or `isHeroInZone`, skip operands with `ip +=`, or loop) and were read by hand: the jumps (relative to the offset word), the loop (count byte after the offset word, `ip += 3`), `if` (variable, operator byte, value, offset), the zone tests (four bytes read, or skipped with `ip += 4` when no talk or look was asked), the walk-area and exit tables (`n * 2 + 1`, `n * 5 + 1`), the script list ended by 0xFF, the cut scene (b b w b b then n triples), the dialog menu (`Dialog::start`: w, x, b, n, n pairs), the near-actor test and the variable ops: all agree in operands, order and length. Result: no opcode used by a CD script differs. Eleven differ and none is used: ten engine `o1_nop` where the original reads operands (0x2e, 0x32, 0x36, 0x3b, 0x49, 0x4a, 0x4c, 0x4e, 0x51, 0x5f) and 0x54 reading its operands in another order (same length). No engine change. Not covered: the Lovecraft Museum's scripts (the same interpreter; they may use those opcodes) and a run of the interpreter itself. P031 moves to already matched (72 dealt with, 17 open of 95).

**Step 122 (29 Nov 2026): P032, the engine's script variables 0..34: they match, row closed.** The original's table was read straight from the data segment of `SHADOW.EXE` (the far pointers at DS:3D64, which `18dd:0323` uses): 0 = DS:2DF6, 31 = DS:60BC, 32 = DS:5E40, 33 = DS:5E74, 34 = DS:2DF0, and for each actor k (record 0x34 bytes at DS:2E54) variable 3k+1 = word at +0x1A, 3k+2 = +0, 3k+3 = +2; entries 35 and up are null. New tool `tools/script_vars_check.py` (result `port_script_vars_result.txt`) compares each of the 35 entries with the assignments in `CometEngine::initSystemVars` and, for the actor fields, with the offsets the engine's save loader reads them from (the original's record layout: x +0, y +2, life +0x1A): all 35 agree. This settles the row's two open points. `_life` is the word at +0x1A (the actor's life points / 'in use' word, set to 10 at start), the one variable 3k+1 reads; none of the 18 engine variables the CD scripts use is a life variable (they use 0, 2, 3, 5, 6, 8, 11, 14, 17, 18, 20, 23, 26, 29, 31, 32, 33, 34). Variable 31 is the steering bit word (1 N, 2 S, 4 W, 8 E or combinations; one bit when the mouse walks): its value, and variable 32, were already compared with the real controller `168f:2100` over 3,000 states (kind `playerin`), and the scripts compare it only against 1, 2, 4 and 8. One difference stays: reading variable 35 or more would hit the engine's assert where the original reads address 0; no script does. No engine change. P032 moves to already matched (73 dealt with, 16 open of 95).

**Step 123 (29 Nov 2026): P033, the dialogue and actor-slot commands 0x59, 0x5A, 0x5B: they match by reading, row closed.** No test was written: the row asked for a scene replay (H3) and the harness has none; the engine's code was read against the original's model (`tools/step33_cmd_model.py`: `dialogue_line` for 0x59, `say` and `w_speech` for the speech and its end, op 0x5A and 0x5B, all of which Step 33 ran against the real handlers). Op 0x59 does the same things in the same order in `TalkText::actorTalkPortrait`: the slot for (the pending kind DS:3D5E = `_animationType`, the file operand), the portrait actor initialised with it, its text position (0, 160) and the colour of the speaking actor, the kind cleared, the actor put at (0, 199), the line spoken in actor 10's colour with the talk animation set (and the old animation, play frame and frame index saved) unless the operand is 0xFF, then DS:3D34 := the speaking actor and DS:3D5C := 1 (the entry dissolve flag, `enableTransitionEffect`). The end of the speech (`handleTalkFinished`) equals `w_speech`: for the portrait the speaking actor is shown again, actor 10's life word is cleared and the transition flag set; for another speaker the animation, frame index and play frame are restored. Op 0x5A selects the owner and initialises it (`init(-1)`) unless it is the hero; op 0x5B gives the owner the slot of (kind, file) and clears the kind. Differences found, none reachable in the data: the original sign-extends the 0x5B operand and compares slot kinds and ids as sign-extended bytes (operands in the CD scripts go up to 122 for 0x5B and 121 for 0x59; the speaking actor operand is 0 to 4 or 8; the animation operand is 1, 2, 3, 5 or 8); the original frees the owner's old slot before asking for the new one, the engine asks first and then replaces it (same end state); the original's no-slot-free quirk (writes before slot 0) is not reproduced (the table has 20 slots on both sides). The slot manager itself (`168f:0484 / 0045 / 01f2` against `AnimationManager`) has no worklist row and was not compared: a candidate for a new row. P033 moves to already matched (74 dealt with, 15 open of 95).

Step 123 addendum (29 Nov 2026): at the user's request a new worklist row P096 was added for the animation / sprite slot manager (the original's `168f:0045 / 0484 / 01f2 / 0106 / 0173 / 0410` against `AnimationManager` and `Actor::loadSprite / unloadSprite`), found while reading P033: it had no row and was never compared. Status unknown, effort M, test planned as a sequence of get / free requests on both sides (kind H2). The worklist now has 96 rows: 74 dealt with, 6 written but not final, 16 open.

**Step 124 (29 Nov 2026): worklist bookkeeping, four stale status cells.** The status column of `PORT_WORKLIST.md` had not followed the notes written into four rows. By each row's own note: P053 (CD quit question) and P055 (CD puzzle loop) were run against the real original routine with mutants failing, so they became `verified`; P044 (cut-scene pacing) and P090 (options write the wrong key) were changed in the engine but only partly tested or not tested, so they became `done`. P059 and P089 stay `todo` because their notes list parts not done. No engine code, test or measurement changed; every cell was set from what the row's note already says, and the "working tree, not committed" caveats stay. Another session had already corrected P022-P033 a minute earlier, so only these four were left.

**Step 125 (29 Nov 2026): why clicking a save slot does not ask for a name (investigation only, nothing changed).** The user clicked a slot on the save screen and got no name prompt. We read the engine screen (`GuiSaveLoadMenu::run`) beside our notes on the original save screen. In the original the name editor opens only when a letter key is pressed; a click or Enter on a slot whose name is empty beeps and saves nothing, and on a slot that already has a name it saves under that name. The engine has no empty-name check on the save side (the check it has is for loading), so the same click or Enter saves at once with an empty name, and nothing on screen says to type first. Why nobody caught it: the original's save screen was modelled and run (`menus_model.py`), including the beep, but that model was never pointed at the engine; no test kind touches the engine's save / load screen; the worklist row for it (P058) was set to "kept as design" in Step 32 and its text lists differences in messages and allowed keys but not this rule; and the screen was never played. Not certain: whether the user also expected a click to open the editor, which the original does not do either. Next: add a row and a test kind that drives the engine screen with the same scripted keys and clicks as the original.

**Step 124 (29 Nov 2026): P049, the inventory list's text and arrows (engine change, the row tested).** The row only suspected a one-pixel offset of the item text; the check was made against the real routine. Generator `gen/gen_invdraw.py`: the REAL `112a:27da` in Unicorn (the `tools/input_rig.py` rig) with real drawing (element draw `207c:0483` with the real icon sprite from `RES.PAK` entry 3, text `2529:0014` with the real font primed by `2529:011f`, outline `2524:000e`), only the item picture `112a:03a1` and the menu text pointer `18dd:1d03` replaced by stand-ins (the second returns the real item name from table 1 of the language file); 300 pages (0 to 20 items, first row, selected row, frame colour), the screen hashed with the columns x < 92 cleared (the item pictures are there). Engine: kind `invdraw` runs `GuiInventory::drawInventory` on the real font, icon and item sprites and item names. First run: 32 of 300 identical (the empty lists), 268 different. After the text fix 165; the rest was the arrows. (1) Item text: original shadow (0x78) at (96, 66 + 12 i), text (0x77) at (95, 65 + 12 i); the engine had the text at (96, 65 + 12 i) and the shadow at (95, 64 + 12 i). (2) Arrows: the original draws element 52 (down arrow, bottom of the box) when the list is scrolled and element 53 (up arrow, top of the box) when more items follow; the engine had them swapped; rendering the two elements (`tools/render_va2.py`) shows which is which, and the contract's 'up arrow / down arrow' labels for 0x34 and 0x35 were wrong about the pictures. Both fixed in `drawInventory`; 300 of 300 identical afterwards. Six mutants fail (old text 258, arrows swapped 135, text colour 258, frame row 268, colour wrap 15, the whole old drawing 268; `invdraw_old` also makes the demo image). The real ScummVM build compiles; other kinds re-run unchanged. Image `commit-images/738c0c7883a.png`: engine before and now on the first page of 14 items, real drawing. Not run: in the running game; the hit rectangles of the two arrows were not re-checked against what they show. P049 moves to fixed (36 fixed, 75 dealt with, 15 open of 96).

**Step 126 (30 Nov 2026): audit of every GUI routine against its tests (`re/GUI_AUDIT.md`; nothing run, nothing changed in the engine).** Question: after the save-screen miss, what else was left unchecked? We listed every function of the engine's GUI file, found which test kinds call a member of each screen class, and set that against the original-side models of Steps 30-34. Finding: the existing tests check small helpers a screen uses (pointer shift after an arrow key, one input rule, one drawing routine), but no test drives a screen's main loop, except the quit question. Of 18 screens or screen groups, 7 have a complete original-side model and no engine test at all or only helper tests (save / load, title entry, main menu, inventory, verb bar, choice menu, speech bubble), 4 have helpers tested but loops and drawing not (options, map, journal, floppy protection), 3 are well covered, and 4 have no original-side model or no engine code (pause, pointer, message boxes, exit and code-word extras). Dead end noted: the pause screen may simply be ScummVM's own pause, to be checked. Not certain: "covered" means a test calls the function, not that every branch is hit; we did not read each test's cases. Next: build the loop driver (scripted keys and mouse, a clock, a frame log) on the null backend and start with the save / load screen.

**Step 125 (29 Nov 2026): P094, boxes that start left of the screen (engine change, the row tested).** Counted first: of the 170 pieces of the 155 real overlays that make a walking box, 5 (D00 entries 0 and 44, D06 entries 4, 30 and 44) have a negative left edge (x/2 - half is -1 or -3), which the original's byte wraps to 255 or 253: an inverted box (255, 109, 9, 113 in chapter 0 scene 0, as `INIT.SAV` holds it); no box has a right edge over 255 or a top edge under 0. Test (new kind `blockhit`, `gen/gen_blockhit.py`): the original's table (`zone_table`, the model of `168f:077e`) and hit rule (`block_hit` of `tools/actor_model.py`, the real `1cc6:04b7` per Step 28: bytes doubled for x, boxes with x1 == x2 skipped, inclusive overlap, first hit wins) against `Scene::checkCollisionWithBlockingRects` after `initBlockingRectsFromAnimation`, on 620 overlays (the 155 real, two position-perturbed and one size-perturbed copy of each) with 40 actor rectangles each (24,800 probes). As committed after P025: the 5 real scenes differed (the engine blocked an actor walking along the left screen edge, the original does not): 150 of 155 real, 106 to 113 of 155 perturbed. A first fix that stored an inverted box as a disabled row still left 12 size-perturbed cases different: the original's overlap test is a plain four-edge comparison, so a NARROW inverted box can be hit by a wide actor rectangle; only the huge inversions of the real data never are. So `initBlockingRectsFromAnimation` now keeps the four edges as bytes exactly (x in half pixels doubled) and stores the box as it is, setting the fields one by one because `Common::Rect`'s constructor rejects an inverted rectangle: 620 of 620 identical, the table test (`blockrects`) still 620 of 620; five mutants fail (left edge signed 121, right edge signed 104, top edge signed 2, inverted box disabled 12, strict overlap 28). The loader of `INIT.SAV` tables (`loadOriginalTables`) still stores an inverted row as a disabled one: exact for the real data, not for a narrow inversion (left as it is). The real ScummVM build compiles. Image `commit-images/fe76ea9e944_schematic.png`: three of the five scenes, the region the engine blocked and the original does not. Not run: walking in the running game. P094 moves to fixed (37 fixed, 76 dealt with, 14 open of 96).

Step 125 addendum (30 Nov 2026): at the user's request the P094 change was shown with the engine's own `walkBoxes` console command drawing (`Scene::drawDebugWalkBoxes`). New demo kind `walkboxdump` (`src/h2/kind_walkboxdump.cpp`): the engine built from the real CD files draws a real scene (background, overlay pieces), builds the walking boxes from the overlay and draws the debug overlay, and writes the screen and the game palette to files; the 'before' picture comes from the mutant `bh_leftsigned` (the engine with the signed edges), the 'now' picture from the engine. Image `commit-images/fe76ea9e944.png`: three of the five scenes (D00 backgrounds 0 and 44, D06 background 30), left edge of the screen, enlarged: before, the box of the piece that starts left of the screen is a frame running off the left edge; now nothing is drawn there and the other boxes are unchanged. The floor limit line of the overlay is not set up in the demo (it comes from the scene's script). While building it, another running session was editing the harness fixture (`fixtureSaveDir`, `fixtureNow`); the build error from its missing include cleared once that session added it, and nothing of its files was touched here.

Step 125 addendum 2 (30 Nov 2026): three small corrections after the user compared the demo with the running game (module 6 scene 15). (1) The first 'now' pictures showed a frame to the right of the inverted box: an artefact of the debug overlay, which framed the inverted rectangle between its swapped edges; `Scene::drawDebugWalkBoxes` now skips a box whose left edge is past its right edge (or top past bottom) and the image was drawn again. The user's screenshot showed the old left frame because their build did not yet hold the change. (2) The user asked why `initBlockingRectsFromAnimation` no longer called `addBlockingRect`: it had been built inline only because `Common::Rect`'s constructor rejects an inverted box. The call is back (edges masked to bytes, x doubled) and `addBlockingRect` itself now sets the four fields one by one, so the script opcode and the table rows go through the same code unchanged for valid boxes. (3) `blockrects` and `blockhit` still 620 of 620 identical after the change. The change was committed as fe76ea9e944; images renamed `fe76ea9e944.png` (the `walkBoxes` before / now demo) and `fe76ea9e944_schematic.png` (the left-edge schematic).

**Step 127 (30 Nov 2026): a loop driver, and what it showed on the save screen (driver built, test not finished).** Question: can a test run a whole screen loop, not just its helpers? We extended the test fixture so a scripted run can press keys (with the character they type), move and click the mouse, and use a sandbox folder for save files, all on the fake clock; a first test (`kind=saveui`) runs the engine's real save screen this way. It worked on the first scenarios and showed two things. (1) A click on a slot saves at once with an empty name (the bug of Step 125), reproduced. (2) Typing a name does not work: the first letter only opens the name editor and is not added, and the letters after it are lost, because the editor reads keys itself but the engine's frame wait (`syncUpdate`) reads and discards every pending key first (the code comment "handleEvents seems to drop characters" describes this symptom). A scripted name of four letters saved as an empty name; with Enter as the last key the editor never ended. This is the likely reason the player never gets to type a name. Dead end: the first scripts ended the screen with Enter and hung, which is how the lost keys were noticed. Not certain: these runs used a scripted keyboard on the fake clock, not a real keyboard in the running game; the original's expected result is not generated yet, so nothing is compared and no mutants were run. Next: generate the original's answers from the real routine, add mutants, then fix the screen and run the same scenarios.

**Step 128 (30 Nov 2026): the save screen, main menu and inventory loops run against the original; real gaps listed, nothing fixed.** Question: with a loop driver, which of the real screen loops differ from the original, so that all gaps are known before anything is changed? What we did: wrote scenario generators that script the same semantic steps (move, click, type a letter, Enter, Esc, arrows) into the real original routines and into the real engine loops. The save screen, the main menu (its sub-screens replaced by stubs that return scripted values) and the inventory page were run this way; the test fixture also learned to turn a mouse warp into a mouse-move event, to end a hanging screen instead of waiting, and to rebuild when its shared header changes. What we learned: save screen, 8 of 48 scenarios agree. A click or Enter on an empty slot saves a nameless file (the original beeps and saves nothing); typed names do not work because the frame wait swallows the keys and the editor never ends in 17 scenarios; the engine packs saves into rows by name where the original uses the file number, so clicking row 3 can overwrite file 3 with an empty name. Main menu, 16 of 41 agree: it always returns 0 where the original returns the sub-screen's result (the verb popup that opened it closes on a non-zero result, so after a finished save or load the engine's popup stays open); the S, L, T, X hotkeys do not move the remembered selection; the selection is never initialised. Inventory, 47 of 48 agree; the one difference is an original quirk (the first click after an arrow key acts twice). Dead ends: the first inventory runs crashed because a test object file was stale (the header change was not tracked); an early comparison that looked at names only could not tell a re-save under the same name from no save, so the engine kind now compares file contents. Not certain: the scripted keyboard and mouse are not a real player; holding times (4 polls) decide the inventory difference; the editor's other differences (old name kept, any key accepted, width limit, no beep) were found by reading and stay unproven until typing works; the load screen, verb bar, options, map, journal, protection, puzzle, choice menu and bubble loops are not driven yet. Result files: `port_saveui_result.txt`, `port_mainmenu_result.txt`, `port_inventory_result.txt`; list: `LOOP_GAPS.md`.

**Step 129 (30 Nov 2026): P045, the speech / menu frame, tested (engine already right, nothing changed).** The engine's `drawBubble` (rounds the size up to a multiple of 8, shifts the box back inside 0..319 / 0..199, then tiles the bubble sprite) was only read against the original (Step 27 point 4), the tile sequence was never drawn. New kind `bubble` (`src/h2/kind_bubble.cpp`, `gen/gen_bubble.py`): the real frame routine `1b34:0563` runs in Unicorn (`emu_text.RealText` over the real executable) with its element draw `207c:0483` hooked, which records the tile calls (element, x, y) in order. The kind draws the engine's frame on the real bubble sprite (RES.PAK entry 1) and, on a second blank screen, the original's recorded calls in the same order with the engine's own element drawing, and compares the two screens. 2,100 boxes: 1,500 random (x from -20 to 330, y from -20 to 210, widths up to 200, heights up to 120), 300 with chosen sizes (0, 1, 7, 8, 9, 15, 16, 24 ... up to larger than the screen) and 300 at the screen edges (-30 ... 320, -30 ... 200): identical 2,100 of 2,100. Mutants (`mutants_h2/bubble_*.py`): width rounded with 7 instead of 8 (374 differ), right limit 320 (713), a box above the screen clipped instead of moved (257), bottom limit 198 (696), a box left of the screen clipped instead of moved (192): all fail. The tile drawing itself is covered by `elemdraw`; the box sizes the callers pass (menu text, speech text) are not part of this row. P045 moves to already matched (77 rows dealt with, 16 open of 99). Nothing in the engine was changed, so no image.

**Step 129 (30 Nov 2026): the verb bar loop run against the original.** Question: does the verb bar's whole loop behave like the original's popup? What we did: scripted 52 scenarios (every verb key, Return on every verb, Tab, Esc, right click, click and hover on a verb, arrows with wrap, sub-page results) into the real `112a:2e01` in Unicorn and into the engine's real loop with stub pages. What we learned: all 52 agree; the comparer was shown to notice changes (shifting every expected value made all 52 differ). The bar's only weakness is outside it: it closes when the main menu returns non-zero and the engine menu always returns 0 (P098). Not certain: the map verb and the real inventory / main menu pages were not part of this run; scripted input is not a real player. Result file `port_verbbar_result.txt`.

**Step 130 (30 Nov 2026): the CD options screen loop run against the original.** Question: does the options screen's whole loop leave the same settings and return the same value? What we did: 52 scenarios (slider keys and clicks, default buttons, voice mode, language, game speed, Esc, right click, hover then arrows) into the real `112a:17d6` and the engine's real loop with the settings held in memory. What we learned: every setting agrees, but the engine screen always returns 0 where the original returns 1 after OK (28 scenarios); the main menu closes on a non-zero result, so after OK the engine's main menu stays open (row P100, with P098). Two random scenarios differ by one step and depend on key hold time; unexplained. Dead ends: keys held 120 ms made the engine repeat the key every frame (the first comparison looked far worse than it is); keys held 10 ms were lost. Not certain: hold times; floppy options loop not run; the real music and mixer calls were not heard. Result file `port_optloop_result.txt`.

**Step 130 (30 Nov 2026): P046, the choice menu drawn and boxed against the real routine (engine change: one line).** The menu drawing `1b34:078e` was only run with its text, frame and draw callees as stand-ins (Step 34), so the pixels and the row boxes had never been compared with the engine's `Dialog`. New kind `choicemenu` (`src/h2/kind_choicemenu.cpp`, `gen/gen_choicemenu.py`). Original: the real `078e` in Unicorn with everything real (measure `0483`, text block `03c2`, frame `0563`, element draw `207c:0483`, the real font and bubble sprite), the state set as the menu start leaves it (selection 0, animation word 0x4F, step -1, pad 4, line pitch 8) and the rows at DS:5E9A holding real strings (table >= 3 of E / D / I / S / T, pointer after the '*'); then further draws with a selection change in between (a change sets DS:3D56 and restarts the animation word at 0x4F, as `0966` does). Observed: the whole screen, the boxes at DS:4368, the animation word and step. Engine: `Dialog::start` fed a script made of the title (none), position, count and the row ids, then `drawTextBubbles` as many times; the engine's selection and `_textColor` set the way `Dialog::update` sets them. 600 menus kept (the text must fit on the screen: the original has no clipping and wraps, P004's decision). Result before the change: screen and animation identical in all 600, hit boxes different in all 600: the engine's box ended at the text line, the original's is 3 pixels lower (y' + 3, inclusive, the number the contract gives). The hit test itself is already inclusive (P038), so the 3 pixels inside the bottom of each frame did not select the row, and the pointer warp to the box centre landed one pixel high. Fix: `dialog.cpp`, `dialogItem.rect.y2 = y + 3`. After: 600 of 600. Eight mutants (`mutants_h2/cm_*.py`) fail: old `y2`, top edge, left edge, base colour 23, grey 158, flag bit 1, animation turn 21, row gap 9. Image `commit-images/780f87fa7ae.png`: the real engine draws a three-row menu; the boxes before the change (red strips = pixels of the frame that selected nothing) and now (the boxes tile with no gap). Not covered: voice mode 2 (lettered buttons), the accept in voice mode 1, the key and mouse handling, the real script handler that builds the rows. P046 moves to fixed (38 fixed, 78 dealt with, 15 open of 99). Not committed.

**Step 131 (30 Nov 2026): the journal loop run against the original.** Question: does the diary page loop agree with `112a:24bd`? What we did: 32 scenarios (Return, Esc, right click, Left / Right including past the first and last page, click and hover on a page, three voice modes) into the real original routine and the engine's real loop with the real page text and voice loader. What we learned: return values, pointer shifts and clicks all agree; the engine starts the page voice in every voice mode while the original does it only in modes 1 and 2 (row P101, 18 scenarios). Dead ends: with 8 script polls per step the original lost the key that followed a page turn (the turn animation uses polls), so the original script uses 64 polls per step; the test setup lacked the sound resource object and crashed until it was created. Not certain: the page reached is not visible on either side, so page limits are not checked here; the mapping of the original's voice mode 0 to the engine's talkie mode is read, not played. Result file `port_journal_result.txt`.

**Step 132 (30 Nov 2026): the CD town map loop run against the original.** Question: does the map loop choose the same place and destination? What we did: 40 scenarios (clicks and Return on every kind of place, locked places, empty spots, chapter change, scene shift, scenes 7 and 8, arrows to the edges, Esc, right click) into the real `112a:32e2` and the engine's real loop. What we learned: the place chosen and the module / scene written agree everywhere; the only real difference is that the engine pins the real pointer inside the map box while the original only draws the cursor clamped (row note T1, tiny). Dead ends: my first idle step moved the engine's pointer to the corner and made the start position differ; the scripted right click still moves it (test artifact, 3 scenarios). Not certain: the floppy map (different input) was not run; drawing was not compared. Result file `port_maploop_result.txt`.

**Step 131 (30 Nov 2026): P047, what the voice tick's sample byte is (read from code, nothing run; engine unchanged).** The user doubted that the game has lip sync. Method: a scan of the CD executable (Capstone) for every instruction that reads or writes the data words DS:5E10 / 5E12 and DS:62A6 / 62A8, then the code around the hits. Results: DS:5E10/5E12 is stored once, at `1098:05a1`, from the allocation that start-up makes (the 60,000-byte block), and copied to DS:5E92/5E94 at once: it is the voice frame the loader fills (the Step 31 label 'icon file' was wrong). DS:62A6/62A8 is written only by `1f8c:*`: the routine at `1f8c:0000` is an interrupt handler (ends in IRET; `1f8c:003f` takes the INT 1Ch vector at start-up and sets this one) that adds 0x366 to the 32-bit position each tick and subtracts 0x8000 when it is above 0x8000; `1f8c:0078` clears it; `1f8c:0085` is the peek (byte at far pointer + position). The voice tick `1f04:0516` calls it every time (after its end-of-sample handling) and, for a byte in 0x7E..0x80, calls the animation setter `168f:0f68` with the record at DS:305C = 2E54 + 10 * 0x34 = record 10 (the talking portrait) and animation 0. The tick is called from the frame tick `168f:23cf` only in voice modes 1 and 2 (`168f:247d`, `168f:24a1`), and from the accept loop `168f:200e` and `112a:2550`. So the game has a crude amplitude lip sync on the portrait: the mouth closes during silences of the speech, otherwise the random mouth animation goes on; it looks like ordinary random mouth movement, which fits the user's impression. Not certain: 870 bytes a tick is about 16 kB/s, a rate not checked against the voice files' real sample rate; the wrap at 0x8000 means the peek reads the first 32 KB again for a sample longer than that (about two seconds), reason unknown; nothing was run. The engine has no such step (`TalkText::updateTalkAnims` is a stub). P047 moves from 'needs RE' to 'RE done, engine work not done'; counts unchanged.

**Step 133 (30 Nov 2026): the load screen run against the original.** Question: does the load screen choose and ask for the same game? What we did: 37 scenarios (click, Return and arrows on named and empty rows, Esc, right click, no files, all ten files, non-contiguous files, title mode) into the real `112a:109f` and the engine's real loop; the test save manager now counts file opens and refuses the game's own reload, so the screen can be run to the point where it asks for a file. What we learned: when the files are not numbered 0 to n-1 the engine loads the wrong game (12 scenarios), and Return on an empty first row loads one where the original does nothing; this is the packed-row cause already found for the save screen (P097). Dead ends: the first load run crashed because the real reload needs a full game; the title-mode runs crashed until the test setup was given the quit-question strings and the pointer shapes (kind `saveui` now uses the shared setup). Not certain: three title-mode Esc scenarios were not compared (the original leaves through its quit question and the game exit); the real reload was never run. Result file `port_loadui_result.txt`.

**Step 134 (30 Nov 2026): the choice menu read against the original (not run).** Question: does the choice menu loop differ from the original? What we did: read `Dialog::update` next to the model of `1b34:0966` and `168f:1fc8`. What we learned: selection by keys and mouse, pointer centring and the accept keys have the same structure; one possible difference (D5): the original always waits for keys and buttons to be released after accepting, the engine only in voice-plus-text mode, so on the CD the accepting click may also reach the scene. Not certain: reading only; a run needs the script stream, actor 0 and the speech state, which the loop driver does not build yet. Recorded in `LOOP_GAPS.md` and on row P046.

Step 131 addendum (30 Nov 2026): the CD executable was loaded in Ghidra and the points were read again there. Agreed: the voice tick (`inferred_voice_tick` `1f04:0516`) peeks the byte at DS:5E10 far pointer + DS:62A6 (`1f8c:0085`), treats 0x7E..0x80 (`0x7d < b < 0x81`) as silence and calls the animation setter `168f:0f68` on DS:305C; its callers are `112a:2550` (journal screen), `168f:247d` and `168f:24a1` (game tick) and `168f:200e` (menu accept), the same four as in the scan; DS:62A6 / 62A8 are written in Ghidra only at `1f8c:0078` (the reset) and read at `1f8c:008e`. Two corrections to the first reading. (1) DS:5E10/5E12 is not a memory block allocated at start-up: its one writer is `1062:0905` (`inferred_init_resident_resources`), from the call that is INT 67h function 41h, the EMS 'get page frame segment' (offset 0), so it is the 64 KB EMS window in which the voice loader maps its pages and puts the sample (consistent with the loader in this contract); the segment label `1098:05a1` in the first note was wrong (my scan picked the nearest far-call segment, the true one is `1062:0905`). (2) Ghidra does not see what advances DS:62A6: the interrupt handler `1f8c:0000` is not disassembled as code there (no function, no reference; its address is only passed to the vector-set call as `CS:0` at `1f8c:0051`), which is why Step 31 could not say who advances it. The byte scan found it (`add [62a6], 0x366`, carry into 62A8, minus 0x8000 above 0x8000), and `1f8c:003f` really sets the INT 1Ch vector (get / set wrappers `2238:...` show as `2000:78cc` / `78de` in Ghidra because it shows the unrelocated segment). Still not run, and the sample rate / 0x8000 wrap questions stay open.

**Step 135 (30 Nov 2026): the game tick and main loop read against the original; the gap list consolidated.** Question: do the non-screen loops differ from the original? What we did: read `updateGame` and `cometMainLoop` next to the tick contract (`contracts/step35_tick_main.md`) and put every finished loop result in one table at the top of `LOOP_GAPS.md`. What we learned: the order of work in the tick and the key-dispatch gate agree by reading; two small points stay open (the 512-tick energy counter, P071, and a fourth click flag the engine has no counterpart for). Not certain: reading only. Proving the tick, actor movement, cut-scene player and scene start needs a whole-scene co-run of the real original and the real engine on the same saved scene, which is a larger build than the screen driver and was not started.

**Step 132 (30 Nov 2026): P047, the mouth closes in silence: engine change, tested against the real routines.** What the original does (Step 131) was written into the engine. Engine: `SoundResource` gets two accessors; `TalkText` keeps the time the voice started (`_voiceStartTime`, set in `playVoice`); the stub in `updateTalkAnims` is replaced by: in the voice modes, while a speech plays, if `isVoiceSilent(data, size, elapsed)` the portrait actor's animation is set to 0 (`Actor::setAnimationIndex(0)`, the engine's `168f:0f68`). `isVoiceSilent` is the original's rule: piece = bytes played (sample rate from the VOC divisor byte, 16,129 Hz in every voice file checked) / 0xFFDF; ticks = milliseconds since the piece began x 18.2065 / 1000; position = 870 x ticks kept in 1..0x8000 (0 before the first tick); a position inside the 0x20-byte header counts as not silent; the byte read is file[piece x 0xFFDF + position] (frame offset = file offset, because the frame is the header followed by the piece); silence is 0x7E..0x80. Test (new kind `lipsync`, `src/h2/kind_lipsync.cpp`, `gen/gen_lipsync.py`): the real tick `1f04:0516`, the real timer handler `1f8c:0000` run once per tick with IRET, the real reset `1f8c:0078` and the real peek, with the EMS window (DS:5E10) holding the patched header and the piece of a real voice entry of D00 / D01 / D02 / D03 / D04 / D05 / D07.NAR (only entries with the usual divisor 194; the engine's loader drops the last byte of an entry, so the same bytes are used), the sound driver query answering 'playing' and the animation setter a recording stand-in. The generator stops if the real handler's position differs from the closed form (it never did). Moments: 0 to the whole length of the line, partly limited to the first 6 and 3 seconds; moments where the position lies beyond the piece's data are left out. Result: 3,000 of 3,000 identical, the mouth closed in 553. Mutants fail: step 880 (465), wrap at 0x10000 (206), low edge 0x7F (72), high edge 0x81 (147), position not counted from the header (409), piece size 0x10000 (40), timer 18 Hz (130). Image `commit-images/pending_lipsync.png`: a real 7.3 s line (D00.NAR entry 35): the waveform, the sample time that the tick reads against the time that is really playing (it lags slightly, goes back to the start of the piece at each 2.03 s and starts in step again with each new piece at 4.06 s), and the frames in which the mouth is closed. Not covered: the piece changes happen at the ideal times (the original waits for the CD read and the sound driver, so it has pauses the engine does not); the header bytes are assumed never silent; past the piece's data the original reads stale EMS contents, the engine does nothing; the call from `updateTalkAnims` (voice mode gate, portrait actor) and the clock are not under test; the journal screen is not wired. The real ScummVM build compiles. Not run in the game. P047 moves to fixed (39 fixed, 79 dealt with, 14 open of 99). Not committed.

Step 132 addendum (30 Nov 2026): the user ran the first version in the game and it stopped with an out-of-range index in `AnimationResource::getFrameList` (a huge negative index, 26 lists). Cause: the portrait is not always on screen while somebody talks, and the engine's portrait actor is not an unused record the way the original's is: it starts with animation slot 0 and no life, so `setAnimationIndex(0)` read whatever animation slot 0 holds (the original's setter copes with an empty record because its sprite kind is 0xFF). Fix: `updateTalkAnims` acts only when the portrait is shown (`_life != 0` and slot >= 0; `Actor::init` sets the life and `handleTalkFinished` clears it). Test: kind `lipsync` got a second sub-test, 40 runs of the engine's own `TalkText` (voice playing through the harness mixer, the clock advanced to a moment that the rule calls silent, no portrait): the first version crashes in all 40 (new mutant `ls_portrait`), the fixed one leaves the portrait's animation alone and the speech playing. This was not caught before because the first test only called the rule, not the code around it; the case with a portrait on screen is still not run (it needs a loaded portrait animation). The real ScummVM build compiles.

**Step 136 (30 Nov 2026): a co-run of the real original and the real engine.** Question: do the game tick, the scene loop and the intro behave the same in the original and the engine when both run for real from a cold start? What we did: built a rig that runs the real original main routine in Unicorn with only the machine around it emulated (DOS files and memory, EMS, CD driver, mouse, keyboard, timer, retrace), found by trial what the start-up needs (the memory check, the configuration file test, the EMS and CD drivers, the pacing wait), and wrote the engine's start-up out in a test kind so its own intro and game loop run on the null backend; both take a snapshot at every presented frame and a comparer lines them up by tick. What we learned: over 577 ticks of the CD intro chapter the chapter, the hero and all 256 story variables agree and the picture is pixel-identical for scene 0; after that the original leaves scene (9,2) at tick 420 while the engine is still in it after 2000 ticks (C1), a water ripple band differs every third tick (C2) and a sprite area differs from tick 134 (C3). The engine also presents each dissolve phase as its own frame and leaves 6 pixels unset for a tick. Dead ends: the first full run hung because the engine busy-waits on the clock (the virtual clock now advances at every reading) and because the music-device probe aborts in the test setup (the start-up is written out without it); the original's first runs looped in its pacing wait until a timer count was supplied. Not certain: no input was pressed on either side; only the CD intro was run, without sound; the causes of C1 to C3 are not found; the original's free DOS memory is about 426 KB. Files: `corun/`, `corun_result.txt`, row P102.

**Step 133 (30 Nov 2026): P047, the lip sync contradicts the running original: engine change taken out, patch parked.** The user ran the engine with Step 132's change and reported that the portrait's mouth stops shortly after the sound starts and does not move again until the next line, which is not what the original does in DOSBox (after the first crash, fixed in the Step 132 addendum). The engine is back to the stub; the full change (`SoundResource` accessors, `TalkText::isVoiceSilent`, the call in `updateTalkAnims` with the portrait-shown guard, the start time in `playVoice`) is saved as `re/pending_engine/lipsync_P047.patch`; the test kind `lipsync` stays in the tree but out of `build_h2.sh`, its eight mutants skip (`needs=`). Two facts found while looking for the cause: (1) the pacing contract already says that the game reprograms the timer to 60.0011 Hz and chains the BIOS INT 8 handler only every fourth interrupt; that handler is what calls INT 1Ch, so the position counter runs at 15 ticks a second (one tick per game tick), not at 18.2 Hz as Steps 131 and 132 assumed: 870 bytes a tick are 13,050 bytes a second, 19% slower than the 16,129 Hz sample (the earlier 'about 2%' was wrong; the picture `commit-images/pending_lipsync.png` was drawn with the wrong rate and is out of date); the engine rule and its test used 18.2 Hz and therefore also did not match the original's timing. (2) With the original's own rules (0f68 always resets the frame to 0; the voice tick runs once per game tick after drawing) a model over 1,593 real voice lines at 15 ticks a second gives the silence test about 20% of the ticks (median; longest run 1.6 s), so the portrait would be reset to animation 0 about every fifth tick and the multi-frame mouth animations would rarely complete: close to what the user saw. The original does not look like that in DOSBox, so one of the things read from the code is not what happens: the byte at the frame (what the EMS window holds while the sound driver plays it), the timer hook (a non-running hook leaves the position at 0, where the byte is the patched header's 0 and never silent), or the tick has no visible effect for another reason. Not resolved. P047 is now 'written, set aside'. What would settle it: in DOSBox-X, a watch on DS:62A6 and on the animation word of actor record 10 during a voiced portrait line. Staging note: the user's git index holds the earlier version of `resource.h` and `talktext.h` (status MM); the working tree equals HEAD for all three files.

**Step 137 (30 Nov 2026): the co-run's first difference diagnosed: the engine's text speed is never initialised.** Question: why does the engine stay in the intro's third scene while the original moves on at tick 420? What we did: added the state of every script (position, status, loop counter) to the snapshots of both sides and compared them tick by tick; the one script that differed was waiting for a speech to end, 100 ticks in the original and until the end of the run in the engine. We found the engine's null sound mixer never finishes a speech sample (a test artefact: the mixer is now run by the virtual clock) and, with the voice off on both sides, that the engine's wait was 50 ticks, half the original's. The cause is `TalkText::_textSpeed`: its constructor does not set it, and the configured value is only applied when the options screen is accepted, so at start-up it reads 0 (fresh memory) and the text time is halved. Setting it to 1 makes scene, hero, all story variables and all script states identical at every one of 719 ticks. What we learned beyond that: the picture still differs (a water ripple band every third tick from tick 54, a sprite area from tick 134), not diagnosed. Dead end: the first conclusion 'the intro never advances in the engine' was the mixer artefact; the first attempt to pump the mixer from the clock reading crashed (it is now pumped from the frame wait only). Not certain: voice-on timing could not be compared (the original rig has no voice device); no input pressed. Row P103; P102 keeps the picture differences.

**Step 138 (30 Nov 2026): the co-run's picture differences diagnosed; most were my test's fault.** Question: why does a water ripple band differ every third tick? What we did: added every actor's state to the snapshots and the draw calls of the original; the ripple actor advanced one frame per tick identically on both sides, yet the original's picture changed a tick later than the engine's. The original's draw calls showed the new picture one tick earlier than my snapshot: I read the video memory at the start of the present routine, before it copies the new frame, so every original picture was one frame late. Correcting that and then the language (the original was running in French because the configuration file I wrote had language byte 0; the game takes its language from that file) made 704 of 718 ticks pixel-identical. What remains are real transition differences: the engine shows a new scene one tick late (a black first tick, then the dissolve, 6 pixels unset for one more tick) and the scroll transition between scenes (9,1) and (9,2) has different intermediate pictures at ticks 115 and 117 to 121. Dead end: I first took the one-frame lag for a drawing difference (period 3 because the ripple picture changes every third frame). Not certain: transition causes not found; no input; no sound. Row P102 rewritten; C2 and C3 withdrawn.

**Step 139 (30 Nov 2026): P096, the animation slot manager compared with the real routines (engine change: one call).** Read first (`slots_exit.md` against `animationmgr.cpp` / `actor.cpp`): same intent; differences by reading: the original's script command `18dd:08bc` (disassembled again here) calls `168f:0173` (free the actor's slot) BEFORE `168f:0484` (get or load) and stores the slot byte afterwards, the engine's `o1_loadActorSprite` gets first and `Actor::loadSprite` releases second; the original unlinks only actors 1..10, the engine's `clearAnimationSlotByIndex` all 11; initial slot values 0/0 against -1/-1; the original's full-table quirk against slot -1. Test: new kind `slots` (`src/h2/kind_slots.cpp`, `gen/gen_slots.py`). Original: the real `0484`, `0173`, `0106` in Unicorn, stand-ins only for the PAK loader (a non-null pointer) and the DOS free, in the order of `18dd:08bc`. Engine: the real script command `o1_loadActorSprite` (found by name in the opcode table, fed a two-byte program and the animation kind through the engine's own variable), `Actor::unloadSprite` and `AnimationManager::purgeAnimationSlots` on real animation files (A00.PAK; all 98 entries load). Operations: get K I A, rel A, busy A 0|1, purge; groups small (ids 1..6), full (up to 69 ids, several busy actors, up to 70 operations: the table fills and is cleaned), zero (ids 0..5). Compared after each operation: per actor 'kind:id/busy' or '-', and the sorted list of what is loaded; slot numbers are not compared, and a sequence where the original's table is full with nothing to free is dropped. First run: 554 of 600 identical; part of the 46 differences was one real bug: for an idle actor (life 0) that asks for the resource it already has, the engine found the loaded slot, then `loadSprite` released the actor's old slot, which is the same one, so the resource was freed and the actor ended with no sprite; the original frees first and loads again. Fix: `o1_loadActorSprite` releases the old resource first; 46 -> 18. The last 18 were all the hero: when the original frees a resource it leaves the hero's slot byte (unlinks 1..10), the engine clears it; with the generator keeping the hero to the fixed kinds (as in the game) 1,500 of 1,500 identical. The engine keeps its clearing (the original's leaves a dangling slot). Six mutants fail: old order (81), a slot used by any actor that points at it (792), a full table frees used slots (17; the first runs missed it, the full group was made to fill the table and keep busy actors), release frees fixed resources (589), a match ignores the file (1,176), an actor in slot 0 never releases (387). The real ScummVM build compiles. Not run in the game; a visible effect only for an idle actor that reloads its own sprite. Image `commit-images/b1f92cfd8d9.png`. P096 moves to fixed (39 fixed, 79 dealt with, 13 open of 99). Not committed.

**Step 139 (30 Nov 2026): the co-run's transition differences narrowed.** Question: why do ticks 115, 117-121 and 130 of the intro differ? What we did: logged the original's screen-effect routines per tick (none is called in those ticks), added the picture through the palette, the palette itself, actor clip windows and, for the engine, the draw mode and element of the frame being drawn; the palette is identical at every tick (so the scene-entry 'one tick late' finding was the index picture hidden behind a black palette, not a real delay). The reveal is the scripted animation of actor 2 (frames 1 to 19, one per tick) with identical state on both sides; only the frames that show elements 2, 4 to 8 (filled polygons with 13 to 23 points) and 17 (a bitmap) differ, e.g. at tick 115 the original shows a band of the previous scene's lake where the engine is flat grey. What we learned: the difference is in drawing those frames, and since the same elements on an empty screen are identical to the original, it depends on earlier state; the likeliest cause is the polygon fill reading edge-table rows left by earlier draws (the same family as P093). Dead ends: first I took the palette-hidden first frame for a late scene start; the first screen-effect hooks fired on nothing because there is no such effect in these ticks. Not certain: the stale-table cause is not proven (needs the table reads logged on both sides). Rows P102 updated.

**Step 140 (30 Nov 2026): a play-through checklist for the recent fixes.** After the lip sync change had to be taken out (Step 133) the user asked how the other fixes can be trusted. `re/PLAYTEST_CHECKLIST.md` lists, per recent commit (P046, P094 / P025 / walkBoxes, P049, P024, P055, journal fade) and the uncommitted P096, what was checked and against what (the original's own routines in an emulator, never the running game), what to do in the game and what is right or wrong. The scene numbers given for the P094 scenes other than module 6 scene 15 are inferred (picture number / 2), not tried.

**Step 140 (30 Nov 2026): the fix plan written, nothing applied.** Question: in what order and how should the gaps found by the loop driver and the co-run be fixed? What we did: wrote the plan into `PORT_WORKLIST.md` as Batch K (steps K0 to K10; the open questions are D7, D12 and D13 in section 10): a regression runner first, then one small change set (text speed start value, main menu result and hotkeys and start selection, options result, journal voice rule, the dissolve's last six pixels, the map pointer clamp), then the save and load screens (rows are file numbers, empty name refused, typed names read through the input state, editor rules, remembered row), then the choice menu release wait and the inventory quirk (needs a decision or a proof), last the polygon fill history (prove first). While planning, the dissolve difference turned out to be exact: 64,000 bytes in 7 phases is 9,142 × 7 + 6, so phases 0 to 5 copy 9,143 bytes and the engine's fixed count of 9,142 leaves the last six pixels. Not certain: the floppy versions of the changed screens were not compared; the stale polygon table cause (batch 4) is still unproven; the open questions are D7, D12 and D13 in section 10 of the worklist. Nothing in the engine was changed.

**Step 141 (30 Nov 2026): P049 reported inverted by the user, not changed yet.** The user, playing, says the inventory arrows are inverted (more items above -> the down arrow shows, and the other way round). Re-read the original's routine in Ghidra (`inferred_inventory_list_draw` `112a:27da`): `if (0 < first) draw element 0x34; if (first + 10 < count) draw element 0x35`; the callers keep `first` as the scroll offset (the down key raises it only when the selection leaves the visible ten). The real routine in the emulator draws the same pixels as the engine in all 300 cases of kind `invdraw`. So the code and the emulation agree with the engine and disagree with the user: as with the lip sync (Step 133) a reading of the code may differ from the running game. Nothing changed; the user is asked what DOSBox shows on the first page of a list of more than 10 items and after scrolling down; if DOSBox shows the down arrow at the bottom when more items follow, the arrow part of `738c0c7` is reverted (the old engine behaviour) and the `invdraw` test and its oracle set-up are re-examined (what the emulated routine is really given).

**Step 142 (30 Nov 2026): is there a debug parameter in the original to get many inventory items? No; a save-file script instead.** The user wanted more than 10 items in the original to compare the inventory arrows (Step 141). Checked: `inferred_main` (`1062:09d4`) takes no arguments, the runtime start-up has no option strings; the only hidden input found is the 7-key code word at DS:054C (scan codes of C, T, H, U, L, H, U) in the in-game key dispatcher: its counter DS:055A is read only there (scan for every instruction that uses the word: five, all in `112a:38f4`) and the effect is printing "Test OK" at the top left, nothing else. So `re/tools/save_add_items.py` makes a copy of a save with item flags set (layout from `contracts/menus.md`: 64-byte header, state XOR-scrambled byte i with (5*(i+1)) & 0xFF, item flag words at DS:392A + 2*id, no checksum); it reads the result back to check it. Made `re/saves/CTU9.SAV` from the CD `INIT.SAV` with items 1..14 (diary, telegram, cotton, ... Tripod; names from the English table 1) and slot name ITEMS; INIT.SAV is not touched. Not tried in the original (the layout was verified by the Step 33 save round trip in the emulator, not by loading this file in DOSBox).

Step 141 addendum (30 Nov 2026): resolved. With `saves/CTU9.SAV` (Step 142) the user opened the inventory with 14 items in DOSBox (the original CD game) and saw what the engine draws: the down arrow shows at the bottom when the list has been scrolled, which looks backwards but is the original's. `738c0c7` stays as it is; this is the first fix of this batch confirmed in the running original, not only against the emulated routine.

**Step 143 (30 Nov 2026): a game option for the inventory arrows (a user request, not a fidelity fix).** The original draws the down arrow when the list is scrolled (items above) and the up arrow when more items follow (confirmed in DOSBox by the user, Step 141), which the user finds counter-intuitive. New ScummVM game option 'Intuitive inventory arrows' (`invert_inventory_arrows`, default off = the original; `detection.h` `GAMEOPTION_INVERT_INVENTORY_ARROWS`, `detection_tables.h` on all entries, `metaengine.cpp`, default in `comet.cpp`, `GuiInventory::drawInventory` swaps elements 52 and 53). Test: the `invdraw` generator now also makes 300 cases of the group `intuitive`: the original's real routine with the two immediates `0x34` / `0x35` exchanged in the emulated memory is the oracle, the kind sets the option through the configuration manager; 600 of 600 identical (default group unchanged); the option-ignored mutant `invdraw_noopt` fails 135, and the older mutants were re-anchored (`invdraw_arrows` 270, `invdraw_old` 536). The key is read with a `hasKey` guard because the harness does not run `CometEngine::run()` where the default is registered. The real ScummVM build links. The option window itself was not opened. Image `commit-images/dc968484333.png`. Not committed.

**Step 144 (30 Nov 2026): P064, the floppy music and sound path: closed, with the music test re-run on a scratch copy of the engine.** The row was written before the floppy program was read; Steps 54-67 had already matched it with the CD's (FLOPPY_ANALYSIS sections 3, 12, 15). What was still missing was a run of the music test over the floppy songs on the current tree: the stashed music change (P061) was never in the tree, and without it the `music` kind fails everywhere (0 of 44; the engine writes all nine voices where the driver sends 6 to 8 down the drum path). To see the floppy songs against the real driver without touching the checkout or the user's stash: a scratch tree `/tmp/svx` (symlinks to every directory of the checkout, a copy of `engines/comet` with the stash's `music.cpp` / `music.h` patched in with `git diff stash^1 stash`), a copy of the harness in `/tmp/ptx` built with `SCUMMVM_SHADOW=/tmp/svx`, the same case file: 44 of 44 identical (CD 15 and floppy 7, each in the group as the game plays it and in the group with the option to play all voices), among them the floppy-only song `SHADOW5.AD` (index 4). The engine has no floppy branch in `music.cpp` or the sample commands. P064 moves to already matched (80 dealt with, 12 open of 99); the music part holds only with P061 applied (stashed by the user). Note for the day the stash is popped: it also contains `detection.h` / `detection_tables.h` / `metaengine.cpp` / `comet.cpp` changes (the `music_all_voices` option, `GAMEOPTION_..` using `GUIO_GAMEOPTIONS2`) that overlap with the committed option 'Intuitive inventory arrows' (`dc96848`, also `GUIO_GAMEOPTIONS2`): they will conflict.

**Step 145 (30 Nov 2026): P071, the hero's slow life regeneration, tested against the real routine (engine already right).** The row asked whether the 'energy-like counter' `1d54:0614` is the health word the engine calls `_life`. Worked out: DS:2E6E = DS:2E54 + 0x1A, the +0x1A word of the first actor record (the hero), which the engine keeps as `Actor::_life` (the actor notes call the word 'in use / busy'; the hero's is the life). Ghidra: the word is written once (`168f:0e7b`, a start-up routine) and read only by this routine, which is why nobody found a reader. The routine (Ghidra `inferred_energy_counter_tick`): `if (life < 1) {empty function} else if ((DS:2E1A & 0x1FF) == 0 && life < 99) life++` (signed compares); it is called at `168f:24ca` near the end of the game tick, after DS:2E1A is incremented at the start of the tick. The engine does the same (`++_gameLoopCounter` first, `updateHeroLife()` near the end). New kind `heroregen` (`src/h2/kind_heroregen.cpp`, `gen/gen_heroregen.py`): the real routine in Unicorn against the engine's `updateHeroLife`: 1,083 of 1,083 identical, including life values at the signed extremes and counters above 16 bits (the original keeps one word, the engine 32 bits; the mask makes no difference). Mutants: cap 100 (8 differ), life 0 regains (8), every 1,024 ticks (20); 'unsigned compare' is equivalent. The test harness also got its `slots` group listing fixed (the kind was missing from the judge's group table). P071 moves to already matched (81 dealt with, 11 open of 99). Not covered: the counter's value after loading a save. Nothing in the engine changed.

**Step 146 (30 Nov 2026): P097, the save and load screens fixed against the real routines (engine change, `comet_gui.cpp` / `.h`).** The loop driver of Step 128 had shown the save screen at 8 of 48 scenarios and the load screen at 22 of 34. Engine changes in `GuiSaveLoadMenu`: rows are the file numbers (no packed list: a save goes to `target.00n`, the list opens `target.00n` for each row n that `listSavefiles` reports); a save with an empty name does nothing; only letters open the name editor; the editor was rewritten: empty start, first key passed in, keys read through `Input` (the old editor polled events itself, but `syncUpdate`'s frame wait had already consumed them: letters lost, Enter never seen), wait for release after each edit, the original's width and length rules, capitals and digits from the keycode (the German Y / Z swap is the keyboard layout's job), Esc / right button restore, Enter / left click keep; arrows move the pointer with the selection (original: row distance, summed and unclamped), and the load screen skips empty rows and ignores the pointer over an empty row. A first version looped for ever in the load screen when no game exists (the skip loop); guarded (the original never opens that screen without a save). Test work: the sandbox cleaner of `kind_saveui` skipped dotted file names (`.004` without a target name), so results depended on the previous run (28 of 48 instead of 48 of 48 on the second run: found because the same binary gave two answers); the shared screens rig scripts the string width (`2529:018e`) and its stand-in allowed 26 letters where the real font allows 22 (the oracle now measures with the real font: `emu_text.Model`); the engine side now gets the swapped letters for the German scenarios; six scenarios at the width limits (found by searching real-font prefixes of width 126 .. 131) were added after the mutant 'limit 130' went unnoticed. Results: save 8 -> 180 of 180, load 22 -> 121 of 121 compared; seven mutants fail. Not done: the original's beep on Enter with an empty name, the editor's pixels, more than 29 spaces. The real ScummVM build links. Not played. Image `commit-images/pending_save_screen.png`. P097 moves to fixed (40 fixed). Not committed.

Step 146 addendum (30 Nov 2026): the bell. The user asked for the original's beep on Enter with an empty name. The original calls `puts("\a")` (the C runtime's console write: DOS CON -> the BIOS teletype, which sounds the PC speaker for the bell character). What DOSBox-X does: its `INT10_TeletypeOutputAttr` (src/ints/int10_char.cpp, read from the repository's master branch) programs PIT counter 2 with 0x0528 = 1320 (about 904 Hz, square wave), switches the speaker on, busy-waits for `BeepDuration()` (a configurable length in releases from 2026.03.29; its definition was not found in the source I could read) and switches the speaker off; nothing else runs meanwhile. The duration was measured on the installed DOSBox-X 2025.12.01 with a 85-byte DOS program (hand-assembled, no assembler available; it writes the bell nine times to the console through the DOS handle 2 and prints the BIOS tick count, 18.2 ticks a second, to a redirected stdout): 54 ticks for nine bells = 3.0 s = 0.33 s each (the source comment says one third of a second). The frequency was not measured. Engine: `CometEngine::beep()` (shadow.cpp): `Audio::PCSpeaker` square wave 904 Hz for 333 ms and a wait of 333 ms (the original's game does not run meanwhile; input typed during the wait stays queued), called from `GuiSaveLoadMenu::run` when a save is refused for an empty name; `_beepCount` counts the calls for the test. The tests now compare the number of bells per scenario (save screen 180 of 180; the load screen must never beep, 121 of 121); mutants 'no bell' (34 differ) and 'load screen beeps' (15) fail. The real ScummVM build links. The sound itself was not heard; the speaker volume is ScummVM's default for its PC speaker (`PCSPK_DEFAULT_VOLUME`), not matched to DOSBox. Not committed.

**Step 147 (30 Nov 2026): P098, the main menu loop fixed against the real routine (engine change: four lines).** The loop driver had the main menu at 16 of 41 (Step 128). The original (`112a:1e9e`, model `screens_model.main_menu`): the selection is kept in DS:6FC (0 in the program's data), a hotkey sets the selection to its entry before the sub-screen opens, a sub-screen result of 0 keeps the menu open, 1 or 2 ends the loop (2 = Esc), and the value returned is `2 - result`. Engine changes (`comet_gui.cpp` / `.h`): `GuiMainMenu::run` returns `2 - mainMenuStatus` (it returned 0, so the verb popup that opens the menu, which closes on a non-zero result, stayed open after a finished save, load or options screen); the hotkeys S, L, T, X also set `_mainMenuSelectedItem`; the constructor initialises it to 0 (the member was uninitialised). Result: 16 -> 40 of 41; the last scenario scripted the original's quit question to return 1, which it never does (yes calls the exit, no returns 0): the scenario was changed. A larger random set (200) then showed seven drifts that were test-side: Enter on a remembered quit entry opened the engine's real quit question, which swallowed the next scripted key (the generator only knew the key X and a click on entry 3). The generator now wraps the original's quit stub to record the steps in which it was entered and answers the engine's question after exactly those steps; 221 of 221 agree. Mutants: always return 0 (56 differ), hotkey S (14), hotkey X (8); the comparer now also checks the selection after construction. The real ScummVM build links. Image `commit-images/pending_main_menu.png` (the highlight after the hotkey T). Not played. P098 moves to fixed (41 fixed). Not committed.

**Step 148 (30 Nov 2026): P103, the text speed is initialised from the configuration; proved by the co-run (engine change: one line and an include).** Step 137 had found that `TalkText::_textSpeed` stays unset until the options screen is accepted, so a fresh start halves every text time (0 = half; the original's default is 1). Fix: the constructor reads `text_speed` (clamped to 0..2; 1 if the key is missing, which only the test harness can see since `CometEngine::run` registers the default before it makes the object). Test: re-ran the original side of the co-run (`corun_orig.py 720`, about 2 minutes) and the engine side without the test's `textspeed` case key and with `voice=0` (the voice off on both sides, as in Step 137: with the voice on the engine waits for the speech sample, which the original rig does not have; a first run without `voice=0` looked wrong, scene 22 ticks late from tick 420, for that reason, and was not a regression: the same result came with the pre-P096 slot order). Results: fixed engine: scene, hero, vars, scripts identical at all 686 common ticks, 14 pictures differ (P102 unchanged); mutant `ts_unset` (the old behaviour, `_textSpeed = 0`): scene differs in 148 ticks from tick 369, scripts in 439, as Step 137 described. Mistake on the way: the first mutant run wrote its output over the fixed engine's file, so the first version of the picture showed the 'now' line like the old one; found because the picture contradicted the comparer, redrawn from a new run. The real ScummVM build links. Not played with a real start. P103 moves to fixed (42 fixed). Not committed.

**Step 149 (30 Nov 2026): P102 G2 cause found, the original's row-offset table is corrupted in rows 74-89 (no engine change).** Polygon calls and their output are identical on both sides (Step 147). At tick 115 the original calls the filled rectangle `24ff:002a` once (0,88,319,199, colour 176) after the polygons; in the co-run its words (0xB0B0) are written from work-screen offset 0, 17,920 words, i.e. rows 0..111, not rows 88..199 (the same routine alone, `emu_raster.Real`, fills rows 88..199). The routine takes the row start from a word table at SS:0 (`mov bp,cx; shl bp,1; mov cx,[bp]`); dumped at the call, entries 74..89 are not y*320. Watching writes to DS:0094..00B3: the table is filled correctly at `2546:00a6` and then eight far pointers (`1ecd:000a` results) are stored by the start-up routine at `1062:072c..086f` into the same words (entry 88 = 0, entry 89 = segment 20994, even rows small offsets, odd rows segment values). So in the original every raster routine that uses the table draws wrongly in rows 74..89; the intro's reveal rectangle is the visible case. The engine draws a clean rectangle. New tools: `corun/corun_order.py` (order of polygon and rectangle calls per tick), `corun/corun_afterrect.py` (writers of the work screen after the rectangle). Not decided: whether to model the overlap (even-row values are far-pointer offsets, odd-row values depend on memory layout). Nothing changed in the engine.

**Step 150 (30 Nov 2026): P102 G2 withdrawn, checked against a DOSBox capture of the real game (no engine change).** The user's capture `dosbox/capture/shadow_001.avi` (zmbv 640x400, 70.08 fps, 44 s, CD intro) was reduced to 80x50 grey and each frame correlated with the co-run's pictures (original rig) and the engine's for ticks 114-118 (the palette of the same tick for both). Video frames 589-593 = tick 114 (correlation 1.000 with both), 594-598 = tick 115, 599-602 = tick 116, 603-607 = tick 117, 608-612 = tick 118, i.e. about 4.7 video frames per tick at 15 ticks/s, 8.4 s into the capture. For ticks 115, 117 and 118 the real game's frames correlate **1.000 with the engine's pictures** and -0.16, -0.08, 0.73 with the emulator's 'original' pictures (the band of scenery, Step 149). Conclusion: the real game draws what the engine draws; the row-offset table overlap seen in Step 149 comes from the emulator rig (its start-up path or the pointers it returns), not from the original. G2 is closed as a test artefact like the earlier 'ripple band' and 'sprite area' findings; only G1 (dissolve, 6 pixels one tick) remains and is minor. Lesson: a difference found only in the emulator needs a capture of the real game before any engine work. Not run: a full-resolution pixel comparison (80x50 block averages only); finding why the rig's table differs.

**Step 151 (30 Nov 2026): P100, the CD options screen returns 1 after OK (engine change: one line).** `GuiOptionsMenu::run` ended with `return 0` for every exit; the original returns 1 when accepted and 0 after Esc, and the main menu closes on a non-zero result. Fix: `return optionsMenuStatus == 1 ? 1 : 0;` (the loop status is 1 for OK, 2 for Esc). Test: kind `optloop` regenerated with the venv Python (the system Python has no unicorn: the first run of the generator failed and the old cases were reused, which gave the old numbers again; the stale result then showed `ret 0` and was recognised by that), run from `build/h2` into `build/results`; 50 of 52 agree (was 23); mutant `op_ret0` (`mutants_h2/op_ret0.py`) gives 23 of 52 again. Two random scenarios (6, 19) still differ; hold times of 24, 60 and 120 ms all leave them different (random 19: row 4 against 5 after hover, down, left, right; random 6: one slider step), 8 ms makes many more differ because keys are lost; not investigated further and not caused by this change. Mistake on the way: a first run passed the results name as `res` and left two stray files `res`, `res_m` in `port_tests` (removed). The real build links. Image `commit-images/pending_options_return.png` (a table, not a screen). P100 moves to fixed (43 fixed). Not committed.

**Step 152 (30 Nov 2026): P101, the journal plays its page voice only in voice modes 1 and 2 (engine change: one condition).** `GuiJournal::handleReadBook` called `playVoice(page)` for every page above 0; the original (`112a:24bd`) calls the voice routine only when DS:568 is 1 or 2. Fix: `pageNumber > 0 && getTalkieMode() != 0`. Test: kind `journal` re-run (the generator was not re-run: the cases are unchanged, the engine is what changed): 32 of 32 agree (was 14); mutant `jr_novoicemode` (`mutants_h2/jr_novoicemode.py`) 14 of 32. First Edit attempt failed on whitespace and a first mutant run failed its own check ('engine line not found') because the engine file was not yet changed; both were seen from the messages and redone. The real build links. Image `commit-images/pending_journal_voice.png`. P101 moves to fixed (44 fixed; no row is left in 'needs a change'). Not committed.

**Step 153 (30 Nov 2026): P067, the exit wipe (new engine code, about 25 lines; decision D10 taken by the user: match DOSBox).** The exit routine blacks the display out with 30 passes of slanted spans (contract `slots_exit.md`). Speed: counted the real wipe's instructions with the real line routine in `emu_raster.Real` (3.68 million; the call needs `DS:59F4` set to the screen), which gave a second or so on a period PC and 'instant' at the user's `cycles=max`; the user answered the pacing question with 'match DosBox' and sent a capture, `dosbox/capture/shadow_002.avi` (zmbv 640x400, 70.09 fps, 100 frames): the screen is static until frame 92, black at frame 97, so the wipe is six video frames (about 86 ms); frame 91 shows the quit question, 92-96 the black growing from an area around the slanted centre line. Engine: `CometEngine::exitGame()` (shadow.cpp, declared in comet.h) draws the passes into the screen surface with the clip window set to the whole screen (the engine's window end is exclusive: a first version with 319 left column 319 unwiped, found by the test) and presents after every fifth pass, then quits; the four `quitGame()` calls after a yes on the quit question now call it. Test: new kind `exitwipe` (`src/h2/kind_exitwipe.cpp`, `gen/gen_exitwipe.py`, `gen/compare_exitwipe.py`): the generator replays the engine's xorshift random source (common/random.cpp) for each seed as the original's `168f:0762` (a hook returns the engine's number and does the far return; 6,002 numbers used each time, asserted), snapshots the original's screen after every 1,000 numbers and at the end; the kind sets the same seed, fills the screen with noise, calls `exitGame` and hashes each presented frame (this needed `initGraphics(320, 200)`; without it the frame hook saw nothing and 0 of 12 agreed for that reason). Result: 12 of 12 identical in all six frames and the final screen (the final screen of the original is black everywhere, so the intermediate frames carry the test); five mutants (`ew_pass29`, `ew_noborder`, `ew_pace1`, `ew_width`, `ew_clip`) make all 12 differ (a mutant run with several names at once built nothing and its 'agree' line was the unchanged result: found and redone one by one). Image `commit-images/pending_exit_wipe.png` built from the capture's frame 91 as the engine's starting screen (palette taken from the capture's colours). The thank-you text and `cd..` need the DOS text screen: not shown. P067 moves to fixed (45 fixed). Not committed.

**Step 154 (30 Nov 2026): P070 skipped by decision.** The code word C T H U L H U that prints 'Test OK' at (10, 10) is a debug leftover of the original; the user chose to skip it. No engine change. P070 moves from 'open: missing code' to a known difference (no row left in 'missing code').

**Step 155 (30 Nov 2026): P010, inventory key repeat measured in DOSBox and implemented (engine change: the release wait after an arrow is skipped).** Request to the user for a capture (first with the wrong key I for the inventory, corrected to O: I had not looked it up; the checklist row of P049 had the same wrong letter, fixed). Capture `shadow_003.avi` (760 frames at 70.09 fps, 10.8 s). The list's selected row has a pulsing background and the outline blinks only one frame in sixteen, so the selected row was found per frame as the row whose dominant non-background colour is not the text yellow, and the scroll from the yellow-pixel counts of the other rows. Result: with Down held the selection goes 0 to 9 in nine consecutive frames (149-157) and the list then scrolls one item per frame (158-162); with Up held the same upwards (239-247, scroll 248-252); a third hold the same; i.e. one step per screen refresh from the first step, no initial delay. Code read at `112a:2d7c..2dc0`: after an action the loop adds 1 to a 32-bit counter while an arrow bit (DS:5A04 & 3) is set until the counter reaches 0x61A80; if the key is released earlier (counter < 0x61698) it waits for the release (`112a:0006`) and clears the counter; if the counter is full it neither waits nor clears it while the key stays down, so later passes repeat without delay; the counter is cleared when no arrow is down. The 400,000 count is under one frame at the user's `cycles=max`. Engine: `GuiInventory::run` skips `waitForKeys()` after the keyboard arrows. Test: `inventory` kind with held-arrow scenarios (`('hold', key, n)` in `gen_inventory.py`: original key down for n polls, engine key down for `14 + 14.27 (n-1)` ms; `POLLS` raised to 40; taps are now 14 ms because 10 ms or less is lost between two polls and 120 ms (the old default) repeats 8 times: swept 6, 10, 14, 40, 120 ms before choosing); `uiScript` takes an optional third field per key step; kind_inventory takes `hold` from the case. A first run showed the engine always taking 8 steps whatever the hold: the harness had not been rebuilt after the parser change (it uses the old default 120 ms), found by the constant result. Result 54 of 55; mutant `inv_norepeat` 48 of 55 (the 7 held scenarios fail). One scenario, `click_up_arrow_after_scroll`, differs with and without the change (selection 24 against 22): not understood; the original may repeat a held mouse click on the arrow as well (not checked). Image `commit-images/pending_inventory_repeat.png`. P010 moves to fixed (46 fixed). Not committed.

**Step 156 (30 Nov 2026): P011, scripted fade time: measured, decision 'keep 10 ms per step' (no engine change).** The original's fades have no retrace wait (contracts/palette.md), so their speed is the machine's. New tool `corun/corun_fades.py` lists the calls of `18dd:0942` / `18dd:0a75` in the co-run: fade-in at ticks 1, 52, 132, 335, 419, fade-out at 51 and 318, a one-step (255 levels) fade-in at 686; step 20 and 11,520 (in) / 10,752 (out) DAC bytes each in the first seven, i.e. 15 and 14 palette programmings. The capture `shadow_001.avi` (mean brightness per frame): fade-outs 86->0 in frames 280-282, 51->0 in 668-669, 103->0 in 1552-1554, 59->0 in 2023-2024 (29 to 43 ms); fade-ins 0->103 in 673-674, 1->51 in 1636-1637, 0->144 in 2028-2029 (29 ms); but the fade-ins after the start (frame 40) and after the first fade-out (frames 293-306) rise in equal steps, each value held for two frames (brightness 8, 17, 25, 33, 42, 50, 59), 14 frames (about 200 ms), which at step 20 means one palette step per refresh with the display repeating every other frame. The two speeds are unexplained (same routine, same step); a slower period PC would take roughly the engine's 150 ms. The user chose to keep 10 ms per step. Not done: finding the reason for the two regimes. P011 moves to a known difference (not counted as fixed; 5 decision rows left).

**Step 157 (30 Nov 2026): P048, spoken lines made of several VOC files were cut short (engine change in resource.cpp, resourcemgr.cpp, talktext.cpp).** The decision row asked to confirm 'whole-entry playback sounds the same'. New tool `tools/nar_scan.py` read every entry with the engine's end rule (next non-zero table dword, else the file size, minus one byte): 1,695 entries; the VOC header, one type-1 block and a terminator account for the whole entry in 1,622 of them, but 73 entries (first byte 1, 2, 3 or 4 instead of the 0 that replaces 'C') hold a second complete VOC file right after the first terminator (checked: the second starts with its own flag byte and 'reative Voice File'; flags count down, 2 then 1 then 0), i.e. a chain of 2 to 5 files; ScummVM's `VocStream::preProcess` stops at the first block of code 0, so only the first file was ever played: 740 s of speech missing. The earlier belief (pieces = 64 KB reads of one file through EMS) came from reading `1f04:0204`, whose chunking is the player's own; the flag byte means 'more files follow'. Fix: `SoundResource::makeAudioStream` joins the data of all pieces (rate 16,129 Hz everywhere); the 413 entries with offset 0 also gave an undefined size and a write past a zero-size buffer: size set to 0, empty resource, NULL stream, guarded in `TalkText::playVoice`. Test: new kind `narstream` (`src/h2/kind_narstream.cpp`, `gen/gen_narstream.py`, `gen/compare_narstream.py`): 264 entries against the samples the file holds; 264 of 264; mutants `ns_onepiece` (73 fail) and `ns_nogap` (10 fail: only entries with 3 or more pieces see it). The oracle is the file, not the original's player (so 'every piece in turn' is my reading, supported by the flag byte and `1f04:0516` playing the next piece when the driver is idle). Image `commit-images/pending_voice_pieces.png` (a bar chart of the cut-off seconds per file). P048 moves to fixed (47 fixed). Not played, not committed.

**Step 158 (30 Nov 2026): debug console command `voice <file 0-7> <line>` (engine, debug only).** To hear the spoken lines of P048 without finding their scenes: `CometConsole::Cmd_Voice` sets the speech file and plays the line (CD only, ignores the voice mode). My byte-pattern search of the scene scripts found only one affected line in two scenes (D00 line 603 in module 0 scene 39 and module 6 scene 10; not confirmed in the game); the other 72 are probably reached through conversation answers. Also: the debug console (Ctrl+D) belongs to the ScummVM build, not to DOSBox (I had said both in one sentence); the ScummVM binary was older than the P048 change and was rebuilt (`make -j8` in `scummvm-shadow-build`, linked). Not run in the game. Not committed.

**Step 159 (30 Nov 2026): the `voice` console command crashed the game; fixed (not run).** First version (Step 158) called `TalkText::playVoice` alone, which sets the text-active flag without any text: the next frame `TalkText::updateText` drew a null string (crash report in `~/Library/Logs/DiagnosticReports/scummvm-2026-11-30-204756.ips`: `Screen::drawText3` called from `TalkText::updateText`, null pointer). I had not run the command before handing it over. Now the command goes the way a script does: sets the text table and the speech file, switches the speech mode to 1 if it was 0 (text only), checks the line number against the text table, and calls `actorTalk(0, line, 21)`, which loads the text and plays the voice. ScummVM rebuilt and linked. It still needs a loaded scene (actor 0 with a position), so not from the title screen. Not run in the game: it is a debug aid only and was not tested by me. Not committed.

**Step 160 (30 Nov 2026): the `voice` console command is stashed on the user's request.** `git stash push` of `engines/comet/console.cpp` and `console.h` on `shadow-adapt` as `stash@{0}` ('debug console command voice <file> <line>'); the P048 files (`resource.cpp`, `resourcemgr.cpp`, `talktext.cpp`) stay in the working tree. Every older stash moved up by one number (`options` is now `stash@{2}`). The ScummVM binary built before still contains the command until it is rebuilt. Nothing committed.

**Step 161 (30 Nov 2026): P058, the save and load screens show the original's messages (engine: comet_gui.cpp/.h, saveload.cpp, comet.h).** Read `112a:00c0` (message, waits for a key or click) and `112a:01f5` ('Game saved': the same drawing, present, 5,000-iteration loop, return) from the disassembly: box x from (320 - width) / 2 - 10 to +20 over the width, y 0x55..0x73, lines 0x15 (top, left) and 0x11 (bottom, right), fill 0x13, text shadow at (+11, +11) in 0x78 then (+10, +10) in 0x77; texts from table 0 of the language file: 1 'FILE ERROR', 7 'No files available!', 8 'Error while saving', 19 'Game saved' (callers pass the result of `18dd:1d03(buffer, id)`). Engine: `GuiSaveLoadMenu::drawMessageBox` (static, for the test) and `showMessage(id, waitForKey)`; `savegame()` returns whether the file was written; `loadgame()` returns ok / no file / bad file. Flow: save ok -> 'Game saved' (no wait); save failed -> 'Error while saving' (wait); load screen opened with no saves -> 'No files available!' (wait), then title mode loads the start state (3) and otherwise the screen closes; chosen file is not a saved game -> 'FILE ERROR' (wait), screen closes as cancelled; a file that cannot be opened stays silent (the original: 'result 1 without loading'). First version treated every failed load as FILE ERROR and `loadui` fell from 121 to 76 of 121: the H2 harness refuses the game's own load on purpose (it counts opens, `fixtureSaveOpenLimit`), which the engine now saw as an open failure; the three-way result (silent for an open failure) is also what the original does, and the 121 agreed again. First message test: 0 of 20 agreed twice for harness reasons, found by dumping both screens: (1) the line and rectangle routines read the row-start table and clip window from the data segment, which my rig had not set (the original drew only the text), (2) I passed the string pointer at its leading star (6 pixels wider: the callers pass the string after the star, as the engine's text reader returns it). Result 20 of 20; mutants `mb_width`, `mb_noshadow`, `mb_edges`, `mb_y` fail all 20. Image `commit-images/pending_save_messages.png`. P058 moves to fixed (48 fixed). Not played, not committed.

**Step 162 (30 Nov 2026): P058 save and load messages parked as a patch.** The user tried the messages and found the 'Game saved' box barely visible, gone at once; he chose to leave it for the end and keep it as a patch. `git diff` of the four files (`comet.h`, `comet_gui.cpp`, `comet_gui.h`, `saveload.cpp`) is `re/pending_engine/save_messages_P058.patch` (159 lines; checked with `git apply --check` in both directions); the changes were taken out of the tree by `git apply -R` of that patch (a first attempt with `git checkout --` of the files was refused by the safety check as destructive; the reverse-apply of the saved patch is the safe way to the same result), so the engine tree is clean again. The H2 harness: `kind_msgbox` is no longer built (removed from `HARNESS` in `build_h2.sh`; its source `src/h2/kind_msgbox.cpp`, `gen/gen_msgbox.py` and the data stay), and the four mutants `mb_*` skip with `needs=`; `saveui` 180 of 180 and `loadui` 121 of 121 still agree on the clean tree. To bring it back: `git apply re/pending_engine/save_messages_P058.patch`, put `kind_msgbox` back into `HARNESS`. Open question for the end: how long the original keeps 'Game saved' on the screen (a DOSBox capture of a save was asked for) and then hold the box for that many frames. P058 leaves 'fixed' (47 fixed) and joins the parked items. Not committed.

**Step 163 (30 Nov 2026): P099, the inventory's double read of the first click after an arrow key is copied (engine: one flag in `GuiInventory::run`).** The only scenario still failing after P010 (`click_up_arrow_after_scroll`, selection 24 against 22) was this quirk. Probed the real routine (`112a:2998` in the rig) with sequences from a preselected middle item: a click on the up arrow alone moves one row; after an Up or Down key (also after two keys, after idle polls) it moves two; two clicks without a key move two; a click then a key then a click are 1, 1, then the second click again single. Code: every action path jumps to `112a:2d86`, the counter section: while an arrow bit (DS:5A04 & 3) is set the 32-bit counter [bp-8]:[bp-0xa] counts up to 0x61A80; at `2d9c` a counter below 0x61698 means a tap: wait for the release (`112a:0006`) and clear it; at `2db9` it is cleared when no arrow is down. A counter that reached the limit therefore skips the wait; it is cleared by the next pass that reaches the counter section with no arrow down, i.e. the next processed input; idle passes never reach it (so idle polls do not help, as measured). The next input is then not waited for and is read again on the next pass: a click on the scroll arrow acts twice. Engine: `repeatCounterFull` (arrow key processed: set, held arrow repeats; next processed input of another kind: clear and do not wait; idle pass: as before). `gen_inventory.py` got nine scenarios; 64 of 64; mutants `inv_noquirk` (8 fail) and `inv_norepeat` (rewritten for the new code, 15 fail; its old text no longer matched). The user's own commit of P010 had dropped my comment in this block, so my first edit of the block found no match and was redone against the current text. Not seen in the running original. Image `commit-images/pending_inventory_click_quirk.png`. P099 moves to fixed (48 fixed). Not committed.

**Step 164 (30 Nov 2026): P099 parked as a patch; new item P104.** The user tried the inventory in DOSBox: the up and down scroll arrows do not respond at all there, so the double read of a first click after an arrow key (Step 163) cannot be seen and he chose to live without it. `git diff` (32 lines, `comet_gui.cpp`) is `re/pending_engine/inventory_click_quirk_P099.patch`, taken out of the tree with `git apply -R` (checked both ways); ScummVM rebuilt on the clean tree. Tests: the nine quirk scenarios of `gen_inventory.py` run only with `INVENTORY_QUIRK=1`; the base 55 give 54 agreeing (the known difference `click_up_arrow_after_scroll` is the quirk); `inv_noquirk` skips (`needs=`), `inv_norepeat` works on both versions of the code (48 of 55 on the clean tree). The observation is itself a difference to look at, P104: in the emulator a click in the arrow rectangles moves the selection; in DOSBox nothing happens, while the engine's arrows work. Not investigated yet. P099 leaves 'fixed' (47 fixed).

**Step 165 (30 Nov 2026): P063 decided: keep the mixer volume (no engine change).** Compared the original's music volume path with the engine's (`music.cpp`, `contracts/sound.md`): the driver and the output-level formula are the same; the engine keeps the driver at 0x7F and scales the mixer with the options slider, the original sets the driver volume (slider x 8) instantly, so the loudness curve differs (about 23 dB against 5.5 dB at slider 8 of 15, 11 against 2 at 12, calculated from the formula) and the timbre dulls in the original; the fade stepping is missing in the engine and unused on the CD. The user asked whether the engine's mixer 'fades quicker' (answer: no, it is the level at each slider position, not a time) and then chose to keep it. Not measured in DOSBox. P063 moves to a known difference; one decision row is left (P069).

**Step 166 (30 Nov 2026): P069, sample volume 0: checked and gated (engine change: 3 lines and an include in shadow.cpp).** Checked whether anything depends on a skipped sample, as promised. Read `18dd:0737` (script opcode 0x63): it returns when a sample plays or the voice flag DS:4626 is set, loads the sample (`2436:000c`, DS:420C := N) and only then tests DS:2E10 and starts it through `1fb1:0036`; `1fb1:0036` and its twin `0052` test only the driver flag DS:4664; the byte DS:4366 written at the three play sites (`18dd:07b0`, `1958:0000`, `1960:0002`) is read nowhere. So the original never has a sample playing at volume 0 and nothing waits for one. The engine played it muted: the handle stayed active for the sample's length (later samples were refused meanwhile) and a long loop became audible when the volume was raised during it. `playSample` now returns after loading when `sfx_volume / 17` is 0 (the options screen keeps v x 17). Test: new kind `samplegate` (`src/h2/kind_samplegate.cpp`, `gen/gen_samplegate.py`): 30 of 30; mutants `sg_nogate`, `sg_raw` fail 12 and 9. The oracle is the code read above, not a run of the original (the opcode needs the script reader's context). The real build links. P069 moves to fixed (48 fixed); no decision row is left. Not committed.

**Step 167 (30 Nov 2026): lip sync: the crash was an uninitialised value, found from the user's report; the freeze is still open.** The user re-ran the engine with the lip sync patch applied again (Step 166 asked for a log) and got `Index 1136246784 out of bounds in AnimationResource::getFrameList (max 8)`; the first lip sync run had given `Index -945941632 ... (max 26)`. I had put the first one down to a missing portrait (the guard `_life != 0 && _animationSlot >= 0` was added for that). Both are the same bug, older than lip sync: `TalkText::_portraitTalkCounter` and `_portraitTalkAnimNumber` (talktext.h) were never initialised (the constructor set only `_talkAnimIndex` and a few flags; `comet.cpp` sets two OLD members of the same name on `CometEngine`, which `TalkText` does not use), so `getPortraitTalkAnimNumber` returned garbage when the counter happened to be non-zero, `Actor::updatePortraitAnimation` passed it to `setAnimationIndex` and the frame list lookup failed. The H2 co-run sets the old members, so no test saw it. Fix: both are initialised to 0 in the `TalkText` constructor. Other `TalkText` members are also uninitialised (`_moreText`, `_textDuration`, ...): not touched. The working tree holds the lip sync patch (re-applied with `patch -p1`, the P103 change moved the constructor line) plus the temporary `LIPSYNC` log; ScummVM rebuilt. Not run. Not committed.

**Step 168 (30 Nov 2026): lip sync works; follow-up cleanup (uncommitted).** After the initialisation fix the user reported that the lip sync works, and then said he had already committed it: `f3c4a4f` 'Stop portrait animations when speech file is silent' contains the lip sync patch (his own edits of the comments), the constructor initialisation and, by mistake of mine, the temporary `LIPSYNC` log line and the 18.2 Hz tick rate (I had not known the commit was made, and treated the patch as still parked). Follow-up in the working tree (`talktext.cpp` only): the log line is removed, the position advances at the game's real 15 Hz (`1193182 / 79544000` ticks per millisecond: the timer runs at 60.0011 Hz = 1193182 / 19886 and every 4th interrupt calls INT 1Ch; the old figure was 18.2065 Hz), and the rule's comment is restored. The `lipsync` test (`gen_lipsync.py` ticks at 15 Hz, `kind_lipsync` back in `HARNESS`): 3,040 of 3,040 identical to the real voice routines (`1f8c:0000/0078/0085` and the tick `1f04:0516`); mutants `ls_tick` (old rate) 703 differences, `ls_high` 130, `ls_piece` 39; an earlier version of `ls_tick` ('15 / 1000') was an equivalent mutant (all 3,040 identical) and was changed to the old 18 Hz. The oracle takes the time to timer ticks as the engine does (ideal), not measured against the running original. For entries of several VOC files the position reads the raw entry (the later files' headers are inside it): not handled. P047 moves from parked to fixed (49 fixed). Not committed.

**Step 169 (30 Nov 2026): clean-up of leftovers in the engine (uncommitted, 7 files, 8 lines added and 55 removed).** Searched `engines/comet` for TODO, FIXME, HACK, NOTE, commented-out code and `debug(` calls. Removed or changed: the dead `#if 0 ... //*** TEST ***//` zoom experiment in `comet.cpp` (about 34 lines); the stale `TODO Also save game speed, text speed` in `GuiOptionsMenu::run` (both are saved right below); an empty `if (_introTextIndex != -1)` that held only a commented-out line (`dialog.cpp`); the never-set `palStatus` of `playCutscene` with its `TODO: Set the anim palette` and the `setFullPalette` it guarded (`shadow.cpp`; nothing ever set it to 1); the `//HACK` comment of `Screen::drawText3` now says what the line does; the `TODO FIXME This is ugly` of `TalkText::playVoice` now says what the line does. A plain `debug("...")` (no level) always prints in ScummVM, so `GenericResource::internalLoad`, `playCutscene` and the three messages of the save and load screens printed on every call: they are now `debugC` with the channels `kDebugResource`, `kDebugAnimation` and `kDebugSaveLoad` (silent unless enabled). Not changed: the `NOTE: unused in Comet CD` explanations, the six commented-out `exit(1)` driver commands of `music.cpp` (P063), `musicSync` FIXME, the upstream FIXME / TODO refactor notes (`metaengine.cpp`, `comet.h`, `actor.h`, `script.h`), and the three crash workarounds in `actor.cpp` (frame number and animation slot guards): the portrait crashes turned out to be an uninitialised value (Step 167), so these may also hide a cause; only a playthrough shows whether they still trigger. Checked: ScummVM links; `saveui` 180/180, `loadui` 121/121, `mainmenu` 221/221, `inventory` 54/55 (the known P099 case), `optloop` 50/52, `journal` 32/32, `exitwipe` 12/12, `narstream` 264/264; the co-run of the CD intro unchanged (state identical at all ticks, 14 picture ticks differ as before). No engine comment holds an executable address and no log line of mine is left. Not committed.

**Step 170 (1 Dec 2026): the three compiler warnings of the engine fixed (uncommitted, `comet_gui.cpp`).** A full rebuild of `engines/comet` with ScummVM's flags (`-Wshadow -W -pedantic`) gave three warnings, all in `comet_gui.cpp`; the linker's `ignoring duplicate libraries: -lSDL2, -lz` comes from ScummVM's own link line and is left alone. (1) `drawInventory` declared a local `kMaxItemsOnScreen` (uint) that shadowed the file-level constant (int): now a local `maxItemsOnScreen` takes its value from the constant. (2) and (3) `GuiCommandBar::run`: `x != kCBAVerbLook || x != kCBAMenu` is always true, so for the Lovecraft Museum the selected item was reset to Look on every opening and every mouse hover on the command bar was ignored; both tests now use `&&` (reset / ignore unless the item is Look or Menu). This changes the museum game (the command bar now follows the mouse over Look and Menu); not run on the museum disc, only the Comet CD tests ran (`verbbar`, `inventory` as before). After the fix a full build has 0 compiler warnings. Not committed.

**Step 171 (2 Dec 2026): second audit of the CD engine, looking between the routines (engine untouched, nothing committed).** **Question.** the user has found bugs in play and asked for them to be caught; why would earlier tests not see them? **What we did.** read the engine's script, main-loop, actor, text, dialog, save/load, music and menu code again, following state that lives longer than one call (stop then play, die then restart, save then load), and checked each suspect against the contracts and the game's scripts; ran the real `music.cpp` through a small throw-away probe. **What we learned.** ten new differences, written up in `CD_REAUDIT.md`. The worst: after a "music off" no song ever starts again (run); the restart after the first death can leave the hero unable to walk; loading a save made during a choice can crash; saves drop the selected item and the voice mode; the flashback palette survives a load. Each earlier test started from a prepared state, so none of these sequences had been exercised. **Not certain.** only the music bug was run; the others are code and data reading and were not seen in play. The bugs the user found were not named, so it is not known whether they are covered.

**Step 171 (2 Dec 2026): saves 6 and 7 of the playthrough failed to load: released animation slots were reloaded (fix uncommitted: animationmgr.cpp, actor.cpp, actor.h).** The user's saves (copied to `shadow-stuff/saves/comet-cd-es.00N`; the app cannot read `~/Documents`) were loaded in the H2 harness (`kind=corun` got the case keys `savedir`, `loadslot`, `loadfile`: it copies the real, already compressed save into the sandbox after start-up and calls the engine's `loadgame`; the error handler now prints the module, scene, pak name and slot table). Saves 6 and 7 stopped with `Animation::load() Unexpected section count` inside `AnimationManager::restoreAnimationSlots`. Cause: releasing a slot deletes the animation but keeps its type and file number; the save writes those two numbers for every slot; loading then loaded every numbered type-0 slot from the CURRENT module's `aNN.pak`, including numbers left over from earlier modules (save 6, module 4: slot 5 held file 58 of an older pak). The original reloads only slots that still have a pointer (`1dbc:05e8`). Fix: `restoreAnimationSlots` loads a type-0 slot only if an actor holds it (`Actors::holdsAnimationSlot`, alive or not); the others are loaded by `getAnimationResource` when asked for, as for any released slot. The save format is unchanged, so existing saves load. Result: all ten saves (0 to 9) load and run 300 frames in the harness; before, 6 and 7 stopped. The difference to the original rule: a slot that was loaded but held by no actor at save time is now loaded on demand instead of at once. Not checked: whether any of the engine changes of this project made left-over slots more frequent; playing on from these saves; the language-switch path (`refreshAnimationSlots`) uses the same function and so changes too. The four crash reports of 1 Dec (an element number out of range while drawing a cutscene) are a different failure, which the user's `8221ad8` guard skips; its cause is not found. Not committed.

**Step 172 (2 Dec 2026): the cutscene crash of 1 Dec explained: the game data names an element that does not exist (the user's guard `8221ad8` matches the original; no further engine change).** The user gave the cutscene: file 25, frame list 0, background 32000, one loop. A scan of the scene scripts for these arguments finds it once, module 1 scene 5 (opcode 0x1E, no sound), file `A01.PAK` entry 25 (also the scene of save 1). That animation has 23 elements (0..22; element 22 is empty) and list 0 has 41 frames whose last four name element 23. The engine's array lookup aborted on it (the four crash reports of 1 Dec). The real element draw `207c:0483` run in the emulator on this entry (`tools/emu_draw.py`): elements 4 and 18 draw 681 and 658 pixels, element 22 and the missing element 23 run and draw nothing. So the original shows the kept background for those four frames, and `drawElement` returning when the index is out of range is the same behaviour. Probe: `kind_portraitprobe` got a `list` key that prints each frame's element, draw mode and parameter. Not checked: other animations of the game with such indices, in particular in draw modes 1 and 2, whose paths use `getElement` with its assert and not `drawElement`; the cutscene was not played after the guard.

**Step 173 (2 Dec 2026): all animations scanned for element numbers that do not exist (no engine change).** All 615 `.VA2` entries of the CD's PAK files were loaded with the engine's loader (`kind_portraitprobe` with `scan`, cases in `build/cases/animscan.cases`): 23,108 frames of all frame lists and 49,112 element pieces. Only two animations name a missing element, both in `A01.PAK`: entry 25 (23 elements, four frames of list 0 name element 23, the cutscene of Step 172) and entry 54 (22 elements, twelve frames of list 0 name element 22). All sixteen frames use draw mode 0 (plain), which goes through `drawElement` and its guard; no interpolated (mode 1) frame is followed by a missing element, and no element piece names a missing element or bitmap. So the paths that use `getElement` and its assert cannot be reached by the game data. Also checked on the user's question whether the `if (holdsAnimationSlot)` of Step 171 can ever be true: the actor's slot number is saved and restored (`Actor::sync`), and in saves 6 and 7 slot 1 is held (by actors 1 and 2, resp. 1, 2, 3) and loaded by that line; the other numbered type-0 slots are held by nobody and stay unloaded; slot 0 is a global (type 1) animation and takes the other branch. The frames checked are those of the lists; the element a script or the engine asks for by number (backgrounds of cutscenes, icons) was not scanned.

**Step 174 (2 Dec 2026): consecutive cutscenes stacked on top of each other: the script must wait a tick after a cutscene (engine fix: `_yield = true` in `o1_playCutscene`, uncommitted).** The user: after the photos are developed in the pharmacy, the three close-ups of the hero holding each photo replace one another in the original, but were drawn on top of each other by the engine. Module 1 scene 5 runs opcode 0x1E three times back to back (file 24, animations 2, 3, 4, background 0x7D00 = keep the screen, no sound records; nothing between them). The clip player takes the DISPLAYED screen as the background (`24cb:000e` from DS:59F4) and on leaving restores only the work screen, without presenting; what separates the clips is the opcode handler: `18dd:105f` ends with `mov word [0x60c6], 1`, the script yield, so the next tick draws and presents the room before the next clip grabs the screen. The engine's handler did not yield, so all three ran in one tick and each grabbed the last frame of the one before. Checked with the real engine and data from the user's save 1 (module 1 scene 5), calling the three cutscenes with and without a redraw of the room between them (a temporary hook in the harness, removed): without it the photos stack, with it the third animation lies over the room only (`commit-images/7b2a2dd29f5.png`). Not run: the original's own clip player on this sequence, and the sequence played through its script in the game. The intro co-run is unchanged (state identical for 720 ticks). A comparison of the contract's yield marks with the engine's `_yield` found no other clear difference except opcode 0x4C (a no-op in the engine, never used by the scripts); the walking and talking handlers whose contract rows do not mention a yield were not re-read.

**Step 175 (2 Dec 2026): shop ladder, the character sinks through the floor (reported, not reproduced; no engine change).**

User video (2026-12-02 08-07-52.mov, running engine, CD Spanish): on the second descent of the shop ladder with the down arrow the character goes below the floor (only the head left), then reappears at the foot of the ladder. Source of the evidence: frames of the video only. Cause not identified: the scene script and a save at the ladder are still needed. Not compared with the original.

**Step 176 (2 Dec 2026): A1 fixed: songs start again after "music off" (engine: music.cpp, uncommitted).** `MusicPlayer::stopMusic` now does what the original's stop does (`1d54:002c`, driver command 0x40: every track marked stopped) and the stream keeps ticking, so the next tick keys off the notes still sounding. Before, it only set `_playing = false`, the tracks stayed 'running' and `playMusic` ignored every later song. `stopMusic` and `playMusic` now take the player's mutex, since the mixer thread keeps ticking after a stop. ScummVM builds. Run with the real `music.cpp` and ScummVM's OPL emulator (throw-away probe): song 4 sounds (peak 31,885); a second request while it plays is ignored, as before; after stop the output falls to 0; song 0 then starts (peak 22,922); stop followed by play with no tick between also starts. Not heard, not played in the game, no permanent test added. The `music` test kind now matches 0 of 44 cases in full and 25 of 44 from tick 0: it was written for the silent-voices change (P061), which is in a stash and not in this tree; the kind calls neither routine changed here, so it says nothing about this fix.

**Step 176 (2 Dec 2026): the ladder sink reproduced; the cause is a walk mode left on from the top of the ladder (no engine change).** The user's save `saves/comet-cd-es.001` (module 1 scene 4, ladder script = R01.CC4 record 4 script 1) loaded in `kind_corun` (new case key `keys`: "ms,type,keycode;..." scripted input). With the right arrow released before the character is at the top, climb and descent are clean, twice in a row, with identical state. With the right arrow still held when the climb ends (the ladder leaves the player facing east and unlocks the controls for a tick), the controller sets walk mode 4; the script's animations then set state 2, which makes set-mode ignore every change, so mode 4 stays through the descent and each frame offset of animation 11 moves the actor: (198,162) to (188,192), through the floor, then the script's set_pos puts the player back. Original, read from the disassembly only: `168f:10b7` also ignores a change in state 2, `168f:19d5` moves whenever mode is 4, `168f:11f2` goes through `10b7`; so the same drift is expected there. Not run: the original on this sequence (emulator or DOSBox).

**Step 177 (2 Dec 2026): an original CD save in the ladder shop, for the DOSBox check (no engine change).** `tools/make_shop_save.py` builds `dosbox/cdc/INFOGRAM/SHADOW.CD/CTU5.SAV` (name LADDER, slot 6) from the user's real original save CTU4 (chapter 1) and the ScummVM save of Step 176 (story variables and item flags), with current scene 3 and next scene 4 so that the first tick does a real scene change. Checked only with the engine's importer (`kind_corun`, new case key `import`): scene 4 is entered at (84,199) and the character can be walked to the ladder and climbs it. The original has not loaded this file. Noted on the way: `finishLoadedState` overwrites the imported next module / scene with the current ones; harmless for `INIT.SAV` (both equal), the harness restores them.

**Step 178 (2 Dec 2026): correction to Step 177, the first LADDER save loaded the wrong scene; rebuilt from a state the original made itself (no engine change).** The user: the save lands in another scene. The original's state read `1dbc:08f6` calls `168f:0cb3(chapter, scene)`, which sets next chapter and scene to the current ones (disassembly), so "next scene 4" was discarded; Step 177's statement that the first tick does a real scene change was wrong, and the engine's `finishLoadedState`, which I had worked around in the harness, does the same as the original. New `tools/make_shop_save_emu.py`: the real game run from a cold start in the emulator, at tick 20 the user's story variables and item flags and "next chapter 1, scene 4" written into its data segment, the state block taken 40 frames later (chapter 1 scene 4, 11 scripts, controls unlocked, player at (160,190)). Written over the broken `CTU5.SAV`. `tools/make_shop_save.py` is superseded. Checked with the engine's importer: the shop loads, up then right reaches the ladder and climbs. Not checked: loading in the original.

**Step 179 (2 Dec 2026): the ladder sink confirmed in the running original; closed, no engine change.** The user loaded `CTU5.SAV` (LADDER) in DOSBox, held right up to the top of the ladder and pressed down: the original sinks the character too. So the behaviour of Step 176 is the original's own bug and the engine reproduces it. This also shows that the Step 178 save loads in the original.

**Step 180 (2 Dec 2026): A2 fixed: the restart from INIT.SAV restores the blocked controls (CD; engine: saveload.cpp, uncommitted).** `importOriginalSave` did not read the blocked-input word (DS:2E28, state offset 0x3A), so the `player_control 0` of the death scene stayed in force in the new game. It now sets it from the state: the CD's INIT.SAV holds 0. Reproduced with the real function and file (throw-away probe: blocked 15 before the import, 15 after); after the change 0. `initsav` 2 of 2 identical (`kind_initsav` now creates `Input`, which the import uses; the case does not compare the blocked word). ScummVM builds. Left to the CD on purpose: the floppy's INIT.SAV holds 0x0F at that offset, and whether its opening scripts release the controls has not been checked, so the floppy behaves as before. Not played: death, restart and walking were not run in the game.

**Step 180 (2 Dec 2026): "loop" when marking the X on the map in the hero's room: not reproduced; a separate Enter-key gap found (no engine change).** Scripts: room `R01.CC4` record 2 script 4 (standing at x 0..54, y 140..172 with the map, item 8, "in use" = 2 and item 7 >= 1: walk to the desk, set item 8 back to 1, `next_scene 12`); scene 12 moves the hand with the arrows and waits for variable 32 (button); it sets 1069 and returns, and the room puts the hero at (32,170), inside the same rectangle. Reproduced in `kind_corun` from `saves/comet-cd-es.009` with the story flags forced back (new case keys `items`, `vars`, `reenter`, `select`, `herox`, `heroy`; the forced state is mine, not a real save): U, map, mouse click, back to the room, and no further entry in about 650 frames; pressing U again there opens the map again. Gap found: Enter did not confirm the X in the engine. The engine's `handleKeyInput` waits for the release of Return before the tick, so `isButtonPressed` never sees it; in the original, read only (`112a:38f4` copies the key to `60BE` before it waits, `168f:2100` sets the button flag when `60BE` is 0x1C), Enter should count as the button. Not run in the original. A temporary trace in `script.cpp` was removed.

**Step 181 (2 Dec 2026): the map loop reproduced, as the user suggested: U pressed on the map screen (no engine change).** Same forced state as Step 180, with U pressed while scene 12 was showing: item 8 goes back to "in use" (2) on the map screen, stays so after the return, and the room script, with the hero put back inside its rectangle, opens the map again. (Enter on the map does not do this: it does not touch the item.) Original, read only: the key dispatcher `112a:38f4` runs on the map scene unless a menu or text is open, chapter is 3, actor 0 byte +0x19 is 4 or `3D2E` is set, none of which scene 12 sets, and its U handler `112a:2788` checks no lock, so the same loop is expected there. Not run in the original.

**Step 182 (2 Dec 2026): an original CD save in the hero's room for the map-loop check (no engine change).** `tools/make_shop_save_emu.py` now takes a name, a scene of chapter 1, a selected item and forced item flags / variables. Made `dosbox/cdc/INFOGRAM/SHADOW.CD/CTU6.SAV` (MAPX, slot 7): state built by the original in the emulator (chapter 1 scene 2), story variables and items of `comet-cd-es.009` with the Step 180 forced values, map (item 8) selected. With the engine's importer: walk left, then up, press U, and the room script walks to the desk. Not loaded in the original yet.

**Step 183 (2 Dec 2026): both map results confirmed in the running original (no engine change yet).** The user, in DOSBox with `CTU6.SAV` (MAPX): (1) pressing U on the map screen loops there too, so the loop of Step 181 is the original's own bug and stays; (2) Enter draws the X in the original, so the Enter gap of Step 180 is a real engine difference, open.

**Step 184 (2 Dec 2026): Return counts as the button again after the key handling took it, CD (engine fix, uncommitted; row P105).** Only `112a:38f4` writes `DS:60BE` (`tools/dsrefs.py`), and `168f:2100` reads it for the script flag, so the value stays while the dispatcher is off (text, menu, ...). Engine: `Input` keeps a latch (`dispatchReturnKey`, called by `handleKeyInput` before it waits for the release; `latchDispatchedKey`, at the tick only while `CometEngine::isKeyInputEnabled`, the former inline condition of the two main loops); on the CD `isButtonPressed` uses the latch instead of the key still held. The floppy path is unchanged. Tests: `kind=playerin` (CD cases now give Return through the latch) 3,000 of 3,000, floppy group 3,000 of 3,000, mutants `enter_lastkey` and `playerin_click` fail; the map scenario of Step 180 now confirms with Return and returns to the room, and does not with mutant `enter_nolatch`; intro co-run state identical (14 picture ticks differ, the known baseline); `dismiss` 2,000 of 2,000; ScummVM rebuilt. Not tested against the original: the sequence dispatcher then tick, and the latch staying while the dispatcher is off (read from the code). Not seen in the running ScummVM. Image `commit-images/b82d403541a.png` (harness).

**Step 185 (2 Dec 2026): a ScummVM save for the Return check (no engine change).** `saves/test-map/comet-cd-es.000` (in its own folder so that the user's ten slots stay as they are), written by the engine in `kind_corun` (new case key `saveat`) from `comet-cd-es.009` with the Step 180 forced values, the character already on the spot by the desk. Loaded back in the harness: U with the map selected, then Return draws the X and returns to the room. The selected inventory item is not part of a save, so the map has to be picked in the inventory. Not tried in the running ScummVM.

Step 185 addendum (2 Dec 2026): the user confirms in the running ScummVM that Return draws the X.

**Step 186 (2 Dec 2026): floppy side of A2 checked: the opening script releases the controls (no engine change).** **Question.** The floppy's INIT.SAV holds 0x0F in the blocked-input word; is it safe to restore it there too? **What we did.** Confirmed the word's place in the floppy program (state offset 0x3A = DS:23EC: the unpacked executable has `mov [23EC],000F` and `mov [23EC],0`); parsed R00 scene 0; ran the real engine on the floppy data from the imported INIT.SAV with the value set to 15 and to 0 (`kind_corun` got the case keys `floppy` and `block`, and `CORUN_BLOCKED=1` prints changes). **What we learned.** The saved state is in the middle of the opening walk: script 1's saved position is the `player_free` right after `walk_y 151`. With 15 the hero walks from y=126 to 151 and the controls are released at tick 20. So the floppy's stored 15 is intentional and the `!isFloppy()` condition of Step 180 is not needed. Today a floppy restart after death is not stuck (the death scene leaves 15 and the opening releases it). **Not certain.** The floppy original was not run; key presses during the walk and a whole death-and-restart were not played.

Step 186 addendum (2 Dec 2026): the user decided to keep the fix of Step 180 CD only, since the floppy opening releases the controls by itself; only the comment in saveload.cpp was reworded to say so. ScummVM builds.

**Step 186 (2 Dec 2026): the save thumbnail shows the game, not the save menu (engine change, uncommitted; a ScummVM feature, the original's saves have no picture).** `savegame` took the thumbnail from the screen, which holds the menu when saving from the game. `Gui` already keeps the picture from before the first menu (`_gameScreen`); new `Gui::getGameScreen` (null with no menu open) and `CometEngine::saveGameThumbnail`, which builds the thumbnail from it with the current palette and otherwise takes the screen as before (quick save, ScummVM's own menu over the game). ScummVM rebuilt. Checked in `kind_corun` (the fixture got `grabPalette`, the script keys an optional typed character): D, save, name, Enter from `comet-cd-es.009`; the stored thumbnail is the room without menus (image `commit-images/02b89da131a.png`). Mutant `thumb_screen` only shows that the branch is used (the null backend's screen thumbnail is black). Not seen in the running ScummVM; existing saves keep their old pictures.

**Step 187 (2 Dec 2026): A3 fixed: no save while a choice is pending, and a load closes the choice menu (engine: comet.h, saveload.cpp, shadow.cpp, uncommitted).** The choice menu is not part of a save, and the original cannot open its save screen during a choice. `canSaveGameStateCurrently` now says no while the menu runs or a script that is not stopped waits for a choice (this includes the tick after the choice); the F7 debug quicksave asks it too; `loadgame` closes the menu and any speech first. Reproduced before: a script waiting for a choice with no menu asserts in `Common::Array`. Run after: the check answers yes when idle, no while waiting, yes for a stopped script. ScummVM builds; two of the user's saves load and run 200 frames; `mainmenu` 41 of 41. `uiharness.h` now creates the `Dialog`. **Not done / not certain.** A save already made during a choice still asserts on load. A load with an open menu was not run (read only). `saveui` (9 ok, 45 crash) and `loadui` (11 ok, 26 crash) give the same counts when every engine file is taken from HEAD without this change, so the cause is elsewhere and not identified; the backtrace of one case was in the GUI theme's font loading.

Step 186 addendum (2 Dec 2026): the user confirms in the running ScummVM that a new save shows a clean picture.

**Step 188 (2 Dec 2026): the `saveui` / `loadui` crashes were the test setup, not the engine (harness: uiharness.h).** The crash reports show `Gui::getGameScreen` on a null object from `saveGameThumbnail` (added in `02b89da`): `uiSetup` never created `_gui`. The game creates it at start-up, before anything can save. `uiSetup` now creates it. After: `saveui` 54/54, `loadui` 34/34 (3 not compared), `mainmenu` 41/41, `journal` 32/32, `verbbar` 52/52, no crashes; `inventory` 54/55 and `optloop` 50/52 as in Step 169; `maploop` 35/40, its differences not looked at here. The font-loading backtrace mentioned in the previous step came from my own debugger run with `PORT_NOFORK`, not from the test's crash.

**Step 187 (2 Dec 2026): the music slice taken out of its stash again (engine change, uncommitted; P061 / F028).** At the user's request `stash@{7}` was re-applied by hand-merging (the stash itself is kept): `music.cpp` / `music.h` as stashed (faithful: voices 6 to 8 of melodic songs stay silent; option `music_all_voices`, default off, plays them), `comet.cpp` default added beside `invert_inventory_arrows`, the option now uses `GUIO_GAMEOPTIONS3` because the inventory-arrow option has taken 2, and every game entry carries it. ScummVM builds. `kind=music` 44 of 44 identical to the real driver (both ways); the five `music_*` mutants fail. Not checked: the checkbox in the launcher and the sound by ear.

Step 187 addendum (2 Dec 2026): the user heard no difference (their setting for the CD game was stored as on, which sounds as before). Recordings for comparison: `music-compare/song5_option_off.wav` and `_on.wav`, 40 s of CD song 5. `kind=music` got a `dump` key (every chip write with its tick) and the new `kind=musicwav` replays a dump into the MAME OPL emulator at the original tick rate; not the engine's mixer path.

Step 187 addendum (2 Dec 2026): the user hears the difference between the two recordings.

**Step 188 (2 Dec 2026): the music change stashed again at the user's request (they will decide later).** `stash@{0}` "music option reapplied 2 Dec ..." holds the Step 187 state (it replaces the older `music slice` stash for re-applying: no slot conflict). ScummVM rebuilt without it. `kind=music` and the `music_*` mutants stay in the harness and fail against the engine as committed.

**Step 189 (2 Dec 2026): ScummVM's save and load dialogs are now the default (engine change, uncommitted; a ScummVM feature, a deliberate departure the user asked for).** The game's Save and Load menu entries, and the load screen a script opens after a death, now open ScummVM's own dialogs. A new game option, "Use original save/load screens", off by default, brings back the game's screens. Both use the same save files. With no save at all the death screen still restarts the game directly; cancelling the load dialog there asks the original quit question and then shows the dialog again (the original screen cannot be left that way either). The screen tests now switch the option on (fixture.cpp); the saveui, loadui and mainmenu comparisons agree as before. Not verified: the new dialog paths have not been run, only compiled. Open: ScummVM's autosave uses slot 0, which is also the first row of the original screens.

**Step 190 (2 Dec 2026): A4 fixed: saves keep the selected item and the voice mode (engine: saveload.cpp, uncommitted).** The original saves its 30-byte settings block (DS:55C..579: selected item DS:55E, voice mode DS:568) and restores it on load, also from INIT.SAV. The engine's save format is now version 4 with both values at the end; version 3 saves still load and keep the current values. The restart from INIT.SAV reads the block too (CD only; INIT.SAV holds item 0, voice mode 1). The voice mode is not changed on the floppy. Run with the real engine (throw-away probe): the import gives item 0 / mode 1; a save with item 7 / mode 2 restores both; 'no item' restores; one of the user's version 3 saves loads over item 5 / mode 2 and keeps them. `saveui` 54/54, `loadui` 34/34, `initsav` 2/2, ScummVM builds. **Not certain.** Not played; the original's restore was taken from the contract, not run again. Version 4 saves do not load in an older build. The other words of the block (slot, verb, palette state) are still not saved (palette state is A5).

**Step 191 (2 Dec 2026): A5 fixed: a load drops the flashback or intro palette (CD; engine: saveload.cpp, uncommitted).** The original's load screen puts the normal palette back when its palette state DS:566 is 1 and clears the state; its main loop switches to the flashback palette again only at chapter 7 scene 1. `finishLoadedState` (loads and the INIT.SAV restart) now restores the normal palette and clears `_paletteStatus` for any non-zero state, including the intro's 2 and 3, from which ScummVM's menu can load. The state is not saved: as in the original, a save made later in the flashback than chapter 7 scene 1 shows the normal palette after loading. Run with the real engine (throw-away probe, states 1, 2, 3 forced, then a load): state 0 and the normal palette each time. `saveui` 54/54, `loadui` 34/34, ScummVM builds. **Not certain.** Not played, and a load of a save at chapter 7 scene 1 was not run (the re-switch is read in `cometMainLoop`). The floppy is unchanged and unchecked.

**Step 192 (2 Dec 2026): A5 and the INIT.SAV part of A4 apply to the floppy too (engine: saveload.cpp, uncommitted).** **Question.** Why were they limited to the CD? Only because the floppy had not been read. **What we did.** Disassembled the floppy load screen (unpacked executable, file offsets 0x2600 to 0x2860) and ran the real engine on floppy data. **What we learned.** The floppy restores the palette buffers when `DS:009E` is 1 before reading a slot and clears the status after, as the CD does; it also reads the 30-byte block into `DS:0094`, from INIT.SAV too (selected item -1 there). The `!isFloppy()` condition of A5 is removed; the floppy INIT.SAV import now reads the block and sets the selected item. Voice mode stays CD only (the floppy has no speech). Run: floppy and CD, flashback palette forced then a load: normal palette, state 0; INIT.SAV import: selected item -1 (floppy), 0 (CD). `initsav` 2/2, `saveui` 54/54, `loadui` 34/34, ScummVM builds. **Not certain.** The floppy original was not run, only read. In the floppy's INIT.SAV path (death with no saves) the status is cleared without restoring the palette buffers first, so a death during the flashback might keep sepia in the original; not checked whether that can happen. The engine restores the palette there.

**Step 193 (2 Dec 2026): a record and replay tool for comparing CD and floppy (test copy of the engine only).** **Question.** CD saves cannot be carried to the floppy, so can the same *actions* be repeated instead? **What we did.** Added to a copy of the engine a driver that writes down what the player does as game-level actions (walk this way until here, press the button, choose this line) and plays them back, waiting for rooms and speech instead of counting time. **What we learned.** In the first room both versions share, a short walking route gave identical positions on the two. The CD opens with its prologue and the floppy with its own opening; both then arrive at the same first room, so the replay starts matching there. **Not certain.** Only walking was tried, with actions written by hand and not recorded from real input; dialogue, items, room exits and the rest of the first chapter are untried; the town map, journal and puzzle are not covered. Usage: `autoplay/README.md`.

**Step 194 (2 Dec 2026): autosave moved to slot 999 and the original save / load screens scroll (engine: comet.h, metaengine, comet_gui, uncommitted; a deliberate departure the user asked for).** ScummVM's autosave went to slot 0, the first row of the game's screens. It is now slot 999, which those screens do not list; slot 0 saves stay what they were (an old autosave there remains as an ordinary save). The screens now cover slots 0 to 998, ten rows at a time, with the inventory's arrow pictures, click areas and arrow-direction option. Down on the bottom row scrolls (the original wraps to the top); Up on the first slot still goes to row 10. The load screen still goes from save to save and wraps, and does not scroll past the last save. Run: `loadui` with 120 random scenarios 121 of 121 (20 not compared); `saveui` with 150: 179 of 180, the one difference being Down on the bottom row in save mode, as intended; `mainmenu` 41 of 41. A first version failed `loadui` random 1 because it lost the original's pointer dragging while Down skips empty rows; restored. Throw-away cases: loading slot 25, wrapping back to 0, saving to slot 10, only an autosave counting as no saves on the death screen; pictures of the scrolled list looked at. **Not certain.** Not played; the autosave itself was not run. With the arrow option off, the arrow drawn at an end of the list points the way one cannot go, as in the original inventory.

**Step 195 (2 Dec 2026): the arrows of the original save / load screens always point the way there is to scroll (engine: comet_gui.cpp, uncommitted).** At the user's request these screens no longer follow the inventory's arrow option: upper arrow when rows are hidden above, lower arrow when more follow. The inventory is unchanged. The autosave-slot part of Step 194 (comet.h, metaengine) was staged at the user's request. ScummVM builds; pictures at the top and after one scroll looked at. Not played.

**Step 196 (2 Dec 2026): scrolling save / load screens stashed at the user's request.** Stash "scrolling original save/load screens, slots 0-998, always-intuitive arrows (2 Dec)"; ScummVM builds without it. That stash and the music one are noted under "Parked items" in PORT_WORKLIST.md, with the option-flag clash the music stash now has.

## Step 102 - A6: autosave slot and startup loading (2 Dec 2026)
- The slot collision is fixed by commit 00e62d2 (autosave in slot 999; the game's own screens use rows 0-9). Engine autosaves are named "Autosave", so ScummVM's overwrite warning does not trigger on them (read in engines/savestate.cpp).
- That left `CometEngine::run` accepting `save_slot` only up to 99: `-x 999` / loading the autosave from the launcher loaded nothing and skipped the intro. Limit is now `kAutosaveSlot`. No original counterpart; same code for CD and floppy.
- Check: real binary under lldb, copies of CD and floppy data in the scratchpad (the binary could not read ~/Desktop there), `-x 999`: `loadgame` is called with `<target>.999` and returns on both. The test save was a copy of an earlier probe save; the loaded game was not looked at. Builds.

## Step 103 - A7: choice menu updated twice per tick in text-only mode (2 Dec 2026)
- CD original: housekeeping 1b34:0caf = one speech tick, one menu update 0966; the main tick's mode branches also call each at most once.
- Floppy original: the same routine at linear 08a55 (speech 8986, menu 8935; main tick calls it once at 05f9b, the clip player at 0901d); the menu routine has no other caller. Read by disassembly.
- Engine: CD `TalkText::update` called `updateTextDialog` in mode 0 and then updated the dialog again. Now one path for modes 0 and 1. The floppy path was already single.
- Check (throwaway probe, five ticks of `TalkText::update` with a menu open): highlight colour before, CD mode 0: 24 25 23 22 24; after: 23 24 25 25 24, the same as CD mode 1 and floppy. Harness choicemenu 600/600, bubble 2100/2100, voicemode 9/9. Not played.
- Follow-up, same step: the CD branch of `TalkText::update` now calls `updateTextDialog` for modes 0 and 1, with voice only as the exception. Same behaviour: the probe's colours are unchanged; builds.

## Step 104 - A10: F7 / F9 quicksave and quickload removed (2 Dec 2026)
- CD key dispatcher 112a:38f4 and floppy one (linear 03227, table jump at 03241) both take the last scan code, subtract 0x0F and return when above 0x18: only scan codes 0x0F..0x27 act. F7 (0x41) and F9 (0x43) are outside. A scan for literal comparisons with 0x41 / 0x43 on memory found none that is a key test (read only, not exhaustive for register compares).
- Engine: the two debug cases in `cometMainLoop` are gone (they saved and loaded `comet.000`, shared by all targets and now an ordinary save slot). The Ctrl debug keys stay. `shadow.o` compiles; the full build and the harness stop on a stray backtick in `talktext.cpp:131`, committed in b5ee538 (not part of this change, left for the user). Not played.

## Step 105 - A9: zoom survives a load (2 Dec 2026)
- Zoom mode: CD DS:3D46, floppy DS:3308 (end-of-tick compares with 0..3 at linear 082e6..08341).
- Besides the script commands it is cleared: CD at 020fa (save accepted) and 024ed (slot load); floppy at linear 012bc (save), 01597 (slot load) and 01463 (the Init.sav path of the load screen). The CD's Init.sav path (023a0: jmp 2508) skips 024ed, so the CD restart keeps the zoom. Read only.
- Engine: `Screen::resetZoom` in `loadgame`, in the in-game save screen, and in `restartGame` on the floppy only. Autosaves and ScummVM menu saves keep the zoom (no original counterpart).
- Check (throwaway probe): load clears it on CD and floppy; restart: CD 2 (kept), floppy 0. saveui and loadui agree. Builds. The save-screen line was not run with a zoom active; not played.
- Noticed: the same CD jump also skips the flashback palette restore, which the engine does in `finishLoadedState` for the restart too (A5). Not changed.
- Follow-up, same step: user decision (2 Dec): the CD keeping the zoom on restart looks like a bug of the original, so `restartGame` ends it on **all versions**. A deliberate difference from the CD. Probe: restart now 0 on CD and floppy; builds.

## Step 106 - Point and click prototype (2 Dec 2026)
- **Question.** Can mouse "click to go there" be added as an option without changing the original behaviour when it is off? (A feature of ours; the original only steers while the button is held.)
- **What we did.** New branch `point-and-click`, new engine file `pointclick.cpp`, option "Point and click" (off by default, CD only). A left click walks the hero with the walk routine scripts already use; clicking an item walks near it and raises the same "look" request as the L key, and a second click raises "take"; clicking an exit walks into it. Tried in the real game by feeding mouse events from a scratch tool and looking at screenshots.
- **What we learned.** Walking, look then take on a bottle, one bottom and one side exit worked. The game's "line of sight" test could be reused as it is to choose where to face.
- **Not certain.** Not played through. No route finding: obstacles can still stop a walk. Characters and the script "zones" (places that react to look or talk) are not handled. The floppy version is not covered (it has no mouse support). The test harness for input routines was not rerun.
- **Uncommitted.**
- Follow-up, same step: pointing at an item now shows its name above the cursor (our addition, only with the option on; hidden while text is on screen or input is off). Seen on the bottle in the real game: label over the item, gone when pointing elsewhere.
- Follow-up, same step: with the option on, a right click now changes the verb (none, look, take, talk, use an item when one is selected) and Tab still opens the verb bar. The cursor is the game's menu arrow with the verb's picture, without its frame, below and to the right. Seen in the real game: the look, take and talk cursors and the arrow in the cycle, and "take" on the bottle. Talk on a character and using an item were not tried. A test run that sometimes stopped at startup turned out to fail inside ScummVM's graphics setup, before the engine starts.

## Step 107 - Seeing where the scripts' zones are (2 Dec 2026)
- **Question.** The scripts ask "did the player press look or talk while standing in this rectangle?". How far are those rectangles (zones) from the things they are about?
- **What we did.** Added a debug view (console command `zones`) that outlines the zones the scripts tested lately: white for look, orange for talk, yellow for other tests, plus the items. Looked at the rooms of the saved games.
- **What we learned.** In these rooms the zones lie on the floor in front of or below an object (chest, desk, bookcase, door), not on it. They differ in size and distance, so the object cannot simply be worked out from the zone. Several things in the pictures have no zone showing. Pictures: `analysis/zones/`.
- **Not certain.** Which zone belongs to which object is read off the pictures; we did not press look in each. A zone test that a script only reaches after look is pressed does not show. Only a few rooms were seen.
- Follow-up, same step: point and click is parked at the user's request (branch `point-and-click`, two commits). The `zones` console command alone was moved to `shadow-adapt`, uncommitted; it builds and draws there.

## Step 197 - "Game saved" box after saving from the game's save screen (2 Dec 2026)
- User request; takes the success part of the parked P058 patch (drawing as 112a:01f5). The other messages ('Error while saving', 'No files available!', 'FILE ERROR') were not asked for and are not in.
- Floppy original: its message routine (linear 0925) has three callers, ids 8, 8 and 7; the save success path (0134b-01361) shows nothing. So the box is **CD only**.
- Duration: one second (user's choice). The original waits in a 5,000-iteration loop whose time depends on the CPU.
- Engine: `GuiSaveLoadMenu::showMessage(text)` (first named showGameSaved); `savegame` returns false when the file cannot be created, so no box then.
- Check: throwaway probe on CD data, 1014 ms, screen looked at; saveui 54/54; builds. Not played. The parked patch no longer applies to the current tree.
- Follow-up, same step: user asked for the box on the floppy too (a difference from the floppy original, user decision). The floppy's `S.CC4` table 0 has only ids 0..8, and asking for 19 gave the quit question (seen in the rendered screen). The engine uses the CD's wording on the floppy: Spanish and French as in the CD files, 'Game saved' otherwise. Probe on Spanish floppy data: right text, 1014 ms; builds. Other floppy languages were not available.
- Follow-up, same step: user decision, since the floppy has no text for it the box is removed there again: **CD only**, as the originals. Builds.

## Step 198 - Save screen arrows "too fast" (2 Dec 2026): not reproduced
- Both originals wait after every pass until no key or button is down (CD 112a:0006, called at 278d/279a; floppy linear 08b3, called at 016a9): one row per press, independent of CPU speed.
- Engine reads the same way (`waitForKeys` at the end of the loop). Probe on CD data with scripted events, save mode: one 100 ms tap -> row 1, three taps -> row 3, 1500 ms hold -> row 1, 400 ms -> row 1.
- Not covered: real SDL keyboard events and pointer warping (the script had the pointer off the list). No engine change.

## Step 199 - Inventory: one item per arrow press (2 Dec 2026)
- The user's "too fast" was the inventory, not the save screen.
- Originals (CD 112a:2998, loop at linear 0401e; floppy linear 026a5, identical): after a pass with an arrow down they count up to 0x61A80 or until release. Released early (count < 0x61698): wait for all keys, one step. Held past it: no more waiting, one step per frame. The delay and the rate depend on the machine.
- Engine had no delay at all: it skipped `waitForKeys` while up/down was down. User decision: one step per press, no repeat. **Differs from both originals** for a held arrow.
- Check: probe (CD and floppy) tap 1 step, three taps 3, 1500 ms hold 1. Harness inventory 48/55: the 6 held-arrow scenarios (24-27, 29, 30) now differ on purpose; 19 differed before. Builds. Not played.

## Step 200: cannot save an eleventh game (2 Dec 2026)

User report. The scrolling of Steps 194-195 is only in the stash; HEAD and the 15:21 build do not
contain it (no scrollTo in comet_gui.o), so the original save screen has slots 0-9 only. No code
changed; asked whether to apply the stash.

**Step 197 (2 Dec 2026): why a loaded game can have no music (question only, engine untouched).** **Question.** is silence after loading a save expected? **What we did.** searched both programs for every call of the music play and stop routines (CD `1d54:006e` / `002c`, floppy `19f0:0057` / `0018`) and read the state reader (CD `1dbc:08f6`). **Found.** a song is started only by script command 0x4D. The state reader sends only the music volume; the saved song number (DS:2E0C on the CD) is written but never read back, and the scene scripts are resumed where they were, not run again. So loading keeps whatever is playing, and the load menu of the title / post-death screen stops the music afterwards. The engine does the same (`loadgame`, `runLoadScreenRequest`). Expected behaviour; nothing changed. Static reading only, not observed in the running original.
- Follow-up, same step: user asked for the repeat back with fixed times: 400 ms delay, then one item every 150 ms, the page drawn meanwhile. Probe (CD and floppy): tap 1, three taps 3, 350 ms hold 1, 1500 ms hold 8, down then up back to the start. Harness inventory 48/55 as before: the held-arrow scenarios still differ, as the times are not the original's. Builds. Not played.

## Step 201: the walking logic compared again (2 Dec 2026)
**Question.**        does the engine's path finding differ from the original's? An earlier reading (Step 28) had said "same".
**What we did.**     read the engine's walking code line by line against the model that Step 28 verified against the original, then checked each suspect in the disassembly of the CD and the floppy. There is no path search in either: a character walks one axis at a time and, when blocked, picks a new target to get round the obstacle.
**What we learned.** three differences, in both versions of the original. (1) Sliding along the back wall while walking east or west: the original looks up the next wall corner from the character's current height, the engine from the height of the target. (2) The "walk to" script command leaves an unfinished walk in the character's flags, so the old target can be taken up again afterwards; the engine wipes the flags first. (3) The detour uses whatever rectangle the last collision test left behind; when the blocker is an exit and not a rectangle, the engine uses an empty rectangle instead. Also, the random left/right (up/down) choice of a detour uses ScummVM's random generator, not the original's. Lesson: "same by reading" is weaker than running both; this loop had never been driven end to end.
**Not certain.**     the engine was not run: no side-by-side test of walking exists yet, and how often each difference shows in play is unknown. The list of wall corners after loading a game was not checked. Nothing changed in the engine. Rows P106 to P108 of `PORT_WORKLIST.md`.

## Step 202: where the original forbids saving (2 Dec 2026, question only, engine untouched)

**Question.** Are there spots where the original does not let the player save?
**What we did.** Followed every path to the save screen `112a:0cac` (only caller: main menu `112a:1e9e`;
its callers: key dispatcher `112a:38f4` and verb popup `112a:2e01`, itself only from the dispatcher),
read the gate in the main loop `1062:0c15..0c38`, traced the writers of the tested variables, and parsed
R03.CC4 of the CD.
**Found.** No menu (D, or Tab / right button then D) when: choice menu open (DS:3D54 != 0); speech text
on screen (DS:3D50 != 0); chapter 3 (DS:2DF2 == 3, the death screen: one scene, ends with the only use of
op 0x53, which opens the load screen); the player walking off through a side exit (DS:2E6D == 4, set by
`168f:1480`); screen faded out (DS:3D2E != 0). Also none inside loops of their own (intro, puzzle,
inventory, journal, map, pause, cut-scene clips, fades). Script control lock (op 0x12, DS:2E28) is NOT
tested (only the map gate tests it), so saving is possible during scripted scenes between texts.
Floppy: same main-loop gate (FLOPPY_ANALYSIS.md section 13). Static reading plus the Step 35 main-routine
emulation; not tried in the running original.
**Engine.** `canSaveGameStateCurrently` governs ScummVM saves; not compared with this list beyond reading it.

Follow-up, same step (engine read only, HEAD c962d2d8f8f): `isKeyInputEnabled` (shadow.cpp) tests the same
five conditions as the original gate, so the in-game D menu matches; the flag set and clear sites agree
(`_value6` = 4 on a side exit, cleared by setPosition and scene change; `_palFlag` set by fade out, cleared by
fade in and scene change). `canSaveGameStateCurrently` (ScummVM save menu and autosave) tests only a running
dialogue: row P109 added. The earlier "Step 201" number was already taken, hence 202.

## Step 203: "The End" never gives control back (2 Dec 2026, question only, engine untouched)

**Question.** After finishing the game, the port stays on the final "The End" screen. Is that a port fault?

**What we did.** The game was still running with full script logging, so the log showed the last scene
loaded. We then read that scene's script in the data of both releases (a script is the small program that
drives one scene), and compared with the main loop we had already read in the original.

**What we learned.** The final scene (chapter 5) only shows its picture, starts the music, stops the player
from walking, and ends. It names no next scene or chapter and does not open the load screen (the death
screen does). CD and Spanish floppy have the same bytes. So the original stays there too: the game is left
through the menu (D, then quit), not by itself.

**Not certain.** Not watched in the running original, and pressing D on that screen in the port was not tried.

Fix, same step (P109, uncommitted): `canSaveGameStateCurrently` now also requires `isKeyInputEnabled()` and
that no loop of the engine's own is running (counter `_ownLoopDepth`, raised by GUI screens, quit question,
copy protection, intro, cut-scene clips, pause, wait-for-key-press, dissolve, scroll and fades). The game
menu's own "save" with the ScummVM dialog is let through. ScummVM loading is unchanged. Autosave follows the
same check and is therefore postponed in those places. Engine and port_h2 build; not run or played.
User asked for a plain flag instead of the scope class: `_ownLoopDepth` / `OwnLoopScope` replaced by the boolean `_saveBlocked`, each place restoring the value it found. Rebuilt; not run.

## Step 202: walking run side by side (2 Dec 2026)
**Question.**        Step 201 found three differences by reading. Are they real when run, and are there others?
**What we did.**     built a test (`port_tests`, kind `walk`: `gen/gen_walk.py`, `build_walk.sh`) that places characters on real CD scenes, gives them walk orders and compares every tick between the original routines in the emulator and the unchanged engine. The engine was given the original's random generator, so only logic can differ. Temporary patched copies of engine files, one per suspected cause, show which cause explains what.
**What we learned.** with a single order per character about one run in six differs; with a new order while walking, about 19 in 20. With the three Step 201 points patched in the copies, all runs agree (two random seeds, 2,000 runs each), so the test found no fourth difference. The rectangle detour (P108) explains most single-order differences, the walk-to command (P107) most of the others, the wall detour (P106) the fewest. Each is needed: leaving any one out leaves differences.
**Not certain.**     the random orders are far more frequent than the game's, so these shares are not how often a player sees it. The random-generator difference was removed on purpose. Not covered: other walk commands, keyboard walking, exit placement in the next scene, loading a game, the floppy. A suspected fourth point (an exit value of 255 or more than 127 read without its sign) does not matter: no exit row in the CD scripts has such a value. Engine unchanged. Results: `port_walk_result.txt`, `port_walk_seed7_result.txt`.

## Step 204: a first look at the Lovecraft Museum (3 Dec 2026, analysis only, engine untouched)
**Question.**        the CD also carries a small second program, the Lovecraft Museum. How much of what we learned about Shadow carries over to it?
**What we did.**     the same moves as for the floppy: compare the two programs function by function by their "skeleton" (the instructions with the numbers blanked out), run our script and text readers over the museum's data, then read only the parts that did not match. Finally we pointed the port at the museum folder.
**What we learned.** it is the Shadow CD engine almost unchanged. What is missing is what a museum does not need (inventory, journal, map), the key handling and verb popup are cut down to match, and it starts in a short street sequence before the rooms. Its data read with our existing tools without changes. The port already had partial support inherited from sev's engine; it only recognises the English files and accepts some keys the original ignores.
**Not certain.**     everything about behaviour is from reading only; nothing was run in the emulator or DOSBox. Matching skeletons hides differences in constants. Notes and the list of gaps: `re/MUSEUM_ANALYSIS.md`.

## Step 205: the museum's menus and saves (3 Dec 2026, analysis only)
**Question.**        which of the museum's menus differ from Shadow's, and does the port already follow them?
**What we did.**     wrote a small disassembler that names each call after the matching Shadow function (the decompiler gave up on the main menu), compared the rectangle tables in both programs' data, and decoded the save file shipped with the museum.
**What we learned.** the main menu and verb popup use the same places as Shadow, and the port's popup rectangles agree. The differences that matter are small: the port accepts more keys than the museum does, the shipped save (a ready-made entry just inside the front door) is not offered, and the menus are coloured for a different palette. Restarting a game turns out not to arise in the museum.
**Not certain.**     read only; no screen was looked at. Notes: `re/MUSEUM_ANALYSIS.md`.

## Step 206: the museum's menu colours (3 Dec 2026, analysis only)
**Question.**        the museum has its own palette, so do its menus use different colour numbers from Shadow's?
**What we did.**     listed every small number that differs between matching functions of the two programs, then looked up the colours in the museum's palette.
**What we learned.** yes: boxes, text, shadows and selection frames all use other numbers, and the save list draws its names once instead of twice. The port still uses Shadow's numbers. The same list also produced a convincing but wrong result: two identical-looking functions had been paired the wrong way round. Lesson: when two functions have the same skeleton, check the address by hand before believing a difference.
**Not certain.**     nothing seen on screen. Notes: section 7 of `re/MUSEUM_ANALYSIS.md`.

## Step 207: first museum changes, and looking at them (3 Dec 2026)
**Question.**        do the colour, key and language fixes work in the running port?
**What we did.**     made the changes, then drove the port with a small add-on that presses keys on a timetable and saves the picture, and looked at the menus. Added a DOSBox-X shortcut for the original museum so the two can be compared by eye.
**What we learned.** the five languages are recognised and the menus are readable in the museum's palette. The museum has no inventory, so the port no longer offers the inventory-arrow option for it.
**Not certain.**     not yet compared side by side with the original; only the English files were run; port tests not completed.

## Step 208: the shipped save, every exhibit, every language (3 Dec 2026)
**Question.**        can the port offer the museum's ready-made save, and does every exhibit and language show properly?
**What we did.**     the port's own load and save screens now list the shipped save in the first slot until the player saves over it. For the tour we added a temporary shortcut that jumps from exhibit to exhibit, took a picture of each, and removed the shortcut afterwards.
**What we learned.** the shipped save loads. All thirty exhibits show picture and text; the other four languages show theirs. The first tour crashed because it jumped past the street scene that prepares the narration: a shortcut can create states the game never reaches.
**Not certain.**     voices not heard (audio was switched off), walking between rooms not played through, no side-by-side comparison with the original; the ScummVM-style load window does not list the shipped save.

*Correction to Step 208 (3 Dec 2026).* The shipped "INIT" entry was taken out of the port again. The museum reads its save slots from the install folder on C:, while the file is in the game folder; that the installer copies it across was an assumption, never shown. The copy put into the DOSBox drive was removed too.

## Step 209: the museum's options and quitting (3 Dec 2026, no engine change)
**Question.**        do the options screen and the way out behave like Shadow's, in the original's code and in the port?
**What we did.**     compared the functions, then drove the port: changed the language, answered the quit question both ways.
**What we learned.** the code is the same as Shadow's apart from a colour, and the port behaves: the language changes, "no" returns, "yes" ends.
**Not certain.**     the exit wipe was not captured; sound sliders and voice mode not tried.

## Step 210: Enter in the museum's popup (3 Dec 2026, no engine change)
**Question.**        does Enter really stop working after the disk menu was opened from the popup?
**What we did.**     followed the one number that remembers the highlighted button through the popup's machine code.
**What we learned.** yes. The two buttons are numbered 0 and 1, but the two keys store the old Shadow numbers 3 and 6, and the Enter test knows 3 but not 6. A leftover from cutting the popup down from seven buttons.
**Not certain.**     read only; not run in the emulator or in DOSBox. In DOSBox: press D in the popup, close the disk menu, press Enter.

*Correction to Step 210 (3 Dec 2026).* The user pressed D and then Enter in DOSBox and Enter worked. The claim that Enter stops working is withdrawn and the port stays as it is. I stated a behaviour as confirmed from reading alone, without running it; whether the tried steps match the case I read (closing the disk menu, then Enter in the popup, pointer away from the buttons) is still open.

## Step 211: a reported difference in "look" (3 Dec 2026, no engine change)
**Question.**        the number comparison listed a difference in the museum's "look" routine; is it real?
**What we did.**     disassembled both places by hand.
**What we learned.** no. The routine is only ten bytes long, and the matching tool had paired it with an unrelated piece of code. The real one sits next to its neighbours and is identical. Very short functions cannot be matched by shape.
**Not certain.**     pause and sample routines are still unchecked.

## Step 212: one more pass over the engine, side by side with the machine code (3 Dec 2026, no engine change)
**Question.**        after all the testing and a full playthrough, what still differs?
**What we did.**     read the engine's game logic file by file against the original's instructions, and for each suspect asked the game scripts whether they ever reach it. The strongest one was then run on both sides: the original routine in the emulator and the engine's own source compiled alone.
**What we learned.** one difference worth fixing first. The scripts usually take an item away by giving it the value minus one, and the original treats anything below one as gone; the engine only treats zero that way, so a used item stays selected. Four small ones besides (a replay key in voice-only menus, a missing wait after choosing a line, a hero state cleared on room changes, two script commands that do slightly less). Lesson: the routine had been verified in the emulator long ago, but only against our model, never against the engine; and a test with the "obvious" value (zero) would have passed.
**Not certain.**     only the item difference was run; the rest is reading. Several engine files were not re-read, the floppy was checked only in two places, and nothing was seen in a running game. List and limits: `FINAL_AUDIT.md`.

## Step 212: why one Return leaves an exhibit (3 Dec 2026)
**Question.**        the user saw that the original leaves an exhibit as soon as Return dismisses the voice, while the port wanted a second press; a click needs two in both.
**What we did.**     read the dismiss routine again, with the museum's exhibit script beside it, then reproduced and fixed it in the port.
**What we learned.** the routine waits for the mouse to be released but, when there is a mouse, not for the key. The key is still down on the next turn of the loop and counts as "action", which the script is waiting for. Our earlier note on this routine had the condition's meaning wrong ("game running" instead of "mouse present"). The port also needed one game tick to pass before reading keys again.
**Not certain.**     the click case and Shadow itself were not run after the change.

*Note to Step 212 (3 Dec 2026).* The user tried two of the findings in DOSBox and saw otherwise: the used item behaviour also happens in the original, and Left does nothing. The item rule was run again with the whole original in the emulator and still deselects the item (with values written by the test, not by a script). Neither is settled; the next thing needed is exactly what was done in DOSBox.

*Second note to Step 212 (3 Dec 2026).* With the telegram and the diary named, the room's own removal scripts were run in the emulated original (started by the test): the selection moves off the removed item on the next frame. The verb bar picture was not produced, so the user's report is still unexplained.

## Step 213: the used item that stayed selected, fixed (3 Dec 2026)
**Question.**        which icon does the original show after the telegram and diary are used?
**What we did.**     the user looked again: it is the notebook. Read the verb bar's own selection rule in both versions, changed the engine, and ran its rules and the original routines on the same random inventories; rebuilt and re-ran the verb bar and inventory screen tests.
**What we learned.** the original was as read; the notebook looked like the used diary. The CD and floppy differ in one point: when nothing is selected the CD verb bar picks the first item, the floppy shows none. Both rules now agree with the originals on every random case; the screen tests are as before (the known held-arrow differences remain).
**Not certain.**     not played in ScummVM; not committed.

## Step 214: Left replays a spoken choice (3 Dec 2026)
**Question.**        is the replay key really there in voice-only menus?
**What we did.**     the user tried it in the original: yes. Checked that the floppy menu has no such key, added it to the engine and built.
**What we learned.** the earlier "Left does nothing" was most likely a text mode, where the key has nothing to replay.
**Not certain.**     the engine change was not played and has no test of its own; not committed.

## Step 215: one press, several lines skipped (3 Dec 2026)
**Question.**        does the missing wait after choosing a line show in play?
**What we did.**     the user saw it: in text-only mode one Enter skips several lines. Moved the engine's wait so that it happens in every voice mode, as in the original; built.
**What we learned.** a gap that had been listed as unproven since the screen-loop tests was real. Reading the original's two wait loops would have been enough to settle it then.
**Not certain.**     not played after the change; no test drives the choice accept.

## Step 216: one Enter skips several lines of speech (3 Dec 2026, no engine change)
**Question.**        the user sees it in ScummVM in text and in text with voice; did a museum fix cause it?
**What we did.**     read the day's commits, then the original's dismiss routine again.
**What we learned.** yes, the museum "Enter to dismiss exhibits" commit changes code Shadow shares. Dismissing no longer waits for the key on the CD (the original with a mouse indeed waits only for its buttons), and the same commit makes the next game tick run at once. While Enter stays down the engine can therefore dismiss a new line on every pass of its loop, not once per game tick as the original could at most.
**Not certain.**     read only. Whether a held Enter also runs through lines in the original, one per tick, has not been tried in DOSBox.

## Step 217: the museum Enter commit removed from history (3 Dec 2026)
**Question.**        how to undo the skipping?
**What we did.**     at the user's request, rewrote the branch without that one commit and renamed the museum commit prefix to MUSEE; checked that old and new tips differ by exactly the removed change, and built.
**What we learned.** the later two fixes applied cleanly without it. The choice-accept fix (P112), never committed, was already absent from the tree.
**Not certain.**     not played. In the museum, Enter on an exhibit behaves as before that commit again.

## Step 218: a harness that plays the game from a written route (3 Dec 2026)
**Question.**        can the game be played automatically, following a walkthrough, to test the port?
**What we did.**     first tried the window helper script (it can list windows, but this app lacks the macOS permissions to capture or click, and it only clicks blindly anyway). Wrote a tool that reads what every room's scripts do out of the CD data, and read a written fan walkthrough for the order of actions (the video was only opened, not watched). Then extended the test copy of the engine from Step 193 so that it obeys a list of commands: walk, take, choose, check an item, save a picture of the screen.
**What we learned.** a command driver inside the engine works where outside clicking cannot, because it knows when the game is ready and can check the result. The opening (arrival, ride to the lodgings, diary and telegram) now replays from a fresh start. Two dead ends: walking has no path finding, and the meeting at the start only happens if Parker goes round two invisible walls, which we found by reading the zone test, after wrong guesses.
**Not certain.**     everything after the opening; room exits, menus, map and puzzle commands are untried. The window sometimes fails to draw at start-up. Usage: `autoplay/README.md`.

## Step 219: path finding for the harness (3 Dec 2026)
**Question.**        straight-line walking needed hand-placed waypoints round every obstacle; can the harness find its own way?
**What we did.**     read how the engine decides whether a step is blocked (room boundary, blocking boxes, other characters, exits), then added a search over a small grid that asks those same tests, plus a command that walks to an item and picks it up.
**What we learned.** the opening now needs no waypoints, and leaving the house and returning works through exits in all four directions. The game keeps Parker in his room until the diary and telegram have been read, which the harness can do by using the item.
**Not certain.**     only a handful of rooms were walked. Areas that start a scene are not avoided. The occasional failed start-up is still unexplained.

*Note to Steps 218 and 219 (3 Dec 2026).* The unexplained failed start-ups are explained: the user saw an error box. The harness had forced ScummVM's software renderer, whose drawing sometimes fails as the window opens and ends in a fatal error. With the default renderer 20 starts out of 20 worked, and the retry workaround was removed. Why the software renderer fails there was not investigated; it is ScummVM's code, not the game engine's.

## Step 220: Day 1 routes up to the magnifying glass (3 Dec 2026)
**Question.**        can the walkthrough be turned into routes that pass?
**What we did.**     wrote routes for the general store and the town hall, reading each room's scripts to learn the exact conditions, and added commands to stand in a script's rectangle or near a character.
**What we learned.** the walkthrough gives the order but the scripts give the conditions: the register conversation only restarts after Parker steps away, the cupboard works only once Jugg has left and the room is entered again, and a footprint on the edge of a rectangle triggers the neighbouring one. Two more faults in the path search showed up (entering a room above its boundary line, or touching a screen edge) and were fixed by using the engine's own test for each direction.
**Not certain.**     nothing past the magnifying glass. Dialogue text is skipped, so these runs do not check what is said. No fault in the game engine has shown up so far.

## Step 221: checkpoints, forest, fishery and rifle (3 Dec 2026)
**Question.**        replaying everything to test one new step was slow; and the next walkthrough steps.
**What we did.**     each passing route now leaves a saved game that the next one can start from, then wrote routes for the forest, the fishery and the rifle, reading the scripts before each.
**What we learned.** loading the checkpoint works and cuts a test from minutes to seconds; this is also the first time the harness exercised loading a saved game. The forest passed first time. One more path-search fault at Jugg's door: we tested blocking boxes before the room boundary, the engine does the reverse. The whole chain from the start passes.
**Not certain.**     the rest of Day 1 and all later days. No fault in the game engine found so far.

## Step 222: Day 1 played to the end by the harness (3 Dec 2026)
**Question.**        can the rest of Day 1, with the map screen, the camera and the night scenes, be driven by routes?
**What we did.**     wrote routes 08 to 16 (gypsies, clue under the drawing, map cross, tavern, Webster, trunk, night meeting, photographs, ceremony), reading each room's scripts first and starting each from the previous checkpoint.
**What we learned.** most steps passed first time once the scripts were read. The map screen takes the arrow keys; the place the cross must go is only checked later, by Webster at night (column 6, top row). The way through the bush opens only on looking at it. At the ceremony the player has no control, yet the script watches the arrows briefly: only right takes the parchment. A wait for control hung there until the time limit. Every failure was in a route, none in the engine.
**Not certain.**     Gloria Tilton's conversation is skipped. Dialogue is skipped, not checked; screens were looked at only for the map and the ceremony. Days 2 and 3 are not written.

## Step 223: Day 1 routes on the floppy (3 Dec 2026)
**Question.**        do the Day 1 routes written for the CD also work on the floppy version?
**What we did.**     ran them on the Spanish floppy, and when one failed, compared the room scripts of both versions for every room Day 1 visits (conditions, exits, items, story variables).
**What we learned.** one real difference in those rooms stops a route: in the records room the floppy tests whether Parker stands in a rectangle before the desk, where the CD tests whether Parker is near Jugg. One shared spot satisfies both. The other differences seen are item names, ambient random scripts and a few background-state tests the routes do not depend on. Day 1 then passes on the floppy. The difference is in the game data, not the engine.
**Not certain.**     only the Spanish floppy and only Day 1. Dialogue and sound are not checked, and the floppy's own controls (no mouse) are not exercised, since the driver sets verbs and choices directly. The comparison looked at conditions and effects, not at every animation command.

## Step 224: Day 2 up to the maze (3 Dec 2026)
**Question.**        can the routes go on through Day 2?
**What we did.**     wrote routes day2_01 to day2_22, reading each room's scripts first. Added to the harness: a walk ends when a conversation opens; `trigger` (walk until a scene takes over) and `slide` (hold left or right to a column) for places the path search cannot handle; `path.py` for long walks.
**What we learned.** the scripts hold conditions the walkthrough leaves out: carrying the Necronomicon out of the room is fatal and it is put back by using it again at the table; the safe needs two looks before its dials respond; the Necronomicon, bush and darkroom lamp all wait for the player to step away or look. The candle is lit by steering the beam and holding it. Safe code 3, 4, 5 matches the script. The gypsies' flashback is long because its narration plays in real time. All failures were in routes or the harness.
**Not certain.**     the maze and what follows. Dialogue is skipped. The narrow ledge of the lighthouse defeats the path search although the keys walk it: assumed to be a limit of the search, not checked against the engine's stepping.

## Step 225: reviewing the engine as another developer would (3 Dec 2026)
**Question.**        apart from matching the original, is the engine's code sound enough to be offered to ScummVM?
**What we did.**     read the whole engine as a code reviewer, checked a few points against ScummVM's own code and compiled each file without building. Nothing was changed.
**What we learned.** behaving like the original and being good ScummVM code are separate questions. Our comparisons did not look for memory mistakes, byte order on other computers, the order of locks between game and audio, or what happens when a save is loaded from ScummVM's menu in the middle of a scene. The findings are listed in [ENGINE_REVIEW.md](ENGINE_REVIEW.md).
**Not certain.**     all findings come from reading; none was reproduced by running the game.

## Step 226: the four small faults from the review (3 Dec 2026)
**Question.**        can the review's quickest findings be fixed without touching behaviour?
**What we did.**     fixed a text cache freed twice, memory released the wrong way on the floppy protection screen, a crash with music switched off, and saved games that could not be deleted. Checked each for both versions and compiled the changed files without building.
**What we learned.** none of the four changes anything the original did; they are faults of our own code. The protection screen exists only on the floppy, the other three affect both.
**Not certain.**     not linked or run, so none is confirmed in play.

## Step 227: the music faults from the review (3 Dec 2026)
**Question.**        can the music player's faults be fixed without changing what it plays?
**What we did.**     read song numbers byte by byte so any computer reads them the same way, stopped the audio before tearing the player down, and freed each song when the next replaces it. Compiled without building.
**What we learned.** one finding of the review was wrong: the silent-buffer case cannot happen, because ScummVM does not ask an ended stream for sound. A finding made by reading should be checked against the caller before it is believed.
**Not certain.**     not run. A before-and-after comparison of the sound chip writes was proposed but not run, so "plays the same" rests on reading the change.

## Step 228: using ScummVM's sound chip interface (3 Dec 2026)
**Question.**        can the music player use the sound chip the user chose in ScummVM, not one fixed emulator?
**What we did.**     replaced the player's own audio stream with ScummVM's chip interface, which calls the player once per tick. Compiled without building.
**What we learned.** the change has a side effect: the music volume setting no longer reaches this kind of sound by itself, so the player now lowers the loudness of the audible parts of each instrument. At full volume it writes what the song wrote.
**Not certain.**     not run: neither the sound, the tempo, the volume slider nor mute has been heard. The tick rate is rounded from 60.0011 to 60 a second.

## Step 229: removing the unused music tick helper (3 Dec 2026)
**Question.**        what is left behind now that the sound chip interface keeps the music tempo?
**What we did.**     removed the engine's own tick-length helper, its test cases and its two deliberately wrong variants, then ran the pacing test again.
**What we learned.** the remaining cases still match the original and every wrong variant is still noticed.
**Not certain.**     no test covers the music tempo any more; it now depends on ScummVM and has to be checked by ear.

## Step 230: parking the sound chip change (3 Dec 2026)
**Question.**        should the move to ScummVM's sound chip interface go in now?
**What we did.**     not yet: it is a large change that nobody has heard. Saved it as two patch files, one for the engine and one for its test, and put both back as they were.
**What we learned.** the engine and its test have to be parked together, or the test no longer matches the engine. Steps 228 and 229 describe work that is currently not applied.
**Not certain.**     the patches apply today; later changes to the same files may need them redone by hand.

## Step 231: letting players remap the controls (3 Dec 2026)
**Question.**        can keys be remapped and a gamepad used without changing how the game reacts?
**What we did.**     added ScummVM's key mapping: each action stands for one key or mouse button of the original, so the game receives what it always did. The floppy gets no mouse actions, the museum no inventory, map or journal, and the letter shortcuts are switched off on the save screen. Compiled without building.
**What we learned.** Ctrl combinations must not fall back to the plain letter, or the debug console key would open the game menu instead.
**Not certain.**     not run: no key, button or gamepad has been tried.

## Step 232: default controls are the original's only (3 Dec 2026)
**Question.**        which bindings should a player get without choosing any?
**What we did.**     removed the gamepad buttons and the keypad Enter added in the last step. The defaults are now the original's keys and mouse buttons.
**What we learned.** convenience bindings are our additions, not the game's; players can still add them on the remap screen.
**Not certain.**     not run.

## Step 233: typing a save name with the key mapping off (3 Dec 2026)
**Question.**        is there a simpler way to keep remapped keys out of a typed save name?
**What we did.**     switched the whole key mapping off while the original save screen is open, as in the Tot engine, and folded the two key groups into one.
**What we learned.** the whole screen needs it, not just the name editor, because the first letter typed there is what opens the editor.
**Not certain.**     not run.

## Step 234: no loading in the middle of a scene (3 Dec 2026)
**Question.**        should ScummVM's menu be able to load a game during a cutscene or a wait?
**What we did.**     no, as in the original, whose menu cannot be opened there. Loading now passes the same check as saving; the game's own menu and the load screen after a death are let through. Checked every place the engine reads input.
**What we learned.** the check for saving was already careful; loading had simply never used it. A visible effect: the intro can no longer be left by loading from ScummVM's menu.
**Not certain.**     not run, on either version. Loading from the launcher goes straight in and is not affected by the check.

## Step 235: save slots stay put, and the original screens scroll (3 Dec 2026)
**Question.**        how should deleting a save and reaching more than ten saves work?
**What we did.**     deleting now removes just that save, and the parked scrolling save screens were brought back, keeping the later "game saved" message.
**What we learned.** our first idea, removing the delete function altogether, would have stopped deleting from working: ScummVM's default only serves a newer save format. Check what a default does before relying on it. The scrolling is our addition; the original shows ten slots.
**Not certain.**     not run on either version, and the save screen tests were not run.

## Step 236: scrolling save screens left parked (3 Dec 2026)
**Question.**        keep the scrolling save screens brought back in the last step?
**What we did.**     no: they were taken out again and stay parked. Only the change to deleting saves remains.
**What we learned.** saves above the tenth slot are not reachable from the original screens, as before.
**Not certain.**     deleting has not been tried in ScummVM.

## Step 237: telling the player when a save or load fails (3 Dec 2026)
**Question.**        does the game notice when writing or reading a saved game goes wrong?
**What we did.**     it now checks, reports the error to ScummVM, shows "game saved" only when it was, and does not treat a failed load as loaded.
**What we learned.** a cut-off save is only noticed after reading it, when the running game is already overwritten; avoiding that would need the old state kept aside.
**Not certain.**     not run; no failure has been provoked.

## Step 238: the game's own error messages on its save screens (3 Dec 2026)
**Question.**        did the original say anything when a save or load failed, and does the floppy do the same?
**What we did.**     found the messages in the game's text files, read the floppy's save and load routines, and added them to our original screens.
**What we learned.** the versions differ: both report a save that cannot be created and wait for a key, only the CD reports a bad file on loading. So the load message is shown on the CD only.
**Not certain.**     the floppy was read, not run; the new messages have not been seen in ScummVM.

## Step 239: removing the room warp keys (3 Dec 2026)
**Question.**        which shortcuts of ours should players not have?
**What we did.**     removed the keys that jumped between scenes and modules; the debug console still can. The two speed-up keys stay.
**What we learned.** nothing new about the original; these were development aids.
**Not certain.**     not run.

## Step 240: waits that let the computer breathe (3 Dec 2026)
**Question.**        do any of our waiting loops hog the processor or ignore the player?
**What we did.**     the palette fade and the wait while a chosen line is spoken now read input, pause briefly each round and stop when the player quits.
**What we learned.** the fade spun without ever reading input; neither loop noticed a request to quit.
**Not certain.**     not run; the fade speed has not been compared by eye.

## Step 241: ScummVM's own saved game format (3 Dec 2026)
**Question.**        can our saves use the format ScummVM provides, without losing the existing ones?
**What we did.**     moved the engine to it and wrote a small converter for old saves; tried the converter on copies of ours and compared the game data byte for byte.
**What we learned.** the new header sits at the end of the file, so a cut-off save is now noticed before anything is loaded. Our test harnesses depended on the old format.
**Not certain.**     no converted or new save has been loaded in ScummVM; the harnesses are not updated.

## Step 242: the original save screen asks ScummVM for the names (4 Dec 2026)
**Question.**        does our save screen need to open the save files itself?
**What we did.**     no: it now takes the names from ScummVM's list of saves. Compiled without building.
**What we learned.** nothing new about the original; each row is still one fixed slot.
**Not certain.**     not run.

## Step 243: leaving the volumes to ScummVM (4 Dec 2026)
**Question.**        did our own volume refresh add anything to ScummVM's?
**What we did.**     no: it set the same three volumes a second time, so it was removed. Compiled without building.
**What we learned.** ScummVM's own version also handles mute; nothing about the original is involved.
**Not certain.**     not run.

## Step 244: ScummVM's speech and subtitle settings (4 Dec 2026)
**Question.**        can the launcher's speech, subtitle and text speed settings work without changing how the original behaves?
**What we did.**     the settings now choose the original's three voice modes and three text speeds. Starting values are the original's. A loaded save still brings its own voice mode, and a changed setting never switches in the middle of a line or a choice. Compiled without building.
**What we learned.** the CD has no text speed control of its own, so a speed set for all games would silently change it; only a speed set for this game counts.
**Not certain.**     not run: no mode, speed or save has been tried.

## Step 245: parking the speech and subtitle settings (4 Dec 2026)
**Question.**        should the new handling of ScummVM's speech settings go in now?
**What we did.**     not yet: saved it as a patch file and put the engine back as it was.
**What we learned.** the previous step describes work that is currently not applied.
**Not certain.**     the patch applies today; later changes to the same files may need it redone by hand.

## Step 246: bringing back the sound chip interface (4 Dec 2026)
**Question.**        can the parked music change come back in small pieces?
**What we did.**     brought back the player's use of ScummVM's chip interface together with its volume handling; the unused helper and its test wait for a second step. Compiled without building.
**What we learned.** the switch and the volume handling cannot be separated, or the volume setting would stop working in between.
**Not certain.**     not run: sound, tempo, volume, mute and emulator choice are unheard.

## Step 247: one way into the debug console (4 Dec 2026)
**Question.**        do we need our own key for the debug console?
**What we did.**     no: removed it; ScummVM's shortcut opens the same console. Compiled without building.
**What we learned.** nothing about the original; the console is a development tool.
**Not certain.**     not run.

## Step 248: the save screen tests after the new save format (4 Dec 2026)
**Question.**        can the save and load screen tests run again?
**What we did.**     gave the test engine the part of ScummVM that writes and lists saves, and read names from the new header. A load request now ends the case instead of failing the load, which would raise the new error message.
**What we learned.** the save screen and the load screen still choose as the original does in every scenario tried.
**Not certain.**     no game state is restored in these tests; their wrong variants were not rebuilt or run; autoplay was not checked.

## Step 249: the crypt maze and a fixed random seed (autoplay)

**Question.** Can the harness get through the maze, where rats, spiders, bats and spikes kill Parker, and does fixing ScummVM's random seed make those runs repeat?

**What we did.** Added `avoid` (keep the path off an area), `dodge` (walk to a point, replanning to keep away from creatures) and an immediate failure on death. Wrote routes for the skulls, the four slabs and the statues, and an unfinished one for the second spider room. Then set `random_seed=1` in `re/autoplay/test.ini` and ran legs five times each from checkpoints, with and without it. Engine source not changed.

**What we learned.** The skulls, slabs and statues legs passed 5 of 5 both with and without the seed (the slabs leg uses `dodge`). The second spider room failed 5 of 5 both ways: with the seed always at the same command, without it at two different commands. So the seed appears to make runs repeat, but does not by itself get past that room.

**Not certain.** Five runs is a small sample. Only the commands where runs failed were compared, not creature positions. The Day 1 and Day 2 routes have not been rerun in full with the seed or with the current harness build; their checkpoints were made without the seed. The maze beyond the second spider room is not covered.

**Later the same day.** Full run of `routes/day2_22_crypt.route` from a fresh start, current harness build, `random_seed=1`: English CD passed (985 commands, 974 s) and Spanish floppy passed (985 commands, 954 s). This replaces the "not rerun" remark above. One run each.

## Step 249: crediting the people behind the engine (4 Dec 2026)
**Question.**        who should the engine's credits name?
**What we did.**     listed the authors in the engine's history, matched their handles to the names ScummVM already uses, added the user, and checked the credits tool picks the file up.
**What we learned.** several of the early authors mostly kept the engine compiling as ScummVM changed.
**Not certain.**     that each person wants to be listed; the built-in credits screen is generated separately and was not regenerated.

## Step 250: naming the rights holder (4 Dec 2026)
**Question.**        what copyright notice should ScummVM show for the game?
**What we did.**     replaced the bare title with title, year and publisher. Compiled without building.
**What we learned.** the executables carry no notice of their own; the publisher shows only in the folder names they use.
**Not certain.**     the year comes from our notes, not from the game files.

## Step 251: file sizes and the unfinished mark in detection (4 Dec 2026)
**Question.**        can detection carry what ScummVM asks of a new engine?
**What we did.**     measured the text and script files whose checksums match our copies, added their sizes, and marked every version as not yet finished. Compiled without building.
**What we learned.** two versions in our list we do not have: the English floppy and an older Spanish CD text file.
**Not certain.**     detection was not run on the game folders.

**Note (4 Dec 2026), correcting Step 251:** the missing Spanish text file is the one in the original 2011 entry. We have the other
Spanish CD version. We do not know which of the two game releases is older.

## Step 252: a second source for the floppy version (4 Dec 2026)
**Question.**        is the floppy copy we studied different from what five disk images hold?
**What we did.**     read the file system inside each image, copied the files out to a fresh folder and compared them one by one with ours.
**What we learned.** every file on the disks is identical to ours, so nothing we learned needs redoing. The configuration file also names the publisher and year.
**Not certain.**     identical copies do not prove either is untouched; the copy protection question stays open.

## Step 253: tidying spaces and tabs (4 Dec 2026)
**Question.**        can the layout faults a reviewer's tool would flag be removed without changing the code?
**What we did.**     rewrote indentation to tabs and removed trailing blanks, then compared ignoring whitespace: no difference. Compiled without building.
**What we learned.** nothing about the original; most faults were in the music player.
**Not certain.**     the data tables aligned with spaces after tabs were left as they are.

## Step 254: first look at the two demos (4 Dec 2026)
**Question.**        what are the two demos made of, and what would the port need to run them?
**What we did.**     unpacked demo 1's program, decoded both demos' archives, ran the script disassembler over their scripts and decoded the debug table found in demo 2's second program.
**What we learned.** both use the same file formats as the floppy; demo 2 carries 723 symbol names with addresses (`re/DEMO_ANALYSIS.md`).
**Not certain.**     nothing was run; start scene, controls, timing and opcode meanings of the demo programs are unread.

## Step 255: reading the first demo's program (4 Dec 2026)
**Question.**        how does demo 1 differ from the floppy game?
**What we did.**     compared its functions with the floppy program and demo 2's symbol names, read its main loop, key handling and start-up, and its scripts' use of the mode variable.
**What we learned.** it is almost the floppy engine: starts at chapter 0 scene 0, the scripts switch between slide show and play, a banner is drawn each tick, save and load are stubs.
**Not certain.**     nothing was run; menus, data loading and music differences are only listed by the matcher, not read.

## Step 256: demo 1 in the port (4 Dec 2026)
**Question.**        does the floppy path of the engine run demo 1?
**What we did.**     added its detection, start, banner, key handling and no-save rule, then drove it by script and looked at screenshots.
**What we learned.** it runs; the demo's tick lacks the puzzle and caption checks, and its scripts reuse the puzzle's variable.
**Not certain.**     not compared with the original running; sound and part of the rooms unchecked.

## Step 257: reading the second demo's program (4 Dec 2026)
**Question.**        how does demo 2 differ from demo 1?
**What we did.**     disassembled start-up, main loop, tick, keys and quit using its symbol names, and compared the two script handler tables.
**What we learned.** same design; the banner, death, quit keys and language choice differ; the opcodes it uses behave alike by instruction pattern.
**Not certain.**     nothing run; menus and windows unread; the pattern comparison ignores numbers.

## Step 258: demo 2 in the port (4 Dec 2026)
**Question.**        what does demo 2 draw and read differently, and does it run?
**What we did.**     read its screens, added the differences, ran both demos by script and looked at screenshots.
**What we learned.** it needs its own bubble, inventory, notebook, options and quit layouts and an action value of 128. Both demos take only Space.
**Not certain.**     not compared with the original running; some demo 1 constants differ from the floppy and are not handled.

## Step 259: demo 1 against the floppy, with numbers (4 Dec 2026)
**Question.**        what does demo 1 still do differently from the floppy path the port gives it?
**What we did.**     compared function pairs keeping constants, and read the ones that differed.
**What we learned.** six behaviour differences, listed in `re/DEMO_ANALYSIS.md`; most also hold for demo 2.
**Not certain.**     read only; some menu and drawing functions not compared.

## Step 254: dropping unused version flags (4 Dec 2026)
**Question.**        which of the engine's own version flags does anything read?
**What we did.**     removed the two CD flags nothing used and kept the floppy and demo ones. Compiled without building.
**What we learned.** nothing about the original.
**Not certain.**     not run; the demos were not tried.

## Step 260: the museum played by the autoplay harness (4 Dec 2026, no engine change)
**Question.**        does every room and exhibit of Lovecraft Museum work in the port, in all five languages?
**What we did.**     rebuilt the harness from the current engine, added the museum as a target and wrote `autoplay/routes/museum_01_tour.route`: walk to each exhibit, look, picture, wait for the narration, button, back. Turned off ScummVM's "unsupported game" box in `autoplay/test.ini`, which stalled every run.
**What we learned.** 8 rooms and 30 exhibits open and return in English, German, Italian, Spanish and French; the pictures show the right art and text. Three route failures were the route's own (long narrations, overlapping exhibit rectangles).
**Not certain.**     sound was off, so voice is unheard; the text pictured is each exhibit's first page only; menus, saving and quitting not run; nothing compared with the original running.

## Step 261: completing the crypt maze (autoplay, 4 Dec 2026)

**Question.** Can the harness get through the whole maze, with the creatures left in?

**What we did.** Worked in a private copy of the harness (another session was using the shared one), with `random_seed=1` and `enable_unsupported_game_warning=false`. Searched paths room by room from checkpoints. Joined the legs into one route and replayed it from a fresh start. Engine source not changed. Files kept in `re/autoplay/maze_wip/`.

**What we learned.**
- Spider rooms can be passed by circling them; where a second door exists, leave by it.
- 4/29 is a lights-out floor (v1128, all nine = 511). 4/31's side door opens with v1126 & 8, set in 4/34, reached through 4/32. 4/35 opens after three circuits of four floor corners.
- 4/32 has a pit that pulls Parker in. Leaving the room after touching it still leaves v1029 = 1, and 4/37 then kills him on arrival.
- 4/37: after Jonas's speech there is time to take statues 79-82 and leave; this sets v1122 = 1, and on the way back rooms collapse over the wrong doors.
- Way out: 36 35 33 31 29 28 27 23 22 21 20 19 17 15 14 13 12 10 9 0 4, then the hole in 4/4 leads through 4/49 to the cemetery (4/46).
- Leg by leg from checkpoints it reaches the cemetery with the four statues. In one unbroken run from a fresh start it passed 1093 commands and died in 4/18 (second spider room).

**Not certain.** The likely reason is that the random generator is further along in an unbroken run than after a checkpoint load, so the spiders start differently; not checked. The floppy was not tried on the maze.

## Step 262: the finale and the "The end" screen (4 Dec 2026, no engine change)
**Question.**        where is the game's ending, and how is it reached?
**What we did.**     read the CD scripts' room changes; in the autoplay build went to room 5/4 with the `goto` cheat and took pictures (`renders/the_end.png`).
**What we learned.** the ending is room 5/4 (Parker and Griffith) then room 5/3, a still "The end / Call of Cthulhu" picture whose first script only fades it in and leaves control off. Scripts lead there from 0/60 (the photographs), entered from 0/77 once story variable 1063 is 4 (it is set to 5 there); 1063 is set to 2 in 2/20, 3 in 1/82, 4 in 1/81. `goto` works. The drawn "The End" text of command 0x32 index 3 is something else: no CD or Spanish floppy scene script found using it.
**Not certain.**     the chain was read, not played; other conditions on the way not traced; the original not run; floppy ending not looked at; what keys do on the end picture not tried.

## Step 263 — The whole crypt maze from a fresh start, CD and floppy (4 Dec 2026)

**Question.** Can one route play through the maze from a new game, on both versions?

**What we did.** Added a `seed N` command to the harness (restarts the random numbers) and put `seed 1`
before each room with creatures. Searched paths through room 4/26 and ways of taking the statues in room
4/37. Added a `# nosave` line to `drive.sh`. Put these and `routes/day2_28_maze.route` in
`re/autoplay/`, updated its README and rebuilt the shared build.

**What we learned.**
- Without reseeding, creatures behave differently after a different history (the CD fresh run died in 4/18).
- A 4/26 path that suits one version can kill Parker on the other; waiting 10 ticks and then taking the
  wide path works on both.
- Room 4/37 starts a timer after the speech (sleep 450, an animation, then death). On the floppy, waiting
  for control between the four takes runs out of time; taking them one straight after another works.
- On the floppy the next conversation starts as soon as Parker is at the cemetery, so the checkpoint save
  at the end never gets an idle moment; hence `# nosave`.
- In a private copy of the harness the route passed from a fresh start on both (1314 commands each),
  ending at the cemetery with all four statues.

**Not certain.** The route has not passed from the shared folder: a `-q` check failed there because the
old checkpoints do not load in the rebuilt program, and the fresh run meant to confirm it was not made.
The paths depend on the seed and on timing, so a change to creature or walking code can break them.

## Step 264: a last code review of the engine as a ScummVM developer (11 Dec 2026, no engine change)

**Question.** Before the engine goes to other ScummVM developers, what would they object to? This time
the question is not "does it behave like the original" but "is it good ScummVM code": does it use the
facilities ScummVM already offers, can bad data make it write outside its arrays, what is duplicated,
and what is dead.

**What we did.** Read every engine file again, with the review of 3 and 4 December at hand so as not
to report the same things twice. Then let three tools look for what reading misses. The compiler was
run with many extra warnings switched on but told to stop after checking (it builds nothing). Clang's
*static analyzer* followed possible paths through each function looking for null pointers, values
read before they are set, and leaks. A short script listed every function that a header *declares*
(promises exists) but no source file *defines*. The results went into a new section of
`re/ENGINE_REVIEW.md` ("Final review", rows FR01 to FR31), next to the existing work list.

**What we learned.**
- Several places still trust numbers from game data or saved games as array positions, and some
  are new: the decompressor's tree depth check comes one step too late, scene exits can point past
  the 320-entry floor table, and some script commands pass an actor or script number straight
  through. Each can only go wrong with damaged data, which is why play-testing never shows them.
- 44 functions are declared and never written, left behind when code moved from the main engine
  class into smaller classes. The compiler does not complain about these, so only a dedicated check
  finds them.
- Some code does by hand what ScummVM already does (saving and loading a slot, managed surfaces), and
  a few uses of ScummVM work against the user (switching off *all* keyboard shortcuts while a save
  name is typed; updating the screen about a thousand times a second while waiting).
- The tools mostly agreed with reading. The analyzer also reported things that cannot actually
  happen; each was checked and set aside, with the reason written down.

**Not certain.** Nothing was run: every finding comes from reading or from the tools. The dangling
choice text (FR11) needs a choice to open while the opening caption is still shown, which was not
checked in the scripts. Fidelity to the original was not judged in this step.

## Step 265: adding the bounds checks (11 Dec 2026)

**Question.** The review (Step 264) found places where a bad number from a file makes the engine read or
write outside an array. Can we add checks without changing anything the real game does?

**What we did.** Before writing any check, we scanned every script of the CD and floppy to see which
numbers the real data actually uses: actor numbers, script numbers, variables, exit positions, text
offsets. Then added the checks. To confirm nothing changed, we ran all the port tests once before the
change and again after it, and compared their outputs case by case.

**What we learned.**
- The shipped data is not clean. One German text table ends in nonsense offsets, so a strict check at
  load time would have stopped the German version from starting. The check now happens only when a
  string is asked for.
- One script names pictures that are not in their archive. Rejecting them could break that scene, so
  the archive loader was left alone and this is an open question.
- A "before and after" comparison catches what reading cannot: one harmless-looking change (a wider
  number type) altered what a test saw.
- A false alarm cost time: the test build only recompiles a file when that file changes, not when a
  header it includes changes, so old and new pieces were mixed and crashed.

**Not certain.** Nothing was played. Whether the game ever runs the script lines that name the missing
pictures, and what the original does then, is unknown. The two drawing routines parked earlier (P005)
are still unchecked.

## Step 266: can the game ask for pictures that are not there? (11 Dec 2026, no engine change)

**Question.** Step 265 found script lines in a chapter 2 room that load pictures missing from the
archive. The engine would stop on them. Can a player get there?

**What we did.** Read the room's script: the lines only run when one *story variable* (a number the
scripts use to remember progress) has a certain value. Then looked for every script that sets it, and
followed all the ways from that moment through the rooms. Also loaded the missing pictures with the
engine itself.

**What we learned.** No. The value is set late in the game, and from then on every path is one-way:
it leads to a second copy of the same scene, which uses a picture that exists, and then to the ending.
The broken lines look like an earlier version of that scene that was left in the data. Following the
conditions on exits, not just the exits, was what settled it: on the map alone the room looks
reachable.

**Not certain.** Worked out from the scripts, not seen in play. What the original program would do if
the lines did run was not examined.

## Step 267: fixing the review findings, and keeping the review document honest (11 Dec 2026, engine changes)

**Question.** The review (Step 264) left a list of faults in how the engine talks to ScummVM. Which can be
fixed without changing how the game behaves, and does the review document say what is done?

**What we did.** Fixed six of them one at a time, each a small change with its own check: the keyboard
shortcuts while typing a save name, the pointer position on a tap, the music failing to start, the way
a song is loaded while the sound thread runs, the save and load code that ScummVM already provides,
the screen being redrawn a thousand times a second while waiting, and which sound devices and options
the launcher offers. After each, the port tests (the test programs that run the engine's own code
against the recorded behaviour of the original) were run and compared with the result from before.
Then the whole review document was read again against the code and every item got a state.

**What we learned.**
- Several things the engine did by hand were things ScummVM now does itself; the engine had been written
  before ScummVM offered them. Removing our copy was safer than keeping both.
- The test programs themselves can be wrong in ways that look like an engine change: one test pressed
  the mouse at a position no real mouse would report, and another threw an exception through ScummVM
  code that cannot carry one. Both were fixed in the test programs, not in the engine.
- A review document goes stale fast: the early sections still said "not committed" for work that had
  been committed, so the states were added as dated notes instead of rewriting the old text.

**Not certain.** None of it was played. Whether the sound options in the launcher now match what the
original offered is judged from the data files (the floppy and demos have no speech), not from a run.

## Step 268: the "no files" message of the load screen (12 Dec 2026, engine change)

**Question.** The review said the original shows a message when you open the load screen and there are no
saves. What exactly does it do, and what does the engine do?

**What we did.** Read the original's load screen again, this time the first few instructions: they scan the
save slots, and when the scan finds nothing they show message 7 in the same box the save errors use, which
waits for a key. Then, only if the screen was opened from the title, the original loads its starting state.
Compared that with the engine, which skipped the message and, outside the title screen, showed an empty list.

**What we learned.** The engine needed three lines: show the message, wait for a key, and then either start
the new game (title) or close the screen. The test programs only check what the screen returns, not what is
drawn, so they could not catch the missing message; reading the original's code could.

**Not certain.** The message was not looked at on screen. The floppy's load screen is documented as showing
the same message, but its box was not checked to wait for a key as the CD's does.

## Step 269: a second look at the engine for newer ScummVM facilities (12 Dec 2026, no engine change)

**Question.** After two days of fixes, is there anything left that newer ScummVM facilities would do
better, or that the first review missed?

**What we did.** Read most of the engine again as it now stands, looking at each place where it does by
hand something ScummVM may offer, and checked each candidate against ScummVM's own code before writing it
down.

**What we learned.** A few real items, listed in the review document. The two that matter to a player: the
character's mouth can fall out of step with the voice after ScummVM's menu, because the engine times it by
the clock and not by how much sound has played; and a gamepad has no default buttons. The second look also
caught a wrong entry of our own: a global-state item had been marked done although one file still had it.

**Not certain.** Found by reading only. The lip-sync effect was not seen in a running game, and some large
files were read only where a search pointed.

## Step 270: replaying the game on the floppy and the German CD (12 Dec 2026, no engine change)

**Question.** Does the current engine still play through the recorded route, and does it also do so in a
CD language whose story had not been tried?

**What we did.** Built a fresh, separate copy of the test build from the current engine and played the
whole recorded route from a new game, on the Spanish floppy and on the German CD (picked at random from
German, French and Italian). A "route" is a written list of player actions with checks on what the game
holds afterwards. Then ran the museum tour in German.

**What we learned.** All three runs passed. The same route, written while playing the English CD, worked
in German without changes.

**Not certain.** The route ends after the crypt maze, not at the end of the game. It skips spoken lines and
does not compare pictures or sound, so wrong text or voice would not be noticed. The French and Italian
story was not run.

## Step 271: the talking mouth now follows the voice, not the clock (12 Dec 2026)

**Question.** The second review found that the portrait's mouth is timed by the computer's clock. Can it
be timed by the voice itself?

**What we did.** ScummVM's mixer (the part that plays sounds) can say how much of a sound it has played so
far. The engine now asks that, where before it noted the time the voice started and subtracted. Then we
extended the lip-sync test: a portrait on screen, the voice really being played by a stand-in mixer, and in
half of the runs the sound paused half way, as ScummVM's menu does. As a check on the test, we gave it a
deliberately wrong copy of the engine that still uses the clock.

**What we learned.** The new engine agrees in every case, and the wrong copy fails when there is a pause.
The first version of the test was fooled twice: the stand-in mixer only advances when told to, and left to
itself it runs about twice as fast as the test's clock. A test that passes because nothing is playing looks
the same as one that passes because the code is right.

**Not certain.** Not watched or listened to in a running game. The original has no such menu, so there is
nothing to compare the pause against; the rule for where the mouth closes is unchanged.

## Step 272: replaying the game on the English floppy (12 Dec 2026, no engine change)

**Question.** We had only played the CD and the Spanish floppy. The English floppy disks were now at hand
as disk images (byte-for-byte copies of the five disks). Does the engine play them?

**What we did.** We copied the files out of the images into a new folder and built a scratch copy of the
replay tool with today's engine. ScummVM did not recognise the folder: it identifies a game by a
checksum (a short fingerprint) of a few files, and this release differs from the English floppy it
already knew. We added its fingerprint to the scratch copy only. The first replay then failed at the town
hall, where the route checks that a game variable has the expected value. A script variable is a numbered
box in which the game remembers what has happened. We compared the room scripts of the CD and these disks
line by line and found that this release uses other numbers for the same boxes. We translated the
numbers in the routes' checks and ran everything again from the start.

**What we learned.** With the checks translated, the whole route passes on the English floppy, from the
arrival to the end of the crypt maze. Every variable the routes check matched exactly one floppy number,
and item numbers are the same. So the failure came from the test, not from the engine. It also shows that
a saved game or a cheat that names a variable by number cannot be carried between these releases.

**Not certain.** As before, speech and text are skipped, so lines are not checked, and nothing after the
maze is covered. We did not compare these disks with the Spanish floppy's numbering, or run the original
program. The fingerprint still has to be added to the engine itself (row F044 of `FLOPPY_WORKLIST.md`).

*Added later the same day (12 Dec 2026):* the fingerprint of this release is now in the engine's list of
known releases, not yet committed. ScummVM built with it recognises the English and Spanish floppy
folders and all five CD languages.

*Second note (12 Dec 2026):* the older English floppy fingerprint, which came from the earlier engine and
for which we have no files to check, was removed at the user's request. Only the release on these disks
is now recognised as the English floppy.

## Step 273: point and click brought up to the current engine (12 Dec 2026, engine change)

**Question.** The optional "point and click" prototype (Step 106) was parked on an old line of the engine. Can it
run on today's engine?

**What we did.** Made a new branch, `point-and-click-v2`, from the current engine and applied the two old changes on
top. Where both had touched the same lines, we kept today's code and added the click handling to it. Then built it and
started the game with the option on, with no window on screen.

**What we learned.** The engine had moved on in ways that mattered: loading and restarting now go through one shared
step (the click state is cleared there), and several engine values became private (the click code was given access).
The option stays off by default and is offered only for the CD game and the Museum, not the floppy or the demos.

**Not certain.** Nothing was clicked: the start test only shows that the game runs for a few seconds. The old limits
remain (no route finding, no characters or script zones). The port tests and the recorded route were not rerun.
The change is staged, not committed.

## Step 273: replaying the game on the Spanish floppy and the French CD (12 Dec 2026, no engine change)

**Question.** After today's last changes, does the whole recorded route still play on the floppy? And does it
play in French, a CD language whose story had not been tried?

**What we did.** Built a new scratch copy of the replay tool from the current engine and played the route
from a new game on both, side by side. The tool no longer fitted the engine: it adds a few lines to the
engine's files, and the lines around them had moved since include lines were sorted; it also reads parts of
the engine that have since been closed to outside code. We redid the added lines and opened that access in
the scratch copy only, and saved the updated patch with the tool.

**What we learned.** Both runs passed every check, up to the end of the crypt maze. The French run showed
French item names and speech text. The floppy run also printed the same warning about the mouse pointer
thousands of times: the engine asks for a pointer picture on every game step, the floppy release has none,
and the engine says so each time. It does no harm to play but fills the log.

**Not certain.** As before, spoken lines are skipped and pictures and sound are not compared. There are no
French floppy files here, so the French floppy was not tried.

*Added later the same day (12 Dec 2026):* the warning was removed; the engine now just does nothing there on the floppy. A short floppy replay passed with no such warnings. Not committed.

## Step 274: point and click shows what a click will do (12 Dec 2026, engine change)

**Question.** Can the cursor say what is under the mouse (look, talk, stand here, take, leave), and can one click
walk there and do it?

**What we did.** First checked every room script: the game only asks "is the hero in this rectangle?" (a
*zone*), and every look and talk zone is asked about even when nothing has been pressed. So the engine can collect
the zones while the scripts run. One function now decides both the cursor and the click. The cursor pictures are
the game's own: the eye, face and hand of the verb bar, the little walking figure of the map, and the word EXIT.
Tried in a throwaway copy of the engine with a hook that moves the mouse and saves pictures.

**What we learned.** Look, talk, take, stand-here and exit clicks all did their job in the rooms tried. Three things
needed a decision: a few rooms have a zone as large as the screen, which would leave nowhere to just walk, so those
only work with a chosen verb; where someone can be both talked to and looked at, talking wins; and a walk that
gets nowhere is now given up after about two seconds. One dead end: the test hook counted program loops as game
ticks, which made walking look far too slow; once counted properly, the old walk time limit was enough.

**Not certain.** Only a few rooms were tried, entered by jumping straight into them. Zones are places on the floor,
not outlines of objects, so the icon appears where the hero must stand. The quick waiting zones have no icon. The
floppy and demos do not have the option. The change is staged, not committed.

## Step 275: a path search for point and click (12 Dec 2026, engine change)

**Question.** A click on the trunk in the first room left the hero walking in circles. Why, and can point and
click find a better way?

**What we did.** Loaded the user's saved game and followed the walk step by step. Then read how the game walks: it
heads straight for a spot and, when it bumps into something, steps round it on a side picked by chance. The
obstacles of a room are simple rectangles under a single floor line, so every spot the hero can stand on can be
searched at once (a *path search*). Point and click now picks a free spot that does what the click asked and feeds
the game's own walking straight legs to it. The game's walking itself is unchanged. To compare, we walked the same
200 random trips in 20 rooms with both.

**What we learned.** The click on the trunk asked for a spot *inside* the trunk's obstacle, which can never be
reached; the hero passed places from which the look would have worked, but the old code only checked at the end of
a walk. Of the trips no room script interrupted, the game's walking failed on about one in thirty; the search on
none. Dead end: the first comparison showed many failures that were the test's own fault (a script's text from an
earlier trip cancelled the later ones), so those trips were rerun one at a time.

**Not certain.** Random free spots are easier than real clicks on objects. Moving characters were only met by
chance. Only CD rooms from a jumped-to state were tried. The change is staged, not committed.

## Step 276: the talk icon on people (12 Dec 2026, engine change)

**Question.** Why does the talk icon not appear on characters?

**What we did.** Counted the two ways a room script can notice "talk": *stand in this rectangle and talk*, and
*talk while near this character*. Point and click only knew the first. The engine now also collects the characters
the scripts are asking about, notes which part of the screen each one covers as it is drawn, and on a click walks
within range and talks.

**What we learned.** The second kind is about as common as the first, so most people were being missed. The scripts
only ask once the story has reached that point, so a room entered by jumping has nobody ready: for the test we set
the story value one scene needs, then saw the face icon, the walk and the conversation.

**Not certain.** One character in one room was tried. A character the story is not ready to let you talk to shows
no icon, even though you can see them. The change is staged, not committed.

## Step 277: choosing among what a spot offers (12 Dec 2026, engine change)

**Question.** Talking should come before looking, and a right click should only go through what the spot under the
mouse can really do. Can the debug view also show the characters?

**What we did.** Each point now yields a list: take, talk, leave, look, stand here, in that order, and a right
click steps through it. Where there is nothing, it does nothing; we also stopped a right click counting as the
game's action button. The character outlines are kept by the room itself, so the `zones` console command can
draw them without point and click.

**What we learned.** The woman at the gate is only "talkable" while her first meeting is pending; her room's
scripts stop asking afterwards, so then there is nothing to talk to. The outlines show that doors, a gate and the
coach are animated objects to the game, the same kind of thing as people.

**Not certain.** Which of the two states the reported case was in: no saved game of it. Using an item cannot be
known in advance, so it is offered on any spot but an exit while one is held. The change is staged, not committed.

## Step 278: no way found from the top of the floor (12 Dec 2026, engine change)

**Question.** In a saved game on the square, clicking the woman on the bench or the spot in front of her did
nothing. Why?

**What we did.** Loaded the save and printed the room's floor line, obstacles and the hero's position.

**What we learned.** The hero stood exactly on the floor's upper line, where entering a room can leave them. That
counts as outside the floor, yet the game still lets the hero walk *down* from there. Our search demanded that every
step be on the floor, so it could not take the first one, and concluded nothing could be reached. It now allows the
same downward steps the game does. With that, the talk and the look both happened.

**Not certain.** The earlier random walks all started well inside the floor, which is why they never showed this.
Being stuck against an obstacle in a similar way was not tried. The change is staged, not committed.

## Step 279: right click not closing speech (12 Dec 2026, engine change)

**Question.** With point and click, a right click sometimes does not dismiss spoken text. Why?

**What we did.** Drove one conversation from the user's save with right clicks of two kinds: held for a moment, and
pressed and released at once.

**What we learned.** The game asks "is the button down *now*?" (*polling*). A click that starts and ends between two
looks is never seen: all the fast ones were ignored. With point and click we also remember that a click happened and
use that. Separately, an earlier change had stopped the right button counting as the game's action button
everywhere; now it only stops while the hero is free to walk.

**Not certain.** The report said it stayed stuck until Escape was pressed; we could not reproduce that part. The
choice menu never takes a right click, as in the original. The change is staged, not committed.

## Step 280: walking past a door that opens by itself (12 Dec 2026, engine change)

**Question.** In a saved hallway, clicking something to look at on the far left took the hero out of the room. Why?

**What we did.** Traced the walk and read the room's script.

**What we learned.** Not every door is an *exit* in the room's table. Here a script waits for the hero to step into a
small area in front of the door and then walks them through. Our path cut across it. The search now treats such
areas, and the "is the hero here?" areas, as a very long way round: it goes through one only if there is no other
way, or if the click itself asks for it. We chose this over switching scripts off during a walk, which would change
what the game does. The debug view draws the waiting areas in magenta.

**Not certain.** Only this room was tried. The change is staged, not committed.

## Step 281: stuck against the side of the screen (12 Dec 2026, engine change)

**Question.** In a saved game, clicking the rope ladder did nothing. Why?

**What we did.** Loaded the save and printed where the hero stood.

**What we learned.** The same trap as with the floor line, on another side: entering the room had left the hero almost
touching the left edge of the screen, which our search counted as off the floor, so it could not take a step. The
game checks each direction on its own, so the search now does the same when the hero starts in such a spot. If it
still finds no step, it lets the game's own walking try. Afterwards the ladder was picked up and the room's own
pick-up scene played.

**Not certain.** Starting stuck against an obstacle or a character has not been seen. The change is staged, not
committed.

## Step 282: an inventory item in the hand (12 Dec 2026, engine change)

**Question.** Can an item be picked in the inventory, follow the mouse, and be used on something in the room?

**What we did.** Read how the game uses an item: it only marks the item "in use", and each room's scripts look for
that mark, usually together with where the hero is. So with point and click, clicking an item in the inventory now
takes it in hand; a click on a spot walks there and sets the mark; a right click puts it away. The cursor is the
item's own picture, gaining the arrow over a spot where it can be tried. We tried the telegram at the trunk and the
rope ladder at the well.

**What we learned.** Both worked, and the scripts reacted as they do to the key. A spot here is where the hero
stands: at the well the area is the ground in front of it, not the well's drawing. The notebook is still read at
once. A first attempt stopped the game on an impossible rectangle in our own cursor code.

**Not certain.** The game does not say in advance which spots accept which item. The well scene was tried from a
made-up saved game: we jumped there and put the ladder in the bag. The change is staged, not committed.

## Step 283: walking on the spot, and the bag on the hero (12 Dec 2026, engine change)

**Question.** After walking to the trunk the hero sometimes kept making walking steps. Why? And can clicking the
hero open the inventory?

**What we did.** Logged the hero's state tick by tick at the moment of arrival.

**What we learned.** Ending a walk only *asks* for the standing pose; the next animation update applies it. Our
click made the room's script turn the hero toward the trunk before that update. A turn to the direction already
faced cancels the request, so the walking cycle stayed. Point and click now waits one tick for the pose before
asking to look, talk or use. (A first guess, about our walking in legs, was wrong.) The hero is now a spot of his
own: hovering shows the verb bar's inventory picture, clicking opens the inventory.

**Not certain.** Whether the original can show the same stuck steps when a key is released just as a script turns
the hero was not checked. The change is staged, not committed.

## Which sound hardware the original supports (13 Dec 2026)

**Question.** Is AdLib the only music option, or did the game also support MT-32, General MIDI, Gravis
Ultrasound or the PC speaker?

**What we did.** Listed the driver programs shipped with the CD game, read the identification text inside each,
and searched the programs of both releases for sound hardware names.

**What we learned.** Music has one driver only, for AdLib. No MIDI, MT-32 or Ultrasound driver or name turned up.
The other drivers play digital samples: PC speaker, Sound Blaster variants, Sound Master, Voice Master, Disney
Sound Source and simple printer-port converters. The program also holds a list of card names, including Tandy.
Details are in `re/contracts/sound.md`.

**Not certain.** The floppy's setup program is packed, so only its visible text was searched. We found no code
that reads the card-name list, and no Tandy driver among the CD files.

## Step 284: the exit sign that fell off the screen (13 Dec 2026, engine change)

**Question.** The marks at the bottom of a room show a way out. Why did no exit cursor appear over them?

**What we did.** Hovered over the marks in a saved game and captured the cursor picture the engine built. Then
looked at every picture in the game's icon, cursor and inventory files on one numbered sheet, to choose a clearer
one for "inventory".

**What we learned.** The exit cursor had been chosen all along. Its word hangs below the arrow, so at the bottom
of the screen it was cut off. The picture now goes above the arrow near the bottom, and left of it near the right
edge. The clickable area of a bottom way out also covers the whole two-pixel mark. The walking figure means a
spot the room's script watches for the hero to step into. The game has no bag picture; the verb bar's fifth
button is only a carved panel.

**Not certain.** The inventory picture is not changed yet. Normal play was not tried.

## Step 285: a satchel of our own (13 Dec 2026, engine change)

**Question.** What picture should stand for "inventory", when the game has none?

**What we did.** Looked through the game's pictures and through the cursors built into other ScummVM engines,
then drew a small satchel and put it in as the cursor shown over the hero.

**What we learned.** Neither source has a bag. Our own drawing uses whichever colours of the current room are
closest to the ones we wanted, so it needs no new palette entries. It is our addition, not part of the original,
and appears only with point and click switched on.

**Not certain.** Checked in one room; a room with a very different palette could tint it oddly.

## Step 286: drawing a matching set of cursors (13 Dec 2026, mock-ups only)

**Question.** Can the other cursor pictures be redrawn to match the satchel?

**What we did.** Drew new pictures outside the engine and placed them over two rooms. The first eye and hand were
typed pixel by pixel and looked crude. The second pair was built from smooth shapes, shrunk to cursor size with a
few shades and given an outline.

**What we learned.** Shading and curves make far more difference than size. The walking figure stays the game's
own.

**Not certain.** Nothing here is in the engine yet.

## Step 287: the whole cursor set is drawn by us now (13 December 2026)

**Question.** Can the pictures beside the point-and-click arrow look like one family?

**What we did.** After the satchel we drew more pictures as mock-ups and put them over real rooms at game size, so they could be judged as they would be seen. The first eye and hand were too crude. The hand was redrawn in the pose of the game's own hand picture, and two eyes were offered; the user chose the first. The talk bubble, the hand, the eye, the exit door and the satchel then went into the port as rows of letters, one letter per colour. Each colour becomes the nearest one in the room's palette (its list of 256 colours). The walking figure is still the game's own picture. The old verb-bar cut-outs and the "EXIT" word are no longer used.

**What we learned.** A picture that looks fine enlarged can turn to mud at its real size, so both sizes are worth looking at before choosing. In a test copy of the game each of the six cursors was captured over a room and showed in its intended colours.

**Not certain.** Each was checked in one or two rooms only; a room with a very different palette might shift a colour. No ordinary play-testing yet. This is our own optional feature, not something the original had.

## Step 288: a click from a doorway that went nowhere (13 December 2026)

**Question.** In a saved game in front of a house, clicking the street to look at it left the character standing still. Why?

**What we did.** Loaded the save in a test copy, clicked several points, and printed the route the planner chose and what the walking code ran into.

**What we learned.** The route was "go left, then down". The character stood in the doorway, where the top edge of the floor steps down by a pixel. The planner looks for routes on a grid of every second pixel, but the character can stop on any pixel. The pixel in between was blocked, so the first step failed, the planner made the same plan again, and after a few tries it gave up. The planner now also checks the floor's edge on the in-between pixel, so here it goes down first and then left. The character walks to the house's name plate and comments on it.

**Not certain.** The same in-between pixel is not checked against obstacles and other characters: doing that as well left one test room with no routes at all from an artificial starting spot. Reachable places were compared before and after in thirteen rooms, from one starting point each.

## Step 289: is one branch in the collision code ever used? (13 December 2026, question only, engine untouched)

**Question.** An old comment in `comet` says that one branch, for when a character bumps into the player, never runs in the CD version. Is that true?

**What we did.** The branch only runs when a certain value on the character equals a particular number. We read the original branch again, searched the program for every instruction that stores into that value, and looked at what the starting saved game puts there. A search like this is useful because "I never saw it happen" is weak, while "nothing can put that number there" is much stronger.

**What we learned.** The original has the same branch. The program only ever stores two other numbers, and the starting state holds zero, so the branch is dead code on the CD. We also found an old mistake in our notes: what we had called a sound inside the branch actually takes life away from the player.

**Not certain.** A write that works out its target address while running would escape the search. The floppy version was not checked. Why the branch exists (another game, or a cut feature) is unknown.

## Step 290: a frame number past the end of its animation (13 December 2026, question only, engine untouched)

**Question.** `comet` resets the frame number to zero when it has run past the end of the animation, and its comment says this was seen after the ritual, cause unknown. What does the original do?

**What we did.** Read the original routine that advances animations, the speech routine that saves and restores a character's animation, and the script command that freezes a character on one frame. Then listed every use of that command in the CD scripts, because a strange argument there would have explained the problem.

**What we learned.** The original does not check before reading. It reads whatever lies past the end, steps, sees that it is past the end and goes back to zero, so the mistake passes unnoticed. That is a general lesson: old programs often survive bad values that a modern engine stops on. `comet`'s rescue lands one frame later than the original would. The freeze command also sets the stored frame count to zero in the original, which the reference copy of `comet` does not do. Its arguments in the scripts are all ordinary, so it is not by itself the cause.

**Not certain.** The cause after the ritual was not reproduced. One guess is that the character's picture set changes while an old frame number is kept, but that is untested. Only the reference copy of `comet` was read, not the port.

## Step 291: the ritual's bad frame number, traced (13 December 2026, engine untouched)

**Question.** Why is the hero's frame number past the end of the animation after the ritual?

**What we did.** Built a private copy of the port with a log line at the rescue, and let the automatic player run from the start through the ritual. When the line appeared we ran it again, logging every change to the hero's animation in that room, and then read the room's script and the original command it uses. A first build failed because the copy brought along compiled files from the real checkout; removing them fixed it.

**What we learned.** The ritual dresses the hero in a second set of pictures, plays a long animation from it, waits for the last frame and switches back to the normal set. Switching the set does not restart the animation, so the last frame number of the long one is now applied to a short walking one. The original command does the same thing; the original simply reads past the end and wraps to the first frame in the same step. So this is not a porting mistake. The guess in Step 290 was right about the picture set; the speech code played no part.

**Not certain.** What the original reads past the end was not checked against the picture file, and it was not watched running. Only this route was traced.

**Step 291, added later the same day.** The guard in the port was changed to go to the first frame and stop there, with a comment giving the reason, and the ritual replayed to the end. We then saved every frame of the ritual room: the hero is the large figure in the foreground, who has already walked off the screen when the picture set is switched, so nothing visible changes at that moment. The sequence is kept in `captures/ritual_switch.png`. These are pictures of the port, not of the original.

## Step 292: the second rescue, for an animation number that does not exist (13 December 2026, question only, engine untouched)

**Question.** `comet` also resets a character when its animation *number* is past the last one the picture set has. Does that ever happen?

**What we did.** Put a log line on both such checks in a private copy and let the automatic player run its longest route, to the end of the crypt maze. Then read the script of the room where a line appeared.

**What we learned.** It happens once on that route, when the hero picks up the statue of the old man. It is the same pattern as the ritual: the script dresses the hero in a special set, plays its animations up to number 28, and switches back to the normal set, which stops at 25. This time nothing restarts the animation, so the rescue is what puts a sensible picture back. The original has no such check and would look up an entry that is not there.

**Not certain.** What the original shows on screen at that moment is unknown: it depends on the bytes that follow the table. Only one route was played; other places may do the same.

## Step 293: who gets switched off on entering a room (13 December 2026, question only, engine untouched)

**Question.** A note in `comet` says that the hero's life is left alone when the other characters' lives are reset. Is that how the original does it?

**What we did.** Read the original's routine that prepares a room's scripts, and the small routine it calls to clear the characters.

**What we learned.** It matches: the original starts its loop at the second character, so the hero is skipped. The value cleared is both a character's life and the sign that they exist, so the reset removes the previous room's people. It is skipped when a saved game is being restored, as in the port. Our own name for the original routine calls the value "busy", which is misleading.

**Not certain.** Read from the program's instructions only, not watched running.

## Step 294: a third kind of picture set that nothing uses (13 December 2026, question only, engine untouched)

**Question.** `comet` has a commented-out third case where it picks a built-in picture set. Does the original have one?

**What we did.** Read the original routine that hands out the built-in sets, searched the program for anything that fills the third one, and listed which kind the CD scripts ask for.

**What we learned.** The original does have a third case. Nothing in the program ever fills the buffer it points to, so asking for it would get an empty pointer. The scripts only ever ask for the first kind. Leaving the case out of the port loses nothing on the CD. This is the usual look of a feature that was planned or used by another game on the same code, but we have no evidence which.

**Not certain.** The search would miss a write whose target address is computed while running. The floppy version was not checked.

## Step 295: tracing the doubtful comments (13 December 2026, question only, engine untouched)

**Question.** The port still has comments that guess ("maybe", "check the floppy", "is this needed?"). Which of them can be answered?

**What we did.** For each one, looked for the cheapest evidence that settles it: the original routine, a count of how often the game's scripts use a command, or a scan of every animation file in the CD and floppy data.

**What we learned.** Most are now answered. Two drawing commands the port doubts never occur, and the extra data section of the animation files is empty everywhere. Two screen effects the port left as notes (sparks, and a patch of TV-like noise) exist in the original, but no script of either version ever switches them on. The port's "beams" are the original's lightning. The extra screen copy after a cutscene is what the original does too. One comment that shows a different "original" condition for a key is right about the original: the port's code differs from it. Reading the data was quicker and firmer than reading code for the "is it ever used?" questions.

**Not certain.** "Never used" here means the game's data never asks for it; the floppy program itself was not searched for other ways of starting the effects. The music driver's doubts were not looked at. Guesses about another game (Eternam) cannot be checked with what we have.

## Step 296: can the scaled-drawing gap ever show? (13 December 2026, question only, engine untouched)

**Question.** When a shape is drawn enlarged or shrunk, the original gives any shape or picture nested inside it a mirroring setting left over from an earlier draw. The port does not copy this. Can a player ever see the difference?

**What we did.** Instead of trying to imitate the leftover, we asked whether the case exists: scanned every animation in the CD and floppy data for frames drawn scaled, and looked at what their shapes are made of.

**What we learned.** Scaled frames exist in only two animations, and their shapes are plain polygons, rectangles and dots: nothing nested and no pictures. Their frames also ask for no mirroring. So the gap cannot show with the game's data, and there is nothing to port. Checking whether a case can happen is often much cheaper than reproducing it.

**Not certain.** Only the animation files inside the packed archives were scanned.

## Step 297: the music driver's "should never happen" spots (14 December 2026, question only, engine untouched)

**Question.** The port's music code has commented-out "stop here" lines and two questioning comments. Can the game's music ever get to them?

**What we did.** A spot can only be reached if the port sends the right command or a song holds the right bytes. So we listed the commands the port sends, scanned every song of the CD, floppy and museum releases, and counted the music commands in their scripts. The original driver's command list was already known from running it.

**What we learned.** The port only ever asks "is a song playing", stops and starts. The songs never use the one setting that would reach the frequency spot, and no melodic song has a track in the two slots that have no sound operator. The original driver can also fade and loop, which the port leaves out; the only script command that would fade is never used by any release. So there is nothing to port. The useful method here: before rebuilding a missing feature, check whether the data can ask for it.

**Not certain.** The songs were scanned, not played through the port for this. The floppy program's own direct calls to its driver were not read.

## Step 298: a tool for drawing the clickable areas by hand (14 December 2026)

**Question.** The rectangles the room scripts test are places for the character to *stand*, usually on the ground in front of the thing. For point and click we would like to point at the thing itself. How much hand work is that, and can we make it easy?

**What we did.** We read every room script again and collected each rectangle that is tested for looking, talking or walking into. A *script* is the small program that runs a room. We grouped rooms that show the same background picture (the same street on two different days), and made a small local web page that shows each picture, says which line the character speaks for each rectangle, and lets us draw rectangles or polygons over the real object. The drawings are saved as data, and also written out as a source file that the engine can include later.

**What we learned.** There are a few hundred rooms but far fewer pictures that need work: about eighty have anything to mark, and roughly a hundred and fifty places are for looking or talking. The walk-into rectangles are mostly invisible triggers, so the tool hides them unless asked. The spoken line is found by reading what the script does when the test succeeds, which tells us what the rectangle is about. A few look rectangles say nothing at all.

**Not certain.** The pictures show the background and its fixed scenery only, so something that a script draws as a moving figure is missing from them. Two rooms are treated as the same picture when most of their pixels match; a detail that differs between them would need checking. The line shown is the first branch of the script, so a room that says different things later in the story may show more than one. The engine does not use the drawings yet.

## Step 299: showing what else is on each picture (14 December 2026)

**Question.** While drawing a hotspot, what must it stay clear of?

**What we did.** We added a layer to the drawing tool that shows everything else the mouse reacts to: ways out of the room, items that can be picked up, the walk-into rectangles, and the upper edge of the floor. All of it is read from the room scripts, and the floor edge is worked out the same way the game works it out from the floor's corner points.

**What we learned.** Ways out and items take priority over looking, so a drawn shape must not rely on the space they cover. A walk-into rectangle gives way to a look shape, so covering one hides its walk icon there. Most ways out are a line only a pixel thick, which the tool has to fatten to make visible.

**Not certain.** Scripts set up some items and exits only at certain points in the story, and the tool shows all of them at once. Characters are not shown, because where they stand changes while the game runs.

## Step 300: tracing the items too (14 December 2026)

**Question.** Items to pick up are also pointed at with the mouse. Can they be drawn like the other areas?

**What we did.** We added every item that any room script places to the drawing tool, with its name in English and Spanish taken from the game's text files. We also changed saving so that the page sends only what it changed, which stops a second open tab from erasing work done in the first.

**What we learned.** The game does not draw items as pictures of their own. An item is an invisible square placed over something in the scene, so the square shows where to look and the drawing goes over whatever is painted there. There are several dozen of them.

**Not certain.** Where an item is not visible in the background, because a script draws it or it is too small to see, the only guide is the square. All items are shown, including ones that appear only later in the story or are already taken.

## Step 301: making the game use the drawn shapes (14 December 2026)

**Question.** A drawn shape marks the object, but the game only reacts when the character stands in the script's own rectangle. Can one be used for pointing and the other for walking?

**What we did.** On a new branch of the engine, point and click now asks the drawings first. Where a rectangle or an item has shapes, only those respond to the mouse; a click then walks to the original rectangle or item, as before, so the scripts run exactly as they did. Anything not drawn behaves as before. The drawing tool writes the file the engine includes, so a new drawing needs only a rebuild. We tried it in a test copy with made-up shapes: pointing at a window of a house walked the character to the street below, and pointing at a shop sign picked up an item lying elsewhere.

**What we learned.** The character can stand on a shape. Clicking him opens the inventory, which comes first, so a shape over the place where he is standing cannot be clicked until he moves. We also explained why the tool shows more in some rooms than the game's own debug view: the tool lists everything a room can have at any point of the story, while the game shows only what is being tested at that moment. Several items are placed on one spot at different times, so the tool now offers that spot once.

**Not certain.** Only the made-up shapes have been tried, and no real play with drawn ones.

## Step 302: seeing the drawn shapes inside the game (14 December 2026)

**Question.** The drawing tool shows the shapes on still pictures. How can we check, while playing, that each one still belongs to the rectangle it was drawn for?

**What we did.** We added a command to the game's debug console that lists the room's drawn shapes and draws them over the picture. Each shape gets the same number and colour as the script rectangle or item it stands for, with a line joining them when they are apart. It uses the same matching as the mouse does, so what it shows is what will respond. We looked at a few rooms in a test copy.

**What we learned.** A room can have many drawn shapes of which only a few respond at a given moment, because the scripts test different rectangles at different points of the story and items come and go. The command therefore draws only those that respond now and marks the others as not active in its list.

**Not certain.** The game only remembers the rectangles its scripts have tested recently. With point and click switched off, the first use of the command shows nothing until the console has been closed and the game has run for a moment.

## Step 303: knowing where to go to try a traced room (14 December 2026)

**Question.** The tracing tool shows a picture, but how do you get to that room in the game to try it?

**What we did.** The tool now labels each picture and zone with its chapter and scene, and prints what to type in the game's debug console to jump there. The console calls a chapter a "module".

**What we learned.** A chapter has its own data and script files, and a scene is one room inside it. One picture is often shared by several scenes, so there can be several ways to reach it.

**Not certain.** Jumping does not move the story forward, so some zones may stay inactive until the right events have happened. The jump itself was not tried in the game for this change.

## Step 304: bringing old saves to the current format (14 Dec 2026)
**Question.**        can saves made before the last format change be loaded again?
**What we did.**     extended the converter and ran it on copies of the old saves; checked that each result reads to exactly its end, then loaded all of them in a temporary build without a window.
**What we learned.** only the version number and the two values added earlier differ. A failed load leaves ScummVM running behind an error box, so "still running" is no test: check against a save that must fail. Most converted saves load.
**Not certain.**     nothing was played after loading. One save stops on a missing animation file, with or without conversion, and the empty autosaves were already unusable.

## Step 305: a look zone with the wrong words (15 December 2026)
**Question.** The tracing tool showed a "look" zone in chapter 8, scene 1 whose description was a line of conversation with Miss Picott. Is the zone a mistake in the game, or is the tool misreading it?
**What we did.** Read the room's script around that zone and the room's text sets. A room can load several sets of lines and pick one depending on a game variable, as the story moves on.
**What we learned.** The zone is real: looking at that spot makes the hero remark on a small hidden passage. The tool had only ever read the first text set, so it showed lines meant for another moment of the story. It now reads every set the room can use and tags each line with the set it came from, so a zone with several possible remarks shows all of them.
**Not certain.** Which set is active depends on story progress, so when jumping to a room to test, the remark you hear may be any of those listed. The same fix could change a few other descriptions; we did not review them all.

## Step 306: trying traced shapes without rebuilding (15 December 2026)
**Question.** Every time a shape was traced, the game had to be rebuilt to try it. Can the game read the shapes from a plain file instead, at least while tracing?
**What we did.** The tracing tool now also writes the shapes as a small text file, one line per zone or item. The game reads that file when it starts, if it is in the game's "extra path" folder (a setting every ScummVM game already has), and a new console command reads it again on demand. With no setting, the game uses the shapes built into it, as before.
**What we learned.** The loop becomes: trace, save, type the command in the game's console, point and click. A start-up run with the file set did not crash; we did not check in a room that a changed shape takes effect.
**Not certain.** This is a temporary aid for tracing, not meant for the finished engine. The check that shapes read from the file are used in play is still to be done by hand.

*Note, 15 December 2026:* saving in the tool now writes only the text file; the engine's built-in header is written only when asked (running the tool with `--header`), so tracing no longer leaves changes in the engine's source.

## Step 307: tracing the doors, and starting the tracing over (15 December 2026)
**Question.** Some ways out in town hall room (chapter 0, scene 10) did not respond to the traced shapes. Can doors be traced too, and can the tracing start again from nothing?
**What we did.** Looked at which zones the game really has in that room: the two shapes traced as "walk-into" were not active, and the real way into the hall is a separate exit marker, not one of those zones. So doors are now their own kind of zone in the tool: the ways out that go through the picture (up into a door) can be traced like the others, and the game points at the shape instead of the thin marker. Ways out on the screen's edges stay as they are. The earlier tracing was copied to a backup folder, then the work was emptied. The tool also got a slider that fades the picture, and the traced fill is stronger.
**What we learned.** A zone that only exists while a script is running can be inactive when you jump to a room, which is why some traced shapes seemed dead. A way out is always there, so it is a safer thing to trace.
**Not certain.** Not yet tried in the running game: the exit shapes were only built and compiled. The built-in shapes in the engine still hold the earlier tracing until the header is regenerated.

*Note, 15 December 2026:* the first version only offered ways out that lead upward, and missed doors on the left and right sides of a picture (for example chapter 1, scene 2). Now every way out with some width is offered; only the ones along the screen's bottom edge and the thin ones on the left and right edges are left out.

*Note, 15 December 2026:* some doors are not in the room's list of ways out at all. In the town hall room a script waits for the hero to step into a rectangle and then sends the game to another scene. The tool now reads those too (and walk-into zones that end the same way) and calls them "door"; 25 were found. In the game, a traced door shows the exit icon and the hero walks into it. We tried it in a test copy with a hand-made shape for the town hall room; it was active and showed the exit icon.

## Step 308: the descriptions in chapter 1, scene 54 look wrong in the tool (15 December 2026)
**Question.** In the tracing tool, the texts next to the zones of the mayor's office (chapter 1, scene 54) do not seem to match what they point at. Why?
**What we did.** Listed what the tool shows for that room, read the room's scripts, and clicked on the desk in a test copy of the game. We also tried making the tool ignore conversation scripts that a zone only pauses and restarts; it changed nothing for this room, so we took it out again.
**What we learned.** The room uses three sets of lines, one per stage of the story, and the tool shows all three for every zone. Many lines in sets 0 and 2 are lines of another scene (a goodbye, a cry from a later scene) because the room's scripts only make sense in one set at a time; the lines that fit the objects (desk, books, binoculars) are in set 1. In the test copy the desk gave a goodbye line, because jumping into a room skips the story state that decides which set is in use.
**Not certain.** Which zone is really active in which set was not worked out, so no filter was added yet.

## Step 309: using the drawing on the table in the first bedroom (15 December 2026)
**Question.** In saved game 49 (chapter 1, scene 2) the hero turns the drawing down when it is used on the table by clicking it, and it only works from the spot below the table. Can point and click take him to the right spot?
**What we did.** Loaded the save in a test copy, listed the zones the room's scripts had registered, and read the scripts that deal with the drawing. In the original an item is used where the hero stands: the room's scripts only react when he stands inside a "stand here" zone, which is a different rectangle from the one used to look at the table.
**What we learned.** The mouse mode was walking to the look zone, so he could stop at a spot that is inside it but outside the stand-here zones; also, it avoided those zones on purpose, because stepping into them can start things. For an item it now prefers a spot inside a stand-here zone that overlaps the look zone, and does not count those as accidents.
**Not certain.** The result of using the drawing (a scene change, or a refusal) was not seen in the test copy; the hero reached the spot and the use was passed to the game, but the story state needed for the scene to play was not worked out. The change is in the working tree only, not committed.

## Step 310: a traced stand-here zone comes first when an item is used (15 December 2026)
**Question.** If the user traces the stand-here zone (the yellow "walk" kind in the tool) under the table, should that be what an item is used on, instead of the look area drawn over the table?
**What we did.** Made the engine, when an item is held and the cursor is over a traced stand-here shape, use that zone as the target before any look area. Without such a shape it falls back to the overlap rule of Step 309. Tried it in the test copy with a made-up shape for the first bedroom.
**What we learned.** With the shape, the hero walks into the stand-here zone (a different spot than before) and the use is passed to the game; the test copy still shows no result for the drawing because of the story state, as in Step 309.
**Not certain.** The shape used in the test was made up for the test and removed again; the user's real `hotspots.txt` has no stand-here shape for that room yet.

*Note, 15 December 2026 (to Step 309):* the automatic fallback of Step 309 (steering the hero into any stand-here zone that overlaps the clicked one) was taken out again. It could not tell an item zone from a door or trigger zone, so it risked walking the hero into one. Only the rule of Step 310 stays: a stand-here zone the user traced is what an item is used on.

*Note, 15 December 2026 (to Step 310):* the stand-here zone the drawing needs in the first bedroom is listed in the tool as a "door", not a "walk" zone, because its script goes on to another scene. So the rule of Step 310 now also takes a traced door shape as the place to use a held item. Tried in the test copy with a made-up door shape: the hero walked round the room into the zone and the use was passed to the game.

## Step 311: the bat on the fighting men, and a tool that was hard to read (15 December 2026)
**Question.** In the fight outside the Dead Horse Inn (save 050) the bat is rejected when used on the picture of the men, and only works when used on the stand-here zone below them. Do we need a new kind of hotspot for such zones?
**What we did.** Loaded the save in the test copy and listed the zones the scene has at that moment: only the stand-here zone along the bottom edge. Then traced a made-up walk shape over the men, held the bat and clicked on the men.
**What we learned.** No new kind is needed. A traced shape of the "walk" kind over the men is already what the engine uses for a held item (Step 310): the hero walked into the stand-here zone and the fight scene played ("¡Lo sentirás! ¿No, BEN?"). The user only has to trace that walk zone over the men in the tool. The made-up shape was removed.
**Not certain.** Which exact area the user wants to trace; and why the extra path of a game entry does not stay set. A likely cause is in ScummVM itself: a development build run from the source folder fills in a default extra path that wins over the one saved for a game. This was read in the code and not tried in the launcher.

*Note, 15 December 2026 (to the tracing tool):* its overlay was made quieter, because the user could not tell the boxes apart: names of other zones show only under the mouse, other zones' walk-into boxes are hidden unless asked for, and the shading is lighter. Only checked that the page loads.

## Step 312: a double click on a way out leaves at once (15 December 2026)
**Question.** Walking to a way out takes a while; can a second quick click on it skip the walk?
**What we did.** Read how the mouse mode leaves a room: it walks the hero to a spot at the edge and then keeps pushing in that direction until the game changes the room. Made a second click (within 0.4 seconds, in nearly the same place) on the way out being walked to put the hero straight on that spot, so the push starts at once. Tried it in the test copy on the inn's bottom exit: after twelve frames a single click had the hero still walking in the first room, a double click had already changed the room.
**What we learned.** Nothing in the game's own rules is touched: the room still changes the way it does after a normal walk, only the walking is skipped. Scripted triggers lying on the way are skipped too, which is what a skip means.
**Not certain.** Whether the new room always sets the hero up as well after a jump as after a walk; only one exit was tried. The change is in the working tree, not committed, and only acts with Point and click on.

## Step 313: no way down the storeroom ladder with the mouse (15 December 2026)
**Question.** In the pharmacy's back room, once Parker has climbed the ladder to the high shelf, a click does nothing and he cannot get down. Why?
**What we did.** Read the room's script (from the notes in the autoplay folder): while Parker is on the ladder it keeps checking whether the down arrow is held, and climbs down when it is. In the original the mouse can stand in for the arrows (hold the button below him), but the point and click mode switched that off and only plans walks. Reproduced it in the test copy by setting the story variables the room needs, climbing, and clicking below him: nothing happened. Then made a click on the floor or air, while a script holds Parker in a pose and he is not walking, press the arrow of the click's direction for a few ticks.
**What we learned.** Clicking below him on the ladder now makes him climb down, and the next click walks as usual; clicking a bottle on the high shelf still picks it up. Item and character clicks, and clicks with an item in hand, are left as they were.
**Not certain.** Only this ladder was tried. Other scripted poses that wait for an arrow would now react to clicks the same way, which is what the original's mouse did, but none was checked. Only active with Point and click on; not committed.

## Step 314: the Necronomicon on the table, where the stand-here zone only exists during the use (15 December 2026)
**Question.** In save 058 (the study at the town hall) the user traced a stand-here shape for using the Necronomicon on the table, but clicking it did nothing. Why?
**What we did.** Loaded the save in the test copy and listed the zones the room has. Only the three book look areas were there; the stand-here zone below the table was missing. Then read the room's script: the check for where Parker stands is inside a branch that only runs once the item is already being used, so the zone is announced to the engine only at that moment, never before. The engine looked for the traced shape among the zones announced so far, so it found nothing.
**What we learned.** When an item is held and the cursor is over a traced stand-here (walk or door) shape, the engine now also takes the shape's own rectangle from the traced data, even if the script has not announced the zone yet. Tried with the user's traced shape: the hero walked to the spot below the table, the item was used there, the zone appeared in the list, and the game answered with a line of its own.
**Not certain.** The answer seen ("I'll put it back in its place") comes from the story state of the save; whether it is the one the player is meant to get was not checked. Other rooms with the same pattern should now work but were not tried. Only active with Point and click on; not committed.

## Step 315: the mask missing from the tracing tool's cavern pictures (16 December 2026)
**Question.** The cavern rooms with a skull to pick up and a mask on the wall seemed to be missing from the hotspot tool.
**What we did.** Found the two rooms in the tool's list: they are there, grouped with the other cavern rooms that look alike, each with its own picture. Loaded them in the test copy and compared with the tool's pictures.
**What we learned.** The mask is not part of the room's picture: the room's script draws it as a character-like object. The tool only builds the background and fixed scenery, so the two rooms looked like any empty cavern. The tool now uses a saved picture of a room, when there is one, instead of the one it builds; for these two rooms the mask was cut from the running game and pasted onto the tool's picture. The saved pictures are game art and are kept out of version control.
**Not certain.** Other rooms may have things drawn by script that the tool leaves out too; only these two were looked at.

## Step 316. Copying a shape inside the tracing tool

**Question.** One object in a room often needs the same area twice, for example once to look at it and once as the place to use something. Drawing it twice is wasted work.

**What we did.** Each traced zone in the tool's right-hand list now has a "copy from" button that adds its shapes to the selected zone. Pointing at the row outlines those shapes on the picture first. We tried it in the built-in browser with saving switched off, so no tracing was changed.

**What we learned.** The list only holds the zones of the rooms that share the picture, so that is what can be copied from.

**Not certain.** Saving after a copy uses the same path as drawing, but this trial did not write anything to disk.

## Step 317: what in the game's data does nothing? (17 December 2026)
**Question.** Are there pictures, animations, sounds, songs, spoken lines or items in the data files that the game never uses, and does the engine have mistakes on the data side?
**What we did.** A game like this is mostly data, and the scene scripts are the only thing that asks for it: "show this background", "play this sound", "say this line". So we read every script of both releases with the script reader built earlier, wrote down every resource each command names, and compared that list with what the archives hold. Whatever is left over is a candidate for unused. Because some data is loaded by the program itself (the sliding puzzle, the constellation sheet, the diary voice), we checked those loads too, so they were not reported by mistake. Then we looked at how the engine loads data that is missing. One try went wrong: our first attempt did not count the portrait that dialogue commands load, which made a dozen sprites look unused; counting it fixed that. The text lines were harder, because each scene picks its text table from a story variable, so we counted a line as used if any table could reach it.
**What we learned.** A small, believable amount of cut content: a handful of sprites, one background picture, nine sound samples, four songs, six spoken lines in the first area, three in a photo-plate shop exchange, six in the doctor scene, and five items (tripod, developed plate, three arrows). The tripod line, the tripod item and a diary remark about a forgotten tripod fit together: a scene that was cut. On the engine side one latent problem: an epilogue-dependent branch in one room asks for two sprites that the archive does not contain; the engine would stop with an error where the original just read whatever lay there. Details and the full lists: `re/DATA_USAGE_AUDIT.md`.
**Not certain.** This is static: nothing was watched in the running original. "Unused" means no script names it; code outside the scripts could still load a few. Actor animation lists and the item-on-hotspot answers were not audited, and the exact text table per story day needs a path-sensitive run. The engine was not changed.

## Step 318: do the characters' animations and the objects' uses all get played?
**Question.** After finding unused pictures and sounds: does any script ask a character for an animation it does not have, which animations does nobody ever ask for, and which objects can be picked up but never used?
**What we did.** We read every script again, this time following each character: which picture set (sprite) it was given and which animation number it was then told to play, and compared that with how many animations the sprite really holds. A first attempt reported dozens of impossible requests; they were all our own mistake (we assumed a character kept a sprite loaded in a different branch of the script), so we made the reader stop assuming across branches. For objects we followed the variable that says whether an item is owned, being used or gone. We also pulled the unused material of the previous step out into a folder you can open: pictures drawn as sheets, sounds as WAV files, spoken lines with their text.
**What we learned.** No script asks for an animation that is missing, in either release. About a third of the characters have animations nobody asks for, but the game's own code chooses standing, walking and talking, so those are only candidates; the hero's 34-animation set has three that never play. A dozen objects can be obtained and never get a reaction when used; some are handled by the program itself (the notebook, the lens), so this is a list to check. The unused background turned out to be a plain colour gradient, probably a fade effect. Details: `re/DATA_USAGE_AUDIT.md` section 3.
**Not certain.** Which object works on which spot was not audited, and whether the program plays the unasked animations needs a log from the running original.

## Step 319: which object works on which spot, and what are the "verb rows"?
**Question.** When the player uses an object on a place, which answers do the scripts hold, and what is command 0x43, which our notes called a verb row?
**What we did.** We found how the game records "this object is being used" (a variable set to 2), then listed every script test for it together with the area the player must stand in and what the success branch does. For 0x43 we went back to the machine code instead of trusting the old name: we read what it stores and what the per-frame routine does with it.
**What we learned.** Most objects have an answer, and every answer does something visible. Command 0x43 is not about verbs at all: it draws a lightning bolt for one frame, and the only place that uses it is the gem room near the end. Our notes had it mislabelled for a long time; the engine already treats it correctly. A handful of objects are answered in a chapter that comes before the chapter where we see them obtained, which is probably just the order chapters are played in.
**Not certain.** The full table of wrong-object replies cannot come from scripts (a wrong object simply matches no branch); it needs a run. Details: `re/DATA_USAGE_AUDIT.md` section 3b.

## Step 320: fixing a wrong name
**Question.** Command 0x43 was named after something it does not do. Where does that name live, and what must change?
**What we did.** We searched the notes, the script reader and the function list for the old name, changed the name in the three places that matter (function list, script reader, the two script contracts) and left old snapshot files alone because they record what we believed at the time. The checklist was regenerated by its tool, and the script reader still parses every script.
**What we learned.** A wrong label spreads quickly: it was copied into several notes. Renaming costs little once the evidence is in; the habit to keep is naming by what the code does, not by a guess.
**Not certain.** The function has no entry in Ghidra (it was found by hand), so there is no name to change there.

## Step 321: is the leftover material worth bringing back?
**Question.** Which of the unused pieces are bugs in the original, which look like cut content, and could any of it come back?
**What we did.** We read the starting state of a new game (its save file is lightly scrambled) to see whether the "impossible" conditions could be true at the start, looked at what the two suspicious conditions guard, and checked whether the unused voice lines repeat text that is spoken elsewhere.
**What we learned.** The starting state does not explain the impossible conditions, so they are dead code in the data itself. None of the unused voice lines duplicates a used one; the doctor exchange reads like one cut conversation. Assessment in `re/DATA_USAGE_AUDIT.md` section 6.
**Not certain.** Whether the exit guarded by the first condition is truly unreachable needs a run of the original.

## Step 322: two more copies of the CD (18 Dec 2026)
**Question.** The user added two disc rips to `refs/`. How different are they from the CD files we work from, and does any difference touch what we reverse engineer?
**What we did.** A BIN/CUE is a raw copy of every sector of a disc, so the files cannot be read until the sector wrappers are peeled off. One rip is the plain data kind, the other the multimedia kind with a longer wrapper, so we cut out the 2048 data bytes of each sector and unpacked the result. Then we fingerprinted (hashed) every file and lined the trees up against our known CD. For each file that differed we compared bytes, headers and dates to see whether it is a small patch or a different build.
**What we learned.** Almost all files are identical everywhere. The second rip adds a Windows launcher and extras; the first has our file list. Six data and program files differ, and our known CD turns out to be a mixture of the two pressings. The first rip's program files are a different link of the same program: same size, same text, but about half the bytes and many address fixups differ.
**Not certain.** What the data differences contain, which pressing the user played, and whether the program difference is real code change or only shifted addresses. Notes: `re/REF_IMAGES.md`.

## Step 323: why two builds of the same program differ (18 Dec 2026)
**Question.** The first disc rip has a `SHADOW.EXE` of the same size and text as ours, but half its bytes differ. Is it a different program, and what is the Windows program on the second disc?
**What we did.** A program file is a header, a list of "fix-up" spots, and the code. We first checked that the headers agree, then lined the two code images up to see whether bytes had simply slid. They had: by one byte after one place and by two after another, and the file size stayed the same because each code block is padded to a 16-byte boundary. Reading the machine code of both with a disassembler (a tool that turns bytes back into instructions) and ignoring the numbers that merely point at moved code left only one genuine change: a division in the frame-speed wait is signed in one build and unsigned in the other. The second change (a vanished padding byte) is a consequence. For the Windows file we read its header and the text inside it.
**What we learned.** The two builds are the same engine with a one-line source difference (a number declared signed instead of unsigned), which does not change play. Everything else is code and pointers sliding. The same difference sits in the museum program. The Windows program is a Director "projector": a multilingual help and menu screen that starts the DOS installer, with a tiny launcher that Autorun starts. It holds no game code. We also found a layout change of about 600 bytes of tables in a few blitting segments that we could not yet explain.
**Not certain.** Which build is later, whether the table change hides a real behaviour change, and whether the pace compare can ever matter. Notes: `re/REF_IMAGES.md`.

## Step 324: trying to run the Windows front end, and why the data differs (18 Dec 2026)
**Question.** Can the 16-bit Windows program on the second disc be started, and why does that disc carry different data files?
**What we did.** We tried to run it with Wine in a throw-away setup of its own; it stops while setting up its 16-bit layer on this Apple-silicon Mac. Then we split the changed data files into their entries and compared them one by one.
**What we learned.** The big file differs only by a short leftover chunk (the start of a ZIP header) tacked onto the end of each entry, which points to a side effect of how that disc was prepared. The room-script file has small real edits, so it is a later fix.
**Not certain.** Whether the engine ignores the tail; what the script edits change; no run of the Windows program yet. Notes: `re/REF_IMAGES.md`.

## Step 325: running the Windows front end in DOSBox-X (18 Dec 2026)
**Question.** Wine could not start the 16-bit Windows program. Does it run inside a real Windows 3.11 under DOSBox-X?
**What we did.** We copied a ready-made Windows 3.11 setup from another project into a scratch folder, put the program in it, mounted the second disc as the CD drive and made the emulator start Windows with the program. We could not look at the screen, so we judged by what changed on the emulated disk.
**What we learned.** Windows came up and the program started: it unpacked its own helper files into the Windows folder, which only a running projector does, and the emulator stayed busy at 640x480.
**Not certain.** What the program shows on screen and whether its buttons work; that needs eyes on the window. Notes: `re/REF_IMAGES.md`.

## Step 344: third of seven controls pieces staged, ways out (18 December 2026)

**Question.** What is the next thing a click should do, now that it can walk?

**What we did.** Staged the piece that makes the ways out of a room clickable. A click on an exit, or just next to it, walks the hero to the edge and keeps pushing him through. A second click on the same exit within 0.4 seconds puts him at the edge at once. To tell what a click points at, the piece reads the traced shapes from the data committed earlier and falls back to the exit's own rectangle where no shape was traced. The earlier piece was merged with the author's edited comments, not copied over them, so those edits survive. It compiles on its own.

**What we learned.** The traced shapes are matched to an exit by room, direction, destination and the exit's span, since the game gives exits no number of their own.

**Not certain.** Not run on its own. The shape lookup for items and zones comes in the next piece.

## Step 345: fourth of seven controls pieces staged, items, zones and characters (18 December 2026)

**Question.** How does a click do what the verb bar does, such as look, take or talk?

**What we did.** Staged the piece that makes a click act on what is under it. It lists what a click could do there (take an item, talk to a character, use a talk or look zone, leave by an exit, walk into a door zone), takes the first, and walks the hero to a spot from which the action works. When he arrives it sends the same request the verb bar sends, so the room's own script does the rest. The route search is retried on shifted grids for narrow floors. The scripts' zones are noted whenever the option is on, and characters are measured for the same reason. The earlier pieces were merged with the author's edited comments. It compiles on its own.

**What we learned.** The click code never carries out an action itself. It walks to the right place and raises the request flag the verb bar raises. That keeps every special case in the scripts untouched.

**Not certain.** Not run on its own. Choosing between several things under one click is simply the first for now. Cursors and the right button come later. The item and zone shapes are only used once data exists for the room, otherwise the original rectangles are used.

## Step 346: fifth of seven controls pieces staged, the right button (18 December 2026)

**Question.** Where a click could do several things, how does the player choose?

**What we did.** Staged the piece that gives the right button a job. When the hero is free to act, a right click over a spot where more than one thing can be done steps to the next one, and the next left click does that. The list is kept while the pointer stays over the same hotspot and starts again at the first when it moves to another. Where there is nothing to choose, the right button does nothing. Tab still opens the verb bar. A right click also closes a text balloon without being read by anything else. The earlier pieces were merged with the author's edited comments. It compiles on its own.

**What we learned.** The original game uses the right button to open the verb bar, so it had to be taken away from that only when point and click is on. A fast click can be over before the game looks at the button, which is why the click is read from the saved presses of the earlier piece.

**Not certain.** Without the cursors from a later piece, the player cannot yet see which action is chosen.

## Step 347: sixth of seven controls pieces staged, the inventory and held items (18 December 2026)

**Question.** How does a mouse player open the inventory and use an item on something in the room?

**What we did.** Staged the piece that connects the inventory to the clicks. A click on the hero opens the inventory. An item chosen there stays in hand, and the next click uses it where the click lands: on the hero himself, on an item, a zone or a character, or on a spot a script marks as the place to use it. A right click puts it away. Because some scenes grab the hero at the place an item is used, the item keeps being used for a few seconds until the script has finished. The earlier pieces were merged with the author's edited comments. It compiles on its own.

**What we learned.** The original uses an item by selecting it and pressing a key, once. A scene that takes the hero over after the first press, such as the rope or the statue, expects another press from the player. A click is a single press, so the code repeats the request while the script holds him.

**Not certain.** The repeat's time limits (about 300 ticks in all, and 50 for a script to take over) come from trying scenes in play and not from the original. The museum has no inventory, so the bag target is left out there.

## Step 348: calling the hero Parker in the point and click code (18 December 2026)

**Question.** The code and its comments speak of "the hero", but the game's character has a name. Can the feature use it?

**What we did.** Changed every mention of the hero in the point and click code to Parker: the comments, the variable that holds him and the two function and parameter names that had the word in them. Only lines the feature added were changed. The game's own code, such as the hero sprite, keeps its original names. The prepared later pieces were changed the same way so they still fit. The engine builds with no new warnings.

**What we learned.** The change touches lines in all of the earlier commits and in the piece being reviewed, so it is a separate edit on top of them and not part of any one piece.

**Not certain.** Not run. It is only text, a variable and two names, but the later pieces (steering, cursors and debug tools) are not yet changed on disk and will be adjusted when they are staged.

## Step 349: removing comments that only restate the code (18 December 2026)

**Question.** Which comments in the point and click code say nothing the code does not already say?

**What we did.** Read every comment in the feature's files and kept those that give a reason, a limit, a rule of the game or a warning. Removed six that only repeated the next line: the note above the table of traced shapes, "the arrow keys take over", two lines about clicking Parker and sight of an item, and the one-line notes on the target structure and its first fields. The prepared later pieces had the same lines taken out. The engine builds with no new warnings.

**What we learned.** Most of the comments already explain a reason, a limit or a game rule, for example why a walk is given up or why a zone counts for a number of ticks, so there were fewer to remove than expected.

**Not certain.** What counts as obvious is a judgment. Comments written by the author were left unless they plainly repeated the code.

## Step 350: last of the seven controls pieces staged, steering (18 December 2026)

**Question.** What does a mouse player do when a script holds Parker in a pose where he only moves with the arrow keys?

**What we did.** Staged the last controls piece. In scenes such as a ladder or a staircase the game does not walk Parker to a point. It moves him a step for each arrow key, and in the original the held mouse button did the same, steering him towards the side the pointer was on. Earlier pieces turned that off, so a click now stands in for the arrow key of that side for four ticks. Clicks on items, characters and the inventory bag still do their own thing there. The earlier pieces were merged with the author's edits. It compiles on its own.

**What we learned.** The original's held button and our click do the same job, so the piece reuses the direction the game already works out for the pointer. This is the case that was missing at the pharmacy stairs.

**Not certain.** Four ticks is a number found by trying. It was not checked against how long a key press lasts in the original.

## Step 351: the cursors staged, what a click will do (18 December 2026)

**Question.** The click code can now do many things. How does the player see what a click will do before clicking?

**What we did.** Took the cursor slice from the earlier series and fitted it to the current branch, with the Parker naming and the new folder. Because it was still large, it was cut in two: the cursors now, the item name above the pointer next. The cursor is the game's arrow with a small picture beside it for talking, taking, looking, leaving and the inventory bag, and the walking figure for everything else. A held inventory item becomes the cursor itself. The picture goes to the other side near the edges of the screen. The pictures are drawn from text rows and coloured from the room's own palette. The first attempt did not compile, because the cursor object was a protected part of the engine, so a read-only getter was added next to the other two. It compiles on its own.

**What we learned.** The engine knows what its cursor shows only by a pointer to its sprite data, so each cursor made here is given a stable address as its identity to avoid rebuilding it every tick.

**Not certain.** Not run on its own. The pictures were hand drawn earlier in play and are matched to palette colours only approximately.

## Step 352: one function for the arrow instead of two openings (18 December 2026)

**Question.** The cursor piece opened two parts of the engine just to get the arrow's pixels. Is there a narrower way?

**What we did.** Took both openings out (a public method on the base cursor class and a getter for the engine's cursor object) and added one free function next to the existing one that decompresses a sprite. The arrow's data moved out of its function to the top of its section, so the function and the class both read it. The cursor code calls the function. The piece compiles on its own and the engine builds with no new warnings.

**What we learned.** The cursor code never needed the engine's cursor object. It only needed the picture of the arrow, so a function that returns the picture is all that has to be public.

**Not certain.** Not run. The arrow's data is only moved, not changed.

## Step 353: the item name above the pointer staged (18 December 2026)

**Question.** Can the player see what an item is called before clicking it?

**What we did.** Staged the small piece cut from the cursor slice. When the pointer is over an item that can be picked up, its name from the game's inventory text is drawn above the pointer, in up to three lines, centred and kept on screen. It uses the same lookup that finds the item under a click. It is drawn once per game tick after the talk text. It compiles on its own.

**What we learned.** The game's item names are a list of lines ending with a star, so the number of lines has to be counted before drawing, to place the block above the pointer.

**Not certain.** Not run on its own. The name is drawn in white with a black outline, a choice made in play and not taken from the original.

## Step 354: the hotspot view staged, first half of the debug tools (18 December 2026)

**Question.** How does the person tracing hotspots, or a reviewer, see which traced shapes belong to a room and what each stands for?

**What we did.** Took the debug-tools slice from the earlier series and cut it in two. This first half is the console command that lists a room's traced hotspots and draws them on the game screen. Each shape is outlined, numbered and joined by a line to the zone, item or exit it stands for, and the list says which ones are in use at that moment. The scripts note their zones while the view is on, so it works with point and click off. The second half, which reads an optional file in place of the built-in shapes, is still to come. The first try did not need a friend class this time, because the engine now has the getters the code reads. It compiles on its own.

**What we learned.** A shape's identity is the rectangle or item it was traced for, so the view has to match it to what the scripts have noted in the room. A shape with no match shows as "not active now", for example one for a door that opens only later.

**Not certain.** Not run on its own. The numbers are drawn so as not to overlap, which only matters in rooms with many shapes.

## Step 355: the file override staged, second half of the debug tools (18 December 2026)

**Question.** While the hotspots are still being traced, can the engine read them from a file instead of the built-in table?

**What we did.** Staged the second half of the debug tools: a hotspots.txt file in the game's folder or extra path, if there is one, replaces the built-in shapes when the point and click object is created, and a console command `reloadHotspots` reads it again without leaving the game. With no file the built-in shapes are used, so a player never sees a difference. The file is read line by line (zones, items and exits, each followed by its shapes), and anything that doesn't fit is skipped. It compiles on its own. With it all prepared pieces are on the review branch.

**What we learned.** This piece is only useful during tracing. It is the part a reviewer may prefer to leave out of what is submitted, since a stray file could change where clicks land.

**Not certain.** Not run on its own. The file format has no check for a broken file beyond skipping short lines.

## Step 356: the file override kept as a patch (18 December 2026)

**Question.** Should the reader for a traced-hotspots file stay in the engine we hand in?

**What we did.** On the author's choice, took the last piece out of the review branch and saved it as a patch beside the other parked engine changes. The branch keeps the console view of the traced shapes but no longer reads a file. The patch was checked to apply cleanly on the branch as it now stands, so the override can be put back for another round of tracing.

**What we learned.** The built-in shapes alone are enough to play. The file only helps while tracing, and a stray file could change where clicks land.

**Not certain.** The patch changes the object's start-up to read the file first, so it needs to be applied before any further tracing session and removed again afterwards.

## Step 357: tracing the freeze (18 December 2026)

**Question.** The freeze, where only Escape got the game going again, could not be reproduced, and the fix for it is not applied. Which key or button is stuck, or what else keeps the game from taking input?

**What we did.** Added diagnostic lines to the log instead of a fix. The input code now remembers the last 32 events (key, button and focus events, not pointer moves) and which keys it has seen go down without a matching release. Every place that waits for the keys or buttons to be let go reports after 3 seconds, and every 10 seconds after that: how long it has waited, the state of each key and button, any key still down with the time since it went down, and the recent events, oldest first. It also says when such a wait ends and by which events. The game loop reports after 20 seconds of the keys doing nothing: whether a dialog, a text, a fade, a script holding Parker or blocked input is the reason, so a freeze that is not a wait is covered too. The changes are saved as patches for the review branch and for the branch the playing was done on, and are not part of any commit.

**What we learned.** The input keeps one "current key" and clears it on any key release, so a release of the wrong key, or a lost release, can leave state behind. The log will say which, if it happens again. A wait that is reported and then ends with an Escape press would fit the earlier theory.

**Not certain.** Not triggered yet, since the freeze has not happened again. It was only built and checked for warnings. The 3 and 20 second limits are guesses, and a long legitimate wait (a key held on purpose) will also be reported.

## Step 358: the file override brought back (18 December 2026)

**Question.** The author wants to amend the reader for the traced-hotspots file, so it has to be on the branch again.

**What we did.** Applied the saved patch to the review branch and staged it, as it was before it was parked. It applies cleanly and the engine builds with no new warnings. The freeze diagnostics stay as separate, unstaged changes.

**What we learned.** The parked patch still fitted the branch exactly, since nothing it touches changed in between.

**Not certain.** The earlier decision to keep this out of the submitted engine is not undone. The patch file is kept in case the amended version should be parked again.

## Step 359: the freeze caught in the log (18 December 2026)

**Question.** What does the freeze trace say about the freeze that just happened, right after the `reloadHotspots` console command was used?

**What we did.** Read the report the new diagnostics printed. It showed the input waiting for the keys to be let go, with the left Alt key and the left Ctrl key listed as pressed seven and a half seconds earlier and never released. The events before them were all mouse clicks, so nothing else was stuck.

**What we learned.** Alt and Ctrl together are what opens the ScummVM console, so the console took the key releases and the game never saw them. The input keeps the last key pressed as the "current key" and waits for it to be let go before it carries on, so a press without a release leaves it waiting. Escape fixes it because its own press and release replace the current key. This is not specific to point and click. Earlier reports in the same trace show focus being lost and regained, which loses key releases the same way, and may explain the freeze seen while playing.

**Not certain.** Whether the first freeze, seen with no console, was a lost release as well. The fix is not applied. It needs a decision on how the original treats the modifier keys.

## Step 360: how the original treats the modifier keys (18 December 2026)

**Question.** Before changing how the engine handles a lost key release, what does the original do with Ctrl, Alt and Shift?

**What we did.** Did not open the program again. The keyboard routine had already been read and run against a model in the first weeks, so we read those notes (the input layer contract) for the answer.

**What we learned.** The original's key table has entries only for the four arrow keys. Every other key, modifiers included, has no special meaning but is still stored as "the last key pressed", and the release of any key clears it. After a handled key the game waits until that last key is released. So the original depends on a release arriving in exactly the way the engine does, and the engine's treatment of Alt and Ctrl as a last key matches it. The difference is the machine: on DOS the keyboard routine sees every release, while on today's systems the console or a change of window can swallow one.

**Not certain.** Nothing was seen in the running original. The notes say the keyboard routine was only compared in an emulator, not played.

## Step 361: the freeze fix, placed under the point and click work (18 December 2026)

**Question.** The freeze comes from the input waiting for a key release that never arrives, which has nothing to do with point and click. Where should the fix live?

**What we did.** Checked that the waiting code and the treatment of Alt and Ctrl are identical in the code before the point and click work, so the bug was already there. Put the fix in its own commit on the branch that the point and click work is built on, and moved the review branch on top of it. The input now forgets every held key and button when the window loses focus and when the console closes, which are the two ways a release got lost. The freeze log lines stay out of the commit, as separate unstaged changes.

**What we learned.** The console has a hook that runs when it closes, so no polling is needed. Moving the review branch needed one small fix by hand, in the list of includes of the console file.

**Not certain.** Not played yet: the fix should be tried by opening the console while holding Alt and Ctrl, and by switching windows with a key held. The branch with the hotspot tracing and the old review slices were not moved.

## Step 362: a mistake in the freeze fix, and its correction (18 December 2026)

**Question.** Why does opening the console twice quickly stop with "Tried to assign to an already busy PauseToken"?

**What we did.** Read the console's own code. When it opens, it pauses the engine and keeps a token for that pause. When it closes, the closing hook gives the token back. The freeze fix replaced that closing hook with its own and did not call the original, so the token was never given back and the second opening collided with it. The fix now calls the original first. The commit on the base branch was amended and the review branch moved onto it again.

**What we learned.** Replacing a hook of a library class needs a call to the original unless the replacement is meant to cancel it. The error appeared only on the second opening, so a single test of the first one could not have shown it.

**Not certain.** Not played again. The test is to open and close the console several times in a row, and then to try the Alt and Ctrl case.

## Step 363: the debugging changes taken out of the tree (18 December 2026)

**Question.** With the freeze fix committed, what is left to remove from the working tree?

**What we did.** Checked that the two remaining sets of changes, the reader for the traced-hotspots file and the freeze log lines, each match a patch saved in the notes folder, then discarded them from the working tree. The engine was rebuilt without them.

**What we learned.** Nothing new; this is housekeeping. The working tree matches the last commit of the review branch.

**Not certain.** Not played with the diagnostics removed. If the freeze comes back, the log patch needs to go on again.

## Step 364: the freeze fix under the branch we play on (18 December 2026)

**Question.** How does the reworded freeze fix get under the point and click branches, keeping the history in one straight line?

**What we did.** Moved the three branches onto the reworded fix, one after another: the point and click branch without the hotspots, then the hotspots branch on top of it, then the review branch. No merges, no pushes. One conflict came up, in the list of includes of the console file, and both lines were kept. The engine was rebuilt on the hotspots branch.

**What we learned.** The reworded fix has the same content as ours, so the review branch moved without trouble. The hotspots branch has 20 commits above the base, the review branch 14, the plain point and click branch 9.

**Not certain.** Not played. The hotspots and point and click branches were already pushed, so their old versions are still on the remote until the author pushes the new ones.

## Step 326: does the first disc have Spanish? (18 Dec 2026)
**Question.** The first disc's text file for Spanish is a different size. Is Spanish missing?
**What we did.** We ran the project's text decoder over all five language files of that disc and compared the Spanish one with ours, line by line.
**What we learned.** Spanish is there. It is an earlier edit of the same text: diary pages wrapped differently, one save message still in English, one name spelled in full. The other four languages are identical to ours.
**Not certain.** Which edits were intended fixes, and which text the original Spanish players saw first. Notes: `re/REF_IMAGES.md`.

## Step 327: why ScummVM does not recognise the first disc's Spanish (18 Dec 2026)
**Question.** ScummVM does not recognise one of the new discs. Which, and why?
**What we did.** We ran ScummVM's game detector on the game folder of each disc and of our own CD. It recognises a game by the fingerprint of two small files: one shared by every language and one holding that language's text.
**What we learned.** The second disc is recognised in all five languages. The first disc loses only Spanish, because its Spanish text file is the earlier edit from Step 326, so its fingerprint is not in the table. We wrote the extra table row as a patch and left the engine alone.
**Not certain.** The row has not been built or tried, so we do not yet know that the game starts and plays from that disc. Notes: `re/REF_IMAGES.md`.

## Step 328: adding the first disc's Spanish to the detector (18 Dec 2026)
**Question.** Does the extra table row from Step 327 make ScummVM recognise the first disc's Spanish?
**What we did.** We applied the row to the engine's working copy, rebuilt, and ran the detector on that disc again.
**What we learned.** All five languages are now listed for that disc.
**Not certain.** Recognising a disc is not playing it; nobody has started the game from it yet. The change is not committed. Notes: `re/REF_IMAGES.md`.

## Step 329: every difference in the first disc's Spanish version (18 Dec 2026)
**Question.** What exactly differs between the first disc's Spanish release and ours?
**What we did.** We listed every file that differs, then compared the decoded Spanish text string by string, separating real wording changes from changed line breaks.
**What we learned.** Beyond the two program files (Step 323) only the Spanish text file differs: 30 strings, of which 4 are wording and 26 are line breaks in the diary pages. Full list in `re/REF_SPANISH_INFOGRAMES_DIFF.txt`.
**Not certain.** Whether the wider diary lines fit the on-screen diary box in the engine; not tried.

## Step 330: the point-and-click option for the first disc's Spanish (18 Dec 2026)
**Question.** The new detector row for the first disc had no point-and-click option. Why, and what is the right row?
**What we did.** We compared the detector tables of the engine branches. The branch we edited has no such option; the three point-and-click branches give it to every CD row, so the row needs it there. We wrote a second version of the patch for those branches and test-applied it to copies of the file.
**What we learned.** Both versions exist; the right one depends on the branch the user builds from.
**Not certain.** The second version was not built or run, and no branch was switched.

## Step 331: putting the first disc's Spanish into the point-and-click branch (18 Dec 2026)
**Question.** Can the point-and-click branch get the new disc row, with the point-and-click option on it?
**What we did.** The user had committed the row on the base branch, so we rebased the review branch onto it (replaying its 14 commits; no conflicts) and then edited the row to carry the option. The edit is not committed. We rebuilt and ran the detector again.
**What we learned.** The disc is recognised in Spanish on that branch with the option available.
**Not certain.** Nobody has launched the game from that disc with point and click on. The other two point-and-click branches were not changed.

## Step 332: playing Day 1 and Day 2 on the two new discs (18 Dec 2026)
**Question.** Does the game get through Day 1 and Day 2 on the two new Spanish discs?
**What we did.** We used the project's scripted player (it plays the game from a written list of moves and checks the game's own state after each). We rebuilt it against the current engine, added the two discs as targets and ran the whole route from a fresh start on both, side by side.
**What we learned.** Both discs passed every one of the 1313 checked moves, to the cemetery with the four statues. So the text edits on the first disc and the data differences on the second do not break the story path.
**Not certain.** The player checks game state, not what is on screen or said, so changed wording and the edited Dice room script are not judged; nothing past the maze, and no point-and-click run.

## Step 333: the game freezes when talking to Mr. Myer in the street (21 Dec 2026)
**Question.** Why does the game hang when Parker talks to the shopkeeper outside the store in the first part, and is it the original's behaviour or the port's?
**What we did.** Read the user's trace: Parker keeps bumping into a character, walks to one side, then goes back to the same spot and bumps again. Matched the target spot to a script step ("walk to height 183", which keeps Parker's own column). Reproduced it in the scripted player on the older, pre-point-and-click build by standing Parker right in front of Myer and talking. Then read the walking notes (contracts/actors.md and script_commands.md).
**What we learned.** It is not specific to point and click: the original's rules do the same. A "walk to height" step marks the walk as finished as soon as the height matches, and a detour sideways keeps the height, so it counts as finished at once and the old target is taken up again, through Myer. In the original a player on the keyboard rarely stands exactly in line with him; the point-and-click code did, because it preferred a spot just in front. The talk spot is now rated worse when Parker would stand in line with the character (engine change, builds).
**Not certain.** Not played with the mouse (the scripted player has no point-and-click build). Other characters whose scripts walk Parker up or down are covered by the same rule but not checked one by one.

## Step 333: what the edited room script on the Dice disc does (21 Dec 2026)
**Question.** The second disc has a changed room-script file. What exactly changed, and could it affect play?
**What we did.** The room scripts are short programs of game commands. We used the project's script reader to turn the file from both discs into lists of commands and compared them command by command. Almost every line differed at first, but only because every jump had moved by four bytes; once we compared the commands and left the jump targets out, one change remained. Earlier we had guessed six changed places, which turned out to come from cutting the file up wrongly; we noted that correction.
**What we learned.** There is a single change, in one cutscene of one room: one character is placed at the bottom edge of the screen instead of the top-left corner, and a short pause with one animation is removed. It reads like a later bug fix.
**Not certain.** Which character it is and whether the old version showed something wrong on screen. Our scripted playthrough never enters that room, so it did not test this. Next: reach the room on both discs and compare. Notes: `re/REF_IMAGES.md`.

## Step 334: seeing the changed cutscene in the game (21 Dec 2026)
**Question.** What does the changed room script look like when it actually plays?
**What we did.** We used the scripted player's shortcuts to drop straight into the room and set the two game flags that start the cutscene, then took a screenshot every twelve game ticks on both discs and compared them pixel by pixel, marking the differences in red.
**What we learned.** The scene is Parker surveying the stone circle with a tripod instrument and sight lines to the stones. The first seven frames are identical; then the old script keeps Parker at the instrument for a few more moments, where the Dice script has him already walking away. That matches the removed pause and animation. After that only blinking lights on a few stones differ.
**Not certain.** The shortcuts force the situation, so this is not a real playthrough. The blinking-light difference is unexplained.

Note to Step 334 (21 Dec 2026): we ran the same scene on the user's own disc too. It matched the first disc exactly in every frame and differed from the second disc in the same frames, so the changed scene is only on the second disc.

## Step 335: the rest of the differences between the discs (21 Dec 2026)
**Question.** What is left unexplained between the three discs, and can we close the list?
**What we did.** (1) Lined up the drawing-code part of the second disc's program with ours: the same instructions, but a small extra routine at its start that nothing calls pushes everything after it 14 bytes along. We then ran the drawing code from that program in our processor emulator, with the addresses moved by 14, on all the game's bitmaps; it drew them exactly as ours does. (2) Unpacked each picture file of the third disc and compared the contents: only one picture file differs, and it is the sprite for the same cutscene as the script change; every point in it was moved up 199 lines and the script moves the actor down 199, so the lines stay where they were. (3) Located the single changed byte in the voice file: a one-sample click. (4) Ran the game's real loader on the third disc's picture archive: it reads all entries fine.
**What we learned.** Every data difference is accounted for: one cutscene (script plus sprite), one audio glitch, and the program edits. No other room can differ.
**Not certain.** Why the authors re-based the sprite; the few tiny differences in other program segments were not examined one by one.

## Step 336: testing the draw-order idea (21 Dec 2026)
**Question.** Does the changed actor position in the Dice cutscene change what is in front of what?
**What we did.** To separate the two changes in that cutscene we made a scratch copy of the first disc with only one of them: the actor placed at the bottom instead of the top (plus the third disc's matching sprite file). Then we played the scene on all three and compared frames, so differences between the first disc and the copy can only come from drawing order, and between the copy and the third disc only from timing.
**What we learned.** The order theory holds. With the old placement two coloured lights on the nearest stones are hidden behind the stone; with the new placement they show on top. The earlier "blinking lights" difference splits into this (two lights visible or not) and a timing part: after the scene the old version freezes the lights, the third disc keeps them cycling.
**Not certain.** Which of those two end states was meant. This was an experiment on a hand-made disc copy, not a real disc.

## Step 337: a set of documents on how the engine works (22 Dec 2026)
**Question.** Can the way scripts and engine talk to each other be explained well enough to learn from?
**What we did.** We read the port's source and wrote a set of guides in the `docs/` folder, moving the earlier overviews there. To have real examples we wrote a small *disassembler* (a tool that turns a script's bytes back into command names) and a second tool that draws a room's floor, exits and test rectangles from its scripts.
**What we learned.** The disassembler read all of the CD's room scripts without an error, and its counts for the commands we compared agree with the project's earlier, separately written reader. Two command names mislead: "break" switches a script off for good, and "stop script" does not end the current turn.
**Not certain.** The guides come from reading code; the engine was not built or run for them. The old "Timing" page was moved and lightly corrected, not rechecked number by number. Notes: `docs/README.md`.

# GUI audit: which engine screens are tested against the original, and which are not (30 Nov 2026, Step 126; loop results added in Step 128)

Why this exists: the save screen saved an empty name on a click (the original beeps and saves nothing) and no test noticed (Step 125). This file lists **every** routine of `engines/comet/comet_gui.cpp` plus the screens that live elsewhere, and says what stands behind each.

## Method and limits
- Engine side: every function defined in `comet_gui.cpp` (12 classes), then the H2 test kinds in `port_tests/src/h2/` that call a member of each class (found by searching the kind sources for the member names).
- Original side: the contracts (`contracts/screens.md`, `menus.md`, `puzzle_screen.md`, `menu_speech.md`) and the Python models (`screens_model.py`, `menus_model.py`, `step34_menu_model.py`, `emu_verbs.py`, `step36_puzzle_model.py`), each of which was compared with the real routine in Unicorn in Steps 30-36.
- **Limit:** "covered" below means a test kind calls the function. It does not mean the kind exercises every branch of it. I did not read each kind's cases, and I did not run anything for this audit.
- Result files named in rows are in `re/port_*_result.txt`.

## What the existing kinds really test
Almost every kind calls a **small helper** the screen uses (pointer shift after an arrow key, selection step, hit test, one input rule, one drawing routine). **No test drives a screen's main loop** (`run`, `runPuzzle`, `handleReadBook`, `handleCommandBar`, `runFloppy`, ...), with one exception: `GuiQuitQuestion::ask` (kinds `quitcd`, `effectframes`). So what is missing is not helper arithmetic but the loop that calls the helpers: which key or click leads to which result, what is drawn, what is stored when the screen closes.

## Table (engine routine, original routine and model, test, gap)

Gap levels: **HIGH** = whole loop untested and a model of the original exists (cheapest to close); **MED** = helpers tested, loop or drawing not; **LOW** = tested well, small remainder; **OPEN** = no original-side model either.

| # | Engine routine | Original routine / model | Tested by (helpers only unless said) | Not tested | Gap |
|---|---|---|---|---|---|
| 1 | `GuiSaveLoadMenu::run`, `handleEditSavegameDescription`, `drawSaveLoadMenu`, `loadSavegamesList` | `112a:0cac` save, `109f` load, `0979` name editor, `0716` / `084d` slot scan and list; `menus_model.py` (save_screen, load_screen, edit_name), `emu_menus.py` | nothing | everything: click and Enter on an empty name (original beeps, saves nothing; engine saves unnamed), the editor opening on a letter key only, allowed keys (A-Z 0-9 space; German Z / Y), Esc / right button restore, load only on named slots, title-mode behaviour, cursor placement on entry, messages (7, 8, 19) | **HIGH** (known bug) |
| 2 | `Gui::run`, `Gui::runTitleLoadMenu` | main-menu entry `112a:1e9e`, title mode flag `DS:3D4A` (P060); `screens_model.py` | nothing | which screen opens for which result, return codes, title-mode load without saves | **HIGH** |
| 3 | `GuiMainMenu::run`, `drawMainMenu`, `draw` | `112a:1e9e`; `screens_model.py` | `arrowPointer` (`menuarrow`), `isQuitYesKey` (`quitkey`), the quit question (`quitcd`) | the loop: rectangles, S / L / T / X keys, selection memory, highlight, what each choice returns, drawing | **HIGH** |
| 4 | `GuiInventory::run`, `canStepSelection` | `112a:2998`; `screens_model.py` | `arrowPointer` (`menuarrow`), `drawInventory` (`invdraw`) | the loop: list building from item flags, selection and scroll, arrow clicks, key U (flag 2 handling), empty list (P092), key repeat, `canStepSelection` itself | **HIGH** |
| 5 | `GuiCommandBar::run`, `handleCommandBar`, `drawCommandBar`, `draw` | verb bar / popup `112a:38f4`, `2e01`, `04c7`, `2788`, `38ce`, `3873`, `37bf`; `emu_verbs.py` | `keyAction`, `moveSelection` (`popup`), `arrowPointer` (`menuarrow`) | the loop: clicks, right button / Tab, what each verb returns, map gate use, drawing | **HIGH** |
| 6 | `GuiOptionsMenu::run`, `runFloppy`, `drawOptionsMenu`, `draw`, `languagesAvailable` | `112a:17d6`, drawing `1527`; `menus_model.py` (options_screen) | floppy keys and text speed (`options`, 800/800), CD input rules (`optionsrows`), language cycling (`language`), voice mode (`voicemode`) | the loops, the drawing (gauges, rows), what is written to the configuration on accept (P090 says no test), the CD text-speed row (P089) | MED |
| 7 | `GuiTownMap::run`, `draw` | `112a:32e2`; `screens_model.py` | `startCursor`, `findPlace`, `readStatuses`, `destination`, `moveCursorFloppy` (`map`) | the loop, drawing, the key gate P040 as used in `run` | MED |
| 8 | `GuiJournal::run`, `handleReadBook`, `draw` | `24bd` with `2184` / `245b` / `2399`; `screens_model.py` | `arrowPointerShift` (`journalarrow`), `drawBookPage`, `bookTurnPage`, `bookTurnPageTextEffect` (`effectframes`) | the loop: page choice, keys, clicks, end of text, close | MED |
| 9 | `GuiProtection::run` (floppy copy protection) | floppy routine read in the floppy work; `kind_protection` | grid, answers, direction bits (`protection`) | the loop, drawing | MED (floppy only) |
| 10 | `GuiPuzzle::runPuzzle`, `drawFinger`, `drawTile`, `loadFingerCursor` | `14ce:0524` (CD), `132c:0566` (floppy); `step36_puzzle_model.py` | the frame rules replayed frame by frame: CD 6,001/6,001 (`puzzlecd`), floppy 403/403 (`puzzle`), clip (`puzzleclip`), `drawField` (`effectframes`) | `runPuzzle` itself (it calls the tested functions), finger and tile drawing, sound calls | LOW |
| 11 | `GuiQuitQuestion` (`run`, `ask`, `answer`, `buttonAt`) | `1dbc:0174` | `quitcd` 300/300, `effectframes`, picture compared by eye only | pixel comparison, screen restore | LOW |
| 12 | `GuiPage::drawIcon`, `drawAnimatedIcon*` | `207c:0483` element draw | `elemdraw`, `invdraw` | the animated variants as used by each screen | LOW |
| 13 | Choice menu (`Dialog`, script op 0x35; P046) | `1b34:078e`; `step34_menu_model.py` | `textdur`, `dismiss` (not the menu) | colours, layout, hit boxes, bounce | **HIGH** (model exists, row open) |
| 14 | Speech bubble `drawBubble` (P045) | `1b34:0563`; `emu_text.py` | nothing | frame size rounding, shift back inside the screen | **HIGH** (model exists) |
| 15 | Pause screen ('Game Paused', key P) | `168f:05d4`; `screens_model.py` | nothing; I found no engine code for it (ScummVM may handle pause itself) | whether the engine shows the text at all | OPEN (check) |
| 16 | Pointer / cursor drawing | `2282:*`, `contracts/pointer_draw.md` | `hit`, `blockhit` (hit tests only) | what the host cursor does against the original's draw and move order | OPEN |
| 17 | Message boxes ('Game saved', 'Error while saving', 'FILE ERROR', 'Insert disc') | `112a:00c0` / `01f5`, `1dbc:0490` | nothing | no engine code (decision D7) | OPEN (decision) |
| 18 | Exit wipe and thank-you text (P067); code word 'Test OK' (P070) | `1dbc:06e0`; `256f:0091` | nothing | no engine code (optional rows) | OPEN (optional) |

## Counts
- Screens or screen groups listed: 18. **No main loop is driven by a test** except the quit question (row 11).
- HIGH: 7 (rows 1-5, 13, 14: save / load, title entry, main menu, inventory, verb bar, choice menu, bubble).
- MED: 4 (rows 6-9: options, map, journal, protection). LOW: 3 (rows 10-12). OPEN: 4 (rows 15-18).
- In every HIGH row an original-side model already exists (Steps 30-34), so the expected results are available; what is missing is only the engine side.

## What would close them all: one loop driver (H4)
The planned H4 (worklist section 7): the real engine on the null backend, scripted keys and mouse fed per frame, a virtual clock, and a log of what each screen did (return value, draw calls or presented frames, saved data). Each screen then needs only a case generator that scripts the same input into the model of the original. Pieces needed that do not exist yet: an event feed and clock for the null backend (the fixture has an empty event queue), and a way to capture each frame's draw log from the engine without a hook (hash the screen at every `syncUpdate`).
Suggested order, by risk and cost: (1) save / load screen (known bug, model complete); (2) main menu and `Gui::run` (decides which screen opens); (3) inventory; (4) verb bar; (5) choice menu and bubble (models exist, rows open); (6) options, journal, map loops; (7) the OPEN rows need a decision or a new original-side model first.

## Not certain
- Which branches of the covered helper kinds are exercised was not read (limit above).
- Row 15: absence of a pause screen is from a text search of the engine; ScummVM's own pause (Space) may be the intended replacement.
- The row count of the table changes if screens are split differently.

## Update, Step 128: loop results
The loop driver (H2, real engine loop, scripted input) now runs rows 1, 3 and 4 against the real original routines. Results and every confirmed gap are in `LOOP_GAPS.md`:
- Row 1 (save screen): 8 of 48 scenarios agree; empty-name save, lost typed keys, slot numbering (**real gaps**).
- Row 3 (main menu): 16 of 41 agree; return value always 0, hotkeys do not move the selection, selection uninitialised (**real gaps**).
- Row 4 (inventory): 47 of 48 agree; the one difference is an original quirk tied to key repeat (row P010).
- Row 5 (verb bar): 52 of 52 agree (`port_verbbar_result.txt`); only its dependence on the main menu's return value (M1) is a gap.
- Row 6 (options, CD loop): 23 of 52 agree; return value 0 after OK (O1) (`port_optloop_result.txt`); floppy loop not driven.
- Row 8 (journal, CD): 14 of 32 agree; voice started in text-only mode (J1) (`port_journal_result.txt`).
- Row 7 (town map, CD): 35 of 40 agree; only a pointer clamp difference (T1) (`port_maploop_result.txt`).
- Row 1, load part: 22 of 34 agree; the packed rows load the wrong game (L1) (`port_loadui_result.txt`).
- Rows 2, 9, 13, 14 and the load screen of row 1 are still not driven.

# engines/comet: code review

3 December 2026, `shadow-adapt` at `4b7b0c27054` (about 15k lines). Reviewed as an upstream
submission. Nothing in the engine was changed.

**Method.** Source reading, a few checks against ScummVM's own `audio/`, `engines/` and `backends/`
code, and a syntax-only compile of every engine `.cpp` (no errors; three `-Wreorder-ctor` warnings:
`comet_gui.h:162`, `input.cpp:47`, `talktext.cpp:36`). The game was not run and no sanitizer was used,
so every defect below is from reading the code. Fidelity to the original is not judged here.

**Verdict.** Not ready to merge. The game logic is in far better shape than the infrastructure around
it: resource ownership, saves, music and the nested game loops need work first.

## Work list

State on 4 December 2026, `shadow-adapt` at `f020a84abea`. **This list is the one to work from and
keep current.** The sections after it are the original findings and their dated updates; their line
numbers are from `4b7b0c27054`. Everything marked done is committed. None of it has been confirmed
by running the game as far as this document records.

Status: `open`, `parked`, `done`.

### ScummVM facilities to adopt (added 4 December)

| ID | Item | Where | Size | Status |
|---|---|---|---|---|
| A01 | Music through `OPL::Config`, with the music volume applied by the player. Applied 4 December, not run. Left: remove `pacingMusicTickSamples` and its test cases (`patches/opl_config_*.patch`) | `music.cpp` | small | open |
| A02 | Honour the standard `subtitles`, `speech_mute` and `talkspeed` settings. Written, then parked 4 December: `patches/A02_speech_subtitle_settings.patch` (see "Parked items" in `PORT_WORKLIST.md`) | `talktext.cpp`, `comet_gui.cpp` | patch ready | parked |
| A03 | Offer `kSupportsChangingSettingsDuringRuntime` and `kSupportsSubtitleOptions` (after A02) | `comet.cpp` | small | open |
| A04 | Remove the redundant `syncSoundSettings()` override | `comet.cpp` | tiny | done |
| A05 | Stop reading the displayed picture back with `lockScreen`: fix the row pitch (R12), or keep our own copy or use `Graphics::Screen`; also no new surface per zoomed frame | `screen.cpp` | small to large | open |
| A06 | Dropped our Ctrl+D console key; ScummVM's debugger shortcut (Ctrl+Alt+D) remains. Not committed | `input.cpp`, `shadow.cpp` | tiny | done |
| A07 | Join the speech VOC pieces with a queuing audio stream (little benefit) | `resource.cpp` | small | open |
| A08 | `Common::Array`, `Common::ScopedPtr`, `nullptr` instead of raw `new`, `malloc`, `NULL` | whole engine | gradual | open |
| A09 | Extended save format and ScummVM's save list | `saveload.cpp`, `metaengine.cpp` | medium | done |
| A10 | Keymapper | `metaengine.cpp` | small | done |

### Left from the review

| ID | Item | Size | Status |
|---|---|---|---|
| W01 | Row pitch when copying the screen (R12; part of A05) | small | open |
| W02 | Bounds checks for bad data or damaged saves (see "Robustness") | medium | open |
| W03 | A failed load from the launcher is ignored: the game runs on from its startup state | small | open |
| W04 | Message 7, "no files available", on the original load screen | small | open |
| W05 | Waits that never call `updateScreen` (cursor freezes, e.g. pause) | small | open |
| W06 | Global mutable state (`console.cpp`, `music.cpp` tables, `_driveLetter`) | medium | open |
| W07 | Cancelling the options screen leaves the previewed music volume: check against the original (`contracts/menus.md` records that the original does too) | tiny | open |
| W08 | Console `viewCursor` can step past the last cel | tiny | open |
| W09 | Submission chores: detection sizes for the English floppy and the 2011 Spanish CD text file (`s.cc4` 95d64f49) (others added, with `ADGF_UNSTABLE`, 4 Dec), NEWS (credits added 4 Dec: `engines/comet/credits.pl`) | small, tedious | open |
| W10 | Cleanup (see "Cleanup") | gradual | open |
| W11 | Test harnesses after the save change. Port tests done: they have a meta engine, `saveui` 54 / 54 and load screen 34 / 34 agree. Autoplay not checked: its engine copy and checkpoints still need updating | small | open |
| W12 | Play-test the fixes of 3 and 4 December on CD and floppy | | open |

Done from the review: R01 to R05, R07 to R11, the debug warp keys (Ctrl+F and Ctrl+G kept on
purpose), the two busy loops, the keymapper and the save format. R06 was not a real defect.

## Must fix: crashes, lost data, broken platforms

**Update 3 December 2026:** R01, R02, R08 and R10 are fixed in the working tree (not committed,
syntax-checked only, not run). The table keeps the original findings. R02 is on the floppy-only path;
the other three apply to both versions.

**Update, later the same day:** R04, R05, R07 and R06 are changed in the working tree
(syntax-checked only, not run; chip writes not compared before and after).
**Correction on R06:** it was not a real defect. `endOfData()` is true while `_playing` is false,
so the mixer does not call `readBuffer` then (`Channel::mix`). The added `memset` is only defensive.
The move to `OPL::Config` was written and then **parked**: it is not in the engine (see "Parked items" in
`PORT_WORKLIST.md`).

| # | Where | Problem | Fix |
|---|---|---|---|
| R01 | `resourcemgr.cpp:222` | `setTextFilename` deletes `_cachedTextResource` and leaves the pointer. The next `getCachedTextResource` (or the destructor) deletes it again. Reached by a language change after any cached string was read. | Set it to `nullptr`. |
| R02 | `comet_gui.cpp:1828` | `delete[]` on a buffer that `loadRawFromPak` got from `malloc` (floppy protection screen). | `free()`. |
| R03 | `saveload.cpp:390`, `comet.h:412` | `canLoadGameStateCurrently` is always true (`_isSaveAllowed` is never cleared), and events are polled inside cutscenes, menus and waits. Loading from the global menu there replaces scripts and resources under the running code. In `o1_playCutscene` the old `soundFramesData` pointer dangles and `script->ip += soundFramesCount * 3` then moves the *loaded* script's ip. | Refuse loading where saving is blocked, or defer the load to the main loop. |
| R04 | `music.cpp:286`, `294`, `322`, `338` | Song data is read through `uint16*`/`uint32*` casts: wrong on big-endian, unaligned on strict targets. | `READ_LE_UINT16/32`. |
| R05 | `music.cpp:128` | The destructor holds `_mutex` and calls `stopHandle` (mixer mutex). The audio thread takes them in the opposite order: possible deadlock on quit. | Stop the handle before locking. |
| R06 | `music.cpp:135` | While `_playing` is false (until the first song) `readBuffer` returns `numSamples` without writing the buffer. | `memset` the rest. |
| R07 | `music.cpp:601` | Every `playMusic` mallocs a song from `MUS.PAK`; nothing frees it. | Keep the pointer, free on replace and destroy. |
| R08 | `shadow.cpp:1146` | `_music->stopMusic()` without a null check; `_music` is null with music device "No music" (`comet.cpp:225`). Crashes after the load screen. | Check it. |
| R09 | `saveload.cpp:169-196`, `396` | `savegame` never calls `finalize()` or checks `err()`; `saveGameState` and `loadGameState` always return `kNoError`. A full disk or a bad file is silent. | Return real errors. |
| R10 | `metaengine.cpp:172` | `querySaveMetaInfos` marks every slot *except* the autosave as not deletable (the base class default is the opposite). Condition is inverted, and unnecessary. | Delete the block. |
| R11 | `metaengine.cpp:127-155` | Deleting a save renames all later slots to close the gap (3, 5, 10 minus 3 gives 3, 4). Users' slot numbers move, and cloud sync sees rewrites. | Remove the file only; or drop the override. |
| R12 | `screen.cpp:72`, `217`, `241` | `lockScreen()` surface copied with `memcpy(320*200)`, ignoring `pitch`. | Copy row by row, or keep an own front buffer. |

**Update, R03:** loading is now refused wherever saving is, as the original cannot open its menu
there; the game's own menu and title load screen are let through. Both versions. Syntax-checked,
not run.

**Update, R11:** deleting a save now removes only that file, slot 0 included. The override has to
stay: the default `removeSaveState` handles only the extended save format. Syntax-checked, not run.

**Update, R09:** save and load errors are now checked and returned. Still open: a save file cut short
is reported, but only after it has partly replaced the running game. Syntax-checked, not run.

The original screens now show the game's own "error while saving" (both versions) and "FILE ERROR"
(CD only; the floppy has none). Message 7, "no files available", is still missing. A failed load
through the launcher is still ignored.

**Update, debug keys:** the scene and module warp keys are removed (the console's `scene` and
`module` commands remain). Ctrl+F and Ctrl+G are kept on purpose, as many engines have them.

**Update, busy loops:** the fade and spoken-choice loops now read events, sleep and stop on quit.
The waits that never call `updateScreen` are unchanged. Syntax-checked, not run.

**Update, save format:** saves now use ScummVM's extended format (version 5; ScummVM lists, describes
and deletes them). A cut-off file is rejected before the running game is touched. Old saves are not
read by the engine: convert them with `tools/convert_saves.py`. Syntax-checked, not run. The `saveui`
port test still uses the removed header reader, and saving from the test harnesses (port tests,
autoplay) needs a meta engine that they do not set up.

## Robustness: bad data or a bad save writes out of bounds

- `unpack.cpp:156`: a match can run past `size` and overrun `dest`.
- `script.cpp:261`, `:115`: `_scriptCount` is not clamped to `kMaxScriptCount` (17), from data or from a save.
- `script.cpp:407`: `getVarPointer` has no range check; `_systemVars` is only filled up to 34 and not zeroed, `_scriptVars` has 256 entries for a 1000-wide range.
- `actor.cpp:683`: `assert(_actors[index])` reads the array before checking the index.
- `animationmgr.cpp:95`: if no slot is free after purging, slot `-1` is written.
- `resourcemgr.cpp`: no index or size checks in any loader.
- `resource.cpp:314` and `graphics.cpp` cel and RLE drawing: unchecked run lengths (the parked P005 patch covers part of this).
- `music.cpp:69`: `globTable[13]` has 12 entries and is indexed with `cl & 0xF`.
- `scene.cpp:476`: `_bounds.size() - 1` wraps when the list is empty.

## Integration with ScummVM

- **OPL**: `OPL::MAME::makeAdLibOPL` bypasses the user's emulator and hardware choice. Use `OPL::Config::create()`; this is a blocker upstream.
- **Debug keys ship to players** (`input.cpp:187-213`): Ctrl+F/G speed hacks, Ctrl+`[ ] . ,` scene and module warps. Move them into the debugger.
- **Keymapper**: added (working tree, syntax-checked, not run), with `engines/comet/POTFILES`. The debug
  keys above are still outside it.
- **Global mutable state**: `console.cpp:36-41`, the tables and `channelTable` in `music.cpp`, `GuiOptionsMenu::_driveLetter`. It survives return to launcher.
- **Busy loops**: `screen.cpp:308` (fades: no delay, no events), `dialog.cpp:158` (speech: no delay, no `shouldQuit`).
- **Waits without `updateScreen`** (`input.cpp:270-300`): cursor and window freeze while waiting for a key, for example on the pause screen.
- **Subtitles and speech**: the voice mode ignores `subtitles`, so the launcher setting does nothing.
- **Saves**: own header with no magic; use the extended save format. `listSaves` matches `.???` (use `.###`). Descriptions longer than 255 bytes corrupt the header (`saveload.cpp:179`).
- **Options screen**: cancelling leaves the previewed music volume on the mixer (`comet_gui.cpp:1250`, `1019`). Check whether this is intended.
- **Console** `viewCursor` can step one past the last cel (`console.cpp:262`).

## Submission chores

- Detection entries use `AD_NO_SIZE`; add file sizes. No `ADGF_UNSTABLE`.
- `getOriginalCopyright` returns the game title, not a copyright line.
- Nothing in `po/POTFILES` although `metaengine.cpp` uses `_s()`; no credits or NEWS entry.
- `git diff --check` against the base reports 210 whitespace problems in the engine.
- `GF_DEMO`, `GF_CD`, `GF_CD_COMPRESSED` are unused.

## Cleanup (not blocking, but a reviewer will ask)

- `CometEngine` is a god class with nearly everything public ("transition phase" comments); `shadow.cpp` is a grab bag.
- `music.cpp` is the weakest file: `var0`...`var1E`, commented-out `exit(1)`, a `FIXEM`, empty `case`s. Also `_value6`, `_value7`, `_flag2` in actors.
- Pointers set to 0 one by one in the constructor with several missed (`_input`, `_talkText`, `_scriptRandomValue`); `_input`, `_talkText`, `_systemMouseCursor` are deleted at the end of `run()`. Use in-class initialisers and delete in the destructor.
- `TextResource::free()` and friends shadow `::free`.
- `Dialog` keeps raw pointers into the one-table text cache (`dialog.cpp:75`): reading another table while a choice is up would dangle.
- Comments such as "Unused in Comet CD", "maybe used in Eternam", "CHECKME"; `// End of namespace Prisoner` in `resourcemgr.cpp`.

## What is good

- The default build is nearly warning-free.
- Saving is carefully gated around the game's nested loops (loading needs the same care, R03).
- `pacing.h` is small, documented and pure.
- Menu and puzzle input logic is split into pure functions that can be tested without hooks.
- sev's history is preserved, with the port as separate commits on top.

## Suggested order

1. R01, R02, R08, R10: a few lines each.
2. R04 to R07 together with the move to `OPL::Config`.
3. R03 and R09, then R11 and R12.
4. Bounds checks, debug keys and keymapper, then the chores.

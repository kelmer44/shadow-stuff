# CD original vs ScummVM engine: second audit (2 Dec 2026, Step 171)

Engine checkout `scummvm-shadow` at `8221ad8d782`. Nothing in the engine was changed.
Evidence level per row: **run** = the engine's own C++ was executed; **read+data** = engine code read against an original contract and the game files; **read** = code reading only.

## New findings

| # | Severity | What the player sees | Cause in the engine | Original | Evidence |
|---|---|---|---|---|---|
| A1 | high | **Fixed 2 Dec (Step 176, uncommitted).** After any "music off", no later song starts | `MusicPlayer::stopMusic` only sets `_playing = false`; the 11 tracks stay marked as running, so `playMusic` (which starts a song only when the query returns -1) ignores every later request | stop sends command 0x40, the tracks stop, the query returns -1 (`contracts/sound.md`, `step35_music_wrappers.md`) | **run**: `play(4)`, `stop`, `play(0)` leaves song 4 selected and `playing=0`. The scripts have 30 "music off" commands in 28 scene records; the loaded-game path also calls stop |
| A2 | high | **Fixed 2 Dec (Step 180, CD, uncommitted).** First death with all ten rows empty: the new game starts and the hero cannot walk | The death script (R03 record 0) does `player_control 0`; `importOriginalSave` does not restore the blocked-input word, and the load path skips `resetVars` | INIT.SAV holds 0 at DS:2E28 and is copied over the whole state. The opening script then waits for the hero to walk into a rectangle | read+data |
| A3 | high | **Fixed 2 Dec (2735fdf; old saves made during a choice still fail).** Loading a save made while a choice menu is open: assertion / crash (or the wrong jump) | `canSaveGameStateCurrently` is always true (GMM, autosave); the `Dialog` object is not saved; the script keeps `kScriptDialogRunning`, so `processScriptDialog` indexes an empty item list. A dialog already open also stays open after a load | the original's save screen cannot be opened during a choice | read |
| A4 | medium | **Fixed 2 Dec (`b6d3eeb`).** After loading, the selected inventory item is whatever it was before (or none); voice/text mode is not restored | `CometEngine::sync` / `Inventory::sync` omit both; `importOriginalSave` skips the 30-byte block | the save carries DS:55C..579: selected item DS:55E, voice mode DS:568, palette state DS:566 (`contracts/menus.md`) | read+data |
| A5 | medium | **Fixed 2 Dec (CD and floppy, `5755291`).** Loading from the flashback (or from the intro) keeps the wrong palette in the loaded game | `_paletteStatus` and `_gamePalette` are neither saved nor reset on load | the load screen restores the normal palette when DS:566 is 1 | read |
| A6 | medium | **Fixed 2 Dec.** Autosave moved to slot 999 (`00e62d2`); startup now accepts `save_slot` up to 999 (CD and floppy). ScummVM's autosave uses slot 0, which is the first row of the in-game save screen; with a manual save there it opens a warning dialog during play | `getAutosaveSlot()` not overridden | (ScummVM feature, no original counterpart) | read |
| A7 | low | **Fixed 2 Dec (`b5ee538`; CD only, floppy was already right).** Text-only mode: the choice menu is updated twice per tick (highlight colour animates at double speed) | `TalkText::update` calls `updateTextDialog` (which updates the dialog) and then updates the dialog again | once per tick (`1b34:0caf`) | read |
| A8 | low | After "game over -> no save" the first lines can use the death scene's text table and voice file until a script sets another; game speed is not reset | `importOriginalSave` does not read DS:2E16 (text table) or DS:2E12 (speed) | both are part of the copied state | read+data |
| A9 | low | **Fixed 2 Dec (uncommitted; CD and floppy; restart also ends the zoom on CD, where the original keeps it: user decision).** A zoom active at load time stays active | `_zoomFactor` is not reset | save and load screens clear DS:3D46 | read (writers found by scanning the executable) |
| A10 | low | **Fixed 2 Dec (`4bbcccb`; CD and floppy).** Both keys removed. F7 / F9 quicksave and quickload a file `comet.000` shared by all targets | debug keys left in `cometMainLoop` | none | read |

## Suspected, not established
- Choice accepted in text+voice mode: the hero is put in a scripted animation (as the original does), but the engine never runs the "speech finished" restore for it.
- `_talkAnimIndex` is not saved: a save made while an actor talks may leave the talking pose after loading.

## Already known and still open (from `PORT_WORKLIST.md`, in case your bugs are among them)
P005 bounds patch parked, P022 dotted line parked, P058 save/load messages parked, P059 no import of the original's CTUn.SAV, P099 inventory click quirk parked, P093 / P102 few-pixel polygon differences, P104 inventory arrows unclear, game speed kept in the ScummVM settings instead of the save.

## Not covered by this pass
Gameplay past the CD intro has never been compared with the running original. Not re-examined here: graphics primitives, resource loaders, puzzle, copy protection, floppy paths, `animationmgr` slot lifetime across chapters (read once, no conclusion), anything that needs ears or eyes.

## Why earlier work missed A1 to A5
Tests compared one routine or one screen loop from a prepared state. These bugs live between calls: stop **then** play, die **then** restart, save **then** load. The music test loaded a song and ticked it but never called `stopMusic` / `playMusic`; the co-run covers the intro without input or loading; the save format was declared "ScummVM's own" and its list of fields was never checked against the original's saved block.

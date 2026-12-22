# Comet engine: a maintainer's overview

Where things are in `engines/comet`, and how they fit together.

Written 12 December 2026 from the `point-and-click-v2` checkout of `scummvm-shadow` (that is `shadow-adapt`, plus the point and click work, plus three staged files). It replaces the 27–28 November [overview](archive/ENGINE_OVERVIEW.html) and [code guide](archive/ENGINE_GUIDE.html), which predate most of the December changes. It was written by reading the source; nothing was built or run for it.

[Index](README.md) · [Glossary](glossary.md) · previous: [Timing](05-timing.md) · next: [Exploring and debugging](07-exploring.md)

**Note, 22 December 2026:** on the current branch the optional point and click files are in `engines/comet/pointandclick/`, and `walkpath.*` is now `pathfinding.*`.

## 1. The engine in one paragraph

This is a port of a 1993 DOS adventure, built on sev-'s `comet` engine and then corrected against the original executable. It runs **Shadow of the Comet** (CD, floppy, two demos) and **Lovecraft Museum**. The game is a set of **chapters** (called `module` in the code), each made of **scenes** (rooms). A room is a painted background, some scenery pieces drawn over it, up to 11 **actors**, and a set of small **bytecode scripts** that hold nearly all the game logic. The engine's job is to run those scripts, move and draw the actors, and show the game's own menus. It runs at a fixed tick of about 14–15 per second and has its own loops, as the DOS program did.

## 2. File map

Sizes are rough line counts.

| Area | Files | What is in it |
|---|---|---|
| Core | `comet.cpp/h` (350/420) | `CometEngine`: construction, `run()`, start-up, the shared state |
| **Game loop** | `shadow.cpp` (1300) | The tick, the main loops, key handling, room changes, cut scenes, sound calls. **Start here.** |
| Scripts | `script.cpp/h` (1060) | The interpreter and all its opcodes (`o1_*`) |
| World | `scene.cpp/h` (620) | Floor outline, exits, blocking rectangles, pick-up items |
| Actors | `actor.cpp/h` (720) | Movement, collisions, animation, drawing an actor |
| Menus | `comet_gui.cpp/h` (2640) | Every full-screen page: inventory, verb bar, journal, map, menu, options, puzzle, save/load, copy protection |
| Talking | `talktext.cpp/h`, `dialog.cpp/h` | Speech bubbles and voice; the dialogue choice menu |
| Drawing | `graphics.cpp/h` (1220), `screen.cpp/h` (480) | Shapes and sprites; fonts, palettes, fades, zoom, transitions |
| Data | `resource.cpp`, `resourcemgr.cpp`, `animationmgr.cpp`, `unpack.cpp` | File formats, the sprite slots, the decompressor |
| Input | `input.cpp/h` | Events turned into the flags the game reads |
| Sound | `music.cpp/h` (670) | AdLib (OPL) music player |
| Save | `saveload.cpp` | ScummVM saves; reading the original `INIT.SAV` |
| Small | `inventory.*`, `pacing.h` | Item states; timing arithmetic |
| Optional | `pointclick.*`, `walkpath.*` | Point and click (experimental, **only on the point and click branch**) |
| Glue | `detection*`, `metaengine.cpp`, `console.*` | Game recognition, launcher options, debugger commands |

## 3. Start-up

`CometEngine::run()` in `comet.cpp`:

1. Sets 320×200 and registers the settings.
2. Creates the subsystems (`Screen`, `ScriptInterpreter`, `Scene`, `ResourceManager`, `Input`, `TalkText`, `Gui`, `MusicPlayer`).
3. Picks the start room by version: CD chapter 9 (intro), floppy chapter 5, demo chapter 0, Museum chapter 0 scene 43.
4. `initAndLoadGlobalData()` loads the permanent things from `RES.PAK`: font, speech bubble, hero sprite, icons, palettes, cursors.
5. Loads a launcher save, or plays the intro (`introMainLoop()`; the floppy then asks the copy protection question).
6. Enters `cometMainLoop()` or `museumMainLoop()`.

## 4. The main loop and the tick

```
cometMainLoop()                       shadow.cpp
 ├─ handle events, special palettes, puzzle request
 ├─ handleKeyInput()                  opens menus, sets look/get/talk
 ├─ updateGame()                      one tick
 └─ afterwards: title load menu, inventory follow-ups
```

`updateGame()` returns early until a tick is due. A due tick does this, **in this order** (order matters):

1. Change chapter or room if the requested one differs from the current one.
2. Copy the background into the work screen.
3. Apply the look and get verbs.
4. Turn the held direction into the hero's walk.
5. `runAllScripts()`.
6. Advance actor animations, then actor movement.
7. Build the draw list (scenery and actors, sorted by y) and draw it.
8. Draw speech and labels.
9. `updateScreen()`, then clear the verb flags.

**Timing** is in `pacing.h`. The `game_speed` setting (0–15) maps to the original's wait: the default is 8 on CD (15 ticks per second) and 13 on floppy (14 per second). Ctrl+F halves the delay and Ctrl+G removes it.

**Loops inside loops.** Menus, cut scenes (`playCutscene`), pause and several waits run their own loop and do not return until done. That is why `_saveBlocked` exists: saving is refused while one of them is active.

## 5. Changing rooms

A script or an exit only *requests* a change by setting `_moduleNumber` / `_sceneNumber`. The next tick acts on it:

- `updateModuleNumber()` switches the three per-chapter files: `aNN.pak` (sprites), `dNN.pak` (backgrounds), `rNN.cc4` (scripts).
- `updateSceneNumber()` frees the room's sprites, loads the room's scripts and runs **script 0**, which sets the room up (background, floor outline, exits, actors).
- `handleSceneChange()` puts the hero at the matching exit and starts the transition or scroll.

## 6. Scripts

This is where the game's behaviour lives. **A bug in "what happens" is usually here or in the data; the data is never edited.**

- Each room has one record in `rNN.cc4`, holding up to 17 scripts.
- Script 0 runs once on entry. The others start stopped, are started by script 0 (or each other), and each runs once per tick until it **yields**.
- A yielded script can be waiting for a walk, a sleep, an animation, another script, a dialogue choice or speech. The bits are `kScript*` in `script.h`; `runScript()` checks them before going on.
- Opcodes are registered in `setupOpcodes()`; **an opcode's number is its position in that list**. `o1_nop` fills unused numbers.
- Arguments are read with the `ARG_BYTE`, `ARG_INT16`, `ARG_VAR`, `ARG_VALUE` macros.

Script variables (`getVarPointer`):

| Numbers | Meaning |
|---|---|
| 0–34 | Views onto live engine values: actor life and position, previous room, keys, random result (`initSystemVars`) |
| 1000–1255 | Story variables (`_scriptVars`) |
| 2000–2255 | Inventory item states |

The engine also reads a few story variables itself, for example index 9 to open the puzzle, and 7 and 8 to block the map.

## 7. Actors, walking and collisions

- There are 11 actors. **0 is the hero; 10 is the talking portrait.**
- Walking has no path finding. An actor moves along one axis, then the other. Each animation frame carries its own step size.
- `updatePosition()` tests the next position against the floor outline, exits, blocking rectangles and other actors. On a hit it tries a simple detour (`moveAroundObstacle`, `moveAroundSceneBounds`).
- Blocking rectangles come from the scenery overlay and from script opcodes.
- "Is the hero here?" is always a rectangle overlap. Look and talk zones exist only as tests inside scripts; scenery has no names in the data.

## 8. Files and resources

| Files | Content | Loader |
|---|---|---|
| `*.PAK` | Sprites (`.VA2`), backgrounds, samples (`SMP.PAK`), music (`MUS.PAK`), palettes, font | `PakResourceLoader`, with `DecompressImplode` |
| `*.cc4` | Room scripts (`rNN`) and language text (`e`, `s`, `d`, `i`, `t` for French) | `CC4ResourceLoader` |
| NAR files | CD voice lines | `NarResourceLoader` |
| floppy `RES.PAK` entry 0 | One bundle holding all permanent data | `loadRawFromRaw` |

`ResourceManager` loads; the classes in `resource.h` parse. A sprite file has **elements** (lists of drawing commands: polygons, lines, bitmaps) and **frame lists** (animations). `AnimationManager` holds up to 20 loaded sprite files in **slots**; actors refer to a slot number.

## 9. Drawing and palettes

- Everything is drawn into one 320×200 8-bit work screen and copied out once per tick. There are no dirty rectangles.
- `CometSurface` (`graphics.cpp`) does the primitives. It deliberately copies the original's line and polygon rounding, so do not "simplify" it onto ScummVM's line drawing.
- Depth is painter's order by y, which is how the hero goes behind scenery.
- Sprites have no palette of their own. **Palette switches are hard-coded by chapter and scene** in `updateScreen()` and `cometMainLoop()` (intro, flashback). Scripts control brightness, red/white tints and fades.

## 10. Input, menus and speech

- `Input` keeps several different notions of "a key": the current key, the last key scripts see, the held direction bits, and the mouse buttons. Read `input.h` before changing any of them.
- `handleKeyInput()` in `shadow.cpp` is the key map: T talk, G get, L look, O inventory, U use, D menu, M map, I journal, P pause, Tab or right button for the verb bar.
- `Gui::run(page)` is the single entry to every menu. Each page is a `GuiPage` with its own loop. Pages can stack.
- Many pages have small **static functions** holding the rules (`moveSelection`, `applyCdInput`, `slideRowTiles`). They exist so the tests can call them without a screen. Keep them that way.
- `TalkText` handles speech: text length gives the duration; on CD the voice mode is text (0), both (1) or voice (2). `Dialog` is the choice menu and hands the chosen script position back to the interpreter.

## 11. Sound and saves

- **Music:** an AdLib player in `music.cpp`, driven by the OPL timer. **Known difference:** in 13 songs the original never sounds voices 6–8, but the engine plays them. A faithful version exists and is parked (see section 16).
- **Samples and voice** share one handle (`_sampleHandle`), so only one plays at a time, as in the original.
- **Saves:** `sync()` in `saveload.cpp` lists everything that is saved. Version 5, oldest accepted 3. To add a field, raise the version and pass it as the minimum version of that field.
- A new game restart reads the original's `INIT.SAV`. That importer is not exposed for a player's old DOS saves.
- The `originalsaveload` option swaps ScummVM's dialogs for the game's own screens.

## 12. Versions

Flags come from the detection table: `isFloppy()`, `isDemo()`, `isEarlyDemo()`, plus `getGameID()` for the Museum. The demos also count as floppy.

The floppy is an **earlier build** of the program, not the CD without voice. It differs in data layout, timing, keyboard-only controls and many menu details. **Check both versions for every fix before guarding it with a flag.**

## 13. Answering a bug report

| Symptom | Look in |
|---|---|
| Wrong event, stuck puzzle or cut scene | `script.cpp`; run with `--debugflags=script --debuglevel=2` |
| Walking, getting stuck, exits | `actor.cpp`, `scene.cpp`; console `walkBoxes`, `toggleRects` |
| Wrong picture, clipping, layering | `graphics.cpp`, `drawSpriteQueue` |
| Wrong colours | `updateScreen`, `screen.cpp` palette functions |
| A menu | `comet_gui.cpp`, the matching `Gui*` class |
| Speech timing, voice | `talktext.cpp` |
| Speed | `pacing.h`, `isTickDue`; check the user's `game_speed` setting first |
| Crash loading data | `resourcemgr.cpp`, `resource.cpp`; check the file checksums |

Debugger commands: `module`, `scene`, `var`, `giveItem`, `takeItem`, `voice`, `walkBoxes`, `zones`, `toggleRects`, `showActorNum`, `testPuzzle`, `puzzleCheat`, `testBeamRoom`. Debug channels: resource, animation, saveload, script, text, collision, screen, sound.

**"Is this a bug or the original?"** Much odd-looking code is copied behaviour. Check before changing:

1. `re/PORT_WORKLIST.md`, `re/FLOPPY_WORKLIST.md`, `re/CD_REAUDIT.md`: known differences and why each change was made.
2. `re/contracts/`: how the original routine behaves, per subsystem.
3. The original itself in DOSBox-X.

## 14. Testing

No tests live in the engine, by project rule. They are in [`shadow-stuff/re`](../re/):

- `port_tests/` (`./run.sh`): compiles the engine's own `.cpp` files and compares their output with the original routines.
- `autoplay/`: replays written routes through the game. It works on a **copy** of the engine with a patch applied, so recopy and rebuild after engine changes.

As of 12 December, the story routes had passed on Spanish floppy and on German and French CD; the Italian story had not been run.

## 15. Branches and rules

- `shadow-adapt`: the main line. sev-'s history replayed on upstream, then the port and fixes.
- `point-and-click-v2`: `shadow-adapt` plus the optional point and click interface.
- `shadow-history`: the untouched replay of sev-'s commits.
- Engine comments carry no executable addresses; provenance stays in the research notes. Comment only what is not obvious.

## 16. Weak spots to know about

- `CometEngine` is large and mostly public; many classes reach into it through `_vm`.
- Much state is implicit: magic chapter/scene numbers, story variable indexes, palette status.
- `module` means chapter and `item` sometimes means actor. These names are inherited.
- The engine is still flagged unstable in detection.
- `re/CD_REAUDIT.md` row A8 is open: after "game over, no save", the first lines can use the death scene's text table and voice file, and the game speed is not reset.

## 17. Parked work (not in the engine)

| What | Where | Note |
|---|---|---|
| Silent AdLib voices (P061), option `music_all_voices` | `git stash list`: "music option reapplied 2 Dec" | Faithful behaviour was decided on 25 November; applying it is still your call |
| Original save/load screens with scrolling and more slots | `git stash list`: "scrolling original save/load screens" | |
| "Game saved" and other save messages (P058) | `re/pending_engine/save_messages_P058.patch` | The box vanished almost at once when tried |
| Bounds checks for bitmap and polygon drawing (P005) | `re/patches/P005_bounds_graphics.patch` | Left for last |

Stash positions shift, so find them by their message. Other stashes and patches exist that were not reviewed for this document.

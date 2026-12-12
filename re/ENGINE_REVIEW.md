# engines/comet: code review

3 December 2026, `shadow-adapt` at `4b7b0c27054` (about 15k lines). Reviewed as an upstream
submission. Nothing in the engine was changed.

**Update 11 December 2026 (evening).** The whole document was read again against the code at
`8dd6e4af8b9`. Every finding now has a state: the work list below has a Status column, and the tables of the
final review have a State column (`done`, `partial`, `open`, `parked`). `done` means the change is committed
and builds, and, where a port test covers it, the test results are unchanged. **Nothing was played in the real
game**, so a `done` is not a confirmation in play. The older sections keep their original text; dated notes
say what changed.

**Method.** Source reading, a few checks against ScummVM's own `audio/`, `engines/` and `backends/`
code, and a syntax-only compile of every engine `.cpp` (no errors; three `-Wreorder-ctor` warnings:
`comet_gui.h:162`, `input.cpp:47`, `talktext.cpp:36`). The game was not run and no sanitizer was used,
so every defect below is from reading the code. Fidelity to the original is not judged here.

**Verdict.** Not ready to merge. The game logic is in far better shape than the infrastructure around
it: resource ownership, saves, music and the nested game loops need work first.

## Work list

State on 11 December 2026 (evening), `shadow-adapt` at `8dd6e4af8b9`, with FR25 staged (first written on
4 December at `f020a84abea`). **This list is the one to work from and keep current.** The sections after it are the original findings and their dated updates; their line
numbers are from `4b7b0c27054`. Everything marked done is committed. None of it has been confirmed
by running the game as far as this document records.

Status: `open`, `partial`, `parked`, `done`.

### ScummVM facilities to adopt (added 4 December)

| ID | Item | Where | Size | Status |
|---|---|---|---|---|
| A01 | Music through `OPL::Config`, with the music volume applied by the player. Applied 4 December (`5f41a182635`); `pacingMusicTickSamples` and its test cases removed 11 December (`cbfabc12ea3`). Not run | `music.cpp` | small | done |
| A02 | Honour the standard `subtitles`, `speech_mute` and `talkspeed` settings. Written, then parked 4 December: `patches/A02_speech_subtitle_settings.patch` (see "Parked items" in `PORT_WORKLIST.md`) | `talktext.cpp`, `comet_gui.cpp` | patch ready | parked |
| A03 | Offer `kSupportsChangingSettingsDuringRuntime` and `kSupportsSubtitleOptions` (after A02) | `comet.cpp` | small | open |
| A04 | Remove the redundant `syncSoundSettings()` override | `comet.cpp` | tiny | done |
| A05 | Stop reading the displayed picture back with `lockScreen`: fix the row pitch (R12), or keep our own copy or use `Graphics::Screen`; also no new surface per zoomed frame. 12 December: the three copies now go row by row at the screen's pitch (staged); the zoom surface is kept (FR31). Reading back at all is left | `screen.cpp` | small to large | partial |
| A06 | Dropped our Ctrl+D console key; ScummVM's debugger shortcut (Ctrl+Alt+D) remains. Not committed | `input.cpp`, `shadow.cpp` | tiny | done |
| A07 | Join the speech VOC pieces with a queuing audio stream (little benefit) | `resource.cpp` | small | open |
| A08 | `Common::Array`, `Common::ScopedPtr`, `nullptr` instead of raw `new`, `malloc`, `NULL` | whole engine | gradual | open |
| A09 | Extended save format and ScummVM's save list | `saveload.cpp`, `metaengine.cpp` | medium | done |
| A10 | Keymapper | `metaengine.cpp` | small | done |

### Left from the review

| ID | Item | Size | Status |
|---|---|---|---|
| W01 | Row pitch when copying the screen (R12; part of A05). 12 December: done (staged) | small | done |
| W02 | Bounds checks for bad data or damaged saves (see "Robustness"). Committed 11 December (`9e9879ade6c` to `39098c33ffd`), and the PAK loader's index, offset and length checks on 12 December (staged; all 1,658 real entries pass). P005 is parked | medium | partial |
| W03 | A failed load from the launcher is ignored: the game runs on from its startup state. 12 December: `run()` returns the load error (or `kReadingFailed` for a slot out of range) and ScummVM shows its failure dialog and returns to the launcher (staged). A first version that showed its own message and started a new game was dropped. Not run: no failing save was loaded | small | done |
| W04 | Message 7, "no files available", on the original load screen. 12 December: shown in the message box that waits for a key, then the title screen starts the new game and the game's own load screen closes (staged). Read from `112a:109f` (CD); the floppy's box not checked. Not seen on screen | small | done |
| W05 | Waits that never call `updateScreen` (cursor freezes, e.g. pause). 12 December: the four waits in `input.cpp` now present the screen every pass (staged); the other event loops already did | small | done |
| W06 | Global mutable state (`console.cpp`, `music.cpp` tables, `_driveLetter`). 11 December: `console.cpp` has none left (**wrong**, see N04: its six debug flags are still globals). 12 December: the `music.cpp` tables are `const` and private to the file, `channelTable` is a `MusicPlayer` member, `_driveLetter` is a member of the options menu (staged) | medium | partial |
| W07 | Cancelling the options screen leaves the previewed music volume: check against the original (`contracts/menus.md` records that the original does too) | tiny | open |
| W08 | Console `viewCursor` can step past the last cel. Fixed 11 December (`39098c33ffd`); the command was removed later the same day (FR29) | tiny | done |
| W09 | Submission chores: detection sizes for the English floppy and the 2011 Spanish CD text file (`s.cc4` 95d64f49) (others added, with `ADGF_UNSTABLE`, 4 Dec), NEWS (credits added 4 Dec: `engines/comet/credits.pl`) | small, tedious | open |
| W10 | Cleanup (see "Cleanup"). Done 11 December: unused functions, classes, members and the music pacing function (`a7a2804a54c`, `a4da91a5a3e`, `cbfabc12ea3`). Left: the rest of "Cleanup" and the refactor and style lists | gradual | partial |
| W11 | Test harnesses after the save change. Port tests done: they have a meta engine, `saveui` 54 / 54 and load screen 34 / 34 agree. Autoplay not checked: its engine copy and checkpoints still need updating | small | open |
| W12 | Play-test the fixes of 3 and 4 December on CD and floppy | | open |

Done from the review: R01 to R05, R07 to R11, the debug warp keys (Ctrl+F and Ctrl+G kept on
purpose), the two busy loops, the keymapper and the save format. R06 was not a real defect. R12 is done 12 December (A05, W01; staged).

Done from the final review (11 December): FR01 to FR07, FR10 to FR13, FR15, FR16, FR20 to FR25, the dead
code. Partly: FR08, FR09, FR14. Open: FR26 to FR31 and the refactor and style lists.

## Final review (11 December 2026)

`shadow-adapt` at `e474e718ee8`, read as a ScummVM developer would before merging. **Nothing in the
engine was changed by the review itself.** Line numbers are from `e474e718ee8`; the State columns below were added
later the same day, after the fixes.

**Method.** Every engine file read; a syntax-only compile with extra warnings (`-Wextra -Wshadow
-Wsuggest-override -Wextra-semi -Wunreachable-code` and others); clang's static analyzer
(`--analyze`) over every `.cpp`; a script that lists declared member functions with no definition.
Nothing was run, so every defect below comes from reading or from the tools.

**Rows of the work list above, checked again** (as found that morning; the work list holds the
current state). Still open as written: A01 (`pacingMusicTickSamples`,
`pacing.h:76`, has no caller), A05 / W01 (`screen.cpp:73`, `218`, `242` still copy `lockScreen` with
`memcpy` of 64,000 bytes), W02 (every item of "Robustness" is still in the code), W05 (the waits in
`input.cpp` never call `updateScreen`), W06, W08 (`console.cpp:272`), W09 (three `AD_NO_SIZE` entries
left). The `git diff --check` count of W10 is now 0. R01 is fixed (`resourcemgr.cpp:226`).

### Update: bounds checks applied (11 December 2026)

Committed the same day in small steps (`9e9879ade6c` to `39098c33ffd`), not played. All port test kinds give the same output
as before the change, except one probe of an archive entry that does not exist (its old result was random memory).

| Rows | State |
|---|---|
| FR01-FR07, FR10-FR13, FR15, FR16, W08 | done |
| FR08 | cel row buffer done; the run-coded bitmap part stays parked (P005) | partial |
| FR09 | `drawPolygon` done; the unwritten fill rows stay parked (P005) | partial |
| FR14 | leak fixed; the 16-bit size is kept (widening it makes the missing-entry probe crash) | partial |
| W02 | done for the decompressor, text, script, raw-bundle and voice loaders, scripts, scene, actors, slots, music. The PAK loader is unchanged (see below) |

Found while checking that real data stays inside the new limits (CD and floppy scripts scanned):
- `D.CC4` (German) text table 4 has garbage offsets after entry 490, so offsets are checked when a string is read, not at load.
- Scripts of chapter 2 (record 20) name `A02.PAK` sprites past the end of the archive (CD 51, 52; floppy 50-52).
  The engine's loader does fail on them (run on all of them; CD 50 exists). Because of this the PAK loader got no index check.
- **Checked the same day: those lines cannot run.** They need story variable 1116 == 3, which only chapter 8 (record 3,
  script 9) sets. From then on chapter 8 closes its other ways out (records 0 and 1 test 1116 < 3) and the only exit is
  to 2/25, a second copy of the same sequence that uses a sprite that exists. 2/25 leads to 1/82, 1/81, 1/80, 0/77,
  0/60 and the ending (or death), with no way back to 2/20. So it is leftover data, not a bug to fix. From reading the
  scripts (CD; floppy gates the same way); not played, and what the original does with such an entry was not looked at.
  An index check in the PAK loader is therefore possible now.

### New: memory safety (add to W02)

| ID | Weight | Where | Problem | State |
|---|---|---|---|---|
| FR01 | high | `unpack.cpp:67` | The tree depth check is one too late: `len == 17` is tested before `len++`, so a depth of 17 reads and writes `fpos[17]` of a 17-entry array. | done |
| FR02 | high | `unpack.cpp:119` | `lengths[256]` takes up to 256 × 16 entries from the tree header; `_literalTree[256]` / `_lengthTree[64]` are walked with no limit either. | done |
| FR03 | high | `scene.cpp:153`, `493` | Exit x edges are byte × 2 (up to 510) and index `_boundsMap[320]`; `initBoundsMap` writes one byte per x step with no limit. | done |
| FR04 | high | `script.cpp:616`, `621`, `714` | `o1_stopScript` and `o1_startMultipleScripts` index `_scripts[17]` with a script byte (`o1_startScript` checks); `o1_setZoomByActor`, `o1_ifSpeakTo`, `o1_ifLookAt`, `o1_ifNearActor`, `o1_actorTalk` pass a byte to `getActor`, which does not check it (the `assert` in `Script::actor`, `script.cpp:73`, is gone in release builds). | done |
| FR05 | medium | `input.cpp:74`, `inventory.cpp:48` | `kFlagsMap[5]` indexed by a script byte; `Inventory` getters take any index (variables 2000 and up go there, up to 30,767). | done |
| FR06 | medium | `talktext.cpp:294`, `talktext.h:80`, `resource.cpp:55` | `loadString` copies a whole string into `_actorTalkText[1000]` without its length. The original has the same buffer; the engine should not trust it. | done |
| FR07 | medium | `dialog.cpp:98` | `_items[0]` with a choice of zero items. | done |
| FR08 | medium | `graphics.cpp:250`, `288` | `lineBuffer[320]` but a cel is up to 4,080 wide (`width = byte * 16`); the RLE cel keeps 200 row pointers computed past the surface and indexes them with a data byte. Part of the parked P005. | partial |
| FR09 | medium | `graphics.cpp:979`, `691` | Analyzer: the polygon fill can read rows of `x1buffer` / `x2buffer` that no edge wrote. `drawPolygon` loops `size() - 1` times, which wraps on an empty list. | partial |
| FR10 | medium | `comet_gui.cpp:2115`-`2117` | `_puzzleSprite` and `_fingerBackground` are deleted and left dangling (and `_puzzleSprite` is not initialised, `comet_gui.h:201`). The puzzle's finger was set as the mouse cursor, and the cursor cache (`graphics.cpp:1152`) compares data addresses, so a later cel allocated at the same address is never shown. | done |
| FR11 | medium | `shadow.cpp:914`, `dialog.cpp:75` | A concrete case of the dangling dialog text noted under "Cleanup": while the "Illsmouth 1910" caption shows, `drawTextIllsmouth` reads table 2 every tick, which frees the table the open choice points into. Not seen in play; whether a choice can open during the caption is unchecked. | done |
| FR12 | low | `music.cpp:440`, `72` | `smallData2[22]` indexed by a song byte; `globTable` (already listed). | done |
| FR13 | low | `resource.cpp:379` | `AnimationResource::free()` deletes the elements but keeps the pointers in the arrays: a second `load()` on the same object would double-delete. No caller does it today. | done |
| FR14 | low | `resource.h:142`, `resource.cpp:305` | `AnimationCel` stores its size in `uint16` (constructor takes `uint32`), and a cel of size 0 leaks its `new byte[0]`. | partial |
| FR15 | low | `input.cpp:46` | `_blockedInput` and `_keyAscii` are not initialised; also `TalkText::_textTableIndex`, `_talkActorIndex`, `_currentText`, `Screen::_fadeStep`, `_currFontColor`. | done |
| FR16 | low | `shadow.cpp:538` | `_mouseCursors[cursorNum]` without a range check (0..6). | done |

### New: ScummVM API and integration

| ID | Where | Problem | Suggestion | State |
|---|---|---|---|---|
| FR20 | `saveload.cpp:200`-`420` | `savegame`, `loadgame`, `loadGameState`, `saveGameState` and `getSavegameFilename` repeat what `Engine` does by default (open the slot file, call `saveGameStream` / `loadGameStream`, append or read the extended header, set the play time). `getSavegameFilename` returns `c_str()` of a function-static `String`. | Drop them; use `getSaveStateName(slot)` where a name is needed. | done |
| FR21 | `comet_gui.cpp:2405` | Typing a save name disables the **whole** keymapper, global keymaps included. | Disable only the `comet-default` keymap. | done |
| FR22 | `input.cpp:236` | Only `EVENT_MOUSEMOVE` updates the pointer position; button events carry one too. On touch backends a tap arrives without a move first. | Take `event.mouse` on button events as well. | done |
| FR23 | `shadow.cpp:249`, `735`, `762` | Between ticks the main loop, `syncUpdate` and `waitForCutsceneFrame` call `updateScreen()` and `delayMillis(1)` in a loop: about 1,000 screen updates a second. On a vsync backend each call blocks, which also coarsens the timing. | Sleep until the due time (bounded), poll events, update the screen once per presented frame. | done |
| FR24 | `music.cpp:100`, `629` | A failed OPL `error()`s out of the whole engine; `playMusic` reads `MUS.PAK` from disk while holding the mutex the audio callback needs. | Warn and run without music; load first, then swap the song under the lock. | done |
| FR25 | `comet.cpp:232`, `detection_tables.h` | Music is created for any device except "no music" (MT-32 or GM picks give AdLib). No `GUIO_MIDIADLIB` / `GUIO_NOMIDI`, no `GUIO_NOSPEECH` on the floppy and demos, so the launcher offers options that do nothing. | `detectDevice(MDT_ADLIB)` and the GUIO flags. 11 December: `detectDevice(MDT_ADLIB)` and `GUIO_NOSPEECH` (floppy and demos) done. `GUIO_MIDIADLIB` and `GUIO_NOMIDI` tried and dropped: most AdLib-only engines (Igor, Tot, Sky, Queen, Gob) set neither, and the first only trims the Edit Game list. | done (staged) |
| FR26 | `metaengine.cpp:87`, `detection_tables.h` | The keymap finds the floppy by the string `extra == "Floppy"`; every CD entry also has `extra = "CD"`, which repeats `ADGF_CD` in the launcher name. | Drop `"CD"`; keep one source of truth for the version. 11 December: the "repeats `ADGF_CD`" part was wrong: `ADGF_CD` only adds `-cd` to the target name, so without `"CD"` the launcher title loses the information (checked with `--detect`). Kept. The real defect was found instead: the keymap treated the demos as CD, so they got mouse actions that their code ignores. Fixed: floppy or any `Demo`. | done (staged) |
| FR27 | `shadow.cpp:892`, `895` | `playSample` reads `ConfMan` `sfx_volume / 17` (the 17 is repeated at `comet_gui.cpp:1018`, `1251`) where the cut-scene path asks the mixer; `makeLoopingAudioStream` gets a null stream when the sample is empty. | `_mixer->getVolumeForSoundType` / `isSoundTypeMuted`; check the stream. 11 December: the volume now comes from the mixer, the 17 is one named constant, the empty-sample case returns; mute is left to the mixer so the sample keeps its timing. | done (staged) |
| FR28 | `scene.cpp:33`, `script.cpp:77`, `saveload.cpp` | `int` fields (script sleep counter, loop counter, zone edges, scene item x / y) are saved with `syncAsUint16LE`: a negative value loads back as 65,535 and up. | `syncAsSint16LE` for signed fields. 11 December: every `int` field of the script, the exits, the scene items, the zoom and the background index; the `int16` fields were already right (the serializer casts). The file layout is unchanged, so saves made before read back as before, with `0xFFFF` now giving -1. | done (staged) |
| FR29 | `console.cpp:253`-`298` | `viewCursor` runs its own render loop from inside the debugger; `dumpResource` neither checks the loaded buffer nor the opened file, and puts a `DumpFile` on the heap. | Draw from the game loop, or drop the command; check results. 11 December: both commands removed (little use now). | done (staged) |
| FR30 | `unpack.h:30` | `HufNode` and `DecompressImplode` are in the global namespace: a clash waits for the next engine with the same names in a static build. | Move into `Comet`. 11 December: done. ScummVM's `decompressDCL` was checked and cannot replace it (DCL has fixed code tables, Comet's entries carry their own trees). | done (staged) |
| FR31 | `screen.cpp:179` | A new 64,000-byte surface for every zoomed frame (part of A05). `CometSurface` re-implements clip rect, ownership, `grabRect` / `putRect`. | `Graphics::ManagedSurface` and `copyRectToSurface`. 11 December: the per-frame zoom surface is gone (one surface kept by `Screen`). The `ManagedSurface` move of `CometSurface` is not done: it is the base of all drawing code. 12 December correction: `ManagedSurface` has no clip rectangle of its own (only a helper that clips a blit), so that part of the finding was wrong; it was also added in March 2016, after `CometSurface` (January 2016). The pitch of the `lockScreen` copies is A05 / W01. | partial (staged) |

### New: dead code

**State, 11 December 2026: done** (`a7a2804a54c` functions, `a4da91a5a3e` classes and members, `cbfabc12ea3`
the pacing function). Kept on purpose: `_beepCount` (a port test reads it) and `TalkText`'s own portrait
counters. The build artefacts in the last bullet are still there and still untracked.

- **44 member functions declared and never defined:** 40 in `CometEngine` (`comet.h`: `shutdown`, `initGame`,
  `getGameFile`, `detectGame`, the `actor*` group from `actorInit` to `actorStartWalking`, `stopText`,
  `updateText*`, `setText`, `blockInput`, `unblockInput`, `getActor`, `drawSceneExits`, ...; left behind when
  they moved to `Actor`, `TalkText` and `Input`), 3 in `Screen` (`screen.h:92`-`95`, the interpolated draws)
  and `FontResource::setColor` (`resource.h:77`). Also the free function `plotProc` (`comet.h:466`).
- **Unused types and values:** `GenericResource` (`resource.h:47`), `PaletteResource` (`resource.h:216`), the
  `kMouse*` enum (`comet.cpp:57`), `pacingMusicTickSamples` (A01).
- **Fields written and never read:** `CometEngine::_portraitTalkCounter`, `_portraitTalkAnimNumber`
  (`comet.h:248`; `TalkText` has its own), `_beepCount` (`comet.h:331`), `_isSaveAllowed` (never cleared,
  so the test in `canSaveGameStateCurrently` is always true), `_console` (`getDebugger()` holds it).
- **No unneeded tracked files.** The local build leaves untracked, ignored artefacts in `engines/comet/`
  (`*.o`, `libcomet.a`, a stale `pointclick.o` from the parked point-and-click branch); they are not in git.

### New: reuse and refactoring

- `clipPolygonLeft/Right/Top/Bottom` (`graphics.cpp`) are one routine four times, with arrays passed as
  `Array**` and `new` / `delete` per call: one helper over the axis, arrays by value.
- The run-length row decoder is written three times (`drawAnimationCelSprite`, its clipped-row skip, and
  `decompressAnimationCel`).
- `const bool wasBlocked = _saveBlocked; ... _saveBlocked = wasBlocked;` appears 11 times (`screen.cpp` 4,
  `shadow.cpp` 3, `comet_gui.cpp` 3 with `Gui::run`, `input.cpp` 1): a small RAII guard.
- The "loop until X: `handleEvents()`, `delayMillis()`" pattern is in about a dozen places (`input.cpp`,
  `screen.cpp`, `dialog.cpp:158`, `showMessage`, `syncUpdate`, `waitForCutsceneFrame`): one wait helper,
  which is also where FR23 and W05 get fixed once.
- The palette swaps in `updateScreen` and `cometMainLoop` (backup, copy into game and screen palette,
  clear, set) are the same five lines six times.
- `Scene::syncExits/SceneItems/Bounds/BlockingRects` are one template over the element type.
- Script opcodes: 104 heap `Functor1Mem` objects plus a parallel `_opcodeNames` array (`script.cpp:123`)
  can be one static table of `{name, member function}`.
- `AnimationFrame` (8 bytes), `AnimationCommand` and the interpolated commands are allocated one by one and
  kept as pointer arrays; arrays of values remove the destructor loops.
- `ResourceLoader` is a virtual base used only through templates, with empty constructors and destructors,
  and every load reopens the archive (`resourcemgr.h:44`): three free functions would do.
- `320`, `200`, `64000` and `768` are literals throughout: named constants.
- Several `static` rule functions in `comet_gui.h` take 10 to 16 reference parameters
  (`cdPuzzleApplyInput`, `applyCdInput`): a small state struct each.

### New: style a reviewer will flag

**State, 12 December 2026:** `override` (35) and stray semicolons (14) done (`ec126d941d2`); namespace-closing
comments and unused includes done (being committed). Left: `0` / `NULL` / `nullptr` mixed (A08), the debug
channel numbering, and `comet.h` including much that every file then gets.

- 38 virtual overrides without `override` and 14 stray semicolons (`comet_gui.h`, `resource.h`,
  `resourcemgr.h`, `graphics.h`).
- `0`, `NULL` and `nullptr` mixed; `// End of namespace Gob` (`music.h:137`); five headers close the
  namespace without the comment.
- `comet.h` includes about 20 headers and every file includes it; many `.cpp` include headers they do not
  use (`input.cpp` audio decoders, cursor and primitives; `shadow.cpp` and `animationmgr.cpp` likewise).
- Debug channels are bit values (`1 << n`); engines now number them 1, 2, 3 (works either way).

### What the tools found clean

No new compiler warnings beyond the two style groups above. Analyzer hits not listed are false positives
(`graphics.cpp:1083` cannot be reached with a null command; the `pcm` "leak" in `resource.cpp` is owned by
the stream) or dead stores (`comet_gui.cpp:348`, `552`, `697`, `1589`; `music.cpp:423`, `520`, `572`).

### Suggested order

1. FR01 to FR05 and the existing W02 list together: one pass of index checks on data and saves. **Done.**
2. FR20, FR21, FR22, FR24: small, and each one a reviewer will ask about. **Done**, with FR23 and FR25.
3. The dead declarations and fields: a deletion-only commit. **Done.**
4. FR23 with the wait-helper refactor (also W05), then the other refactors as separate commits. FR23 was done
   on its own (one helper, `presentAndSleep`, for the three waits); W05 and the refactors are open.
5. Left: FR26 to FR31, W03 to W07, W09, A02, A03, A05 / W01 / FR31, A07, A08, the PAK loader index check, P005.

## Second look (12 December 2026)

`shadow-adapt` at `bb21e609b96`. Nothing was changed. Read for newer ScummVM APIs and for anything the earlier
passes missed. Most engine files were read; `comet_gui.cpp`, `script.cpp`, `actor.cpp`, `scene.cpp`, `music.cpp` and
`graphics.cpp` only in the parts a search pointed to. From reading; nothing was run or played.

| ID | Weight | Where | Finding | Suggestion | State |
|---|---|---|---|---|---|
| N01 | medium | `talktext.cpp` (`updateTalkAnims`, `playVoice`) | The portrait's mouth follows `getMillis() - _voiceStartTime`. ScummVM's global menu pauses the mixer but not the clock, so after it the mouth is out of step with the voice for the rest of the line. CD only. | `_mixer->getSoundElapsedTime(_sampleHandle)`. The lip-sync port test uses a virtual clock and would need the same change. | done (in the working tree) |
| N02 | medium | `metaengine.cpp` (`initKeymaps`) | No gamepad defaults: nothing is mapped to `JOY_A` and friends, so on a console or handheld the click and verb actions start unbound. 76 engines set them. | Add `JOY_*` defaults to the actions. | open |
| N03 | low | `resource.cpp` (`AnimationResource::internalLoad`, `loadOffsets`, `SoundResource::makeAudioStream`), `shadow.cpp` (`initAndLoadGlobalData`) | The sprite parser has no bounds checks (the offset count and cel sizes come from the file and can underflow or ask for gigabytes); the joined voice pieces trust their block sizes; the palettes are copied as 768 bytes without checking the entry's size. Only damaged data. This is a gap in W02. | Same treatment as the other loaders. | open |
| N04 | low | `console.cpp:32`-`37`, `console.h` | Six debug flags are mutable globals. W06 wrongly said the file had none. | Make them members and reach them through the console. | open |
| N05 | tiny | `comet.cpp` (`run`), `comet_gui.cpp:366` | ScummVM already registers the defaults of the extra options (`registerDefaultSettings`), so three of the five `registerDefault` calls repeat it; `hasKey(x) && getBool(x)` repeats it too. | Keep only `text_speed` and `game_speed`. | open |
| N06 | optional | `metaengine.cpp`, `input.cpp` | The keymap sends made-up key presses. Current engines use custom engine actions (`EVENT_CUSTOM_ENGINE_ACTION_START`). | Worth it only if a reviewer asks: the game's scripts read key codes, so a translation would still be needed. | open |
| N07 | tiny | `graphics.cpp` (`BaseMouseCursor::setCursor`), the `sync` functions | `CursorMan.replaceCursor` takes a `Surface`; `Common::Serializer::syncArray` covers the array loops. | Cosmetic. | open |
| N08 | feature | `talktext.cpp` | No text to speech. Many current engines offer it (`Common::TextToSpeechManager`); it would mostly help the floppy, which has no voices. | A feature, not a fix. | open |

## Must fix: crashes, lost data, broken platforms

**Review note, 11 December 2026:** R01 to R05 and R07 to R11 are fixed and committed (the work list says
so); R06 was not a defect; **R12 was open until 12 December** (A05, W01: the three `memcpy` of 64,000 bytes in `screen.cpp`
ignored the pitch; now copied row by row, staged). The dated updates below describe the state on 3 and 4 December and are kept as
written.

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
(CD only; the floppy has none). Message 7, "no files available", was still missing then (done 12 December, W04). A failed load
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

**Review note, 11 December 2026:** done except the PAK loader (`resourcemgr.cpp`, no index check, kept as
it is because real data points past the end of `A02.PAK`) and the cel and RLE parts of P005. See "Update:
bounds checks applied" and rows FR01 to FR16.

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

**Review note, 11 December 2026:** done: OPL (`OPL::Config`), debug keys, keymapper, busy loops, the extended
save format, `listSaves` pattern, the console `viewCursor` step. Still open: waits that never call
`updateScreen` (W05), subtitles and speech settings (A02, parked), the options-screen music volume (W07),
global mutable state (W06, partly).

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

**Review note, 11 December 2026:** `git diff --check` is clean (W10). Done: `ADGF_UNSTABLE`, `getOriginalCopyright` (no longer
in the code), the unused `GF_CD` flags (gone). Still open: file sizes for three detection entries (`AD_NO_SIZE`),
the NEWS entry (credits file added 4 December). Not checked: `po/POTFILES`.

- Detection entries use `AD_NO_SIZE`; add file sizes. No `ADGF_UNSTABLE`.
- `getOriginalCopyright` returns the game title, not a copyright line.
- Nothing in `po/POTFILES` although `metaengine.cpp` uses `_s()`; no credits or NEWS entry.
- `git diff --check` against the base reports 210 whitespace problems in the engine.
- `GF_DEMO`, `GF_CD`, `GF_CD_COMPRESSED` are unused.

## Cleanup (not blocking, but a reviewer will ask)

**Review note, 11 December 2026:** all items here are still open (W10); the dangling dialog text was fixed
as FR11.

- `CometEngine` is a god class with nearly everything public ("transition phase" comments); `shadow.cpp` is a grab bag.
- `music.cpp` is the weakest file: `var0`...`var1E`, commented-out `exit(1)`, a `FIXEM`, empty `case`s. Also `_value6`, `_value7`, `_flag2` in actors.
- Pointers set to 0 one by one in the constructor with several missed (`_input`, `_talkText`, `_scriptRandomValue`); `_input`, `_talkText`, `_systemMouseCursor` are deleted at the end of `run()`. Use in-class initialisers and delete in the destructor.
- `TextResource::free()` and friends shadow `::free`.
- `Dialog` keeps raw pointers into the one-table text cache (`dialog.cpp:75`): reading another table while a choice is up would dangle.
- Comments such as "Unused in Comet CD", "maybe used in Eternam", "CHECKME"; `// End of namespace Prisoner` in `resourcemgr.cpp`.

## What is good

**Review note, 11 December 2026:** still true. The first draft's "Suggested order" at the end of this
document is superseded by the work list.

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

**N01 done, 12 December 2026** (not committed, not played): the mouth is timed by `getSoundElapsedTime`, `_voiceStartTime` is gone. Kind `lipsync`: 3,200 of 3,200, including 80 runs with the mixer paused half way; mutant `ls_clock` (the old clock) fails 40 of those 80.

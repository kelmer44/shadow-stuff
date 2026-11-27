# port_tests: running the ScummVM engine's own C++ against the original (harness H1)

Row P001 of `re/PORT_WORKLIST.md`. Built in Step 38.

## What it does, in plain words
The ScummVM port (`scummvm-shadow/engines/comet`) is written in C++. We want to know, routine by routine, whether it does the same as the original game. This folder compiles **the engine's own `.cpp` files, unchanged**, into a small test program, feeds it inputs prepared in Python, and checks its output against what the original produces (or against a Python model already proven identical to the original in Unicorn).

Nothing inside the ScummVM checkout is edited, built or linked into: we read its headers, compile its `.cpp` files into `build/obj/` *here*, and link its already built libraries (read only). Project rule kept: no test hooks in the engine.

## How to run it
```
cd re/port_tests
./run.sh                      # build, make cases, run, compare, run the mutants, run the compiler-level check
```
Takes about three minutes (most of it making the expected bytes with the Python decoder, 25 s, and running the program 6 times, 30 s each). It needs the CD game folder and the floppy folder (defaults are the usual ones on this Mac; pass them as arguments to `run.sh` otherwise) and a built ScummVM (its `.a` libraries and generated `config.h`; default is the out-of-tree build `~/Desktop/source/scummvm-shadow-build`, override with `SCUMMVM_BUILD`; sources and headers come from the checkout, override with `SCUMMVM_SHADOW`).

Results land in `re/`:
- `port_implode_result.txt`: the real engine against the expected bytes ("N identical, M different").
- `port_implode_mutation_result.txt`: the deliberately wrong variants; each **must** show "different".
- `port_implode_optlevels_result.txt`: the same engine file compiled at three optimisation levels.

## The pieces
| File | Role |
|---|---|
| `build.sh` | compiles chosen engine `.cpp` files unchanged + our `src/`; `./build.sh mutants` also builds the wrong variants |
| `src/stubs.cpp` | the only thing the engine needs from ScummVM's system layer: a null `g_system` and an error handler that turns the engine's `error()` into a catchable result |
| `src/runner.cpp`, `src/harness.h` | reads a case file, runs each case in its own child process (a crash or hang is a result, not the end of the run), writes a result file |
| `src/kind_*.cpp` | one file per routine under test ("kind"); `kind_implode.cpp` runs `DecompressImplode::decompress` |
| `gen/portlib.py`, `gen/gen_*.py` | write the case file (tab-separated `key=value`) and the blob of expected bytes |
| `gen/compare.py` | decides each case, prints `cases N: identical X, different Y`, saves the result file |
| `mutants/*.py` | each writes a patched **copy** of an engine file into `build/mut/` (the real file is never touched); `build.sh mutants` compiles it |

## Case format
One line per case, tab-separated `key=value`: `id`, `kind`, the arguments of the kind, and for the expected output `exp_file`, `exp_off`, `exp_len` (a range in a blob next to the case file). The result file has one line per case: `id`, `status` (ok / error / crash / timeout) and the kind's own fields (for implode: length, hash, bytes consumed, bytes written past the end, bytes that differ). The comparer recomputes the expected hash itself; it does not trust the case file.

## What compiles unchanged, and what does not (probed in Step 38)
Compiled with the checkout's own defines, each `.cpp` on its own:
- **All 14 probed files compile unchanged**: `unpack, graphics, resource, resourcemgr, screen, scene, talktext, input, script, actor, animationmgr, dialog, inventory, music`. Compiling is cheap; *linking* is where they differ.
- `unpack.cpp`: needs only `error()`. Links with `libcommon.a` + our stub. This is what the first routine uses.
- `graphics.cpp` (lines, pixels, rectangles, polygons, type-10 bitmaps): links with `libgraphics.a`, `libcommon.a` and `libformats.a`, no stand-in `comet.h` needed. A test program that creates a surface and draws a line ran. The drawing routines now have their case kind, `kind=draw` (Step 40, see below).
- `resource.cpp`: also needs `libaudio.a`, `libcompression.a` and the codec libraries (`-lvorbisfile -lvorbis -lFLAC -logg -lmad -lfaad -lz`) just because it makes a VOC audio stream, plus the drawing routines above. Linked and ran an empty test fine.
- `screen.cpp`, `scene.cpp`, `talktext.cpp`, `input.cpp`, `script.cpp`, `actor.cpp`, `dialog.cpp`, `music.cpp`: compile, but each leaves 11 to 82 undefined symbols, nearly all members of `CometEngine` (the engine class in `comet.h`). Using them needs either a stand-in `comet.h` that declares just the members they touch (the plan in section 7 of the worklist) or linking `comet.o` and everything it drags in (`OSystem`, mixer, saves, the whole front end). Not attempted; the stand-in route is still the plan, to be done per routine.
- `comet.cpp` / `comet_gui.cpp` / `metaengine.cpp` / `detection.cpp` / `saveload.cpp` / `shadow.cpp`: not probed for linking; they are the glue to the rest of ScummVM, which H1 does not need.

Pitfalls met: ScummVM's `forbidden.h` breaks the standard C++ headers if they are included after its own headers (our stub includes the standard ones first); the SDL include path is needed only because `scummsys.h` asks for `SDL_endian.h`; `libcommon.a` alone has an unresolved `parsePoFile` (it lives in `libformats.a`); the real `error()` exits, so we install ScummVM's own error-handler hook to turn it into an exception.

## kind=draw (Step 40)
`src/kind_draw.cpp` runs one primitive of the engine's `CometSurface` (graphics.cpp, unchanged) on an empty 320x200 screen and compares the whole screen with the expected one. Expected screens come from the ORIGINAL routines run in Unicorn by `tools/emu_raster.py` (`Real`, needs `re/.venv` and SHADOW.EXE), stored sparse. `gen/gen_draw.py` makes 2,092 cases: pixel, hline, line, fill rect, rect outline, convex and arbitrary polygon, each with the full screen as clip window and with a random smaller one. Results: `port_draw_result.txt`; three mutants of graphics.cpp (`mutants/draw_*.py`) in `port_draw_mutation_result.txt`. The mutation check for draw counts only cases that were identical with the real engine (`--baseline`), since many cases already differ for real. A difference here is a finding about the engine, not a harness failure: `run.sh` prints the per-primitive table.

**Step 51 additions to kind=draw:** the fill-rectangle cases now give the primitive sorted corners (the rectangle command sorts them before it calls the primitive, as the engine's `drawRectangle` now does); an `edge` group puts points, horizontal lines and rectangles exactly at and one pixel outside the window edges (random positions almost never hit them: a window-edge mutant survived the random cases); every case generator now refuses duplicate case ids (results are matched to cases by id; a duplicate id in the first version of the `edge` group made its results meaningless until found).

## kind=pak (Step 42)
`src/kind_pak.cpp` runs the engine's `PakResourceLoader::load` (resourcemgr.cpp, unchanged) on one entry and compares length and hash of what it returns. Files are served from a directory by a small `Common::Archive` of ours (no ScummVM filesystem layer needed). `gen/gen_pak.py` writes 1,658 real cases (every entry of the CD and floppy PAKs; expected = pakdec.py) and 14 synthetic ones: a PAK built by the generator whose entry headers carry an extension block (X = 0 to 400); the expected bytes of those are what the ORIGINAL loader 1ecd:000a returns for the same file, run in Unicorn. `resourcemgr.cpp` needs `resource.cpp`, which refers to ScummVM's audio codecs; `src/codec_stubs.cpp` stands in for them (nothing calls them; the real ones in /usr/local/lib cannot be loaded by a new binary here). Results `port_pak_result.txt`, mutants `port_pak_mutation_result.txt`.

## kind=font (Step 43)
`src/kind_font.cpp` loads the real font (RES.PAK entry 0, saved by the generator as `build/cases/font.pfn`) into the engine's `FontResource`, calls `drawText` on a 320x200 buffer that sits between two 16 KB guard areas, and compares the screen and the guard bytes. `gen/gen_font.py` makes 3,000 cases from real strings (lines of the CD language files) in seven groups: `inside`, `left`, `right`, `top`, `bottom`, `corner`, `outside`. Expected: for `inside` the ORIGINAL routine 2529:0014 run in Unicorn (these cases also check the ideal model equals the original), for the others the ideal drawing clipped to the screen (the original has no clipping and spills into its 64 KB segment, which the port does not copy). Results `port_font_result.txt` (and `port_font_before_result.txt`, the same cases against the engine before the fix), mutants `port_font_mutation_result.txt`.

## kind=rle and the guarded screen (Step 44)
`src/guarded.h` puts the engine's 320x200 `CometSurface` inside a larger arena filled with a marker, so writes outside the screen are counted (`outside`); the `draw` kind uses it too now. `src/kind_rle.cpp` builds an `AnimationCel` from a type-10 record and calls `drawAnimationCelRle`. `gen/gen_rle.py` makes one case per type-10 record of the CD sprite files (centred, two edge positions, tall records at the origin); the centred cases take their expected screen from the ORIGINAL routine 210c:0678 run in Unicorn, the others from tools/type10.py with writes outside the 64,000-byte buffer dropped (only hash and pixel count of the expected screen are stored). `gen_draw.py` also writes 150 `poly_big` polygons with a clip window larger than the screen. Results `port_rle_result.txt`, `port_rle_before_result.txt` (against the engine before the fix), mutants `port_rle_mutation_result.txt` and `port_draw_mutation_result.txt`.

## kind=pace (Step 45)
`src/kind_pace.cpp` calls the engine's `comet/pacing.h` (header only, nothing to link). `gen/gen_pace.py` writes 653 cases: `tick` (speed 0..40; expected = the number of timer interrupts the ORIGINAL wait routine 168f:0000, run in Unicorn through the rig of tools/emu_pace.py, lets pass, and the milliseconds that follow from the game's PIT divisor) and `retrace` (expected = the first retrace of a 70 Hz clock after `now`, found by stepping through the retraces). Header-only mutants (`mutants/pace_*.py`) carry a copy of the kind and a patched `comet/pacing.h`; `build.sh` puts the mutant folder first on the include path. Mutants of code that only exists with a parked engine patch (`rle_*`, `poly_noguard`, row P005) are skipped with a message while that patch is not applied. Results `port_pace_result.txt`, `port_pace_mutation_result.txt`.

## H2: the real engine on ScummVM's null backend (Step 49)
`build_h2.sh` builds a second runner, `build/h2/port_h2`, that links **every engine .cpp, unchanged** (all but the plugin glue `metaengine` / `detection`) with ScummVM's libraries and runs the REAL `CometEngine` on ScummVM's own headless backend (`backends/platform/null/null.cpp`, the one its unit tests use: timer, event, save-file managers, null graphics, null mixer; compiled into the fixture). No stand-in header and nothing of the engine is replaced; a test builds the parts of the engine it needs the way `CometEngine::run()` does and feeds them real game files. H1 (`build.sh`, `port_h1`) stays as it was: it defines its own empty `g_system`, which cannot share a binary with a real one.
Pieces: `src/h2/fixture.cpp/.h` (system + engine + a case-insensitive directory archive for the game files), `src/h2/lib_stubs.cpp` (generated stand-ins for FreeType, libpng, libjpeg, fribidi, SDL_net, RetroWave and the plugin managers that ScummVM's GUI / image code refers to and no test calls: a call aborts the case), `src/h2/h2_stubs.cpp` (error handler, version strings, plugin singletons), `src/h2/kind_engine.cpp` (smoke test: the constructor runs), `src/h2/kind_text3.cpp` (first real kind), `mutants_h2/*.py` (wrong variants of one engine file each, `./build_h2.sh mutants`). `PORT_NOFORK=1 port_h2 cases res` runs the cases in the runner's own process, for a debugger. Compile flags now include `-DHAVE_CONFIG_H` (without it the system object has another layout in the harness than in ScummVM's libraries); `build.sh` and `build_h2.sh` rebuild every object when their flags change.
**kind=text3** (`gen/gen_text3.py`): the engine's `Screen::drawText3` (centred / left text blocks of up to three lines) with the font loaded by the engine's own resource manager from `RES.PAK`, against the ORIGINAL block routine `1b34:03c2` in Unicorn, on 1,500 blocks of real game lines (+ a `zerowidth` group with control codes, which the real text never has but the width code handles). The generator checks every expectation against the model of tools/emu_text.py. Results `port_text3_result.txt`, mutants `port_text3_mutation_result.txt`.

**kind=scriptop** (`gen/gen_scriptop.py`, rows P027 / P028): one script command, run by the ORIGINAL interpreter in Unicorn (the Step 33 tools `emu_script_cmds.py`: real `18dd:2489` and real handler on a random game state; every state is also run through the Step 33 model, which must agree), against the engine's own handler on the same state: the 11 actor records, the script owner and the 320-byte floor table are copied into the real engine's actors and scene (the floor table member is protected, so the kind opens it with `#define protected public` for that one include). Op 0x11: the destination the original hands to its walk routine vs `Actor::_walkDestX/Y` (collisions of the actor disabled so `startWalking` adds no second filter; cases where the actor is already there are dropped, the engine returns early). Op 0x61: fell through / jumped vs where the instruction pointer ends. Results `port_scriptop_result.txt` (and `port_scriptop_before_result.txt`, the same cases against the engine before the two fixes), mutants `port_scriptop_mutation_result.txt`.

**kind=playerin** (`gen/gen_playerin.py`, rows P034 / P035 / P036): the engine's input layer for ONE game tick against the REAL player controller `168f:2100` (Unicorn, the `tools/emu_player.py` rig). Key events go through `Input::handleEvent`; the original's key bits come from `tools/input_model.py` (the model of the real keyboard ISR, key table of the CD) so a sequence of presses and releases is compared, not just a final state; mouse position and buttons, lock mask, choice menu, text on screen, the player's position and 'Enter was the last key' are set on both sides. Compared after the tick: steering bits, walk direction, script click flag, last steering direction, button-was-down. The kind builds `Input`, `Dialog` and `TalkText` itself (the constructor leaves them null) and opens their protected members with `#define protected public`. 3,000 states. Results `port_playerin_result.txt` (and `port_playerin_before_result.txt`, the engine before the fixes), mutants `port_playerin_mutation_result.txt`.
**kind=portrait** (`gen/gen_portrait.py`, row P037): `TalkText::getPortraitTalkAnimNumber` from 264 start states; the original is the real `168f:12f1` run with 40 random seeds per state, the comparison is of the SET of outcomes (animation, counter) because the two random generators cannot be aligned. Results `port_portrait_result.txt` (and `..._before_...`), mutants `port_portrait_mutation_result.txt`.

## Limits of what a result here means
- A case is "identical" for **this compiler** (Apple clang on arm64 on this Mac) and the options in `build.sh`. The implode routine contains an expression whose evaluation order C++ leaves open; the optimisation-level file shows the engine file gives the same output at -O0, -O2 and -O3 with this compiler, but another compiler (for example GCC on Linux or MSVC) was not available to try.
- The harness has run the implode decoder only. The other 87 rows are untouched.
- The expected bytes for the implode cases come from `tools/pakdec.py`, which was shown identical to the game's own decoder run in Unicorn on the same entries (`re/emu_implode_result.txt`: 778/778 CD, 677/677 floppy).
- The runner gives the decoder the open-file stream the engine would use, so stream reads past the entry's end are real reads of the following bytes, not zeros; `consumed` in the result is the stream position after decoding.

## Adding a routine
1. Write `src/kind_<name>.cpp` registering a function with `registerKind("<name>", fn)`; add it to the `for f in stubs runner kind_implode` line and the link line in `build.sh`; add any engine `.cpp` it needs to `ENGINE=`.
2. Write `gen/gen_<name>.py` with `CaseWriter`.
3. Add a judge function in `gen/compare.py`.
4. Write at least one `mutants/<name>_*.py` and make sure its result is "different".
5. Only then change the worklist row, and only to `verified` if the case count and the mutation check are in the result files.

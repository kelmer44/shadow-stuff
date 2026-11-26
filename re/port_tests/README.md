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
- `graphics.cpp` (lines, pixels, rectangles, polygons, type-10 bitmaps): links with `libgraphics.a`, `libcommon.a` and `libformats.a`, no stand-in `comet.h` needed. A test program that creates a surface and draws a line ran. So the drawing routines (P012-P014) are ready for the next case kind; **not done in this step** (kept out on purpose, see below).
- `resource.cpp`: also needs `libaudio.a`, `libcompression.a` and the codec libraries (`-lvorbisfile -lvorbis -lFLAC -logg -lmad -lfaad -lz`) just because it makes a VOC audio stream, plus the drawing routines above. Linked and ran an empty test fine.
- `screen.cpp`, `scene.cpp`, `talktext.cpp`, `input.cpp`, `script.cpp`, `actor.cpp`, `dialog.cpp`, `music.cpp`: compile, but each leaves 11 to 82 undefined symbols, nearly all members of `CometEngine` (the engine class in `comet.h`). Using them needs either a stand-in `comet.h` that declares just the members they touch (the plan in section 7 of the worklist) or linking `comet.o` and everything it drags in (`OSystem`, mixer, saves, the whole front end). Not attempted; the stand-in route is still the plan, to be done per routine.
- `comet.cpp` / `comet_gui.cpp` / `metaengine.cpp` / `detection.cpp` / `saveload.cpp` / `shadow.cpp`: not probed for linking; they are the glue to the rest of ScummVM, which H1 does not need.

Pitfalls met: ScummVM's `forbidden.h` breaks the standard C++ headers if they are included after its own headers (our stub includes the standard ones first); the SDL include path is needed only because `scummsys.h` asks for `SDL_endian.h`; `libcommon.a` alone has an unresolved `parsePoFile` (it lives in `libformats.a`); the real `error()` exits, so we install ScummVM's own error-handler hook to turn it into an exception.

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

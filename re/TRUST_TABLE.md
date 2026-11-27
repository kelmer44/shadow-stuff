# Trust table: what each engine change is actually backed by (26 Nov 2026)

Purpose: for every worklist row marked done or verified (and the other things changed in the engine checkout this session), say **what it was checked against, what is assumption or judgement, and what was never run**. Read the one row you care about; you do not need the chat. Numbers come from the result files named in each row (`re/port_*_result.txt`, `re/port_*_mutation_result.txt`); the harness is `re/port_tests/` (README there).

## How to read the labels

| Label | Meaning |
|---|---|
| **vs original** | the engine's own C++ was run and compared with the ORIGINAL game routine run in Unicorn (an x86 emulator), the same code the DOS program executes |
| **vs proven model** | compared with a Python model that was itself shown identical to the original on thousands of cases earlier (the name of that proof is given) |
| **vs exact arithmetic** | compared with an independent exact calculation; no original routine involved |
| **by reading** | the engine code was read and judged to match the notes; the C++ was never run against anything |
| **judgement** | a decision about what the port should do; not a copy of the original, no oracle exists |
| **mutants** | deliberately wrong variants of the engine code run through the same test; a test that cannot fail proves nothing, so each must be caught |

A passing test says the engine agrees with its oracle **on the cases generated**, with **this compiler (Apple clang, arm64)**. It does not say the game plays right.

## 1. Rows changed or verified this session

| Row | State | Checked against | Cases / mutants | Assumption or judgement | Never run / limits | What would raise confidence |
|---|---|---|---|---|---|---|
| **P001** test harness | built, 6 kinds | it is the checker itself | 11,460 cases in total (implode 1,455, draw 2,242, pak 1,672, font 3,000, rle 2,382, pace 709); 15 wrong variants caught, 0 missed, 3 skipped (they need the parked P005 patch) | the glue code of each test kind and each case generator is mine and could itself be wrong; where an expected result comes from my own model that is said in the row below | one compiler; eight engine files (script, actor, input, screen, scene, talktext, dialog, music) cannot be run at all yet (they need a stand-in for the engine class) | build the stand-in; a second compiler (GCC/Linux) |
| **H2 fixture** real engine on the null backend | built, Step 49 | it is the checker itself: the real `CometEngine` and all its files, unchanged, on ScummVM's own headless backend | smoke: the constructor runs (game id, CD / floppy, language, default speed); 1 test kind so far | stand-ins only for libraries no test calls (font, image, network, plugin manager: a call aborts the case) | one kind; the parts of the engine a test needs are built by the test, not by `run()`; the system is headless (no real graphics, sound or clock beyond the null backend's) | more kinds on this base |
| **P079 (drawText3 part only)** text block drawing | `done` by reading, now partly run | **vs original** (`1b34:03c2` in Unicorn) through the REAL engine: `Screen::drawText3` with the font loaded by the engine's own resource manager | 1,500 cases: centred 600/600, left aligned 300/300, centred with width-0 glyphs 300/300 identical; 4 mutants caught (one needed an extra test group because real text never exercises that code) | the engine's left-aligned mode always draws (original: draws nothing when a stale stack word is 0): a design decision | the rest of P079 (string decoding, durations, speech tick, bubble) is still by reading; font width of real text only (no glyph of width 0 in game text) | run the other parts the same way |
| **P027** op 0x11 signed offsets | verified, engine change **in the working tree, not committed** | **vs original**: the engine's handler on the real engine vs `18dd:2489` + the real handler in Unicorn (Step 33 harness); the Step 33 model agrees with the real code on every state used | 1,500 random game states, identical; before the fix 473/1,500; 5 mutants caught (shared with P028 and the clamp / near code) | none | only the destination handed to the walk is compared: whether the walk starts, the yield, and the walk itself (P034 area) are not; states are random, not taken from game play (the original data has 7 of 34 uses with a byte >= 0x80) | replay real scripts (H3) |
| **P028** op 0x61 near test of the script owner | verified, working tree, not committed | **vs original**, same set-up as P027 | 1,500 states (786 fell, 714 jumped, 908 with an owner other than the hero), identical; before 1,035/1,500; mutants caught | none | outcome = where the instruction pointer ends; the rectangle rule of `isActorNearActor` is confirmed on these states only | same |
| **P002** implode decoder order | verified, **committed** | **vs proven model**: `tools/pakdec.py` (identical to the game's decoder `23dc:0318` on 778/778 CD and 677/677 floppy entries, `emu_implode_result.txt`) | 1,455/1,455 at -O0, -O2 and -O3; 2 mutants caught (other evaluation order: 0/1,455 decode; wrong minimum match) | none | other compilers (the point of the fix); stored (type 0) entries are not decoded by this routine; changes nothing on Apple clang | build with GCC/MSVC |
| **P003** PAK entry extension block | verified, **committed** | 1,658 real entries **vs proven model** (pakdec); 14 synthetic entries **vs original**: the loader `1ecd:000a` run in Unicorn on the same synthetic PAK returned the designed data for all 14 | 1,672/1,672; before the fix the 10 synthetic entries with X >= 8 crashed; 2 mutants caught | none | synthetic entries are stored (type 0) only; the original also turns the leading offset table into far pointers when X != 0, the engine never did, and that is **not tested** (it concerns one real floppy entry, `RES.PAK` 0) | none cheap |
| **P004** font drawing clipped | verified, **committed** | the 429 cases fully on screen **vs original** (`2529:0014`); the 2,571 cases across an edge **vs ideal drawing clipped to the screen** (an expectation derived by me, validated by the 429 equal cases) | 3,000/3,000 (before the fix 576/3,000, 1,064 cases wrote outside the buffer); 2 mutants caught | **judgement**: the port drops pixels outside the screen; the original wraps into the next row / its 64 KB segment, which is not worth copying | the callers `Screen::drawText` / `drawTextOutlined` are not run | stand-in engine class |
| **P005** bitmap + polygon bounds | **parked**, patch saved (`re/patches/P005_bounds_graphics.patch`), engine back to committed state | centred bitmaps **vs original** (`210c:0678`), edge placements **vs decoder model with writes outside the buffer dropped** | with the patch: 2,382/2,382 and 150/150 oversized-clip polygons; without it (today): 639 bitmap cases write outside the screen, 119 polygons crash; 3 mutants (skipped now) | the claim "this can crash the real game" is **not** supported: centred draws never wrote outside; whether the game places type-10 bitmaps off screen or sets a clip larger than the screen is unknown | only the 794 CD records; a row beyond the 200 cursors is ignored where the original reads past its table | log draw positions and clip windows while scenes run |
| **P006** map table read | closed as harmless, **by reading** | nothing was run | none | relies on the map gate (`&&`, **committed**) keeping scene % 30 in 0..22; two call sites read | no test | none needed |
| **P007** game tick | engine written, **not committed**, status `done` | the rule **vs original**: `168f:0000` run in Unicorn lets 4, 3, 3, 3, 2 (x6), 1 (x6) timer interrupts pass for speed 0..15 (41 speeds tested) | 709 pace cases identical; 4 mutants of the tick/retrace functions caught | milliseconds are rounded to whole ms; **the rate was assumed**: 30 ticks a second at speed 8 is a ceiling, not a measured rate (my mistake, corrected); default speed 0 is a **judgement** (D11) from one DOSBox-X capture (13.2 picture changes a second) plus the user's feel | the game loops (`updateGame`, waiting in 2 ms slices, three removed delays) are not run; which game speed the DOSBox session ran at was not read; only the intro was recorded | more captures; read DS:2E12 in the debugger; stand-in engine class |
| **P008** screen presenting at 70 Hz | engine written, not committed, status `done` | retrace times **vs exact arithmetic** (an independent step-by-step definition); the 70 Hz itself is the user's decision D1, and the DOSBox capture is 70.086 frames a second | 612 cases identical; 2 mutants caught | the original machine's retrace rate is not measured by us; 70 Hz is a decision | `syncUpdate` and `Screen::update` are not run; the removal of the double wait is untested; effects counted in frames (row P009) are unchecked | play-test; stand-in engine class |
| **P062** music tick | engine written, not committed, status `done`, **staged** | **vs exact arithmetic** with the game's own timer divisor (19,886 read from its data); the 60.0011 Hz itself was measured earlier (Step 25: 20/20 key-ons within 1 ms of the original sound driver run in Unicorn) | 56 cases (mixer rates 8,000..96,000 Hz, up to 3,600,000 ticks); 2 mutants caught | the first tick still waits the old 1,500 samples | the music player is not run; **not heard**; whether anything else in the music differs is separate (P061, not done) | listen; build the stand-in |
| `game_speed` config key | one line, not committed | **by reading** only | none | none | untested; the options screen is not run | play-test |
| CD / Floppy names in the game list | **committed** | run: `scummvm --detect` on both game folders showed the new names | n/a | cosmetic | games already added to ScummVM keep their old title until re-added | none |

## 2. Rows marked "done" by reading, not by me this session

15 rows have status `done` since Step 37: **P057, P065, P072 to P084** (all "already matches"). `done` here means *the engine code was read and judged equal to the notes*; **no C++ was run against anything**. Treat them as plausible, not verified. They are the cheapest to check once the stand-in engine class exists.

## 3. What the tests cannot tell you

- **Shared blind spots.** The original is the oracle, but my glue code (how the engine is called, how clip windows are converted, how files are served) sits between. An error there could make a wrong engine look right or the reverse. The mutants guard against the second kind of error only partly.
- **Models I derived.** Three expectations are my own derivations, each checked against the original on the cases where both exist: the clipped text drawing (P004 edges), the bitmap decoder with writes dropped (P005 edges), the 70 Hz retrace definition (P008).
- **One compiler.** Apple clang on arm64 only.
- **Behaviour in motion.** Nothing here runs the game loop. Pacing, feel and timing, anything "it plays right", can only come from a play-test or a recording.

## 4. Mistakes found and corrected this session

1. **Ceiling taken as rate (P007).** I presented 30 ticks a second as what the original does and said the engine was about 3x too slow. The routine never catches up, so that is a maximum. The DOSBox capture (about 14 changes a second) showed it. Corrected in the worklist, the process log and D11.
2. **Polygon "extra pixel" cases.** I first described 3 windowed polygons as a separate clipping difference; they were the same stale-table read as P005.
3. **A dangling pointer in my own test code** (`kind_draw`), caught by the compiler warning before it produced a result.
4. **A table column added by mistake** in the decisions table, and a **duplicate decision number** (D9), both fixed.
5. **Stale text in the P001 row** ("1 kind, 1,455 cases"), fixed with this table.

## 5. Open claims with no evidence yet

- The default game speed 0 matches what players saw in DOSBox generally (one scene, one machine).
- Floppy and CD timing are the same (the floppy program is packed and unread, row P064).
- The 70 Hz screen rate suits the whole game (decision, not measurement).
- P005 matters for real data at all.

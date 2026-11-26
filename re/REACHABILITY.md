# What is reachable, and what really blocks the engine port (Steps 35 and 36, plain-language summary first)

Written by `tools/reach.py` + `tools/reach_report.py` from the executable itself (own disassembly scan of every function, every indirect call resolved or listed, dynamic coverage of the verified test harnesses). Numbers below are produced by the tool, not typed. Nothing here changes a function's status; the ledger only got notes and tiers (via `tools/mark.py`).

## The short answer

- **272 functions** were still `untouched` (220) or only `understood` (52) in the ledger when this analysis started. Starting from the program entry and following every call, jump, table and hook:
  - **98 are Borland runtime / start-up code** (80 used, 18 never called). The engine replaces these; they never need to be read for fidelity.
  - **42 are dead game code**: no call, jump, pointer, table row or hook address reaches them anywhere in the executable (also checked by a raw byte scan of the whole code area for near calls and far pointers: the only references come from other dead code).
  - **41 already ran for real inside tests that were verified** (their effect is inside the compared whole-memory result of a verified caller; they just never got their own contract).
  - **30 were read and run in Step 35** (Part 2 and 3 below): the game tick, scene and chapter change, the main routine, present-frame, the dotted clipped line, the per-frame effects and the music wrappers.
  - **5 more were read and run in Step 36**: the sliding-puzzle screen and the code-word text display with its number converters (`contracts/puzzle_screen.md`, `contracts/code_word_display.md`).
  - **56 are reachable, game-tier and still not verified** (5571 bytes). **56 of them are start-up / shut-down / hardware-driver glue** (CD check, EMS, timer and music-driver hooks, video mode, the start-up message box, debug leftovers): the port replaces the platform layer. **0 are real game logic**: .

## Can the engine port start?

**Yes. Nothing blocks starting the engine port, and (Step 36) no reachable game-logic function is left unverified.** The question was whether 220 untouched functions are a risk. They are not, for these reasons (all numbers from this analysis):

- Of the 272 functions that were untouched or only read, **140 are not game code the engine needs at all** (98 Borland runtime and start-up, 42 dead code), **41 already ran for real inside verified tests**, **Step 35 read and ran another 30** (the game tick with scene / chapter change, the whole main routine, present-frame, the dotted clipped line, the spark / lightning / noise / caption effects, the animation-frame helper, the music wrappers, the puzzle drawing helpers and a few small routines) and **Step 36 read and ran the last 5 game-logic ones**: the sliding-puzzle screen (`14ce:0524`) and the code-word text display (`256f:0091`, `00f4`, `000f`, `23ce:0056`), each against a Python model on thousands of random runs with deliberately wrong models caught.
- **Everything the game does every frame, at every scene change, at every script command, in its main loop, in the puzzle screen and after the code word is now either verified, dead, or platform glue.** The order of the whole game tick is pinned down (`contracts/step35_tick_main.md`); the puzzle screen's loop in `contracts/puzzle_screen.md`.
- **0 reachable game-logic functions remain unverified.** The code-word display is a debug text printer that the game calls once, with the constant text "Test OK" and no `%` codes; its other letter handlers are verified too but nothing in the game reaches them.
- **56 reachable functions are unverified platform glue** (CD-ROM and EMS checks, timer, keyboard-hook and music-driver install / remove, video mode set, the start-up error message box, DOS file wrappers, the exit sequence). A ScummVM engine replaces all of these; they define no behaviour the player sees except the exit wipe, which was verified in Step 33.
- Code without a ledger row: Step 36 classified every unlisted stretch (`GAPS.md`): 14 reachable routines got rows (nine of them verified earlier inside other tests, three now), 55 never-referenced routines got rows as dead code, the rest is tables, buffers and tails of functions whose ledger size was too small.
- Caveats that stay open: nothing was observed in the running original; "dead" means no call, jump, far pointer, table row or hook refers to it, and code built at run time would not show; the tick, main routine and puzzle screen were verified with stand-ins for their callees (themselves verified earlier, except start-up).

## What this analysis found that earlier notes did not say

1. **Indirect calls.** The ledger counts 9 functions with an indirect call (10 sites). A scan of every instruction finds **50 indirect sites in 34 functions**: 21 are `jmp cs:[bx+table]` switches and 29 are calls or jumps through a pointer. Ghidra's count missed, among others, the script command dispatch `lcall [bx+43B8]` that reaches 104 handlers, the script native-call table, the music/timer/cursor/file-error hooks, and the Borland exit vectors. All are resolved below; the ones that do not call program code at all (stack-built INT thunks, the BIOS chain) are listed as such. **Nothing is left unresolved.**
2. **The type-10 bitmap table has 128 rows, not 12.** The routine patches the operand of its own `or bl,imm` instruction, so every row can be used; resolving only the 12 rows that were read first made 22 handler fragments look dead. All are reachable (they ran in the Step 18 tests).
3. **Code without a ledger row.** Five routines that reachable code calls are not in the ledger at all (listed below), and five interrupt/hook handlers are only installed through `lea ax,[offset]` + CS (no relocation, so Ghidra never saw them as function addresses).
4. **Coverage by existing tests is large.** The Unicorn harnesses behind the result files were run again, unchanged, under a block-level coverage hook (`tools/cov_hook.py`, `tools/cov_run.py`; `reach_cov/`): a function counts as exercised only if its entry block ran in a harness that did not replace it by a stub.

## The 272 functions by code segment (cluster)

Columns: how many of the segment's untouched/understood functions fall into each class. RT = Borland runtime, dead = unreachable game code, ran in old tests = exercised for real inside already verified tests, read+run Step 35 / 36 = read and run against a model in that step, open = reachable and not yet verified.

| segment | what it is (from the functions' names / roles) | n | RT used | RT dead | dead | ran in old tests | read+run Step 35 | read+run Step 36 | open |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1000 | C start-up (entry, DOS version, environment) and long arithmetic helpers | 20 | 18 | 2 | 0 | 0 | 0 | 0 | 0 |
| 1062 | main, start-up checks, resident resources | 8 | 0 | 0 | 2 | 0 | 1 | 0 | 5 |
| 112a | screens / input dispatch / hints | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |
| 14ce | sliding-puzzle minigame | 7 | 0 | 0 | 3 | 0 | 3 | 1 | 0 |
| 15d7 | shut-down glue | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 15ef | start-up checks | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 1607 | start-up (small) | 3 | 0 | 0 | 1 | 0 | 0 | 0 | 2 |
| 1613 | start-up message box helpers | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| 1617 | start-up message box (centred text box with a beveled frame) | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 3 |
| 168f | game tick, scene and chapter change, init | 11 | 0 | 0 | 1 | 0 | 8 | 0 | 2 |
| 1b34 | drawing, text, clip player | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| 1d46 |  | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| 1d54 | music wrappers, spark/particle effects, per-tick counter | 12 | 0 | 0 | 1 | 0 | 11 | 0 | 0 |
| 1f04 | voice files / "insert disc" | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 1f8c | driver glue | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1f9e | start-up check | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1fb1 | sample driver wrappers, DOS drive helpers | 4 | 0 | 0 | 3 | 0 | 0 | 0 | 1 |
| 1fc3 | polygon rasteriser | 4 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| 2004 | screen helpers, dotted clipped line | 6 | 0 | 0 | 3 | 0 | 1 | 0 | 2 |
| 207c | sprite draw: shape handlers | 6 | 0 | 0 | 0 | 6 | 0 | 0 | 0 |
| 210c | type-10 bitmap blit (128-row table) | 27 | 0 | 0 | 1 | 26 | 0 | 0 | 0 |
| 2216 | CD-ROM (MSCDEX) calls | 8 | 0 | 0 | 4 | 0 | 0 | 0 | 4 |
| 2238 | EMS calls | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 2307 |  | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 230e | INT 08h frames-per-second hook | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 2315 | DOS file wrappers | 7 | 0 | 0 | 7 | 0 | 0 | 0 | 0 |
| 234f | music driver wrappers | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| 236a | timer ISR and hook list | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 7 |
| 238d | small helper | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 239b | small helper | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 23ce | Borland atoi / overflow text | 3 | 0 | 0 | 0 | 2 | 0 | 1 | 0 |
| 2436 | PAK loader variants | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 247b |  | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 24cb |  | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 24d0 |  | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 250a |  | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| 2516 |  | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2529 |  | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2546 | video: mode set, present frame, wait for retrace | 4 | 0 | 0 | 0 | 0 | 2 | 0 | 2 |
| 2569 | init / shut-down sequence | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 256f | debug formatter (letters B..W after %) | 5 | 0 | 0 | 2 | 0 | 0 | 3 | 0 |
| 25a4 | Borland library module | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25a8 | Borland library module | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 25ae | Borland library module | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25df | Borland library module | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25f4 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25f6 | Borland library module | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2610 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2615 | Borland library module | 3 | 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| 262a | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 262d | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 262e | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2642 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2645 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 264b | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2658 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 265a | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2670 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2675 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2678 | Borland library module | 4 | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2687 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2695 | Borland library module | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2699 | Borland library module | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 26a1 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26a3 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26b1 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26b4 | Borland library module | 4 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |
| 26e0 | Borland library module | 6 | 1 | 5 | 0 | 0 | 0 | 0 | 0 |
| 2735 | Borland library module | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2769 | Borland library module | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 276c | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2781 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2784 | Borland library module | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 278c | Borland library module | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 278e | Borland library module | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 279c | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27a5 | Borland library module | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27af | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27b2 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27b8 | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27ba | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27bd | Borland library module | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27c4 | Borland library module | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |

## Priority list: reachable game code that is not yet verified

Ranked: per-frame path first (runs every game tick), then script commands, main loop, puzzle, the code-word display, then the start-up/shut-down glue (platform layer, replaced by ScummVM). Inside a group: more verified callers first, then size. "Status" is the ledger status; "verified callers" are callers that were run against a model (they used a stand-in for this function).

### start-up / shut-down / drivers (56 functions, 5571 bytes)

| function | status | bytes | verified callers | role / evidence |
|---|---|---:|---:|---|
| `236a:0158` | understood | 22 | 3/3 | inferred_timer_hook_add |
| `15d7:003f` | untouched | 329 | 2/5 | called from `1062:005d` |
| `2216:01b4` | understood | 22 | 2/2 | inferred_cd_stop_audio_retry |
| `1062:05ef` | understood | 996 | 1/1 | inferred_init_resident_resources |
| `1062:01c2` | understood | 964 | 1/1 | inferred_startup_checks |
| `168f:0a35` | understood | 97 | 1/1 | inferred_load_text_table |
| `2216:00e5` | untouched | 48 | 1/1 | called from `168f:0263` |
| `234f:0111` | understood | 36 | 1/1 | inferred_music_driver_shutdown |
| `2216:006f` | understood | 24 | 1/1 | inferred_mscdex_first_cd_drive |
| `230e:0033` | untouched | 23 | 1/1 | called from `168f:0263` |
| `1f8c:0063` | untouched | 20 | 1/1 | called from `168f:0263` |
| `236a:01ab` | understood | 20 | 1/1 | inferred_timer_hook_remove |
| `2238:004e` | understood | 12 | 1/1 | inferred_ems_release_handle |
| `15d7:0034` | untouched | 10 | 1/2 | called from `1062:005d` |
| `168f:0ccd` | untouched | 439 | 0/1 | called from `1062:05ef` |
| `1617:0103` | untouched | 369 | 0/1 | called from `1062:05ef` |
| `1f9e:000b` | untouched | 291 | 0/1 | called from `1062:01c2` |
| `2546:0006` | understood | 176 | 0/1 | inferred_video_init |
| `1617:0037` | untouched | 127 | 0/2 | called from `1617:0103` |
| `1062:007f` | untouched | 118 | 0/1 | called from `1062:05ef` |
| `1062:012b` | untouched | 117 | 0/1 | called from `1062:01c2` |
| `2307:0002` | understood | 109 | 0/1 | inferred_unload_sound_drivers |
| `15ef:0125` | untouched | 98 | 0/1 | called from `1062:01c2` |
| `15ef:0054` | untouched | 97 | 0/1 | called from `15ef:011b` |
| `15ef:00b6` | untouched | 90 | 0/1 | called from `1062:01c2` |
| `234f:00b3` | understood | 84 | 0/1 | inferred_music_driver_init |
| `1617:00b7` | untouched | 75 | 0/2 | called from `1617:0103` |
| `2569:0003` | untouched | 65 | 0/1 | called from `15d7:000f` |
| `1fb1:0000` | understood | 53 | 0/1 | inferred_sample_driver_detect |
| `236a:0202` | understood | 48 | 0/1 | inferred_timer_restore |
| `230e:0004` | understood | 46 | 0/1 | inferred_fps_hook_install |
| `236a:01d5` | understood | 44 | 0/2 | inferred_timer_hook_remove_entry |
| `1607:0072` | untouched | 39 | 0/1 | called from `15d7:000f` |
| `1607:009a` | untouched | 39 | 0/1 | called from `15d7:000f` |
| `15d7:000f` | untouched | 36 | 0/1 | called from `1062:01c2` |
| `236a:0186` | understood | 36 | 0/2 | inferred_timer_hook_insert |
| `1f8c:003f` | untouched | 35 | 0/1 | called from `1062:05ef` |
| `2004:06db` | untouched | 34 | 0/1 | called from `168f:0ccd` |
| `1062:005d` | untouched | 33 | 0/1 | called from `1062:01c2` |
| `239b:0004` | untouched | 29 | 0/2 | called from `1062:01c2` |
| `2216:0008` | untouched | 28 | 0/7 | called from `2216:00e5` |
| `2569:0045` | untouched | 25 | 0/1 | called from `15d7:0034` |
| `1613:002a` | untouched | 24 | 0/1 | called from `1617:0103` |
| `236a:016f` | understood | 22 | 0/1 | inferred_timer_hook_add_b |
| `236a:01c0` | understood | 20 | 0/1 | inferred_timer_hook_remove_b |
| `2004:0008` | untouched | 18 | 0/1 | called from `168f:0ccd` |
| `2546:00cf` | understood | 16 | 0/1 | inferred_video_restore_mode |
| `2238:0040` | untouched | 13 | 0/1 | called from `1062:05ef` |
| `15ef:011b` | untouched | 9 | 0/2 | called from `1062:01c2` |
| `1613:0018` | untouched | 8 | 0/2 | called from `1613:002a` |
| `1613:0021` | untouched | 8 | 0/2 | called from `1613:002a` |
| `1613:0043` | untouched | 8 | 0/2 | called from `1617:0103` |
| `2238:0030` | untouched | 8 | 0/1 | called from `1062:05ef` |
| `2238:0039` | untouched | 6 | 0/2 | called from `1062:01c2` |
| `1613:000e` | untouched | 5 | 0/2 | called from `1613:0018` |
| `1613:0014` | untouched | 3 | 0/2 | called from `1613:0021` |

## All 50 indirect call / jump sites and how each was resolved

The ledger knew 9 functions with an indirect call. Complete list from the instruction scan (a `jmp word ptr cs:[bx+x]` switch is listed in the second table):

| site (linear) | in function (ledger knew an indirect call there?) | how resolved | targets | evidence |
|---|---|---|---|---|
| 100cf | `1000:0000` (yes) | ds-near:startup-vector | `1000:019f` | DS:5d7a holds near offset 019f in segment 1000 (initialised data; no code writes it: no store to that address anywhere) |
| 100ea | `1000:0000` (yes) | ds-near:startup-vector | `1000:01a6` | DS:5d7e holds near offset 01a6 in segment 1000 (initialised data; no code writes it: no store to that address anywhere) |
| 10118 | `1000:010d` (yes) | ds-near:startup-vector | `1000:019f` | DS:5d7c holds near offset 019f in segment 1000 (initialised data; no code writes it: no store to that address anywhere) |
| 15eb8 | `15d7:003f` (no) | ds-far:exit-vector | `25a4:0045` | DS:5ae0 initialised to 25a8:0005 (a bare RETF); only readers, no writer anywhere |
| 19949 | `18dd:0b4f` (no) | ds-far:native-call-table | `18dd:0447`, `18dd:0466`, `18dd:046d`, `18dd:0629` | DS:4554, 4 initialised far pointers (the first is also script slot 0x67) |
| 1b30e | `18dd:2489` (no) | ds-far:script-handler-table | `18dd:0496`, `18dd:04ca`, `18dd:04fe`, `18dd:0532`, `18dd:0566`, `18dd:059a`, `18dd:05bc`, `18dd:05de` … (98 in all) | DS:43B8, 104 initialised far pointers (relocated): the 104 command slots (Step 26/33) |
| 20cbc | `207c:0483` (yes) | cs-table:shape-handlers | `207c:0740`, `207c:0780`, `207c:07c4`, `207c:07ef`, `207c:0819`, `207c:0856`, `207c:08b4`, `207c:08f2` | 207c:0015, 11 near entries (types 0..10), checked in Step 17-23 |
| 20d50 | `207c:050b` (yes) | cs-table:shape-handlers | `207c:0740`, `207c:0780`, `207c:07c4`, `207c:07ef`, `207c:0819`, `207c:0856`, `207c:08b4`, `207c:08f2` | 207c:0015, 11 near entries (types 0..10), checked in Step 17-23 |
| 20e5a | `207c:059f` (yes) | cs-table:shape-handlers | `207c:0740`, `207c:0780`, `207c:07c4`, `207c:07ef`, `207c:0819`, `207c:0856`, `207c:08b4`, `207c:08f2` | 207c:0015, 11 near entries (types 0..10), checked in Step 17-23 |
| 20eef | `207c:06ad` (yes) | cs-table:shape-handlers | `207c:0740`, `207c:0780`, `207c:07c4`, `207c:07ef`, `207c:0819`, `207c:0856`, `207c:08b4`, `207c:08f2` | 207c:0015, 11 near entries (types 0..10), checked in Step 17-23 |
| 2178f | `210c:0678` (yes) | cs-table:type10-handlers | `210c:074e`, `210c:07c0`, `210c:0832`, `210c:08ae`, `210c:092a`, `210c:0979`, `210c:09c8`, `210c:0a1d` … (26 in all) | 210c:0578..0677, 128 near entries (index = (bl & 0xC0) | patched mask 0x12/0x3C: the code patches its own OR-immediate, so every row of the table can be used; Step 18) |
| 217fa | `210c:06e3` (yes) | cs-table:type10-handlers | `210c:074e`, `210c:07c0`, `210c:0832`, `210c:08ae`, `210c:092a`, `210c:0979`, `210c:09c8`, `210c:0a1d` … (26 in all) | 210c:0578..0677, 128 near entries (index = (bl & 0xC0) | patched mask 0x12/0x3C: the code patches its own OR-immediate, so every row of the table can be used; Step 18) |
| 225f2 | `223e:01d4` (no) | cs-table:key-type-handlers | `223e:01d4` | 223e:01c4, 5 near entries (key type 0..4), all inside the ISR body (Step 30) |
| 2264d | `223e:01d4` (no) | bios-chain | — (no program function) | jumps to the previous interrupt vector saved at install time (BIOS or DOS handler, not program code) |
| 23248 | `2315:0031` (no) | ds-far:file-error-hook | `1dbc:0490` | DS:59F8 starts as 0:0 and is set to 1dbc:0490 by 1062:05ef, 112a:0716 and 168f:0ccd (mov word ptr [59F8],490 / [59FA],0DBC: relocated segment found by the scan) |
| 237c0 | `236a:00de` (no) | taken:timer-hook-list | — (no program function) | resolved below from every caller of timer_hook_add (236a:0158 / 016f) |
| 237c0 | `236a:00de` (no) | taken:timer-hook-list-targets | `223e:0374`, `223e:03e7`, `2282:06e7` | hooks put in the 6-slot list by 2282:04ed (lea ax,[6E7] + CS), 223e:0303 (lea ax,[374]), 223e:0334 (lea ax,[3E7]); 234f:00b3 adds 234f:0108 (no ledger row, see list below) |
| 237d3 | `236a:00de` (no) | ds-far:per-tick-hook-cell | — (no program function) | DS:59AC/59AE initialised to 236a:0030, a bare RETF with no ledger row (the relocation seen at DS:59AE); no code writes the cell |
| 237f3 | `236a:00de` (no) | bios-chain | — (no program function) | jumps to the previous interrupt vector saved at install time (BIOS or DOS handler, not program code) |
| 25574 | `2546:0109` (no) | ds-far:cursor-hook | `2282:0530` | DS:5a22 (hook before the copy) is set to 2546:0005 (a bare RETF, no ledger row) by 2546:0006 and then to 2282:0530 / 0543 by 2282:04ed |
| 2558c | `2546:0109` (no) | ds-far:cursor-hook | `2282:0543` | DS:5a26 (hook after the copy) is set to 2546:0005 (a bare RETF, no ledger row) by 2546:0006 and then to 2282:0530 / 0543 by 2282:04ed |
| 257d9 | `256f:0091` (yes) | ds-near:letter-table | `256f:0050`, `256f:0058`, `256f:0148` | DS:5a44, 22 near offsets in 256f, one per letter B..W after a % sign (initialised data) |
| 25a93 | `25a8:0006` (no) | ds-far:atexit-table | — (no program function) | table DS:6306 is BSS (zero); filled only by atexit(), which no game code calls (no code pushes a far function pointer as its argument); count DS:5aee starts at 0 |
| 25aa2 | `25a8:0006` (no) | ds-far:exit-vector | `25a4:0045` | DS:5ae0 initialised to 25a8:0005 (a bare RETF); only readers, no writer anywhere |
| 25aa6 | `25a8:0006` (no) | ds-far:exit-vector | `25a4:0045` | DS:5ae4 initialised to 25a8:0005 (a bare RETF); only readers, no writer anywhere |
| 25aaa | `25a8:0006` (no) | ds-far:exit-vector | `25a4:0045` | DS:5ae8 initialised to 25a8:0005 (a bare RETF); only readers, no writer anywhere |
| 26e75 | `26e0:0060` (no) | param-pointer | — (no program function) | far pointer passed to the printf engine (callback that writes the formatted piece); resolved from its callers below |
| 2797f | `278e:0043` (no) | stack-thunk | — (no program function) | calls code assembled on the stack (55/cd NN/cb...): an INT NN stub (Borland intr/int86x); no program function is called |
| 27ac2 | `27a5:0005` (no) | stack-thunk | — (no program function) | calls code assembled on the stack (55/cd NN/cb...): an INT NN stub (Borland intr/int86x); no program function is called |

Switch tables (`jmp word ptr cs:[bx+table]`, table directly after the code, bound from the preceding `cmp`): all targets inside the function body except those listed.

| site | table | entries | targets inside body | targets that are another function |
|---|---|---:|---:|---|
| `1062:01c2` @0x10814 | 1062:01f9 | 5 | 5 | — |
| `1062:01c2` @0x1096d | 1062:0352 | 5 | 5 | — |
| `1062:01c2` @0x109d6 | 1062:03bb | 5 | 5 | — |
| `1062:01c2` @0x10a70 | 1062:0455 | 5 | 5 | — |
| `112a:0569` @0x1181e | 112a:0583 | 8 | 8 | — |
| `112a:17d6` @0x12bc8 | 112a:192d | 6 | 6 | — |
| `112a:17d6` @0x12be6 | 112a:194b | 5 | 5 | — |
| `112a:1e9e` @0x13212 | 112a:1f77 | 4 | 4 | — |
| `112a:1e9e` @0x133b4 | 112a:2119 | 4 | 4 | — |
| `112a:2e01` @0x141b0 | 112a:2f15 | 7 | 7 | — |
| `112a:2e01` @0x14335 | 112a:309a | 8 | 8 | — |
| `112a:2e01` @0x143f6 | 112a:315b | 7 | 7 | — |
| `112a:38f4` @0x14c0a | 112a:396f | 25 | 11 | — |
| `14ce:0524` @0x15313 | 14ce:0638 | 22 | 22 | — |
| `168f:186c` @0x18170 | 168f:1885 | 4 | 4 | — |
| `168f:1bf0` @0x18507 | 168f:1c1c | 4 | 4 | — |
| `168f:1cbf` @0x185d3 | 168f:1ce8 | 4 | 4 | — |
| `168f:2100` @0x18a9a | 168f:21af | 4 | 4 | — |
| `18dd:029c` @0x19085 | 18dd:02ba | 8 | 8 | — |
| `1dbc:0174` @0x1df02 | 1dbc:0347 | 5 | 5 | — |
| `26e0:0087` @0x26f00 | 26e0:0105 | 24 | 24 | — |

Function addresses taken in code (hook / vector installers; each makes an edge from the installer to the handler):

| installer | handler | how | instruction |
|---|---|---|---|
| `1062:01c2` | `26b1:000c` | reloc segment + offset | `mov cl, 0x16 ... lcall 0x16b1, 0xc` |
| `1062:05ef` | `1dbc:0490` | reloc segment + offset | `mov word ptr [0x59fa], 0xdbc ... mov word ptr [0x59f8], 0x490` |
| `112a:0716` | `1dbc:0490` | reloc segment + offset | `mov word ptr [0x59fa], 0xdbc ... mov word ptr [0x59f8], 0x490` |
| `168f:0ccd` | `1dbc:0490` | reloc segment + offset | `mov word ptr [0x59fa], 0xdbc ... mov word ptr [0x59f8], 0x490` |
| `223e:0303` | `223e:0374` | offset + CS | `lea ax, [0x374]` |
| `223e:0303` | `223e:01d4` | offset + CS | `lea dx, [0x1d4]` |
| `223e:0334` | `223e:03e7` | offset + CS | `lea ax, [0x3e7]` |
| `2282:04ed` | `2282:06e7` | offset + CS | `lea ax, [0x6e7]` |
| `2282:04ed` | `2282:0530` | offset + CS | `lea ax, [0x530]` |
| `2282:04ed` | `2282:0543` | offset + CS | `lea ax, [0x543]` |
| `2282:05b4` | `2282:06e7` | offset + CS | `lea ax, [0x6e7]` |
| `234f:00b3` | `234f:0108` | offset + CS | `lea ax, [0x108]` |
| `234f:0111` | `234f:0108` | offset + CS | `lea ax, [0x108]` |
| `2546:0006` | `2546:0005` | offset + CS | `lea ax, [5]` |
| `2546:0006` | `2546:00b7` | offset + CS | `lea ax, [0xb7]` |
| `262e:0009` | `2648:0002` | reloc segment + offset | `mov word ptr [0x5ae2], 0x1648 ... cmp di, 2` |
| `262e:0009` | `2648:0002` | reloc segment + offset | `mov word ptr [0x5ae2], 0x1648 ... mov word ptr [0x5ae0], 2` |
| `26b1:000c` | `26b4:01da` | reloc segment + offset | `mov ax, 0x16b4 ... mov ax, 0x1da` |

Handlers and defaults that have **no ledger row** (found by reading the installers; they are code, not Ghidra functions):

| address | what | installed by | evidence |
|---|---|---|---|
| `230e:004b` | INT 08h chain hook (frames-per-second counter, decrements DS:59A8) | `230e:0004` | mov dx,4Bh after mov ax,2508h: installs it with INT 21h |
| `234f:0108` | timer hook: music driver tick (xor ax,ax; int F0h) | `234f:00b3` | lea ax,[108h] pushed with CS to timer_hook_add_b |
| `2546:00b7` | INT 24h critical-error handler (returns failure to DOS) | `2546:0006` | lea ax,[0b7h] stored at 0:0090 |
| `2546:0005` | default cursor hook (a bare RETF), replaced by 2282:04ed | `2546:0006` | lea ax,[5] stored in DS:5A22 / 5A26 |
| `236a:0030` | default per-tick hook (a bare RETF) in DS:59AC | `-` | initialised data |

Routines that reachable code **calls** but that have no ledger row (found while scanning; each was added as a pseudo-node `seg:off*` and scanned like a function):


Data cells that hold far function pointers and are used by code:

- DS:43b8..4563: 107 pointers, used by `112a:38f4`, `18dd:0b4f`, `18dd:2489`, `26e0:0087`, `27c4:7109`
- DS:59ac..59af: 1 pointers, used by `236a:00de`
- DS:5ae0..5aeb: 3 pointers, used by `15d7:003f`, `25a8:0006`, `262e:0009`
- DS:5d80..5d83: 1 pointers, used by 

Not detectable by this method (stated honestly): a function reached by computed `push`/`retf` or by code that is built on the stack and jumped to. The only stack-built code found is the `int NN` thunk in the Borland `intr` family (two sites above). A byte scan of the whole image for calls and far pointers to the 91 unreached functions found references only from other unreached functions.

## Every untouched / understood function

`how` is the last step of the shortest path from the program entry (call, tail-jump, switch, cs-table, ds-far/ds-pointer = through a table in memory, taken = installed as a hook). `ran in` lists harnesses where the function really ran.

| function | name | status | class | flow | how reached | callers | ran in |
|---|---|---|---|---|---|---|---|
| `1000:0000` |  | untouched | runtime (Borland start-up / library) |  | `—` root | 0 |  |
| `1000:010d` | inferred_c_exit | understood | runtime (Borland start-up / library) |  | `1000:01af` call | 2 |  |
| `1000:012f` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` call | 1 |  |
| `1000:0172` |  | untouched | runtime (Borland start-up / library) |  | `1000:010d` call | 1 |  |
| `1000:019f` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` ds-pointer | 0 |  |
| `1000:01a6` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` ds-pointer | 0 |  |
| `1000:01a7` |  | untouched | runtime (Borland start-up / library) |  | `1000:01af` call | 1 |  |
| `1000:01af` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` tail-jump | 4 |  |
| `1000:01d0` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` call | 1 |  |
| `1000:025e` |  | untouched | runtime (Borland start-up / library) |  | `1000:01d0` call | 1 |  |
| `1000:02ce` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` call | 1 |  |
| `1000:03a6` |  | untouched | runtime (Borland start-up / library) |  | `1000:0395` tail-jump | 1 | actor, loader, player_more… |
| `1000:03c2` | inferred_far_ptr_sub_long | understood | runtime (Borland start-up / library) |  | `1ecd:000a` call | 2 |  |
| `1000:03d2` |  | untouched | runtime (Borland start-up / library) |  | `1000:03c2` tail-jump | 1 | step34_loader |
| `1000:03f0` |  | untouched | runtime (Borland start-up / library) |  | `2699:000f` call | 10 | menus, scene, scenestart |
| `1000:044d` |  | untouched | runtime, never called |  | — | 1 |  |
| `1000:04f4` |  | untouched | runtime, never called |  | — | 1 |  |
| `1000:0531` | inferred_long_shr | understood | runtime (Borland start-up / library) |  | `1062:01c2` call | 4 | voice |
| `1000:0550` |  | untouched | runtime (Borland start-up / library) |  | `168f:05d4` call | 9 | menus, screens, voice |
| `1000:0570` |  | untouched | runtime (Borland start-up / library) |  | `15d7:003f` call | 1 |  |
| `1062:005d` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `1062:007f` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:05ef` call | 1 |  |
| `1062:00f6` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `1062:012b` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `1062:01c2` | inferred_startup_checks | understood | reachable, not yet verified | start-up / shut-down / drivers | `1062:09d4` call | 1 |  |
| `1062:0587` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `1062:05ef` | inferred_init_resident_resources | understood | reachable, not yet verified | start-up / shut-down / drivers | `1062:09d4` call | 1 |  |
| `1062:09d4` | confirmed_main_loop | understood | read and run in Step 35 | start-up / shut-down / drivers | `1000:0000` call | 1 |  |
| `112a:005a` | inferred_place_date_caption | untouched | read and run in Step 35 | per-frame (game tick) | `168f:23cf` call | 1 |  |
| `112a:03a1` | inferred_draw_anim_frame_element | untouched | read and run in Step 35 | per-frame (game tick) | `112a:27da` call | 3 |  |
| `14ce:0005` | confirmed_puzzle_draw_tile | understood | read and run in Step 35 | puzzle minigame | `14ce:04b5` call | 3 |  |
| `14ce:0055` | confirmed_puzzle_draw_finger | understood | read and run in Step 35 | puzzle minigame | `14ce:04b5` call | 3 |  |
| `14ce:04b5` | confirmed_puzzle_draw_field | understood | read and run in Step 35 | puzzle minigame | `14ce:0524` call | 1 |  |
| `14ce:0524` | confirmed_puzzle_screen | understood | read and run in Step 36 | puzzle minigame | `1062:09d4` call | 1 |  |
| `14ce:0ab7` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `14ce:0aed` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `14ce:0d6a` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `15d7:000f` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `15d7:0034` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:005d` call | 2 |  |
| `15d7:003f` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:09d4` call | 5 |  |
| `15ef:0054` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `15ef:011b` call | 1 |  |
| `15ef:00b6` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `15ef:011b` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 2 |  |
| `15ef:0125` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `1607:003d` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `1607:0072` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `15d7:000f` call | 1 |  |
| `1607:009a` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `15d7:000f` call | 1 |  |
| `1613:000e` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1613:002a` call | 2 |  |
| `1613:0014` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1613:002a` call | 2 |  |
| `1613:0018` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1613:0043` call | 2 |  |
| `1613:0021` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1613:0043` call | 2 |  |
| `1613:002a` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1617:0103` call | 1 |  |
| `1613:0043` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1617:0103` call | 2 |  |
| `1617:0037` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1617:0103` call | 2 |  |
| `1617:00b7` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1617:0103` call | 2 |  |
| `1617:0103` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:05ef` call | 1 |  |
| `1617:0275` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `168f:09a9` | inferred_clear_story_variable_tables | untouched | read and run in Step 35 | start-up / shut-down / drivers | `168f:0ccd` call | 1 |  |
| `168f:0a35` | inferred_load_text_table | understood | reachable, not yet verified | start-up / shut-down / drivers | `112a:0329` call | 1 |  |
| `168f:0c0b` | confirmed_patch_chapter_digits | understood | read and run in Step 35 | per-frame (game tick) | `168f:0cb3` call | 1 |  |
| `168f:0cb3` | confirmed_set_chapter_files | understood | read and run in Step 35 | per-frame (game tick) | `1062:05ef` call | 3 |  |
| `168f:0ccd` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:05ef` call | 1 |  |
| `168f:1438` | confirmed_step_all_anims | understood | read and run in Step 35 | per-frame (game tick) | `168f:23cf` call | 1 |  |
| `168f:179a` | confirmed_scene_change | understood | read and run in Step 35 | per-frame (game tick) | `168f:23cf` call | 2 |  |
| `168f:1849` | confirmed_chapter_change | understood | read and run in Step 35 | per-frame (game tick) | `168f:23cf` call | 1 |  |
| `168f:18eb` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `168f:1f9f` | confirmed_dismiss_text | understood | read and run in Step 35 | per-frame (game tick) | `1062:09d4` call | 4 |  |
| `168f:23cf` | confirmed_game_tick | understood | read and run in Step 35 | per-frame (game tick) | `1062:09d4` call | 1 |  |
| `1b34:0f9c` | inferred_draw_actor | understood | ran for real inside verified tests |  | `1b34:13e5` call | 1 | scene |
| `1b34:1143` |  | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `1d46:0036` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `1d46:007e` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `1d46:00b6` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `1d54:006e` | confirmed_music_play | understood | read and run in Step 35 | per-frame (game tick) | `18dd:084e` call | 1 |  |
| `1d54:0103` | confirmed_music_jingle | understood | read and run in Step 35 | per-frame (game tick) | `18dd:0718` call | 1 |  |
| `1d54:0153` | inferred_music_jingle_loop | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `1d54:0243` | inferred_spark_respawn | untouched | read and run in Step 35 | per-frame (game tick) | `1d54:02f1` call | 2 |  |
| `1d54:02a1` | inferred_sparks_start | untouched | read and run in Step 35 | per-frame (game tick) | `18dd:0447` call | 1 |  |
| `1d54:02f1` | inferred_sparks_tick | untouched | read and run in Step 35 | per-frame (game tick) | `1b34:0003` call | 1 |  |
| `1d54:03ee` | inferred_lightning_bolt | untouched | read and run in Step 35 | per-frame (game tick) | `1d54:04a4` call | 1 |  |
| `1d54:04a4` | inferred_lightning_tick | untouched | read and run in Step 35 | per-frame (game tick) | `1b34:0003` call | 1 |  |
| `1d54:050d` | inferred_noise_rect | untouched | read and run in Step 35 | per-frame (game tick) | `1d54:05e6` call | 1 |  |
| `1d54:05e6` | inferred_noise_rect_from_vars | untouched | read and run in Step 35 | per-frame (game tick) | `1b34:0003` call | 1 |  |
| `1d54:0614` | inferred_energy_counter_tick | untouched | read and run in Step 35 | per-frame (game tick) | `168f:23cf` call | 1 |  |
| `1d54:0645` | confirmed_sub_clamped_at_0x1a | untouched | read and run in Step 35 | per-frame (game tick) | `168f:1d68` call | 1 |  |
| `1f04:0799` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `1f04:0806` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `1f8c:003f` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:05ef` call | 1 |  |
| `1f8c:0063` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `168f:0263` call | 1 |  |
| `1f9e:000b` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `1fb1:0000` | inferred_sample_driver_detect | understood | reachable, not yet verified | start-up / shut-down / drivers | `168f:0ccd` call | 1 |  |
| `1fb1:00e3` | inferred_dos_set_drive | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `1fb1:00f9` | inferred_dos_get_cwd | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `1fb1:010f` | inferred_dos_chdir | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `1fc3:023d` |  | untouched | ran for real inside verified tests |  | `1fc3:000a` call | 1 | draw, draw_flips, interp… |
| `1fc3:02b8` |  | untouched | ran for real inside verified tests |  | `1fc3:000a` call | 1 | draw, draw_flips, interp… |
| `1fc3:0334` |  | untouched | ran for real inside verified tests |  | `1fc3:000a` call | 1 | draw, draw_flips, interp… |
| `1fc3:03a6` |  | untouched | ran for real inside verified tests |  | `1fc3:000a` call | 1 | draw, draw_flips, interp… |
| `2004:0008` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `168f:0ccd` call | 1 |  |
| `2004:01d8` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2004:0382` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2004:03ab` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2004:04e8` | confirmed_draw_dotted_line_clipped | untouched | read and run in Step 35 | per-frame (game tick) | `1b34:0f1e` call | 1 |  |
| `2004:06db` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `168f:0ccd` call | 1 |  |
| `207c:0740` |  | untouched | ran for real inside verified tests |  | `207c:0483` cs-table | 0 | draw, draw_flips, interp… |
| `207c:0780` |  | untouched | ran for real inside verified tests |  | `207c:0483` cs-table | 0 | draw, draw_flips, interp… |
| `207c:07c4` |  | untouched | ran for real inside verified tests |  | `207c:0483` cs-table | 1 | draw, draw_flips, interp… |
| `207c:07ef` |  | untouched | ran for real inside verified tests |  | `207c:0483` cs-table | 0 | draw, draw_flips, interp… |
| `207c:08b4` |  | untouched | ran for real inside verified tests |  | `207c:0483` cs-table | 0 | draw_flips, step34_clip_real |
| `207c:08f2` |  | untouched | ran for real inside verified tests |  | `207c:0483` cs-table | 0 | draw_flips |
| `210c:06e3` | inferred_blit_bitmap_type10_draw_only | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `210c:074e` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:07c0` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0832` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:08ae` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:092a` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0979` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:09c8` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0a1d` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0a53` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0a89` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0ad0` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0b17` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0b66` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0b7c` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0bee` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0c60` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0cdc` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0d58` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0da7` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0df6` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0e4b` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0e81` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0eb7` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0efe` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0f45` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `210c:0f94` |  | untouched | ran for real inside verified tests |  | `210c:0678` cs-table | 0 | draw_flips, step34_clip_real, type10 |
| `2216:0008` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `2216:00e5` call | 7 |  |
| `2216:006f` | inferred_mscdex_first_cd_drive | understood | reachable, not yet verified | start-up / shut-down / drivers | `1062:09d4` call | 1 |  |
| `2216:00e5` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `168f:0263` call | 1 |  |
| `2216:0116` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `2216:0165` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `2216:01b4` | inferred_cd_stop_audio_retry | understood | reachable, not yet verified | start-up / shut-down / drivers | `1dbc:0490` call | 2 |  |
| `2216:01cb` |  | untouched | dead code (nothing reaches it) |  | — | 1 |  |
| `2216:0208` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2238:0030` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:05ef` call | 1 |  |
| `2238:0039` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 2 |  |
| `2238:0040` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:05ef` call | 1 |  |
| `2238:004e` | inferred_ems_release_handle | understood | reachable, not yet verified | start-up / shut-down / drivers | `168f:0263` call | 1 |  |
| `2307:0002` | inferred_unload_sound_drivers | understood | reachable, not yet verified | start-up / shut-down / drivers | `15d7:0034` call | 1 |  |
| `230e:0004` | inferred_fps_hook_install | understood | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `230e:0033` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `168f:0263` call | 1 |  |
| `2315:020e` |  | untouched | dead code (nothing reaches it) |  | — | 2 |  |
| `2315:0219` |  | untouched | dead code (nothing reaches it) |  | — | 2 |  |
| `2315:0247` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2315:027a` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2315:02af` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2315:02f8` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2315:0345` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `234f:0061` | confirmed_music_sfx_start | understood | read and run in Step 35 | per-frame (game tick) | `1d54:0103` call | 3 |  |
| `234f:00b3` | inferred_music_driver_init | understood | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 1 |  |
| `234f:0111` | inferred_music_driver_shutdown | understood | reachable, not yet verified | start-up / shut-down / drivers | `168f:0263` call | 1 |  |
| `236a:0158` | inferred_timer_hook_add | understood | reachable, not yet verified | start-up / shut-down / drivers | `223e:0334` call | 3 |  |
| `236a:016f` | inferred_timer_hook_add_b | understood | reachable, not yet verified | start-up / shut-down / drivers | `234f:00b3` call | 1 |  |
| `236a:0186` | inferred_timer_hook_insert | understood | reachable, not yet verified | start-up / shut-down / drivers | `236a:016f` call | 2 |  |
| `236a:01ab` | inferred_timer_hook_remove | understood | reachable, not yet verified | start-up / shut-down / drivers | `2282:05b4` call | 1 |  |
| `236a:01c0` | inferred_timer_hook_remove_b | understood | reachable, not yet verified | start-up / shut-down / drivers | `234f:0111` call | 1 |  |
| `236a:01d5` | inferred_timer_hook_remove_entry | understood | reachable, not yet verified | start-up / shut-down / drivers | `236a:01c0` call | 2 |  |
| `236a:0202` | inferred_timer_restore | understood | reachable, not yet verified | start-up / shut-down / drivers | `2569:0045` call | 1 |  |
| `238d:0004` | confirmed_rng_shift_register | untouched | read and run in Step 35 | per-frame (game tick) | `1d54:03ee` call | 2 |  |
| `239b:0004` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `1062:01c2` call | 2 |  |
| `23ce:0008` | confirmed_int_to_decimal_text | untouched | ran for real inside verified tests |  | `256f:0148` call | 5 | screens |
| `23ce:0056` | confirmed_long_to_decimal_text | untouched | read and run in Step 36 | debug / code-word display | `256f:0148` call | 1 |  |
| `23ce:00d7` |  | untouched | ran for real inside verified tests |  | `23ce:0008` call | 2 | screens |
| `2436:032c` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `247b:01b0` | inferred_set_clip_x | understood | ran for real inside verified tests |  | `14ce:0295` call | 3 | scene, step34_clip_real, step34_loader |
| `247b:01c3` | inferred_set_clip_y | understood | ran for real inside verified tests |  | `14ce:0072` call | 3 | puzzle, scene, step34_clip_real… |
| `24cb:0026` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `24d0:0008` |  | untouched | dead code (nothing reaches it) |  | — | 2 |  |
| `250a:0053` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `250a:0098` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `2516:0097` | inferred_bitmap_size | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `2529:017b` | inferred_font_set_spacing | understood | dead code (nothing reaches it) |  | — | 0 |  |
| `2546:0006` | inferred_video_init | understood | reachable, not yet verified | start-up / shut-down / drivers | `2569:0003` call | 1 |  |
| `2546:00cf` | inferred_video_restore_mode | understood | reachable, not yet verified | start-up / shut-down / drivers | `2569:0045` call | 1 |  |
| `2546:00e0` | confirmed_wait_vretrace | understood | read and run in Step 35 | per-frame (game tick) | `2546:0109` call | 2 |  |
| `2546:0109` | confirmed_present_frame | understood | read and run in Step 35 | per-frame (game tick) | `1062:09d4` call | 26 |  |
| `2569:0003` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `15d7:000f` call | 1 |  |
| `2569:0045` |  | untouched | reachable, not yet verified | start-up / shut-down / drivers | `15d7:0034` call | 1 |  |
| `256f:000f` | confirmed_text_clip_rows | untouched | read and run in Step 36 | debug / code-word display | `256f:0091` call | 1 |  |
| `256f:0060` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `256f:0073` |  | untouched | dead code (nothing reaches it) |  | — | 0 |  |
| `256f:0091` | confirmed_text_format_draw | untouched | read and run in Step 36 | debug / code-word display | `112a:38f4` call | 1 |  |
| `256f:00f4` | confirmed_text_draw_char_8x8 | untouched | read and run in Step 36 | debug / code-word display | `256f:0091` call | 3 |  |
| `25a4:000a` |  | untouched | runtime (Borland start-up / library) |  | `1000:0570` call | 15 |  |
| `25a4:0045` |  | untouched | runtime (Borland start-up / library) |  | `25a8:0006` ds-far | 0 |  |
| `25a8:0006` |  | untouched | runtime (Borland start-up / library) |  | `1000:0000` ledger | 4 |  |
| `25a8:0039` |  | untouched | runtime, never called |  | — | 0 |  |
| `25ae:0008` |  | untouched | runtime (Borland start-up / library) |  | `1000:02ce` call | 5 |  |
| `25ae:001d` |  | untouched | runtime (Borland start-up / library) |  | `25ae:0209` call | 3 |  |
| `25ae:0085` |  | untouched | runtime (Borland start-up / library) |  | `25ae:0209` call | 1 |  |
| `25ae:0135` |  | untouched | runtime (Borland start-up / library) |  | `25ae:0209` call | 1 |  |
| `25ae:01a3` |  | untouched | runtime (Borland start-up / library) |  | `25ae:0209` call | 1 |  |
| `25ae:0209` |  | untouched | runtime (Borland start-up / library) |  | `25ae:0008` call | 1 |  |
| `25df:0008` |  | untouched | runtime (Borland start-up / library) |  | `25df:00df` call | 2 |  |
| `25df:0098` |  | untouched | runtime (Borland start-up / library) |  | `2735:0136` call | 1 |  |
| `25df:00df` |  | untouched | runtime (Borland start-up / library) |  | `25ae:01a3` call | 3 |  |
| `25f4:000a` |  | untouched | runtime (Borland start-up / library) |  | `25df:0008` call | 1 |  |
| `25f6:000a` |  | untouched | runtime (Borland start-up / library) |  | `25f6:003d` call | 1 |  |
| `25f6:0029` |  | untouched | runtime (Borland start-up / library) |  | `25f6:003d` call | 1 |  |
| `25f6:003d` |  | untouched | runtime (Borland start-up / library) |  | `1f9e:000b` call | 1 |  |
| `2610:000a` |  | untouched | runtime (Borland start-up / library) |  | `25f6:003d` call | 1 |  |
| `2615:0007` |  | untouched | runtime (Borland start-up / library) |  | `2615:0055` call | 2 |  |
| `2615:0055` |  | untouched | runtime (Borland start-up / library) |  | `262e:0009` call | 1 |  |
| `2615:00e3` |  | untouched | runtime, never called |  | — | 0 |  |
| `262a:0004` |  | untouched | runtime (Borland start-up / library) |  | `25f6:003d` call | 1 |  |
| `262d:0001` |  | untouched | runtime (Borland start-up / library) |  | `26b4:001f` call | 1 |  |
| `262e:0009` |  | untouched | runtime (Borland start-up / library) |  | `26b4:001f` call | 1 |  |
| `2642:000b` |  | untouched | runtime (Borland start-up / library) |  | `1f9e:000b` call | 1 |  |
| `2645:000c` |  | untouched | runtime (Borland start-up / library) |  | `25f6:003d` call | 2 |  |
| `264b:000c` |  | untouched | runtime (Borland start-up / library) |  | `1f9e:000b` call | 1 |  |
| `2658:0001` |  | untouched | runtime (Borland start-up / library) |  | `1f9e:000b` call | 2 |  |
| `265a:0001` |  | untouched | runtime (Borland start-up / library) |  | `26a3:0004` call | 1 |  |
| `2670:0007` |  | untouched | runtime (Borland start-up / library) |  | `26b4:01da` call | 3 |  |
| `2675:0003` |  | untouched | runtime (Borland start-up / library) |  | `2670:0007` call | 4 |  |
| `2678:0000` |  | untouched | runtime, never called |  | — | 4 |  |
| `2678:0084` |  | untouched | runtime, never called |  | — | 0 |  |
| `2678:00b1` |  | untouched | runtime, never called |  | — | 0 |  |
| `2678:00d1` |  | untouched | runtime, never called |  | — | 0 |  |
| `2687:000c` |  | untouched | runtime (Borland start-up / library) |  | `112a:2184` call | 1 | screens |
| `2695:000a` |  | untouched | runtime (Borland start-up / library) |  | `168f:09a9` call | 3 | player_more |
| `2695:0030` |  | untouched | runtime, never called |  | — | 0 |  |
| `2699:0063` |  | untouched | runtime, never called |  | — | 0 |  |
| `26a1:0003` |  | untouched | runtime (Borland start-up / library) |  | `25f6:003d` call | 1 |  |
| `26a3:0004` |  | untouched | runtime (Borland start-up / library) |  | `26b4:01da` call | 4 |  |
| `26b1:000c` |  | untouched | runtime (Borland start-up / library) |  | `1062:09d4` call | 4 |  |
| `26b4:0000` |  | untouched | runtime (Borland start-up / library) |  | `26b4:01da` call | 1 |  |
| `26b4:001f` |  | untouched | runtime (Borland start-up / library) |  | `26b4:01da` call | 3 |  |
| `26b4:01c1` |  | untouched | runtime, never called |  | — | 0 |  |
| `26b4:01da` |  | untouched | runtime (Borland start-up / library) |  | `26b1:000c` taken | 0 |  |
| `26e0:000b` |  | untouched | runtime, never called |  | — | 2 |  |
| `26e0:0036` |  | untouched | runtime (Borland start-up / library) |  | `26b1:000c` call | 1 |  |
| `26e0:004a` |  | untouched | runtime, never called |  | — | 1 |  |
| `26e0:0057` |  | untouched | runtime, never called |  | — | 1 |  |
| `26e0:0060` |  | untouched | runtime, never called |  | — | 1 |  |
| `26e0:0087` |  | untouched | runtime, never called |  | — | 0 |  |
| `2735:000d` |  | untouched | runtime (Borland start-up / library) |  | `15d7:003f` call | 2 |  |
| `2735:001f` |  | untouched | runtime (Borland start-up / library) |  | `2735:021b` call | 1 |  |
| `2735:00be` |  | untouched | runtime (Borland start-up / library) |  | `2735:021b` call | 1 |  |
| `2735:0136` |  | untouched | runtime (Borland start-up / library) |  | `2735:02e7` call | 1 |  |
| `2735:021b` |  | untouched | runtime (Borland start-up / library) |  | `2735:02e7` call | 1 |  |
| `2735:02e7` |  | untouched | runtime (Borland start-up / library) |  | `2735:000d` call | 1 |  |
| `2769:001d` |  | untouched | runtime (Borland start-up / library) |  | `1062:01c2` call | 1 |  |
| `2769:0026` | inferred_dos_select_drive | understood | runtime (Borland start-up / library) |  | `1062:09d4` call | 2 |  |
| `276c:0006` |  | untouched | runtime (Borland start-up / library) |  | `15d7:003f` call | 1 |  |
| `2781:000f` |  | untouched | runtime (Borland start-up / library) |  | `1f9e:000b` call | 1 |  |
| `2784:0000` |  | untouched | runtime (Borland start-up / library) |  | `15d7:003f` call | 1 |  |
| `2784:0073` |  | untouched | runtime (Borland start-up / library) |  | `15d7:003f` call | 1 |  |
| `278c:000c` |  | untouched | runtime (Borland start-up / library) |  | `1f8c:003f` call | 1 |  |
| `278c:001e` |  | untouched | runtime (Borland start-up / library) |  | `1f8c:003f` call | 2 |  |
| `278e:000f` |  | untouched | runtime (Borland start-up / library) |  | `15ef:0125` call | 2 |  |
| `278e:0043` |  | untouched | runtime (Borland start-up / library) |  | `278e:000f` call | 1 |  |
| `279c:0031` |  | untouched | runtime (Borland start-up / library) |  | `15ef:00b6` call | 2 |  |
| `27a5:0005` |  | untouched | runtime (Borland start-up / library) |  | `15ef:0054` call | 2 |  |
| `27a5:004c` |  | untouched | runtime (Borland start-up / library) |  | `27a5:0005` call | 1 |  |
| `27af:000a` |  | untouched | runtime (Borland start-up / library) |  | `168f:2031` call | 1 | actor, player |
| `27b2:0004` |  | untouched | runtime (Borland start-up / library) |  | `15ef:00b6` call | 1 |  |
| `27b8:0009` |  | untouched | runtime (Borland start-up / library) |  | `278e:000f` call | 2 |  |
| `27ba:0006` |  | untouched | runtime (Borland start-up / library) |  | `15d7:003f` call | 2 |  |
| `27bd:000e` |  | untouched | runtime (Borland start-up / library) |  | `2307:0002` call | 1 |  |
| `27c4:6f91` |  | untouched | runtime, never called |  | — | 0 |  |
| `27c4:7109` |  | untouched | runtime, never called |  | — | 1 |  |

## What this step read and ran itself

| function | name | contract / result |
|---|---|---|
| `1062:09d4` | confirmed_main_loop | Unicorn vs python model, 3 seeds x 2000, whole data segment + outside-call log): contracts/step35_tick_main.md; whole routine, all 25 callees stand-ins (start |
| `112a:005a` | inferred_place_date_caption | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; string table 2 entry 0x24 = "ILLSMOUTH 1910" |
| `112a:03a1` | inferred_draw_anim_frame_element | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; animation-table frame lookup + draw (callees 168 |
| `14ce:0005` | confirmed_puzzle_draw_tile | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; supersedes the earlier Step 35 reach note "not y |
| `14ce:0055` | confirmed_puzzle_draw_finger | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; supersedes the earlier Step 35 reach note |
| `14ce:04b5` | confirmed_puzzle_draw_field | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; supersedes the earlier Step 35 reach note; the b |
| `14ce:0524` | confirmed_puzzle_screen | Unicorn vs python model, 3 seeds x 1500 runs, whole data segment + outside-call log + return value; real callees: memmove, hit test, is_solved, both slides, d |
| `168f:09a9` | inferred_clear_story_variable_tables | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md |
| `168f:0c0b` | confirmed_patch_chapter_digits | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md |
| `168f:0cb3` | confirmed_set_chapter_files | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md |
| `168f:1438` | confirmed_step_all_anims | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md |
| `168f:179a` | confirmed_scene_change | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md |
| `168f:1849` | confirmed_chapter_change | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md |
| `168f:1f9f` | confirmed_dismiss_text | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md; busy-waits for key / button release |
| `168f:23cf` | confirmed_game_tick | Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md; all callees stand-ins |
| `1d54:006e` | confirmed_music_play | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log + INT F0h registers): contracts/step35_music_wrappers.md |
| `1d54:0103` | confirmed_music_jingle | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_music_wrappers.md |
| `1d54:0243` | inferred_spark_respawn | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `1d54:02a1` | inferred_sparks_start | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; this is script native call 1 (18dd:0447) |
| `1d54:02f1` | inferred_sparks_tick | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `1d54:03ee` | inferred_lightning_bolt | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `1d54:04a4` | inferred_lightning_tick | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `1d54:050d` | inferred_noise_rect | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `1d54:05e6` | inferred_noise_rect_from_vars | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `1d54:0614` | inferred_energy_counter_tick | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; who reads DS:2E6E is unknown |
| `1d54:0645` | confirmed_sub_clamped_at_0x1a | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `2004:04e8` | confirmed_draw_dotted_line_clipped | Unicorn vs python model, 3 seeds x 4000, whole data segment + outside-call log + screen segment, divide faults predicted): contracts/step35_present_and_dotted |
| `234f:0061` | confirmed_music_sfx_start | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log + INT F0h registers + code-segment bytes): contracts/step35_music_wrappers.md; |
| `238d:0004` | confirmed_rng_shift_register | Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md |
| `23ce:0056` | confirmed_long_to_decimal_text | 3 seeds x 2000: pointer, text, whole data segment; "*Overflow*" above 655,359): contracts/code_word_display.md |
| `2546:00e0` | confirmed_wait_vretrace | inside the present-frame test (port 3DAh read sequence and count compared, 3 seeds x 4000): contracts/step35_present_and_dotted_line.md |
| `2546:0109` | confirmed_present_frame | Unicorn vs python model, 3 seeds x 4000, whole data segment + outside-call log + both screen segments): contracts/step35_present_and_dotted_line.md |
| `256f:000f` | confirmed_text_clip_rows | inside the 256f:0091 test (signed flags model, 2 x font-row skip quirk): contracts/code_word_display.md |
| `256f:0091` | confirmed_text_format_draw | 3 seeds x 2000 random format strings + the real "Test OK" call, picture + data segment + code-segment scratch bytes + registers): contracts/code_word_display. |
| `256f:00f4` | confirmed_text_draw_char_8x8 | inside the 256f:0091 test: contracts/code_word_display.md |

## Unlisted code and data regions (no ledger row): Step 36 result

Step 35 listed 58 stretches of the code area that no ledger row covers (the recount in `GAPS.md` splits a few differently and finds 65; the last one is the data segment; 2997 bytes of code pieces). After the Step 36 rows, 32 stretches with 4 or more non-zero bytes remain (tables, buffers, tails). Step 36 cut the code ones into 89 routine pieces (`tools/gap_routines.py`, classification of every range in `GAPS.md`):

- **14 pieces are reachable**: tails of functions whose ledger size is too small and that ran inside verified tests (menus, input, screens, loader), the tails of `26b4:01da` and `23dc:0318`, five hook handlers and the Borland fatal-message writer. Their owners got notes; the hook handlers and the writer got rows.
- **55 routines no reachable code refers to** now have ledger rows (note "Step 36 gap scan", status untouched): dead as far as every call, jump, far pointer, table and hook can say.
- 14 reachable routines that had no row now have one (nine pseudo-nodes and five hook handlers); eight of them had been verified inside earlier tests and are marked with the evidence, three are the `%` letter handlers verified in Step 36.
- The rest of the unlisted bytes are tables and run-time buffers (key / mouse tables of module 223E, cursor save-under buffers, the 128-row bitmap table, zero-filled scratch areas) and padding: see `GAPS.md`.

## Method and limits

- Own scan (`tools/reach_scan.py`): Capstone over each function body (ledger size, stretched to the next function for the four spill functions; skip-data mode); direct calls, tail jumps, indirect sites, addresses taken. The union with the Ghidra edges adds only 1 edge(s): the two graphs agree on 1454 call edges.
- Search (`tools/reach.py`): breadth-first from `1000:0000`; edge kinds: call, tail-jump, switch, cs-table, ds-far (initialised far-pointer table in the data segment), ds-pointer, taken / taken-cs (address installed as hook), ledger (Ghidra-only). Hardware interrupts are reached through the code that installs the handler.
- Coverage: `tools/cov_hook.py` wraps `unicorn.Uc` (no harness is edited) and records executed block starts; single-address code hooks (stubs) are recorded so a stubbed function does not count as run.
- The notes in the ledger ("unread priority N of M") were written when 65 were still open; four of them (the three puzzle drawing helpers and the dotted line) were verified afterwards, so the ranks there can be off by up to four. This file has the final list.
- Not observed in the running original; reachability is static. A function listed as dead is dead as far as every call, jump, pointer and table in the file can say.

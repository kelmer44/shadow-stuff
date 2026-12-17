# Script commands that call other modules: every handler run (Step 33, 27 Nov 2026)

Method: handlers and helpers read from the disassembly (`tools/disasm.py`), a Python model written from the assembly (`tools/step33_cmd_model.py`, built on the Step 26 model), the REAL interpreter `18dd:2489` run in Unicorn on one command per program
(`tools/emu_script_cmds.py`; rig `tools/input_rig.py`, `tools/step33_common.py`). The program is `[command][set var 1000 := 1; end][set var 1001 := 1; end]` with every relative jump aimed at the second block, so "fell through", "jumped" and "yielded" are different in the data.
Compared after every run: the **whole data segment (0xF000 bytes)**, the far text buffer, the ordered log of calls to other modules (name and the sixteen-bit words as pushed). Random state: all actor records (positions and box sizes chosen so overlap tests go both ways), script records, flags, text and sample state, input words.
3 seeds x 200 runs per command: **all identical** (`re/emu_script_cmds_result.txt`, with the outcome counts: fell through / jumped / yielded). 30 wrong models (one deliberate fault each) were all caught (`re/emu_step33_mutation_result.txt`).
Also run: the six wait routines of the interpreter prelude (random flag combinations, partner scripts, menu entries), the eight hang handlers (instruction limit reached, state identical to the model), the scene loader and run-all (`tools/emu_step33_scene.py`).
Real inside the runs: the interpreter, every handler and wait routine, `234a:000e` box overlap, `18dd:162e` / `1b35` / `1722` (rectangle and proximity tests), `1cc6:0170` (walk-target clamp), `168f:1ef4` (set position, first run here), `18dd:1d03` / `1d49` / `1e18` (text pointer, show text, say), `18dd:0a12` (palette group fade), `1b34:077c`, the C helpers `1000:0395` / `0411` / `0451`, `168f:0762` + `27b5:0011` (random).
Stand-ins (arguments compared in order, results scripted and shared with the model): the actor routines `168f:108c` `10dc` `0f68` `0f3a` `11f2` `0173` `0fd9` `0484` and the walk start `1cc6:0250` (all run against models in Step 28 / Step 33 slots test), text loader `168f:0a97`, `1b34:0483`, voice `1f04:00d9` / `0428`, sound and music wrappers, palette and drawing leaves, `112a:0006`, and the five **unverified callees** listed under "Not certain".
Result of the work: **every one of the 104 table slots has now been run in the original code** (the 16 real handlers that never occur in the data included); nothing about a handler's own behaviour remains read-only. What remains unverified is a handful of callees (below).

## What the commands do (confirmed, beyond the one-line semantics of `scripts.md`)
- **Owner and actor pointer.** Almost every command acts on the *owner* (script record `+8`, a byte: 0 = the hero, 1..10 = other actors, 0xA = the dialogue actor). The actor record is `DS:2E54 + 0x34 * owner` (sign-extended; the data only uses 0..10).
- **Walking** (`04 05 0F 10 11 24`, callee `1cc6:0250(owner, x, y)` returns non-zero when a walk starts): the actor's state word `+6` is cleared first. `04` (x = 2 * operand, y unchanged) and `05` (y = operand, x unchanged) and `0F` / `10` (player x / y **plus an UNSIGNED byte**, y / x unchanged) set bit 8 (x walks) / 0x10 (y walks) in the actor word `+0x22` when a walk starts; `24` (x = 2 * a, y = b) and `11` do not (`11` clears `+0x22`). `11` adds two **signed** bytes to the player's position, then clamps the target with `1cc6:0170`: x into `1 + w .. 0x13E - w - 1` (w = actor byte `+0x15`), y to at least `floor + h + 2` at both ends (floor table DS:339E, h = byte `+0x16`) and at most 199. A walk that starts sets script flag 1 and yields; the wait routine `21cc` then runs every tick: while `+0x22 & 3` and `+0x1A != 0` it keeps yielding, otherwise it clears flag 1 and sets animation 0.
- **Rectangle and proximity tests** (`0E 3F 42` rectangle; `3E 41 61` proximity; `27 28` zone waits). One inclusive signed rectangle overlap (`234a:000e`): the actor box is `(x - w, y - h, x + w, y)`. `0E` / `3F` / `42` read two halved x bytes and two y bytes, **store them in the script record `+0xE..+0x14`** and test them against the hero's box; `3F` / `42` skip the four rectangle bytes without storing when the click flag is 0. `3E` / `41`: the hero's box against actor b's position grown by 40 x 40 (plus-minus 20); `61`: the **owner's** box against actor b1's position grown by b2 x b3 (plus-minus half each); both clear the click flag (DS:60E4 / 60E2) only when they succeed. `28` stores the rectangle and, while the hero is NOT inside, sets IP back to the command and yields; `27` (no operand) tests the stored rectangle and yields **while the hero is inside** (IP stays on the command).
- **Text** (`36 52 59`, via `18dd:1d49 show_text(owner, text id, colour = actor byte +0x1C)`): the text is loaded into the far buffer DS:60A2/60A4 (first dword 4 = the text offset) through `168f:0a97(table = DS:2E16 + 3, id, buffer + 4)`; voice mode byte DS:568: 0 text only (measure the block), 1 text and voice, 2 voice only (`1f04:0428(id)`); DS:3D50 := 1 (text up), DS:60A6 := colour. `52` (`18dd:1e18`) shows it, optionally starts the talk animation of that actor (operand 0xFF = none; saves the actor's current animation word `+0xC` into DS:3D34 and the `+0x14` / `+0xE` values into DS:60E6 / 60D6 so the speech wait can restore them), then sets script flag 0x40 and yields. `59` is the dialogue line: it takes slot kind DS:3D5E / id b4 (`168f:0484`), initialises actor 0xA from it (`168f:0fd9`), copies actor b1's colour byte, puts actor 0xA at (0, 0xC7), then does `52` for actor 0xA; DS:3D34 := b1, DS:3D5C := 1. `36` is `show_text` without animation and sets DS:60E8.
  The speech wait (`2261`, flag 0x40) waits while DS:3D50 != 0; then it clears the flag and, for speaker 0xA, marks actor DS:3D34 (byte `+0x32` := 1) and sets DS:3D5C; for every other speaker it restores the saved animation (`168f:0f68`) and the saved values.
- **Choice menu `35`**: reads the title id (0xFFFF = none), a position (x halved, y), the entry count n and n pairs (text id, jump offset). It builds, in the same far buffer, a table of dword offsets (entry i at buffer + 4 * i, text i starts after the previous one: lengths come from the text loader) and fills the entries at **DS:5E9A, 10 bytes each: text id, far pointer to the text (`18dd:1d03`), far pointer to the jump word in the script**; sets DS:3D54 := 1 (waiting), DS:463C := 0xFFFF, DS:3D56 := 0, script flag 0x10, yields; calls `112a:0006` and the menu drawing `1b34:078e`. The menu wait (`22f5`) runs every tick: when DS:3D54 becomes 0 it clears the flag and **jumps by the offset word of entry DS:3D56** (the player's choice). If the title id equals the first entry's text id DS:60B6 := 0xFFFF.
- **Actor and script housekeeping:** `01` direction (`168f:108c`, state cleared), `14` face the hero (`168f:10dc` direction toward, then `108c`), `07` set position (`168f:1ef4`: x, y, byte `+0x19` := 0, word `+0x22` := 0), `30` puts the owner at the hero's (x, y + 1), `29` (owner != 0): busy word `+0x1A` := 0 and, if it has a slot, `168f:0173`, `5A` sets the owner and, if not the hero, `168f:0fd9(owner, 0xFFFF)`, `5B` frees the owner's slot and gets slot (kind DS:3D5E, id b sign-extended) into actor byte `+0xB`, `2D` starts animation b1 (word `+0xC`, `+0x12` := 0, state `+6` := 2, `+0x14` := b2, `+0xE` := b2), `57` / `58` set animation b (`58` plain, `57` also waits: flag 4 until the actor's frame `+0xE` equals `+0x12 - 1`), `12` b = 0: DS:6098 := 0, DS:2E28 := 0xF and `168f:11f2(hero)` (stop); b != 0: DS:2E28 |= word at DS:4570 + 2b (the table is 0, 1, 8, 2, 4 for b = 0..4; larger b would read other data and never occurs).
- **Scene and display state:** `16` walk area (n pairs into DS:41A8 then `168f:0f3a`); `1E` effect clip: five operands then b5 three-byte records; stores the pointer to the records in DS:60DC/60DE and skips them, calls `1b34:10d1` and yields; `25` black screen (DS:2E22 := 1, DS:2E06 := 0); `26` brightness (DS:2E06 := b, scale + set the palette); `33` / `34` zoom centre and mode (DS:2E1E / 2E20 / 3D46; DS:3D38 := 1 when a non-zero mode goes to 0); `3A` background pair (DS:2E14 := 2b, `1b34:159a`); `49` zone words DS:5E4C..5E52 and DS:60D8 := 1; `5D` / `5E` fade request DS:6096 := step, DS:6084 := 1 / 2; `5F` `18dd:0a12` (palette group g: offset 48g, 16 colours, level); `60` DS:2E16 := b and the voice file open `1f04:00d9`; `4C` DS:3D3E := 1 and yield.
- **Sound** (`2E 4D 4E 63 64 65 66`): `4D` 0xFF = music stop, else music play; `4E` volume; `2E` jingle; `63` (b = 0xFF: stop and DS:420C := 0xFFFF) otherwise **does nothing if a sample is playing or the voice byte DS:4626 is set**; loads the sample (`SMP.PAK` entry b through EMS pages 0..3 into the buffer DS:5E7E) when it is not the one already loaded (DS:420C) and plays it only if the sample-volume word DS:2E10 is non-zero; `64` the same without the voice check and with a repeat count; `65` / `66` red / white tint (`1d54:0211` / `01b4`).
- **`56` wait for a click**: first waits until the mouse word DS:5A0C, key byte DS:5A06 and direction byte DS:5A04 are all released (three spin loops), then spins until any of them is pressed, **calling `rand()` on every idle iteration** (the generator is churned by the time the player takes; this only matters for reproducing random sequences).
- **`4F` random** `DS:5E74 := rand() mod b` (0 for b < 2). **`32` native call**: operands b, x (halved), b2 -> DS:5E62 / 5E64; b = 0..3 call the table DS:4554: 0 DS:3D58 := 0; 1 DS:3D58 := 1 and `1d54:02a1(x, y, 0x32, 0x1F4)`; 2 DS:3D5C := 1; 3 draws "The End" in colour 0x49 at DS:5E62 / 5E64 on the display. Index 4 and 5 point at the program start (garbage): never used.
- **Hang handlers** (`00 0B 0C 0D 18 31 4B`, bare `RETF`; `67` sets DS:3D58 := 0 and returns): the opcode byte is not skipped, so the interpreter's loop calls the same handler for ever. Run: the instruction limit was reached in every run and the state equals the model's (nothing but the interpreter's own variables changed).
- **Interpreter prelude and waits (all run):** flags are tested in the order 8, 2, 1, 4, 0x10, 0x40; each wait routine may leave DS:60C6 = 1, and if it did the dispatch loop is not entered. Rendezvous `20c8`: waits until the partner script (rec `+0xA`) has flag 8 and its `+0xA` equals this script's number, then clears both; sleep `2239`: decrements `+0xA` and clears flag 2 at 0; anim `218b`; walk `21cc`; menu `22f5`; speech `2261` (above).
- **`18dd:254d`** (per tick): `2489(n)` for n = 1 .. count - 1 (run). **`18dd:01f5`** (scene change): reads record DS:2DF8 of the current `R0n.CC4` (`18dd:000b`: DOS open, seek 4 * index, read a dword, seek, read up to 3000 bytes, close) and either starts all scripts (`01ac`: `0154` clears the scene flags, count = first word / 2, `00be` resets each script (flags 0x20), script 0's flags := 0, `0125`, run script 0 once) or rebases them (`1dbc:056d`, see `slots_exit.md`).
- **`18dd:2338`** (no caller anywhere in the program): a debug screen "WARNING:OVERFLOW DETECTION!" / "PLEASE, PUT A 'TEMPO n'" / "TOO MANY OBJECT" / "IN .RUL FILE MODULE:" with the chapter, scene and script numbers, waits for a key and exits with 6. Run with stand-ins: identical. The strings name the original authoring tool (`.RUL` files, "TEMPO"); the check that would call it was compiled out.

## The complete table (generated by `tools/script_cmd_table.py` from `scripts.md` and these results)
Status words: **verified-run** = the real handler was run in Unicorn and its whole data segment effect and call log equal the model; "callee stand-in (verified Step n)" = the callee itself was verified against a model in that step; **"callee unverified"** = the callee has never been run (see below). No slot is "read-only" any more.

| op | handler | name | operands | uses in CD data | other modules it calls | status |
|---|---|---|---|---|---|---|
| 00 | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 01 | 18dd:0ded | `actor_turn_anim` | `b` | 548 | 168f:108c actor_set_dir | verified-run (Step 33), callee stand-in (verified Step 28) |
| 02 | 18dd:11d0 | `end` | `-` | 2250 | - | verified-run (Step 26: whole data segment vs model) |
| 03 | 18dd:1288 | `jump` | `R` | 1937 | - | verified-run (Step 26: whole data segment vs model) |
| 04 | 18dd:13ab | `walk_x` | `x` | 579 | 1cc6:0250 actor_walk_to | verified-run (Step 33), callee stand-in (verified Step 28) |
| 05 | 18dd:13b5 | `walk_y` | `b` | 430 | 1cc6:0250 actor_walk_to | verified-run (Step 33), callee stand-in (verified Step 28) |
| 06 | 18dd:1597 | `loop` | `Rb` | 125 | - | verified-run (Step 26: whole data segment vs model) |
| 07 | 18dd:15dc | `set_pos` | `xb` | 1675 | 168f:1ef4 actor_set_position (real) | verified-run (Step 33, callee run for real) |
| 08 | 18dd:1610 | `sync` | `b` | 10 | - | verified-run (Step 26 handler; the wait routines they arm, 18dd:20c8 rendezvous and 2239 sleep, were first run in Step 33) |
| 09 | 18dd:2125 | `sleep` | `b` | 2355 | - | verified-run (Step 26 handler; the wait routines they arm, 18dd:20c8 rendezvous and 2239 sleep, were first run in Step 33) |
| 0A | 18dd:05de | `if` | `IbVR` | 3599 | - | verified-run (Step 26: whole data segment vs model) |
| 0B | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 0C | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 0D | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 0E | 18dd:183e | `if_player_in_rect` | `xbxbR` | 192 | 234a:000e boxes_overlap (real) via 18dd:162e / 1b35 | verified-run (Step 33, all real) |
| 0F | 18dd:1465 | `walk_rel_x` | `b` | 16 | 1cc6:0250 actor_walk_to | verified-run (Step 33), callee stand-in (verified Step 28) |
| 10 | 18dd:146f | `walk_rel_y` | `b` | 10 | 1cc6:0250 actor_walk_to | verified-run (Step 33), callee stand-in (verified Step 28) |
| 11 | 18dd:147a | `walk_rel` | `bb` | 34 | 1cc6:0170 clamp (real) + 1cc6:0250 | verified-run (Step 33): clamp real, walk start stand-in (Step 28) |
| 12 | 18dd:1c9f | `player_control` | `b` | 1409 | 168f:11f2 actor_stop (stand-in, Step 28) | verified-run (Step 33) |
| 13 | 18dd:1cfa | `player_free` | `-` | 868 | - | verified-run (Step 26: whole data segment vs model) |
| 14 | 18dd:0e30 | `face_player` | `-` | 46 | 168f:10dc direction_toward, 168f:108c actor_set_dir (stand-ins, Step 28) | verified-run (Step 33) |
| 15 | 18dd:2148 | `set_owner` | `b` | 4024 | - | verified-run (Step 26: whole data segment vs model) |
| 16 | 18dd:0e93 | `set_walk_area` | `bN2` | 257 | 168f:0f3a build_floor_line (stand-in, Step 28) | verified-run (Step 33) |
| 17 | 18dd:0ef1 | `set_exits` | `bN5` | 287 | - | verified-run (Step 26: whole data segment vs model) |
| 18 | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 19 | 18dd:104a | `add_hotspot_b` | `bxb` | 105 | - | verified-run (Step 26: whole data segment vs model) |
| 1A | 18dd:11c5 | `set_3d60` | `-` | 0 | - | verified-run (Step 26: whole data segment vs model) |
| 1B | 18dd:11e0 | `start_script` | `b` | 1957 | - | verified-run (Step 26: whole data segment vs model) |
| 1C | 18dd:121b | `stop_script` | `b` | 322 | - | verified-run (Step 26: whole data segment vs model) |
| 1D | 18dd:1246 | `start_scripts` | `Z` | 4 | - | verified-run (Step 26: whole data segment vs model) |
| 1E | 18dd:105f | `effect_seq` | `bbwbbS3` | 74 | 1b34:10d1 effect clip player (stand-in here; run in Step 34: contracts/clip_player.md) | handler verified-run (Step 33); callee verified in Step 34 (900 runs vs model, 74 real uses pixel-identical) |
| 1F | 18dd:0496 | `set` | `IV` | 1385 | - | verified-run (Step 26: whole data segment vs model) |
| 20 | 18dd:04ca | `add` | `IV` | 170 | - | verified-run (Step 26: whole data segment vs model) |
| 21 | 18dd:0566 | `sub` | `IV` | 106 | - | verified-run (Step 26: whole data segment vs model) |
| 22 | 18dd:059a | `talk_on` | `-` | 300 | - | verified-run (Step 26: whole data segment vs model) |
| 23 | 18dd:05bc | `talk_off` | `-` | 94 | - | verified-run (Step 26: whole data segment vs model) |
| 24 | 18dd:12a0 | `walk_to` | `xb` | 394 | 1cc6:0250 actor_walk_to | verified-run (Step 33), callee stand-in (verified Step 28) |
| 25 | 18dd:217b | `black_screen` | `-` | 0 | - | verified-run (Step 33: state only, no callee) |
| 26 | 18dd:208a | `brightness` | `b` | 22 | 2073:000e scale_palette, 1d54:0674 set_palette (stand-ins, Step 20) | verified-run (Step 33) |
| 27 | 18dd:1c01 | `wait_player_out_of_rect` | `-` | 152 | 234a:000e boxes_overlap (real) via 18dd:162e / 1b35 | verified-run (Step 33, all real) |
| 28 | 18dd:1c2d | `wait_player_in_rect` | `xbxb` | 161 | 234a:000e boxes_overlap (real) via 18dd:162e / 1b35 | verified-run (Step 33, all real) |
| 29 | 18dd:10cf | `actor_release` | `-` | 641 | 168f:0173 free_actor_slot (stand-in; run for real in Step 33 slots test) | verified-run (Step 33) |
| 2A | 18dd:1116 | `set_actor_2c` | `xx` | 60 | - | verified-run (Step 26: whole data segment vs model) |
| 2B | 18dd:1150 | `set_actor_30` | `bb` | 25 | - | verified-run (Step 26: whole data segment vs model) |
| 2C | 18dd:118a | `next_scene` | `b` | 274 | - | verified-run (Step 26: whole data segment vs model) |
| 2D | 18dd:06be | `actor_anim` | `bb` | 55 | - | verified-run (Step 33) |
| 2E | 18dd:0718 | `jingle` | `b` | 0 | 1d54:0103 music_jingle (stand-in, callee NOT verified) | handler verified-run (Step 33); callee stand-in, callee unverified |
| 2F | 18dd:08ae | `set_3d5e` | `b` | 166 | - | verified-run (Step 26: whole data segment vs model) |
| 30 | 18dd:0dcd | `place_at_player` | `-` | 2 | 168f:1ef4 actor_set_position (real) | verified-run (Step 33, callee run for real) |
| 31 | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 32 | 18dd:0b4f | `native_call` | `bxb` | 0 | table DS:4554: index 0..3 = 18dd:0629 / 0447 / 0466 / 046d, 1d54:02a1 (stand-in, unverified), 1b34:0324 + 2529:0014 (stand-ins) | verified-run for indexes 0..3 (Step 33); index >= 4 jumps into garbage (unused) |
| 33 | 18dd:0b81 | `zoom` | `xbb` | 2 | - | verified-run (Step 33: state only, no callee) |
| 34 | 18dd:0bbe | `zoom_actor` | `bb` | 28 | - | verified-run (Step 33: state only, no callee) |
| 35 | 18dd:0c13 | `choice_menu` | `wxbbMENU` | 199 | 1b34:077c (real), 168f:0a97, 18dd:1d03 (real), 112a:0006, 1b34:078e draw_menu_text (stand-in, callee NOT verified) | handler verified-run (Step 33); draw callee unverified; the choice itself is resolved by the menu wait 18dd:22f5 (run) |
| 36 | 18dd:1ff6 | `say` | `wb` | 0 | 18dd:1d49 show_text (real) -> 168f:0a97, 1b34:0483, 1f04:0428 (stand-ins, Steps 27 / 32); 18dd:1e18 (real); 168f:0f68; 168f:0484 / 0fd9 / 1ef4 for 0x59 | verified-run (Step 33) |
| 37 | 18dd:0d9f | `set_3d3e` | `-` | 14 | - | verified-run (Step 26: whole data segment vs model) |
| 38 | 18dd:04fe | `or` | `IV` | 139 | - | verified-run (Step 26: whole data segment vs model) |
| 39 | 18dd:0532 | `and` | `IV` | 20 | - | verified-run (Step 26: whole data segment vs model) |
| 3A | 18dd:0daa | `background` | `x` | 342 | 1b34:159a load_background (stand-in, callee understood only) | handler verified-run (Step 33); callee unverified |
| 3B | 18dd:0dc1 | `set_2e2a` | `b` | 0 | - | verified-run (Step 26: whole data segment vs model) |
| 3C | 18dd:1a5e | `add_table_3544` | `bbbb` | 521 | - | verified-run (Step 26: whole data segment vs model) |
| 3D | 18dd:185a | `if_flag_60e4` | `R` | 1 | - | verified-run (Step 26: whole data segment vs model) |
| 3E | 18dd:18af | `if_flag_60e4_near` | `bR` | 48 | 234a:000e boxes_overlap (real) via 18dd:1722 | verified-run (Step 33, all real) |
| 3F | 18dd:187b | `if_flag_60e4_rect` | `xbxbR` | 45 | 234a:000e boxes_overlap (real) via 18dd:162e / 1b35 | verified-run (Step 33, all real) |
| 40 | 18dd:1944 | `if_flag_60e2` | `R` | 1 | - | verified-run (Step 26: whole data segment vs model) |
| 41 | 18dd:1999 | `if_flag_60e2_near` | `bR` | 0 | 234a:000e boxes_overlap (real) via 18dd:1722 | verified-run (Step 33, all real) |
| 42 | 18dd:1965 | `if_flag_60e2_rect` | `xbxbR` | 206 | 234a:000e boxes_overlap (real) via 18dd:162e / 1b35 | verified-run (Step 33, all real) |
| 43 | 18dd:19da | `lightning_bolt` | `xbxb` | 15 | - | verified-run (Step 26: whole data segment vs model) |
| 44 | 18dd:1ac4 | `patch_table_3544` | `bb` | 24 | - | verified-run (Step 26: whole data segment vs model) |
| 45 | 18dd:1df1 | `set_actor_1c` | `b` | 144 | - | verified-run (Step 26: whole data segment vs model) |
| 46 | 18dd:204e | `set_actor_1e` | `xb` | 37 | - | verified-run (Step 26: whole data segment vs model) |
| 47 | 18dd:151f | `nop` | `-` | 0 | - | verified-run (Step 26: whole data segment vs model) |
| 48 | 18dd:1291 | `anim0_jump` | `R` | 46 | - | verified-run (Step 26: whole data segment vs model) |
| 49 | 18dd:1a33 | `set_rect_5e4c` | `xbxb` | 0 | - | verified-run (Step 33: state only, no callee) |
| 4A | 18dd:1524 | `set_actor_0a` | `b` | 0 | - | verified-run (Step 26: whole data segment vs model) |
| 4B | 18dd:0630 | `hang` | `-` | 0 | - | hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data |
| 4C | 18dd:156d | `op4c` | `b` | 0 | - | verified-run (Step 33: state only, no callee) |
| 4D | 18dd:084e | `music` | `b` | 641 | 1d54:006e music_play (stand-in, unverified) / 1d54:002c music_stop | handler verified-run (Step 33); play callee unverified (0xFF = stop is verified) |
| 4E | 18dd:0879 | `music_volume` | `b` | 0 | 1d54:000f music_set_volume (stand-in, Step 25) | verified-run (Step 33) |
| 4F | 18dd:0898 | `random` | `b` | 348 | 168f:0762 random + 27b5:0011 (real) | verified-run (Step 33) |
| 50 | 18dd:11b1 | `next_chapter` | `b` | 215 | - | verified-run (Step 26: whole data segment vs model) |
| 51 | 18dd:1553 | `skip_xbxb` | `xbxb` | 0 | - | verified-run (Step 33: state only, no callee) |
| 52 | 18dd:1ebb | `say_actor` | `bwb` | 1587 | 18dd:1d49 show_text (real) -> 168f:0a97, 1b34:0483, 1f04:0428 (stand-ins, Steps 27 / 32); 18dd:1e18 (real); 168f:0f68; 168f:0484 / 0fd9 / 1ef4 for 0x59 | verified-run (Step 33) |
| 53 | 18dd:1e97 | `set_3d4a` | `-` | 1 | - | verified-run (Step 26: whole data segment vs model) |
| 54 | 18dd:1054 | `add_hotspot_w` | `wxb` | 0 | - | verified-run (Step 26: whole data segment vs model) |
| 55 | 18dd:2143 | `nop` | `-` | 0 | - | verified-run (Step 26: whole data segment vs model) |
| 56 | 18dd:0688 | `wait_click` | `-` | 1 | 27b5:0011 rand (real), polls DS:5A0C / 5A04 / 5A06 | verified-run (Step 33, input scripted at the loop heads) |
| 57 | 18dd:0674 | `anim_wait` | `b` | 3865 | 168f:0f68 actor_set_anim (stand-in, Step 28) | verified-run (Step 33) |
| 58 | 18dd:0631 | `anim` | `b` | 801 | 168f:0f68 actor_set_anim (stand-in, Step 28) | verified-run (Step 33) |
| 59 | 18dd:1f34 | `dialogue_line` | `bwbb` | 365 | 18dd:1d49 show_text (real) -> 168f:0a97, 1b34:0483, 1f04:0428 (stand-ins, Steps 27 / 32); 18dd:1e18 (real); 168f:0f68; 168f:0484 / 0fd9 / 1ef4 for 0x59 | verified-run (Step 33) |
| 5A | 18dd:2159 | `set_owner_release` | `b` | 1199 | 168f:0fd9 actor_init (stand-in, Step 28) | verified-run (Step 33) |
| 5B | 18dd:08bc | `actor_cmd_5b` | `b` | 1632 | 168f:0173, 168f:0484 (stand-ins here; both run for real in the Step 33 slots test) | verified-run (Step 33) |
| 5C | 18dd:091b | `set_actor_32` | `b` | 154 | - | verified-run (Step 26: whole data segment vs model) |
| 5D | 18dd:0afc | `fade_in` | `b` | 125 | - | verified-run (Step 33: state only, no callee) |
| 5E | 18dd:0b3b | `fade_out` | `b` | 262 | - | verified-run (Step 33: state only, no callee) |
| 5F | 18dd:0b10 | `fade_group` | `bb` | 0 | 18dd:0a12 (real) -> 2073:000e, 2073:0087, 2546:01ad (stand-ins, Step 20) | verified-run (Step 33) |
| 60 | 18dd:1ea8 | `set_text_table` | `b` | 785 | 1f04:00d9 voice_file_open (stand-in, Step 32) | verified-run (Step 33) |
| 61 | 18dd:18f0 | `if_near` | `bbbR` | 22 | 234a:000e boxes_overlap (real) via 18dd:1722 | verified-run (Step 33, all real) |
| 62 | 18dd:1000 | `remove_hotspot` | `b` | 30 | - | verified-run (Step 26: whole data segment vs model) |
| 63 | 18dd:0737 | `sample` | `b` | 1005 | 1fb1:00b5 / 007c / 0036 / 0052 (stand-ins, Step 25), 1f04:000b (Step 32), 2436:000c pak_load_entry_into (stand-in, NOT verified) | handler verified-run (Step 33); load callee unverified |
| 64 | 18dd:07c9 | `sample_repeat` | `bb` | 17 | 1fb1:00b5 / 007c / 0036 / 0052 (stand-ins, Step 25), 1f04:000b (Step 32), 2436:000c pak_load_entry_into (stand-in, NOT verified) | handler verified-run (Step 33); load callee unverified |
| 65 | 18dd:1ef6 | `red_palette` | `b` | 32 | 1d54:0211 / 1d54:01b4 (stand-ins, Step 20-24) | verified-run (Step 33) |
| 66 | 18dd:1f15 | `white_palette` | `b` | 22 | 1d54:0211 / 1d54:01b4 (stand-ins, Step 20-24) | verified-run (Step 33) |
| 67 | 18dd:0629 | `hang` | `-` | 0 | - | hang: sets DS:3D58 := 0 and returns without advancing IP (run: instruction limit reached, state identical); never in data |

Slots 68..6F do not exist: the interpreter stops at any opcode byte above 0x67 without calling a handler (it then loops, since DS:60C6 stays 0).

## Not certain / open (callees outside the interpreter that still have no run)
- **`1b34:10d1` effect clip player**: **run and verified in Step 34, see contracts/clip_player.md** (the Step 33 reading below was right on the flow; the open question about the records is resolved: only byte 1 of each record (the trigger frame) and byte 0 of the first record (the sample) are used). Original reading:  (op `1E`, **74 uses** in the CD data, e.g. `[38, 1, 32000, 3, 1, [3,3,0]]`): read in full this step, **not run**. It is the cut-scene / animated-sequence player: sample stop, voice stop, dismiss text, `168f:0410` load of PAK entry b1 (a vector file), check of the file header (first dword 0x14 = a five-section header; then section 4, a palette, is fetched with `168f:0528(4, file)`, applied at the first frame and the game palette is put back at the end), the animation table of section b2 (`1b34:0d75` per frame: verified in Step 23), background chosen by w (0 = black, negative = element -w of the loaded file, < 0x7D00 = element w of the scene's own sprite file DS:4212, 0x7D00 = keep the screen), then b4 repetitions of the whole clip; per frame it waits (`168f:0000`), copies the background, draws, presents, plays the clip's sample (SMP.PAK entry = first byte of the first record, loaded through EMS) when the frame number equals a record's second byte (the first and third bytes of later records are read but only the first record's sample is loaded: **how the other records' bytes are used is unresolved**), checks P (pause screen `168f:05d4`), **Return skips the rest of the clip and Esc opens the quit question** (`1dbc:0174`), and finally reloads the scene background (`1b34:1547`). Ghidra has no function at its start: the function it lists at `1b34:1143` begins in the middle of an instruction of this routine (the routine runs from `1b34:10d1` to `13e4`, 788 bytes). Without it no cut scene can be reproduced exactly: this is the main RE item still open for the engine (see the final report of Step 33).
- `1b34:078e` menu drawing (op `35`, 199 uses): read in Step 27, not run. The *logic* of the menu (entries, choice, jump) is now verified; the pixels of the menu are not.
- `1b34:159a` (op `3A`, 342 uses) was read and described in Steps 21 / 22 (clear screen, RAW, VA2 pair, composite) but never run as a whole; its pieces (`207c:0483`, scene layers) were.
- `1d54:0103` jingle, `1d54:006e` music play (the query and the commands were run in Step 25), `1d54:02a1` (op `32` index 1, never in data), `2436:000c` (PAK load into a caller buffer, used by the sample ops): read only.
- The four palette routines `18dd:0942` / `0a75` (fade in / out) were run in Step 24; `1d54:0211` / `01b4` (red, white) in Step 20-24.
- Nothing was seen in the running original (no DOSBox-X). Input words for `56` were scripted at the loop heads; the zone and proximity tests were run on random geometry, not on the geometry of real scenes (the real box test was run on 6,000 random cases in Step 28 and on real scenes there).
- Operand ranges in the runs: actor indexes 0..10, native-call index 0..3, `12` operand mostly 0..5, up to 6 menu entries, up to 6 walk-area points. Larger values read neighbouring data and are not used by the game.

## Comparison with comet (read after the results above)
See `COMET_COMPARISON.md`, section "Step 33". In short: comet's structure for walking, proximity, zone waits, speak/look flags, sleep and rendezvous matches; two measured differences: **(1) `0x11` (walk to the hero plus a delta) reads two signed bytes in the original, comet's `ARG_BYTE` is unsigned** (7 of the 34 uses in the CD data carry a value >= 0x80, e.g. `[2, 252]` = (+2, -4): comet walks 252 pixels to the right/down instead of 4 up); **(2) `0x61` tests the script's OWNER against actor b1, comet tests the hero** (5 of the 22 uses are in scripts whose owner is not the hero, by a linear scan of the script).

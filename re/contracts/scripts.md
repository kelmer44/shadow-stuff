# Scene scripts: interpreter 18dd:2489 and the R0n.CC4 data (25 Nov 2026, Step 26)

Method: interpreter, helpers and all 0x68 handlers read from the disassembly (`tools/disasm.py`, most handlers are not Ghidra functions because they are
reached only through the table at DS:43B8); data parser `tools/script_parse.py` checked on every script of the CD; pure parts run in Unicorn against
a Python model (`tools/emu_script.py`). comet was read only after these results existed (section "Comparison").
Result files: `re/script_check_result.txt`, `re/emu_script_result.txt`, `re/comet_script_compare_result.txt`.

## Data: R0n.CC4
- `R00..R09.CC4` = CC4 offset-table container, one **record per scene** (R00 84, R01 115, R02 26, R03 1, R04 50, R05 6, R06 23, R07 5, R08 4, R09 10). The file used is the current
  chapter's (name template DS:4236 `R00.CC4`, digits patched by `168f:0c0b`); the record is DS:2DF8 (scene), loaded by `18dd:01f5` through `18dd:000b` (open, read dword at
  4*index, seek, read up to 0xBB8 = 3000 bytes) into the buffer DS:4216 (far pointer).
- Record = **table of u16 script offsets** (relative to the record start; first word / 2 = number of scripts, stored in DS:2E02) followed by the scripts. Every script is a
  byte stream that ends with opcode 0x02. Script 0 is the scene-entry script; scripts 1.. are started by it (ops 0x1B/0x1D) or run from the start.
- Checked on the CD: 324 records, **1,835 scripts, every one parses to exactly its slot, every one ends with op 0x02, 6,895 of 6,895 jump and menu targets are the start of an instruction of
  the same script, 0 exceptions**. Museum game (`MUSEE/R00.CC4`, same engine): 94 of 94 scripts, 161 of 161 targets. Floppy data was not parsed (older layout, not read).
- 80 of the 104 table positions occur in the CD scripts (counts in the table below). The 24 that never occur: 0x00 0x0B 0x0C 0x0D 0x18 0x31 0x4B 0x67 (handler is a bare RETF: the interpreter would loop forever) and
  0x1A 0x25 0x2E 0x32 0x36 0x3B 0x41 0x47 0x49 0x4A 0x4C 0x4E 0x51 0x54 0x55 0x5F (real handlers, operand layout read but **not exercised by any data**, so not confirmed by the parse check).

## Interpreter state
| address | meaning |
|---|---|
| DS:3110 + 0x16*n | script record n (n < DS:2E02 = number of scripts): +0 start far ptr, **+4 IP far ptr (offset, segment)**, +8 owner actor (byte), **+9 flags**, +0xA wait value (sleep ticks / sync target / menu), +0xC loop counter, +0xE..+0x14 rectangle saved by op 0x28 |
| flags (+9) | 0x01 waiting for the owner's walk to end (`18dd:21cc`), 0x02 sleeping (`2239`), 0x04 waiting for an animation to reach its last frame (`218b`), 0x08 rendezvous with another script (`20c8`), 0x10 waiting for a menu choice (`22f5`), 0x20 halted, 0x40 waiting for a speech to end (`2261`); initial value 0x20 (`18dd:00be`) |
| DS:5E86 | far pointer to the record being run; DS:5EEA = its number; DS:60C6 = yield request (handlers set it, the loop `18dd:2489` runs until it is non-zero) |
| DS:2E54 + 0x34*n | actor records (11), see scene_layers.md; DS:3090 exit table (8-byte rows); DS:32FE 20 hot-spot rows of 8 bytes (+0 id, +2 active, +3 type, +4 x, +6 y); DS:3544 4-byte rows (count byte DS:3542); DS:5EF2 8-byte rows (count DS:3D42); DS:41A8 walk-area polygon |
| script variables | `18dd:0323(n)`: n < 1000: far pointer from table DS:3D64[4n] (engine state, below); 1000..1999: word at DS:3B2A + 2(n-1000); >= 2000: word at DS:392A + 2(n-2000). All are **16-bit signed words**. Used in the data: 18 engine variables, 1000..1146 (146 distinct), 2000..2120 (116 distinct) |
| engine variables | 0 = DS:2DF6 (previous scene), 34 = DS:2DF0 (previous chapter), 31 = DS:60BC, 32 = DS:5E40, **33 = DS:5E74 = result of op 0x4F (random)**, 3k+1 / 3k+2 / 3k+3 for actor k (k = 0..9) = actor[+0x1A] (walk busy flag), x, y (var 2/3 = player x/y, 5/6 actor 1, 8/9 actor 2, 11/12, 14/15, 17/18, 20/21, 23/24, 26/27, 29/30); table entries 35.. are 0 |

## Execution model (`18dd:2489(n)`)
Set DS:5EEA = n, DS:5E86 = record, DS:60C6 = 0. If flag 0x20: return. Otherwise run the **pending waits** in this order (each can leave the script waiting by setting DS:60C6): 0x08, 0x02, 0x01, 0x04, 0x10, 0x40 (`20c8, 2239, 21cc, 218b, 22f5, 2261`).
Then loop: read the opcode byte at IP, if above 0x67 stop (DS:60C6 untouched, the loop ends only because the check `<= 0x67` fails: data never does this), call the far pointer DS:43B8[4*op], repeat until DS:60C6 != 0.
**Scheduling:** `18dd:01f5` (scene change) resets all scripts (`18dd:01ac`: all start halted, script 0 not) and runs script 0 once; the per-frame tick `168f:23cf` (call at +0x49) runs `18dd:254d`, which calls `2489(n)` for n = 1 .. count-1 each frame. A script therefore advances until it yields, once per frame.
- Read helpers: `18dd:027f` skip opcode byte; `022a` u8; `0242` u8*2 (**x coordinates are stored halved**); `025e` u16; `0384` u16 variable index; `0395` variable value; `03bc` immediate; `0418` **value operand**: tag `0B` + u16 variable number | tag `0C` + u8 immediate | any other tag + u16 immediate; `0288` relative jump: IP = (address of the offset word) + s16 offset; a branch not taken skips the 2-byte offset word.
- Compare `18dd:029c(a, b, op)`, signed 16-bit: 0 ==, 1 !=, 2 >, 3 >=, 4 <, 5 <=, 6 (a AND b) != 0, 7 (a OR b) != 0; any other code gives false.

## Opcode table (read from DS:43B8; status: **run** = the real handler was run in Unicorn against the model, **read** = disassembly only, **unused-hang** = bare RETF)
Operand letters: b u8, x u8 stored halved (value*2), w u16, I variable number (u16), V value operand, R s16 relative offset, `N2`/`N5` count byte then groups of 2/5 bytes, `Z` bytes ended by 0xFF.
Names are mine (inferred); the "count" column is the number of occurrences in the 1,835 CD scripts.

| op | handler | name | operands | count | status | semantics |
|---|---|---|---|---|---|---|
| 00 | 18dd:0630 | `hang` | `-` | 0 | unused-hang | handler is a bare RETF: IP not advanced, interpreter loops forever (never used) |
| 01 | 18dd:0ded | `actor_turn_anim` | `b` | 548 | read | owner state=0; start animation/direction b (168f:108c) |
| 02 | 18dd:11d0 | `end` | `-` | 2250 | run | script flags |= 0x20 (halted), yield |
| 03 | 18dd:1288 | `jump` | `R` | 1937 | run | unconditional relative jump |
| 04 | 18dd:13ab | `walk_x` | `x` | 579 | read | owner walks to x=2*b (same y) via 1cc6:0250; if started: flags|=1 (wait for arrival), yield |
| 05 | 18dd:13b5 | `walk_y` | `b` | 430 | read | owner walks to y=b (same x) |
| 06 | 18dd:1597 | `loop` | `Rb` | 125 | run | counter[+0xC]++; if < b jump else counter=0 and fall through (djnz style) |
| 07 | 18dd:15dc | `set_pos` | `xb` | 1675 | read | place owner at (2*x, y) (168f:1ef4) |
| 08 | 18dd:1610 | `sync` | `b` | 10 | run | owner.[+0xA]=b; flags|=8; yield: rendezvous with script b (see 18dd:20c8) |
| 09 | 18dd:2125 | `sleep` | `b` | 2355 | run | owner.[+0xA]=b; flags|=2; yield; one tick consumed per run until 0 |
| 0A | 18dd:05de | `if` | `IbVR` | 3599 | run | if (var OP value) continue else jump; OP: 0== 1!= 2> 3>= 4< 5<= 6 test(&) 7 or!=0 (signed 16-bit) |
| 0B | 18dd:0630 | `hang` | `-` | 0 | unused-hang | unused (bare RETF) |
| 0C | 18dd:0630 | `hang` | `-` | 0 | unused-hang | unused (bare RETF) |
| 0D | 18dd:0630 | `hang` | `-` | 0 | unused-hang | unused (bare RETF) |
| 0E | 18dd:183e | `if_player_in_rect` | `xbxbR` | 192 | read | player (actor 0) box overlaps rect (2x1,y1,2x2,y2)? continue : jump |
| 0F | 18dd:1465 | `walk_rel_x` | `b` | 16 | read | owner walks to player.x + b (same y) |
| 10 | 18dd:146f | `walk_rel_y` | `b` | 10 | read | owner walks to player.y + b (same x) |
| 11 | 18dd:147a | `walk_rel` | `bb` | 34 | read | owner walks to player.pos + (s8,s8), clipped by 1cc6:0170 |
| 12 | 18dd:1c9f | `player_control` | `b` | 1409 | read | b==0: clear [6098], [2E28]=0xF, 168f:11f2(player); else [2E28] |= DS:4570[b] |
| 13 | 18dd:1cfa | `player_free` | `-` | 868 | run | [2E28]=0; if player state[+0x6]==2 -> 0 |
| 14 | 18dd:0e30 | `face_player` | `-` | 46 | read | owner state=0; direction from 168f:10dc toward player; 168f:108c |
| 15 | 18dd:2148 | `set_owner` | `b` | 4024 | run | this script now controls actor b (script rec +8) |
| 16 | 18dd:0e93 | `set_walk_area` | `bN2` | 257 | read | n=b, then n pairs (x,b) -> DS:41A8; 168f:0f3a |
| 17 | 18dd:0ef1 | `set_exits` | `bN5` | 287 | run | n=b, then n rows (b,b,b,x,x) -> exit table DS:3090 (8-byte rows); DS:2DFC=n |
| 18 | 18dd:0630 | `hang` | `-` | 0 | unused-hang | unused |
| 19 | 18dd:104a | `add_hotspot_b` | `bxb` | 105 | run | free slot of DS:32FE table: id=b, active, type 0, x(*2), b |
| 1A | 18dd:11c5 | `set_3d60` | `-` | 0 | run | [3D60]=1 |
| 1B | 18dd:11e0 | `start_script` | `b` | 1957 | run | if b < script count: reset script b to its start (18dd:00be) and clear its halt flag |
| 1C | 18dd:121b | `stop_script` | `b` | 322 | run | script b flags |= 0x20 |
| 1D | 18dd:1246 | `start_scripts` | `Z` | 4 | run | list of script numbers ended by 0xFF: start each |
| 1E | 18dd:105f | `effect_seq` | `bbwbbS3` | 74 | read | b1,b2,w,b4,b5 then b5 triples; [3D5A]=b5; calls 1b34:10d1(b1,b2,w,b4); yield |
| 1F | 18dd:0496 | `set` | `IV` | 1385 | run | var = value |
| 20 | 18dd:04ca | `add` | `IV` | 170 | run | var += value |
| 21 | 18dd:0566 | `sub` | `IV` | 106 | run | var -= value |
| 22 | 18dd:059a | `talk_on` | `-` | 300 | run | owner actor [+0x17]=8 |
| 23 | 18dd:05bc | `talk_off` | `-` | 94 | run | owner actor [+0x17]=0 |
| 24 | 18dd:12a0 | `walk_to` | `xb` | 394 | read | owner walks to (2*x, y) via 1cc6:0250; if started flags|=1, yield |
| 25 | 18dd:217b | `black_screen` | `-` | 0 | read | [2E22]=1, brightness [2E06]=0 |
| 26 | 18dd:208a | `brightness` | `b` | 22 | read | [2E06]=b, scale palette, set palette |
| 27 | 18dd:1c01 | `wait_player_out_of_rect` | `-` | 152 | read | uses rect saved by op 0x28; while player overlaps it: yield |
| 28 | 18dd:1c2d | `wait_player_in_rect` | `xbxb` | 161 | read | saves rect in script rec +0xE..+0x14; if player not overlapping: IP back to this op, yield |
| 29 | 18dd:10cf | `actor_release` | `-` | 641 | read | owner!=0: [+0x1A]=0; if [+0xB]!=0xFF 168f:0173(actor) |
| 2A | 18dd:1116 | `set_actor_2c` | `xx` | 60 | run | actor[+0x2C]=2*b, [+0x2E]=2*b |
| 2B | 18dd:1150 | `set_actor_30` | `bb` | 25 | run | actor[+0x30]=b, [+0x31]=b |
| 2C | 18dd:118a | `next_scene` | `b` | 274 | run | DS:2DFA = b (0xFF -> 0xFFFF) |
| 2D | 18dd:06be | `actor_anim` | `bb` | 55 | read | owner [+0xC]=b1 [+0x12]=0 [+6]=2 [+0x14]=[+0xE]=b2 |
| 2E | 18dd:0718 | `jingle` | `b` | 0 | read | music jingle b (1d54:0103) |
| 2F | 18dd:08ae | `set_3d5e` | `b` | 166 | run | [3D5E]=b |
| 30 | 18dd:0dcd | `place_at_player` | `-` | 2 | read | owner placed at player (x, y+1) |
| 31 | 18dd:0630 | `hang` | `-` | 0 | unused-hang | unused |
| 32 | 18dd:0b4f | `native_call` | `bxb` | 0 | read | x -> [5E62], b -> [5E64]; far call through DS:4554[4*b] |
| 33 | 18dd:0b81 | `zoom` | `xbb` | 2 | read | zoom centre [2E1E]=2*x, [2E20]=b, mode [3D46]=b3 (tick calls 2004:0322/02A9/0236 for modes 1/2/3); old!=0 && new==0 -> [3D38]=1 |
| 34 | 18dd:0bbe | `zoom_actor` | `bb` | 28 | read | zoom centre = position of actor b; mode [3D46]=b2 |
| 35 | 18dd:0c13 | `choice_menu` | `wxbbMENU` | 199 | read | w -> [60B6], x,b -> [5E58],[5E5A], n=b -> [5E66]; then n x (w text, R target); yield flag 0x10 |
| 36 | 18dd:1ff6 | `say` | `wb` | 0 | read | text w spoken by owner (1d49), [60E8]=b |
| 37 | 18dd:0d9f | `set_3d3e` | `-` | 14 | run | [3D3E]=1 |
| 38 | 18dd:04fe | `or` | `IV` | 139 | run | var |= value |
| 39 | 18dd:0532 | `and` | `IV` | 20 | run | var &= value |
| 3A | 18dd:0daa | `background` | `x` | 342 | read | DS:2E14=2*b; load background pair (1b34:159a) |
| 3B | 18dd:0dc1 | `set_2e2a` | `b` | 0 | run | [2E2A]=b |
| 3C | 18dd:1a5e | `add_table_3544` | `bbbb` | 521 | run | entry (b,b,b,b) appended to DS:3544 (count DS:3542) |
| 3D | 18dd:185a | `if_flag_60e4` | `R` | 1 | run | [60E4]==0 ? jump : clear flag and continue |
| 3E | 18dd:18af | `if_flag_60e4_near` | `bR` | 48 | read | [60E4]==0 ? jump : (player near actor b (tol 40,40) ? clear, continue : jump) |
| 3F | 18dd:187b | `if_flag_60e4_rect` | `xbxbR` | 45 | read | [60E4]==0 ? jump : (player in rect ? clear, continue : jump) |
| 40 | 18dd:1944 | `if_flag_60e2` | `R` | 1 | run | as 0x3d with DS:60E2 |
| 41 | 18dd:1999 | `if_flag_60e2_near` | `bR` | 0 | read | as 0x3e with DS:60E2 |
| 42 | 18dd:1965 | `if_flag_60e2_rect` | `xbxbR` | 206 | read | as 0x3f with DS:60E2 |
| 43 | 18dd:19da | `lightning_bolt` | `xbxb` | 15 | run | row (x1, y1, x2, y2) appended to DS:5EF2 (count DS:3D42); drawn by 1d54:04a4 as a lightning bolt for one frame (not a verb) |
| 44 | 18dd:1ac4 | `patch_table_3544` | `bb` | 24 | run | for entries (b1,b2): entry[2]=entry[0] |
| 45 | 18dd:1df1 | `set_actor_1c` | `b` | 144 | run | owner actor [+0x1C]=b |
| 46 | 18dd:204e | `set_actor_1e` | `xb` | 37 | run | owner [+0x1E]=2*x, [+0x20]=b |
| 47 | 18dd:151f | `nop` | `-` | 0 | run | opcode byte only |
| 48 | 18dd:1291 | `anim0_jump` | `R` | 46 | run | owner [+0xC]=0 then relative jump |
| 49 | 18dd:1a33 | `set_rect_5e4c` | `xbxb` | 0 | read | [60D8]=1; rect -> DS:5E4C..5E52 |
| 4A | 18dd:1524 | `set_actor_0a` | `b` | 0 | run | owner actor byte [+0xA]=b |
| 4B | 18dd:0630 | `hang` | `-` | 0 | unused-hang | unused |
| 4C | 18dd:156d | `op4c` | `b` | 0 | read | call 18dd:1568(b) (empty), [3D3E]=1, yield |
| 4D | 18dd:084e | `music` | `b` | 641 | read | b==0xFF stop (1d54:002c) else play song b (1d54:006e) |
| 4E | 18dd:0879 | `music_volume` | `b` | 0 | read | 1d54:000f(b) |
| 4F | 18dd:0898 | `random` | `b` | 348 | read | DS:5E74 (script variable 33) = random(b): 0 if b<2 else rand%b (168f:0762, checked in the code) |
| 50 | 18dd:11b1 | `next_chapter` | `b` | 215 | run | DS:2DF4=b, yield |
| 51 | 18dd:1553 | `skip_xbxb` | `xbxb` | 0 | read | operands read and discarded |
| 52 | 18dd:1ebb | `say_actor` | `bwb` | 1587 | read | actor b says text w, talk anim b (1e18) |
| 53 | 18dd:1e97 | `set_3d4a` | `-` | 1 | run | [3D4A]=1, yield |
| 54 | 18dd:1054 | `add_hotspot_w` | `wxb` | 0 | run | as 0x19 but id is a word, type 1 |
| 55 | 18dd:2143 | `nop` | `-` | 0 | run | opcode byte only |
| 56 | 18dd:0688 | `wait_click` | `-` | 1 | read | busy-wait for mouse button release/press (DS:5A04/5A06/5A0C) |
| 57 | 18dd:0674 | `anim_wait` | `b` | 3865 | read | play animation b, flags|=4 until its last frame, yield |
| 58 | 18dd:0631 | `anim` | `b` | 801 | read | owner 168f:0f68(b), state=2 |
| 59 | 18dd:1f34 | `dialogue_line` | `bwbb` | 365 | read | speech with actor 0xA (see contract) |
| 5A | 18dd:2159 | `set_owner_release` | `b` | 1199 | read | as 0x15, then 168f:0fd9(owner,0xFFFF) if owner!=0 |
| 5B | 18dd:08bc | `actor_cmd_5b` | `b` | 1632 | read | actor [+0xB] = 168f:0484([3D5E], b); [3D5E]=0 |
| 5C | 18dd:091b | `set_actor_32` | `b` | 154 | run | owner actor [+0x32]=b |
| 5D | 18dd:0afc | `fade_in` | `b` | 125 | read | DS:6096=b step, DS:6084=1 |
| 5E | 18dd:0b3b | `fade_out` | `b` | 262 | read | DS:6096=b step, DS:6084=2 |
| 5F | 18dd:0b10 | `fade_group` | `bb` | 0 | read | fade palette group b1 to level b2 (18dd:0a12) |
| 60 | 18dd:1ea8 | `set_text_table` | `b` | 785 | read | DS:2E16=b (language-file entry = b+3 in 168f:0a97), then 1f04:00d9 (loads the NAR narration file: comet calls it setNarFileIndex) |
| 61 | 18dd:18f0 | `if_near` | `bbbR` | 22 | read | owner near actor b1 (tolerances b2,b3) ? continue : jump |
| 62 | 18dd:1000 | `remove_hotspot` | `b` | 30 | run | DS:32FE rows with id==b and active: clear |
| 63 | 18dd:0737 | `sample` | `b` | 1005 | read | play sample b once |
| 64 | 18dd:07c9 | `sample_repeat` | `bb` | 17 | read | play sample b1 repeating, b2 loops |
| 65 | 18dd:1ef6 | `red_palette` | `b` | 32 | read | 1d54:0211(b) |
| 66 | 18dd:1f15 | `white_palette` | `b` | 22 | read | 1d54:01b4(b) |
| 67 | 18dd:0629 | `hang` | `-` | 0 | unused-hang | [3D58]=0 and RETF without advancing IP (never used) |

## Verification
1. **Format** (`tools/script_check.py`): see Data. The first parser version failed on 50 scripts; the cause was two operand layouts I had misread from the assembly (`0x24` walk_to reads a halved byte and a byte, not a word; `0x43` reads two halved bytes and two bytes, not words). After fixing those two lines all scripts parse exactly. Opcodes whose layout is wrong would show up as shifted opcode bytes (and as the 'hang' opcodes appearing), so the 80 opcodes that occur are well tested; the 16 real handlers that never occur are not.
2. **Interpreter against a model** (`tools/emu_script.py`): the real `18dd:2489` with its helpers, `0323`, `029c` and 43 handlers (`run` in the table) on random programs (all three value forms, all eight compare codes plus out-of-range ones, signed edge values, all three variable ranges, forward and backward jumps, loops). The **whole 0xF000-byte data segment** after each run must equal the model's. **2,653 of 2,653 identical; 347 skipped, all counted: 283 where the model hit its step limit (random endless loops), 52 scripts starting themselves (IP then moves to another segment), 5 hot-spot table full (the real code would write through a null pointer), 4+3 table overflows by random loops.** Nothing swallowed.
3. Not run: handlers that call other modules (walking `1cc6:0250`, the box test `234a:000e`, animations `168f:0f68/108c`, text `1d49`, sound, palette, zoom, menu `0x35`, `0x16`, `0x1E`, `0x32`, `0x3A`), and the 'if near' tests that use `18dd:1722`. They are read, not run.
4. `168f:0762` (op 0x4F) was read and is a random number: n < 2 -> 0, else `rand() mod n` with rand from `27b5:0011`.

## Not done / open
- **Update (Step 28):** walking (`1cc6:0250`), the box tests, the animation step, the click flags DS:60E2/60E4/60DA and the actor record are now in `contracts/actors.md` (zoom `2004:0322/02A9/0236` still not read).
- Meaning of DS:60E4 and DS:60E2 (set outside this module; ops 0x3D..0x42 test and clear them; comet's names suggest speak / look verbs). Writers not traced.
- Text: `168f:0a97(table, id)` opens the language file (DS:423A `T.CC4`), reads a dword at 4*table (= DS:2E16 + 3 for the speech ops), then a header and a dword at 4*id; **decoded later (Step 27): see contracts/text.md** (second offset = string offset inside the table, obfuscation `byte - 0x54*(rel+j+1)`, `*`/NUL line format, all language files parsed).
- `1722` / `1b35` / `162e` rectangle and proximity tests, walking `1cc6:0250`, the zoom modes of `2004:0322/02A9/0236`, `0x1E` (`1b34:10d1`), `0x32` (table DS:4554) were read only partly or not at all.
- DS:3D58 (op 0x67 target, only touched by the unused hang) and the three bare `retf` handlers.
- Not observed in the running original; floppy scripts not parsed.

## Comparison with comet (`reference/comet-sev/script.cpp`, read after the results above; `tools/comet_script_compare.py`)
- **Opcode numbering is identical** for all 103 positions comet registers (comet has no entry for 0x67). The table positions of the original were used as the map and comet's names fit every behaviour read (the clear mismatches are only names, listed below).
- Operand layouts: a text extraction of comet's `ARG_*` reads agrees with the verified layout on 63 of 94 handlers. The other 31 were **not all read by hand**: the ones I looked at (walkToX/loadScene use `ARG_BYTEX` where the original reads one byte and doubles it in the handler: same byte count; addBlockingRect/removeBlockingRect: same count, comet scales on read, the original stores raw bytes; comet `nop` for opcodes that never occur) are not real differences; the rest (loop, zone tests, scene bounds/exits, dialog, 0x1E, set/inc/sub/or/and var, actorTalk, playActorAnim, initActor) have helper-based reading that the extractor cannot see and still need a manual look. The parse check of the original data is the authority; comet's own data parsing was not run.
| item | original (measured) | comet |
|---|---|---|
| 0x2E jingle, 0x32 native call, 0x36 say(w,b), 0x3B, 0x49, 0x4A, 0x4C, 0x4E music volume, 0x51, 0x5F fade one palette group, 0x25 black screen | working handlers; **none of 0x2E 0x32 0x36 0x3B 0x49 0x4A 0x4C 0x4E 0x51 0x5F 0x25 occurs in the CD scripts** | `o1_nop` ("unused in Comet CD"): consistent with the data |
| 0x33 / 0x34 | writes zoom centre DS:2E1E/2E20 and mode DS:3D46; tick runs 2004:0322/02A9/0236 | setZoom / setZoomByActor (same operands order x,y,factor) |
| 0x60 | DS:2E16 = b; the text routines use entry b+3 of the language file; also calls 1f04:00D9 | setNarFileIndex |
| 0x4F | DS:5E74 = random(b), exposed as script variable 33 | setRandomValue |
| 0x22 / 0x23 | actor[+0x17] = 8 / 0 | actorDisableCollisions / actorEnableCollisions (flag meaning not verified here) |
| jump targets | relative to the offset word, branch-not-taken skips 2 | same (`script->jump()`, `ip += 2`) |
| terminator / halt | op 0x02 does not advance IP, sets flag 0x20 | o1_break sets kScriptPaused |
| sleep/sync/walk/anim/dialog waits | six wait kinds in a fixed order | processScriptSynchronize/Sleep/Walk/Anim/Dialog: same set (order not compared) |

## Update (27 Nov 2026, Step 33)
**Every handler in the table above has now been run in Unicorn against a model** (the walking, box-test, animation, text, sound, palette, zoom, menu, slot and native-call commands, the six wait routines, the eight hang handlers), with the callees real where state-only or verified earlier and logged stand-ins otherwise. The complete 104-row table with callee and status, the confirmed semantics (owner / actor pointer, `0x11` signed bytes, `0x61` owner-vs-actor, the `0x35` buffer and entry layout, the waits) and the callees that still have no run (`1b34:10d1` effect clip player first among them) are in **`contracts/script_commands.md`**. The status words 'read' in the table above are superseded by it. The scene-script loader (`18dd:01f5`, `000b`, `01ac`, `0125`, `0154`, `254d`) and the rebasing (`1dbc:056d`) were run in the same step (`contracts/slots_exit.md`).

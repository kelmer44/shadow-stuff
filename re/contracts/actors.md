# The actor layer: records, walking, collisions, zones, click flags (25 Nov 2026, Step 28)

Method: all functions read from the disassembly (`tools/annotate.py`, `tools/disasm.py`); pure and state-only parts run in Unicorn against a Python model
written from the assembly (`tools/actor_model.py`, `tools/emu_actor.py`, result `re/emu_actor_result.txt`); real scene geometry from the CD scripts
(`tools/scene_geom.py`); a real walk rendered (`tools/render_walk.py`). comet was read only afterwards (`re/comet_actor_compare_result.txt`).

## Per-frame order (`168f:23cf`)
`168f:2100` player input -> `18dd:254d` scripts (each runs until it yields) -> `1b34:15f4` -> `168f:1438` animation step for actors 0..9 that are in use (`+0x1A != 0`), then
`168f:12f1` for **record 10** (the talk portrait, comet: updatePortraitAnimation) -> `168f:1e9e` movement of all 11 records -> depth list and draw -> `1c9c:0130(0)` hover highlight
-> ... At the end the three click flags are cleared. So **one animation record = one tick = one walking step** (the `dx, dy` of the current record of the VA2 animation).

## Actor record (0x34 bytes at DS:2E54 + 0x34*n; 11 records; fields with the code that proves them)
| off | size | meaning | evidence |
|---|---|---|---|
| +0x00 | w | x | draw 1b34:0f9c, 1cc6:0250, 19d5 |
| +0x02 | w | y (feet) | same; depth key of the draw list |
| +0x04 | w | mode: 0 stand, 4 walk (anim = direction + mode - 1) | 10b7 sets it, 120d computes `+8 + +4 - 1`, 19d5 moves only if 4 |
| +0x06 | w | 1 = animation must be restarted, 2 = scripted animation (op 0x58/0x2D; 108c/10b7 then do nothing), 0 normal | 108c, 10b7, 120d, draw steps the counter when 2 |
| +0x08 | w | direction 1 N, 2 E, 3 S, 4 W | 113b, 10dc, 19d5 / 1953 / 186c |
| +0x0A | b | op 0x4A; if 1 a sound (1d54:0645) plays when an actor bumps the player (class 6 branch) | 1d68 |
| +0x0B | b | sprite kind = row of the DS:3286 table (6-byte rows, far pointer at +2); 0xFF none | 0f68, 120d |
| +0x0C | w | animation number (VA2 section 2) | 0f68 |
| +0x0E | w | frame (record index inside the animation) | 120d |
| +0x10 | w | step counter of interpolated (mode 1) records; the draw (0d75) increments it, 120d resets it | 120d |
| +0x12 | w | number of records of the current animation | 0f68 |
| +0x14 | b | 0xFF = animation runs; other = frame held (op 0x2D writes it) | 120d |
| +0x15, +0x16 | b, b | half-width, height of the collision box (init 4 and 2) | 0fd9; rectangle `(x-hw, y-hh, x+hw, y)` in 1cc6:06d0 |
| +0x17 | b | last collision class: 1 wall, 2 bottom, 3 blocking rect, 4 exit, 5 hot spot, 6 actor; **8 = collisions off** (ops 0x22/0x23, set while the player walks off through an exit) | 0766, 0250, 19d5 |
| +0x18 | b | index belonging to that class (rect row, exit row, actor number) | 0766 |
| +0x19 | b | counter used by 1480 (set 4) and by the actor-bump branch (needs 6; no code seen ever stores 6) | 1480, 1d68 |
| +0x1A | w | in use (non-zero; init 0xA) | 1438, 1e9e, draw |
| +0x1C | b | text colour (op 0x45) | scripts.md |
| +0x1E, +0x20 | w, w | speech anchor override (op 0x46), 0xFFFF = none | scripts.md |
| +0x22 | w | walk flags: **bit0 walking along x, bit1 along y** (only one set while moving), bit2 a saved earlier target exists, bit3 / bit4 the walk was relative to the player in x / y (ends when that coordinate matches) | 0250, 1de3, 13c0 |
| +0x24, +0x26 | w, w | walk target x, y | 0250 |
| +0x28, +0x2A | w, w | saved earlier target (detour: resume after the detour) | 0222, 1de3 |
| +0x2C, +0x2E | w, w | draw clip x1, x2 (1480 narrows it while the player leaves) | draw |
| +0x30, +0x31 | b, b | draw clip y1, y2 | draw |
| +0x32 | b | drawn (op 0x5C) | draw |

## Scene geometry tables (set by script ops, all in DS)
- **Walk area** (op 0x16): DS:41A8 = n, then n points (x doubled, y) as words; DS:2E04 = n. `168f:0f3a` runs `2004:047e`, which draws the polyline into the **floor table DS:339E, one byte per x**
  (x = 0..318): `floor[x]` is the *top* of the walkable ground at that x (the back wall line); the actor's top (`y - height`) must stay below it. All 257 real areas run x = 0..318.
  **Quirk (measured against the real code):** if the last segment is vertical (x1 == x2) the final byte (`floor[318]`) is the low byte of x1 = 62, not a y. 11 of the 257 areas do this. `floor[319]` is never written.
- **Exits** (op 0x17): 8-byte rows at DS:3090, count DS:2DFC: +0 side (1 N, 2 E, 3 S, 4 W), +1 target chapter, +2 target scene (0xFF = end), +4 x1, +6 x2 (words, doubled). `168f:16ed` turns a row into a
  rectangle that follows the floor line: `(x1, floor[x1], x2, floor[x2])` (y swapped if reversed; x1==x2 -> y2 = 199; side 3 -> y 199..199).
- **Blocking rectangles** (op 0x3C): 4-byte rows at DS:3544, count byte DS:3542: `(x1/2, y1, x2/2, y2)`; a row with x1 == x2 is disabled (op 0x44 does that).
- **Hot spots** (ops 0x19/0x54): 8-byte rows at DS:32FE, 20 rows: +0 id, +2 active (1), +3 type, +4 x, +6 y. Hit box = 16 x 16 around (x, y) (`1cc6:0572`).

## Zone ("box") tests
`234a:000e(A, B)`: **inclusive** overlap of two rectangles `(x1, y1, x2, y2)` of signed words: false if A.x1 > B.x2, A.y1 > B.y2, A.x2 < B.x1 or A.y2 < B.y1. This single routine is behind
every "player is in this box" script test (ops 0x0E, 0x27, 0x28, 0x3F, 0x42 through `18dd:1b35` / `18dd:183e`: rectangle `(x1*2, y1, x2*2, y2)` against the player's box `(x-hw, y-hh, x+hw, y)`)
and behind all collision tests. Verified 6000/6000.

## Walking (`1cc6:0250(actor, x, y)`, returns 1 started / 0 already there)
1. Unless `+0x17 == 8`, the target goes through `1cc6:0034`: x clamped to `hw+1 .. 318-hw`; if the box touches an exit of any side the y clamp is skipped; otherwise y is pushed down to
   `floor[x-hw] + hh + 2` and `floor[x+hw] + hh + 2` if the box top is at or above the floor line; y <= 199.
2. If already there (x and y equal) return 0. Remember the previous target once (`0222`, bit 2). Store the target. **Axis choice:** x equal -> walk y; y equal -> walk x; neither: if not walking yet a random axis
   (`random(2)+1`), else the other axis than before. Mode 4, direction by `113b`. The walk is **axis by axis (an L shape)**, never diagonal: see the rendered path (`re/renders/walk_path.png`).
3. Each tick (`168f:1e9e` -> `19d5`): if mode 4, add the `dx, dy` of the current animation record (`168f:1953` adds the biases DS:2E2A / 2E24 / 2E26, **all 0 in the CD data**), clip so the target is not overshot
   (`186c`), unless collisions are off ask `1cc6:06d0` (below). No collision: move. Collision: `1cc6:0766` stores class/index; a **player hit on an exit (class 4) calls `168f:1480`** (next scene = row+2,
   chapter = row+1, or end of game; for east/west exits the player keeps walking off the screen with collisions off and a narrowed clip window) and then moves; any other class: the actor did not move.
4. `168f:1de3`: if it did not move: `168f:1d68`: wall/bottom hit -> `1bf0` (**detour**: going east/west retarget to y = first walk-area vertex ahead whose y is at/below the box top, + height + 2 (west: +1), found by `1b29/1b87`; going
   north/south retarget the other coordinate to the real target x; the old target is resumed later through bit 2); other classes (blocking rect, exit, actor) -> `1cbf` (**detour around the rectangle**: north/south: x = rect.left - (hw+2) or rect.right + hw + 2, east/west: y = rect.top - 2 or rect.bottom + hh + 2, side chosen by `random(2)`); the actor-bump branch
   (class 6, +0x19 == 6, +0x18 == 0) stops the actor. Then: both coordinates equal (or the relative-walk bit satisfied) = arrived: resume the saved target if bit 2 else stop (`11f2`); one axis done = switch axis and turn.
   This detour logic is the whole "path finding": there is no search.
5. Collision classification `1cc6:06d0(actor, x, y, hw, hh, side)` with box `(x-hw, y-hh, x+hw, y)`, in this order: `033e` walk-area line / bottom edge (class 1/2; overridden by an exit row `05eb` of the same side, class 4), `04b7` blocking rectangles (class 3, rectangle copied to DS:5E42),
   `03f4` other active actors without collisions-off (class 6). Hot spots (class 5) are not part of it. Returns `class << 8 | index`.
   `033e`: side 1 (north): hit if box top <= floor at either end; side 2: floor[x2] >= top or x2 == 319; side 4: floor[x1] >= top or x1 == 0; any side: box bottom > 199 -> class 2 (wins).
   `05eb` per side: 1 and 3: box x-range inside the exit's x-range; 2: top inside the exit's y-range and right edge >= exit x1; 4: top inside the y-range and left edge <= exit x2.

## Animation step per tick (`168f:120d`)
`+6 == 1`: clear, restart animation `+8 + +4 - 1` (`0f68`). Else if `+0x14 == 0xFF`: read the record's word 1 (`mode << 14 | param`); mode 1 (interpolated): `max(param,1)`, if counter >= param-1 then counter = 0 and frame++; any other mode: frame++;
if frame >= count then 0. Held frame: counter = 0. (Verified inside the tick test, whole data segment.) Walking animations are 4..7 (N, E, S, W; 12 records each of MARCHE0.VA2, dx/dy per record), standing 0..3.

## The two (three) click flags and the verbs
`112a:38f4` (in-game key handler) maps scan codes to: **T -> DS:60E4, G -> DS:60DA, L -> DS:60E2**, Tab or right mouse button (DS:5A0C bit 0) -> the verb popup `112a:2e01` (7 verbs, current one DS:562,
left click chooses: verb 0 sets 60E4, verb 1 sets 60DA, verb 3 sets 60E2; other verbs open other screens). The flags live for **one tick**: `168f:23cf` acts on 60E2 (`1c9c:029b` = hover with text) and 60DA (`1c9c:01f5` take) after the scene change check, the scripts (ops 0x3D..0x42) test and clear
them during the script pass, and the end of the tick zeroes 60E4, 60DA, 60E0, 60E2. Reading of the three: 60E2 "look" (shows the name text of the hot spot in front of the player), 60DA "take" (type-0 hot spot: variable 2000+id := 1, hot spot removed, text),
60E4 "use/talk" (no engine action, scripts only). The names are my guesses from the code, not from the game. `1c9c:004b` builds the "reach" rectangle in front of the player from his facing direction (DS:2E5C) and `1c9c:0130` finds the hot spot in it (DS:3D40 = highlight).
Script ops 0x3E/0x41/0x61 use `18dd:1722` (proximity); not run.

## Verification (`re/emu_actor_result.txt`, seed 7, 6000 rounds)
- Leaf routines run in Unicorn against the model: box test, equal flags, direction toward a point, mouse direction: **6000/6000 each** (mouse direction: coordinates >= 0; the real code subtracts as unsigned words, my model as integers: negative coordinates differ and never occur).
- `2004:047e` through `168f:0f3a`: **557/557** data segments identical (all 257 real walk areas + 300 random polylines). My first model failed 11 of 557 (the vertical-end quirk above), found by the whole-segment comparison.
- Composite: **6000/6000** runs of 1..8 ticks of (`168f:120d` for actors in use + `168f:1e9e`) on random actor records inside real scene geometry (walk area, exits, blocking rectangles of random CD scenes; 11 records, random rand() seed),
  whole 0xF000 bytes of the data segment compared after every tick. Events in the compared ticks (6000 runs): 75,951 walking steps, 8,211 arrivals, 2,593 axis switches, 20,233 wall hits, 189 bottom hits, 308 exit hits,
  1,572 blocking-rect hits, 154 actor hits, 116 player exits through `1480`, all bump branches. Real bumps that call the sound routine: 28 (that routine is stubbed; effect on the data segment not covered).
- Mutation check (`tools/emu_actor_mutate.py`): four deliberately wrong model changes are all detected (clip off by one 6 of 600 runs differ, axis flags 94 of 300, edge off by one 5 of 300, random side swapped 108 of 300).
- A real walk: `tools/render_walk.py`: scene chapter 0 / scene 0 (beach), hero from script 1 (`walk_y 151`, then `walk_to (104,171)`): the **real routines and the model give an identical actor record on all 75 ticks**; the pictures
  (`re/renders/walk_sheet.png`, `walk_path.png`, not committed) show the hero walking south, west, south on the beach, never leaving the yellow walk-area line.

## Not done / open
- `168f:2100` (player controller: keyboard direction bits, mouse, cursor arrows), `168f:1559` (placing the player after a scene change by the opposite exit), `168f:12f1` (portrait animation), `168f:0fd9`, the hot-spot and reach code `1c9c:*`, `1cc6:0572`, the verb popup `112a:2e01` and the script ops that call these (`0x0E` `0x27` `0x28` `0x3E` `0x3F` `0x41` `0x42` `0x61`, `18dd:1722`, `18dd:1b35`, `18dd:183e`): read, not run.
- The zoom effect (`2004:0322/02A9/0236`, ops 0x33/0x34) was **not read** in this pass. The sound call on actor bumps is stubbed. `+0x19 == 6` never seen set.
- Collision test only against the script geometry as static scans (all scripts of a scene merged: conditional blocks all present); the real per-script state of DS:3544 at a given moment was not tracked.
- Not observed in the running original.

**Correction (13 Dec 2026).** The call in the `+0x19 == 6` branch of `168f:1d68` is not a sound. `1d54:0645` subtracts the bumping actor's word `+0x1A` from the **player's** `+0x1A` (clamped at 0), so `+0x1A` is the life value (0 = not in use) and `+0x0A == 1` means "this actor hurts". This replaces the "sound" wording above (field table and test notes). The branch needs `+0x19 == 6`: a byte scan of the CD executable finds stores of only 4 and 0 to that offset, and `INIT.SAV` holds 0 for all 11 records, so the branch is dead on the CD (scan, not a proof against computed-offset writes). Floppy not checked.

**Sprite change keeps the animation (13 Dec 2026).** Script op `5B` (`18dd:08bc`) frees the old sprite slot, loads the new one and writes only `+0x0B`. `+0x0C`, `+0x0E` and `+0x12` keep the old values. In the Day 1 ritual (chapter 2 room 20, script 7) the hero's 20-frame list 4 on sprite 7 ends on frame 19 and sprite 0 is loaded at once; its list 4 has 12 records. The `120d` step of the same tick reads past the list, increments to 20 and wraps to 0 (`20 < +0x12` is false). This assumes the word read as the draw mode is not mode 1; not checked in the data or in the running original.

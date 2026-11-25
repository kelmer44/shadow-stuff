# Scene layers: how a whole scene is put together (read and run 24 Nov 2026, Step 22)

Evidence: assembly of every routine below + `tools/emu_scene.py` (the **real** routines in Unicorn on the **real** D0n.PAK / RES.PAK data, SS == DS, no stubs, versus a Python model written from the assembly: 155 scenes (every 64,000-byte RAW of the CD's D0n.PAK files), 0 skipped, 0 mismatches; two deliberately wrong models fail 65 scenes / 81 frames, so the test is sensitive) + pictures (`re/renders/layers_F00.png`, `scene_F00.png`, `layers_F07_F23.png`, ignored: game art). Not observed in DOSBox-X.

## Answer to the black patches
The RAW is **not** a complete picture. It has holes (palette index 0) exactly where a foreground object stands. The paired `.VA2` (entry 2n+1, the "overlay") is a vector file whose **element 0 is a list of pieces** (mostly type 0 = nested element, a few type 1 = run-coded bitmap) that draw those objects; the game draws element 0 at (0,0) over the RAW. F00: 5,453 index-0 pixels in the RAW, 25 after the overlay. The `.ADD` entries are **not** layers: all 7 of them (plus 8 `.AD`) are AdLib music in MUS.PAK (SHAD5.ADD ...); no D0n.PAK has one. D0n.PAK names: only `.RAW` and `.VA2` (long names such as STRAIL07.RAW look like `.R` when cut at 10 characters, which `render_va2.load_entry` and the early extension counts did; that cut hid scenes from my first test run: 101 instead of 155).
Overlay element 0 in the data (155 pairs): 69 have an empty element 0 (command count 0), 86 have pieces; command types there: 177 x type 0, 3 x type 1 (D01 I30 two, D04 I54 one); every command has exactly one point (the anchor), element flags byte 0.
Scenes that still have index 0 after the overlay: the two looked at (F07 house, F23 lighthouse railing) are real black in the art; 106 scenes have more than 200 such pixels in the RAW and 82 still do after the overlay: not all looked at (night, interiors and silhouettes have large real black areas; unverified for most).

## Buffers (DS offsets, far pointers off,seg)
| var | what |
|---|---|
| DS:59F0 | work screen (320x200) everything is drawn into; presented later |
| DS:5E82 | **background buffer** = RAW **plus the overlay pieces baked in** (see load) |
| DS:4212 | the paired VA2 (overlay), kept for the whole scene |
| DS:34DE / DS:34E0 | depth list: count (byte), then pairs (key byte at 34E0+2i, value byte at 34E1+2i) |
| DS:2E54 | 11 actor records of 0x34 bytes |
| DS:3286 | sprite table, 6-byte rows indexed by actor kind; far pointer to the sprite file at +2 |

## Building the background (once per background change)
`1b34:159a inferred_load_background` (script op 0x3A): clear work screen -> `1b34:1547` loads the RAW (D0n.PAK entry DS:2E14) into DS:5E82 -> `1b34:1564` frees DS:4212 and loads entry DS:2E14+1 (the VA2) into DS:4212 -> copy DS:5E82 to the work screen (`2000:4cbe`) -> **`1b34:1504` draws element 0 of DS:4212 at (0,0) into the work screen, only if its command count (byte 1) is not 0** (`confirmed_draw_element` 207c:0483) -> copy the work screen **back** into DS:5E82. So the background buffer holds the finished picture: RAW + all pieces.
Verified: 1b34:1504 on all 155 RAW+VA2 pairs: whole work screen identical to RAW + our `draw_element(element 0, 0, 0)` (155/155).

## Every frame (`168f:23cf` inferred_game_tick), the layer part, in order
1. `2004:0126` (`inferred_copy_background_to_screen`): if DS:5E4A != 1, `REP MOVSW` 0x7D00 words DS:5E82 -> DS:59F0 (else `MOVSD` 0x3E80 dwords, same bytes). **Verified 155/155** (only the MOVSW path: DS:5E4A = 0 in the test; the MOVSD path is read, not run). It wipes the previous frame's actors.
2. `168f:0939 inferred_depth_list_seed`: reads element 0 of DS:4212 (`168f:055d` section 0, element 0), n = command count, and for each command (8 bytes: type, count, p1, p2, x, y) stores **key = low byte of the command's y, value = 0x10**; DS:34DE = n. Called from the tick every frame and from the scene change. **Verified 155/155** (list equal to the model after the seed and after random inserts, 6 rounds per scene).
3. `168f:1f2e` calls `168f:08c6 inferred_depth_list_insert(actor n, y)` for each actor n (0..10) with record+0x1A != 0 and record+0x32 != 0: finds the first entry whose key is **greater than** y&0xFF (equal keys: the newer one goes after, so in front), shifts the rest up, stores (key = y&0xFF, value = n), count++. Pieces first, then actors by number among equal keys. The model with `<` instead fails 65 of 155 scenes.
4. `1b34:13e5 inferred_draw_layers`: sets the full clip (`1b34:035a` -> `1b34:033b`: 0..319 x 0..199), then walks the list in order. For each value v: high nibble 0 -> actor v&15 -> `1b34:0f9c(v&15)`; high nibble 0x10 -> the **next piece** of the overlay (a cursor over the same command array, each piece once per frame, in file order): type 1 -> `2000:4986` run-coded bitmap blit (sprite section 1, to the work screen); otherwise `confirmed_draw_element(index word p2:p1, x, y, DS:4212)`. Finally, if DS:3D40 != 0 and DS:2E5C != 1 it calls `1b34:0f1e` (a rectangle around the player, not read in detail).
   **Depth rule: painter's algorithm by y.** Things are drawn in increasing y (feet / the piece's bottom anchor), so what stands lower on the screen covers what stands higher. The character is behind a crate when his y is smaller than the piece's anchor y and in front when larger. The pieces are already baked in the background, so drawing them again matters only where an actor was drawn before them. Order within one key and the one-byte key are as above (y above 255 or below 0 wraps).
5. `1b34:0f9c inferred_draw_actor(n)`: record DS:2E54 + 0x34*n: x at +0, y at +2, sprite far pointer from DS:3286 row [byte +0xB] (+2), animation +0xC, frame +0xE: element = word at `animation table[anim] + 2 + 8*frame` (sprite section 2, via `1b34:0d5c` = `168f:055d(2, ...)`); the actor's own clip window from +0x2C (x1), +0x2E (x2), +0x30 (y1), +0x31 (y2) through `1b34:033b`; `confirmed_draw_element`; clip reset by `1b34:035a`. If record+6 == 2 the frame counter is stepped first by `1b34:0d75` (not run, not read). If it is actor 0 and DS:3D40 and record+8 == 1, `1b34:0f1e` runs first.
   **Verified:** random actors (MARCHE0.VA2, all 26 animations, half with their own clip windows, 1..5 per frame, record+6 = 1) over every one of the 155 scenes: whole 64,000-byte frame identical to the model in 930/930 frames (6 per scene); in 81 of them removing the pieces from the model changes the picture (a piece really hides part of an actor).
After `13e5` the tick calls `1b34:0caf` / `1b34:0b52` / `1b34:0966` (text, cursor) and the flip: not read here.

## Actor record (0x34 bytes, only fields the layer code reads)
`+0 x`, `+2 y`, `+6 == 2` step animation, `+8 == 1` player outline case, `+0xB` sprite kind, `+0xC` animation, `+0xE` frame, `+0x1A != 0` in use, `+0x2C/+0x2E/+0x30/+0x31` clip x1/x2/y1/y2, `+0x32 != 0` drawn. The rest of the record is unread.

## Harness lessons (test mistakes, kept for the next run)
- The first run showed 3 bake mismatches: the original patches its own code (flip flags) and Unicorn kept the old translation after the code image was restored; fix `ctl_flush_tb()` after each restore.
- Then 67 frame mismatches: `emu_puzzle.STUBS` (shared by the puzzle tests) stubs `247b:01b0`, the x-clip setter, so actor clip x was ignored. `emu_scene.py` clears the stub list. Found by running the single actor draw and printing the clip the real code left.

## Comparison with comet
Not done in this step (to do: how `reference/comet-sev` composes scene pieces and sorts sprites by y; it may only bake the overlay instead of redrawing pieces per frame).

## Not done / open
- `1b34:0d75` (animation stepping), the animation tables of the sprites (timing, sound, offsets), how actor records get their y and kind (scripts, `168f:1438` -> `168f:120d`, walking), the player's scale by y.
- `1b34:0f1e`, the MOVSD copy path, scenes with a y outside 0..255 (not checked in the data).
- Scenes where more than one overlay element beyond 0 is used: the other elements of the scene VA2 (e.g. F00 has 4) are not drawn by this path; who draws them (probably scripted objects, ops that call `1b34:1143`-like routines taking a negative/positive element number) is open.

**Comet comparison (Step 24):** same picture; comet does not bake the overlay but redraws every piece from its depth queue (same order and tie rule; key is the full y instead of y & 0xFF; all 180 overlay pieces have y 0..200). re/COMET_COMPARISON.md row 21.

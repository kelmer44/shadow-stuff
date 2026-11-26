# The sliding-tile puzzle screen: 14ce:0524 and helpers   (read 24 Nov 2026)

| addr | name | status | what |
|---|---|---|---|
| 14ce:0524 | `inferred_puzzle_screen` | understood | the whole screen/minigame; returns AX = 2 (solved) or 0 (given up) to `main` |
| 14ce:044a | `confirmed_puzzle_is_solved` | emu-compared | AX = 1 if the inner 4x4 is in order |
| 14ce:0295 | `confirmed_puzzle_slide_row` | emu-compared | `(y, dir)`: slide row y, dir -1 = left, +1 = right |
| 14ce:0072 | `confirmed_puzzle_slide_column` | emu-compared | `(x, dir)`: slide column x, dir -1 = up, +1 = down |
| 14ce:04b5 | `inferred_puzzle_draw_field` | understood | redraws: restores the background, frame 0x11 of the sprite, the 16 tiles (`14ce:0005`), then the finger (`14ce:0055`) |
(14ce:0005 `inferred_puzzle_draw_tile(a, b, c, d)` draws `board[a][b]` at `((a-1)*24+119+c, (b-1)*24+60+d)`; 14ce:0055 `inferred_puzzle_draw_finger` draws element 0x12 at the clamped mouse position. Both read; the whole screen was rendered with our own renderer: see re/renders and contracts/207c_drawing.md.)

**Data (DS = 27c4):** board = 6x6 words at DS:0A34, element (x, y) at `0A34 + x*12 + y*2`; x = column, y = row; the inner 4x4 is x,y in 1..4;
index 0 and 5 are wrap slots. Initial board at DS:09EC (72 bytes, copied to DS:0A34 on entry): by column x=1..4 (top to bottom y=1..4):
(0,4,10,15), (5,11,13,12), (8,1,2,6), (3,7,9,14). **Solved** when `board[x][y] == (y-1)*4 + (x-1)` for all 16 cells (tile number = row*4 + column).
Hotspot table at DS:0A7C: 21 entries of 5 words `(x1, y1, x2, y2, id)` in screen pixels: ids 0-3 top arrows (columns 1-4), 4-7 right arrows (rows 1-4),
8-11 bottom, 12-15 left, 16-19 corners (TL, TR, BR, BL), 20 = the grid itself (119,60)-(216,157). Cells are 24 pixels; grid origin (119, 60).
Variables: DS:5DEA = selected column, DS:5DEC = selected row (0..5; 0 and 5 = border arrows), DS:5DEE/5DF0 = clamped mouse x/y, DS:5DF2/5DF4 = far pointer to the
loaded sprite, DS:420C = current sample id.

**Flow of 14ce:0524:** `1062:01a1(0,0x40)`; reset the board; load `A07.PAK` entry 24 (0x18) = the sprite (frame 0x11 background, 0x12 finger, 0..15 tiles); load `SMP.PAK` entry 75 (0x4B)
into the shared buffer (DS:5E7E; a sound, played when sliding if DS:2E10 != 0); loop: clamp the mouse to x 103..231, y 44..171 (`1f95:000f` hit test over the 21 rectangles (verified in the emulator: 3,336/3,336 points); a hit on an arrow or a corner
selects that cell, a hit on the grid selects the cell under the mouse); redraw; flip (`2546:0109`); wait for input (DS:5A0C mouse bits, DS:5A06 scancode, DS:5A04 direction bits). On the first input after the puzzle is already
solved the loop ends with result 2. Arrow keys move the selected cell (bits 1/2/4/8 = up/down/left/right) and the pointer follows; **Enter, or the left mouse button over an arrow, slides**; Esc or the right mouse button
ends with 0. (DS:5A0C bit 0 = right button and bit 1 = left button in this game's convention: read from the code, matches comet.) Frees the sprite, `1062:01a1(0,0)`, returns 2 or 0.
A slide animates 12 steps of 2 pixels (24 px) with `2546:0109` between steps, then rotates the line.
**Board effect of a slide (verified):** the four inner cells rotate cyclically one step; the wrap slots then mirror the opposite inner cells: `b[0] = b[4]`, `b[5] = b[1]` along that line.
**Hazard/unknowns:** the sample id is stored in DS:420C but the play routine `1fb1:0036` is unread.

**Evidence:** assembly reading; Unicorn run of the real routines (`tools/emu_puzzle.py`, drawing calls stubbed): is_solved 400/400, row slides 3,200/3,200, column slides 3,200/3,200 on random boards (random junk in the border cells) against a Python model.
**Compared with `comet` (commit 34f821076 `puzzle.cpp`), after the fresh read:** same sprite entry, tile array, clamp rectangle, cell formula, 21 rectangles, initial board (its non-cheat table), key-to-hotspot mapping, wrap-slot behaviour and return value.
**Differences found:** (1) comet ends as soon as a slide solves the puzzle; the original tests *at the next input* (an arrow press or click after solving) and can run that input's action first. (2) comet leaves the slide sound as a TODO; the original plays sample 0x4B when DS:2E10 != 0. (3) comet sleeps 40 ms per frame; the original has no sleep but every flip (`2546:0109`) waits for the vertical retrace, so a slide's 12 steps take about 12 / 70 s = 0.17 s (see contracts/2546_video.md). (4) comet's `PUZZLE_CHEAT` is on by default: it starts almost solved, and must be off to match the original board. (5) comet's column-slide clipping is commented out (a bug note); the original clips with `247b:01b0` (x 120..215 in the row slide; column clip not checked).
**Not done:** not observed in DOSBox-X; `14ce:0005`, `14ce:0055`, the sound routine is unread (the tile and finger routines and the rasterisers are now read) (hit test, clip setters and flip are now read: contracts/2546_video.md, 207c_drawing.md); the full loop was not emulated.

**Step 24 measurement:** comet's row slide drops the pixel column x = 215 (96/96 frames), its column slide is unclipped (52,735 px over 96 frames); the original clips x 120..215 and y 60..156 inclusive. See re/COMET_COMPARISON.md row 23.

**Note (30 Nov 2026, Step 36):** the "not done: the full loop was not emulated" line above is superseded. The whole screen 14ce:0524 was run against a model: **contracts/puzzle_screen.md** (flow in detail, win and Esc order, how the result reaches the script, comet differences measured). Correction to the flow above: **the win is noticed at the next input and Esc / right button overrides it with 0**; Enter and a left click over an arrow slide with **no wait for release** afterwards.

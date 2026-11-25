# The software mouse pointer: drawing (26 Nov 2026, Step 31)

Result of running the REAL routines of module 2282 (`tools/emu_cursor_draw.py`, model `tools/cursor_draw_model.py`; whole data segment, the code-segment state 0..0x41B and three whole 64 KB screens compared, 3 seeds x 1500, `re/emu_cursor_draw_result.txt`). 4 of 5 wrong models caught (the fifth ran too long to finish and is not counted).
State layout is in input_layer.md (module 2282); new here: cs:00 busy, cs:11B a 256-byte buffer for the clipped path.

## The three entry points
- **2282:0530 (hook BEFORE the frame copy)**: if visible: busy := FFFF; **draw the pointer into the WORK screen** (DS:59F0/59F2): clip, save the pixels under it, draw, remember (screen, x, y).
- **2282:0543 (hook AFTER the frame copy)**: if visible: put the saved pixels back into the work screen, aim the save-under at the **display** segment (DS:59F6); if the mouse moved since (compared with cs:02/04): put the saved pixels back again onto the display and **draw at the new place directly on the display** (`057f`); busy := 0.
  So the flip copies a work screen that holds the pointer, then the hook moves it on the display without waiting for the next frame: the pointer never lags more than the input read.
- **2282:06e7 (timer hook, runs between)**: if visible and busy == 0: copy the mouse position into cs:02/04; if the drawn screen pointer equals DS:59F4/59F6 and the position equals the last drawn one: nothing; if only the position differs: restore; then clip, save, draw on the display, remember.
## Clipping and the shape format
Rows := 16, width := 16; if x > 0x130 (signed compare) width -= x - 0x130; if y > 0xB8 rows -= y - 0xB8 (so the pointer is cut at the right and bottom edge, never at the left or top: positions are clamped at 0).
Save-under (`2282:0689`): destination offset = screen offset + x + (y & 0xFF) x 256 + (y x 64) (y x 320 with the high byte of y ignored in the 256 part: correct for y < 256); copies rows x width bytes into cs:1B..; restore (`0650`) is the reverse (rows x width, line pitch 320).
Shape (`0796`): per row: a triple count, triples (skip, words, bytes) = skip bytes untouched, `words` x 4 bytes copied, `bytes` single bytes copied, then a final skip; after the row the destination moves 0x130 more (rows are 16 wide). **"words" counts 4-byte units** (the code does `rep movsw` with cx = 2 x count). Colour 0 is not special on this path.
Clipped path (width < 16, `07E0`): the whole shape is first expanded into the cs:11B buffer (skips become 0 bytes), then copied **skipping colour 0** into the screen, `width` bytes per row. So a shape that touches the right edge loses its colour-0 pixels as transparency while a full-width draw leaves unrelated pixels alone: both give the same picture because skips are the only zeros in well-formed shapes.
## Not certain
Shapes were synthetic well-formed ones plus random pixel bytes (the real shapes are loaded from a resource at run time and not in the executable image); a malformed shape (triple count 0 = 256 triples) was not run. Timer timing / re-entrancy (the busy flag against a real interrupt in mid-draw) cannot be covered by a sequential test.

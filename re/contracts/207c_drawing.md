# The vector sprite renderer (segment 207c and friends)   (read 24 Nov 2026)
Sprites are the `.VA2` files ("vector animation"; 1,204 entries in the PAKs). All draw routines take the same stack frame (far, cdecl):
`draw(u16 frame_and_flags, i16 x, i16 y, far sprite [, i16 param])`; `frame_and_flags` low 12 bits = element index, bits 0x2000 / 0x8000 = mirror Y / mirror X.

## File format (verified: every element of all 615 CD and 589 floppy VA2 files parses to exactly its slot, tools/va2.py)
- `u16 [0]` = offset of section 0 (0x10 everywhere); the header holds `u32` offsets of the sections (4 seen). Section 0 = elements: starts with a `u32` offset table
  (first entry = table size, so count = first/4), element i at `section0 + table[i]`; the section ends where section 1 begins.
- Element: `u8 flags, u8 command_count`, then the commands, then a `u16` **tail word** (meaning unknown; not read by any draw routine; values 0, 4, 8, 16, 24, 32... mostly 0;
  **the last element of a file has no tail**). `flags` bit 0x10 = coordinates are signed bytes, 0x80 / 0x20 = mirror X / Y (all 20,000 elements seen have flags 0: the caller supplies mirroring).
- Command: `u8 type, u8 point_count, u8 param1, u8 param2`, then `point_count` points (x, y), each coordinate int16 (or int8 with flag 0x10). param1 = outline/second colour or index low,
  param2 = fill colour or index high (0xFF in param1 = no outline).
- Types in the data (CD): 0 (3,812), 1 (9,850), 2 (1), 4 (22,825), 5 (3,012), 6 (7,790), 7 (301), 10 (1,521). Types 3, 8, 9 are handled by the code but absent from the data.

## Routines
| addr | name | what |
|---|---|---|
| 207c:0483 | `confirmed_draw_element` | plain draw: walks sprite -> section 0 -> element -> commands, copies `(x+X, y+Y)` points into a buffer at CS:002B, calls the handler for the type through the call table at `207c:0015` |
| 207c:050b | `confirmed_draw_element_scaled` | same with points multiplied by a signed 8.8 factor (`[bp+0x10]`): `(coord * scale) >> 8` |
| 207c:059f | `confirmed_draw_element_rotated` | same with a rotation by an angle (`[bp+0x10]`, 256 steps) using the sine table at DS:4B34 (cos = +0x40); rotation constants are patched into the code |
| 207c:06ad | `inferred_draw_element_interpolated` | linear interpolation between two key elements: `p1 + (p2-p1)*t >> 8` (**guess** from the arithmetic; reads another section) |
| 207c:0413 / 207c:044b | `confirmed_patch_flip_code_a/b` | **self-modifying code**: toggle opcodes inside the point loops (`LODSW;NOP` <-> `LODSB;CBW`, `NOP;NOP` <-> `NEG AX`) according to the flip flags (CS:[12] / CS:[13] remember the current state) |
| 247b:01b0 / 247b:01c3 | `inferred_set_clip_x` / `_y` | write the clip window: DS:0196/0198 = x1/x2, DS:0192/0194 = y1/y2 (args low then high) |
| 1f95:000f | `confirmed_hit_test_rects` | `(x, y, far table, count, default)`: id (+8) of the **first** 10-byte rectangle `(x1,y1,x2,y2,id)` with `x1<=x<=x2, y1<=y<=y2` (inclusive), else default |

## Shape handlers (reached only through the call table; Ghidra had not created them, `ghidra/DefineDrawHandlers.java` does). Segments below are file values + 0x1000.
| type | handler | draws | callee seen |
|---|---|---|---|
| 0 | 207c:0819 (`confirmed_draw_cmd_subelement`) | nested element at the first point, index `param2:param1`, recursion into 207c:0483 | |
| 1 | 207c:0856 (`confirmed_draw_cmd_bitmap`) | bitmap at the first point (section 1 of the file), mirror offsets from 2516:000E / 2516:0056 | blit 247b:01D6 (822 B, unread) |
| 2, 3 | 207c:08f2 | nothing; skips to the end of a 256-point block (`SI += (256-n)*4`) | |
| 4 | 207c:0740 | filled polygon: clip (1fc3:000A) then fill; optional outline when param1 != 0xFF | 1fc3:000A, polyline handler |
| 5 | 207c:0780 | rectangle from two points (corners sorted), fill; optional outline | 24ff:002A, 2524:000E |
| 6, 8, 9 | 207c:07c4 | polyline: one line per consecutive point pair | 24d5:000A (line) |
| 7 | 207c:07ef | pixels: set colour once, plot each point | 250a:00C2, 250a:000D |
| 10 | 207c:08b4 | delta-coded scanline bitmap from section 1 (index `(param2:param1) & 0x3FFF`), anchored bottom-left, never clipped | 210c:0678 (read and verified: contracts/210c_type10.md) |
**Verified by running (tools/emu_draw.py):** the real `207c:0483` with its handlers for types 0, 1, 4, 5, 6, 7, against our renderer (tools/render_va2.py, built from the verified primitives): 608/608 draws of the puzzle sprite (every element, 8 placements, 4 clip windows) and 12,118/12,118 draws over all 558 CD sprites without type 10 (random elements, positions and clips; 8,227 put pixels). Type 10 is covered too (13,038/13,038 over all 615 files). Flip flags and the scaled/rotated variants: see the next section. Not covered: the interpolated variant.
**Evidence:** assembly reading (annotated asm for the draw routines; Capstone disassembly of the handlers straight from the file, 16-bit); the format by the exact-fit parse of 20,000 elements; the hit test by Unicorn (3,336 points, all matching); the other routines are read, not run.
**Rasterisers: now read, see contracts/rasterisers.md** (pixel, line, hline, rectangle, outline and polygon verified in Unicorn; run-coded bitmap format verified on the data; type 10 bitmaps unread). **Not done:** the interpolation semantics, the other sections of the file (bitmaps, animation tables), the palette use, and a comparison with `comet`'s `drawAnimationElement`; not observed in DOSBox-X.


## Flip flags (read and verified 24 Nov 2026, Step 19)
**Where the flags live.** In `207c:0483` the register DH is built as `(frame_high_byte & 0xA0) | element_flags_byte` (frame bit 0x8000 -> 0x80, 0x2000 -> 0x20; bits 0x4000/0x1000 of the frame are dropped, the index is `frame & 0x0FFF`). `CS:[0012]` holds the flag byte the point loop is currently patched for; if DH differs the routine calls `207c:0413`, which XORs (`CS:[0012] ^ DH`) opcode words **inside the point loop**:
| flag | patch | effect on each point |
|---|---|---|
| 0x10 | words at 04e0 / 04e8: `AD 90` <-> `AC 98` (`LODSW;NOP` <-> `LODSB;CBW`) | coordinates are signed bytes (point = 2 bytes) |
| 0x80 | word at 04e2: `90 90` <-> `F7 D8` (`NOP;NOP` <-> `NEG AX`) | x is negated **before** the position is added |
| 0x20 | word at 04ea, same | y negated before the position is added |
So a point is drawn at `(+-px + X, +-py + Y)` (16-bit wrap). Mirroring is a negation of the element's own coordinates around the placement point, **not** a reflection of the finished picture; nothing is reordered (polygon winding reverses, the rasteriser does not care). The patch state is global: the top-level routine never restores it, the next call just XORs the difference.
**Nesting (type 0, 207c:0819).** pushes `CS:[0012]`, calls `207c:0483` with index `param1 | ((param2 | CS:[0012]) << 8)`, afterwards compares the pushed value with `CS:[0012]` and re-patches back. Flags are therefore **ORed** (a nested element that requests mirror X inside a mirrored X parent is mirrored once, not cancelled; the OR carries only 0x80/0x20 because the callee masks the frame with 0xA0; the parent's byte-coordinate flag 0x10 is not inherited). The nested position is the first point after the parent's negation.
**Bitmaps (type 1, 207c:0856).** index word `^= CS:[0012] << 8` (so the 0x8000 *request* is toggled by the mirror-X flag; the 0x2000 toggle is ignored by the blitter), then if flag 0x80: `x -= 2516:000e(index)` = bitmap width in pixels (16 * record byte 0); if flag 0x20: `y += 2516:0056(index)` = bitmap height (record byte 1). **The pixels of a bitmap are never flipped vertically**; Y mirroring only moves a bottom-left-anchored bitmap to hang below the mirrored anchor. Type 10 (`207c:08b4`) ignores flags (only its anchor point comes out negated); 2, 3 skip. Other handlers (polygon, rectangle, lines, pixels) never read `CS:[0012]`.
`2516:0097(index, far section, far *width, far *height)` is the same lookup returning both sizes through pointers; nothing in the draw path calls it (read only).
**Scaled (207c:050b) and rotated (207c:059f).** They use the *second* patcher `207c:044b` and its own state byte `CS:[0013]`, whose patch sites (0565, 0567, 0574, 0576) are inside the **scaled** loop only:
- scaled: x' = ((+-px * scale) >> 8) + X (signed 16x16 multiply, bits 8..23 kept); flags 0x80/0x20/0x10 work as in the plain routine.
- rotated: x' = ((px*cos - py*sin) >> 14) + X, y' = ((py*cos + px*sin) >> 14) + Y with sin = table[a], cos = table[(a+0x40)&0xFF] (words at DS:4B34, 16384 = 1.0; angle byte `[bp+0x10]`). **Its loops contain no patch sites, so frame/element flip flags have no effect on rotated draws** (the call to 044b only edits the scaled routine's code and the state byte). Found by reading, confirmed by running.
- both call the **same handlers**, which read `CS:[0012]`, a state they never update: type-0 / type-1 commands in a scaled or rotated draw take their flags from whatever the last *plain* draw left there. A nested element is drawn plainly (unscaled). Neither routine tests for a zero command count (the plain one does at 04ad): `CX = 0` loops 65,536 times into garbage and the emulator hits an invalid instruction, so the game cannot be drawing empty elements this way.
- interpolated (207c:06ad): **no flip code at all** (and no patcher call); different data layout, not modelled.
**Verified by running (tools/emu_draw.py):** the real routines against `tools/render_va2.py` (whole 320x200 screen compared, clip windows 0..319x0..199 or 40,30..280,170): `--flips` all 615 CD sprites, every draw in the four frame-flip combinations (0, 0x8000, 0x2000, 0xA000): 34,641 of 34,641 draws identical, 0 different (by frame bits: none 11,113; Y 10,519; X 6,802; both 6,207); 17,060 draws skipped because the original would mirror a bitmap record of 300+ bytes (see below); `--variants` scaled and rotated with random scale (-600..599) / angle, four flip combinations, patch state CS:[12] left by a random earlier plain draw: 4,268 draws, 0 different (2,452 put pixels; an earlier run without the oversize filter: 6,349 identical); `--synthetic` made-up sprites with element flags 0x10/0x20/0x30/0x80/0x90/0xA0/0xB0, byte and word coordinates and nested elements carrying random flip bits (no real sprite has element flags): 2,824 draws, 0 different. **Quirk found by running:** mirroring a run-coded bitmap (request != record flag) reverses the record in place through a work buffer of about 399 bytes in the code segment (`247b:000d..019c`, filled downwards). A bigger record overruns it (stub at 247b:0000, then wraps below offset 0 into the top of the segment) and destroys code, so a working game never mirrors such records. The harness therefore does not run mirrored records >= 300 bytes (conservative bound; counted, `guarded_run` also restores memory if damage is seen). The first unfiltered run showed ~2,000 false differences caused by exactly this. **Skipped (counted, never swallowed):** polygons where the model sees rows covered by one edge table only (original reads stale data), type 10 draws whose first row or pixels fall off the 320x200 screen (the type-10 routine is unclipped), empty elements for scaled/rotated.
**Still not covered:** the interpolated routine `207c:06ad` (semantics guessed from arithmetic), flags 0x40/0x08/... of the element byte (never present; they would be carried in CS:[0012] and the nested index), flip of type-1 bitmaps under a *scaled* parent beyond what the random draws reached, comparison with `comet`'s renderer.

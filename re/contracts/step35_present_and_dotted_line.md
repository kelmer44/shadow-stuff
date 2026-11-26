# Present frame 2546:0109 and the dotted clipped line 2004:04e8 (Step 35)

Both read fresh from the machine code (Ghidra + `tools/disasm.py`), then run in Unicorn (`tools/emu_step35.py`, models in `tools/step35_model.py`) against Python written from the assembly.
Results: `re/emu_step35_result.txt` (3 seeds x 4000 runs each, all identical), `re/emu_step35_mutation_result.txt` (wrong models, all caught). The nearby leaves they touch (`2546:00e0` retrace wait) ran for real inside.

## `2546:0109` present frame (far, no arguments, no result)
Order of events, every call:
1. Hook 1: `callf [DS:5A22]` with one argument, the data segment value. (Set by video init `2546:0006` to a bare RETF, replaced by `2282:0530` (cursor draw before the copy) by `2282:04ed`.)
2. Destination = far pointer at DS:59F4/59F6 (the display), source = far pointer at DS:59F0/59F2 (the work screen). Both are **variables**, with their own offsets (not fixed to A000:0 / a segment base).
3. **Wait for the vertical retrace** (`2546:00e0`, run for real): read port 3DAh; if bit 3 is set, read until it clears; then read until it is set. So the copy starts at the beginning of the next retrace; if the retrace is already on, the routine waits one whole frame first.
4. Copy **0x7D00 words (64,000 bytes)** with `rep movsw` (forward unless the direction flag is set: the routine never executes CLD; every test also ran with the flag set and the real code then copies backwards). Offsets wrap inside their 64 KB segment.
5. Hook 2: `callf [DS:5A26]` with the data segment value (cursor erase / move after the copy: `2282:0543`).
6. `DS:5A1E` (frame counter, word) += 1.
Registers DS, ES, SI, DI, BP are preserved; on return AX = 0x2700 | last byte read from port 3DAh, CX = 0, DX = 0x3DA (nothing depends on them).
Engine: present the work screen to the display once per call, call hook 1 before and hook 2 after (the pointer drawing, `contracts/pointer_draw.md`), count frames. Pacing is elsewhere (`contracts/pacing.md`).

## `2004:04e8` clipped **dotted** line `line(x1, y1, x2, y2, colour)` (far cdecl)
Draws into the work screen (far pointer DS:59F0), one byte per pixel, clipped to the window DS:0192 ymin, 0194 ymax, 0196 xmin, 0198 xmax (inclusive limits). Row offsets come from the word table DS:0000 (y*320).
- Endpoints are put in order of x only (if x1 > x2 they are swapped; equal x are not swapped). Colour = low byte of the argument.
- Clipping is Cohen-Sutherland with integer maths: outcode bits 1 x<xmin, 2 x>xmax, 4 y<ymin, 8 y>ymax; both zero draws; the two codes sharing a bit rejects (nothing drawn); otherwise the endpoint with a non-zero code (the first one if both) is moved to the first edge that applies in the order **y max, y min, x max, x min**, with `idiv` (truncating toward zero) and the loop repeats. The scratch words DS:4B28 (edge bit used last), 4B2A (outcode of the clipped point), 4B2C / 4B2E (clipped x / y) are left behind in the data segment.
- A zero-length line (after clipping) draws nothing at all.
- Drawing: the first pixel (the first endpoint **after clipping**) is always plotted, then a Bresenham walk of max(|dx|,|dy|) steps plots **two pixels, skips two** (steps 1 and 4, 5 are plotted, 2 and 3 are not, period 4). The pattern starts again at the clipped start point, so a clipped line has a different phase than the same line unclipped. Ties (|dx| == |dy|) walk in y (the test is dx <= dy). The error term starts at half the major length.
- Quirks (all measured): no check against the screen size, a clip window larger than the screen draws outside it (the engine can clip to the screen); the CPU's divide fault is possible for huge coordinates (quotient over 16 bits, e.g. endpoints near +-30000 against a small window): the real code has no handler. The clipping loop can also **never end** for some far-out coordinates (integer truncation makes the clipped point oscillate; the real code ran past 3 million instructions and the model, cut off after 200 clip steps, agreed). The game never does either (its endpoints are near the screen); the test counted these cases and the model predicted every one of them.
- Caller: `1b34:0f1e` (the pointing line near the hero, Step 34). So **the pointing line is dotted** (2 on, 2 off), not solid.

## Not covered
Nothing was observed in the running original; the retrace wait ran with scripted port values; hooks were logging stand-ins (arguments checked, their own work was verified in Step 31).

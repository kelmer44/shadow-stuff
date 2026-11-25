# The input layer: keyboard, mouse, key dispatcher, verb popup, cursor, scene-start screen effects (25 Nov 2026, Step 30)

Method: every routine read from the disassembly (`tools/disasm.py`, `tools/dsrefs.py`), a Python model written from the assembly (`tools/input_model.py`), the REAL routine run in Unicorn
(`tools/input_rig.py`: stubs that record outside calls with their arguments, INT 21h / 33h hooks, IN/OUT port hooks) from fuzzed state and the WHOLE data segment (0xF000 bytes; the harness
stack lives above), the code-segment state and every outside call compared. comet was read only afterwards (`tools/comet_input_compare.py`, `re/comet_input_compare_result.txt`).
Results: `re/emu_input_result.txt`, `re/emu_verbs_result.txt`, `re/emu_scenestart_result.txt`; deliberately wrong models (21 of them, all detected): `re/emu_input_mutation_result.txt`.
Nothing here was seen in the running original.

## Corrections to Step 28/29 (dated 25 Nov 2026)
- **There is no space-bar action key in the CD game.** Steps 28/29 read the key table of module 223E from the bytes stored in the EXE (scan 0x39 -> 0x5090, i.e. DS:5A04 bit 0x80) and called bit 0x80 "space". That table is stale data:
  start-up (`1062:01c2`) first clears it (`223e:0427`) and then installs the triplets at **DS:B4** through `223e:02d3`. The installed table has exactly **four entries: scan 48, 50, 4B, 4D (up, down, left, right) = word 0x7001 / 7002 / 7004 / 7008**
  (type 3 = DS:5A04, bit 12 set = do not store as "last key"). So DS:5A04 only ever holds bits 1, 2, 4, 8; the `& 0x80` terms in `168f:2100` (`5E5C := 60BC & 0x80`, the space test in `5E40`) can never be true in the CD game. The model of `168f:2100` is still exact (it reads the variable); only the meaning of bit 0x80 was wrong.
- The same fact answers "consumer of the click flags / `3D5C`": `3D5C` is consumed by the frame flip (`1b34:0003`, below) which runs the dissolve `2004:0190`; see the end of this file.

## Module 223E: keyboard interrupt, key table, mouse (all verified, `emu_input_result.txt`)
Key table: `cs:000E`, one word per scan code 0..127 (index = (scan & 0x7F) * 2). Word = **bits 15-13 handler type, bit 12 = do not store the scan code in DS:5A06, bits 11-0 value**.
Handlers (cs:01C4): 0 none, 1 modifier flags -> DS:5A18 (OR on press, AND-NOT on release), 2 -> DS:5A02, 3 -> DS:5A04 (value & 0x8F is OR-ed / AND-NOT-ed into the word; value bits 5-4 also set / clear DS:5A0C bits 0-1: "key acts as mouse button"),
4 -> DS:5A0C (value & 3), 5-7 none. `223e:0427` clears the table (256 bytes), `223e:02d3(far ptr)` installs (scan byte, word) triplets up to a scan byte 0 (`bl = scan << 1` in a byte: scan >= 0x80 would wrap).
`223e:01d4` **keyboard ISR (INT 09h)**: DS is set to the data segment itself; reads port 60h; if DS:5A20 != 0 the make/break bit is kept and the scan code goes through the byte table `cs:0144` (swaps 10<->1E, 11<->2C, 27<->32: A/Q, W/Z, M/;);
handler by type; then unless bit 12: **a release of ANY key clears DS:5A06 to 0, a press stores the (translated) scan code there** (so with two keys held, releasing one clears the "last key"); **press of scan 0x53 (Del) with DS:5A18 & 5 == 5 (Ctrl+Alt) jumps to FFFF:0000 (reset)**;
then if byte DS:5A0A != 0 jump to the old INT 9 handler (saved at cs:010E, set by `223e:0303` through INT 21h 35h / 25h) else acknowledge (port 61h bit 7 toggled, port 20h EOI) and IRET. AX, BX, CX, DI, DS preserved (checked).
**DS:5A20 = 1 for every language except French** (`112a:0329` and start-up: `5A20 := (DS:564 != 0)`, language index 0 = French): the game's internal scan codes are the AZERTY key positions (T 14, G 22, L 26, U 16, O 18, M 27 ...), QWERTY hardware is translated into them.
Keys the game handles are letters only; the code word and Ctrl+Alt+Del are the only multi-key logic.
`223e:0334` (start-up): if the INT 33h vector is not null and its first byte is not CFh (iret): INT 33h function 0 (reset) and timer hook `223e:03e7` (`236a:0158`); then **always** `223e:0303`: timer hook `223e:0374`, save INT 9 vector, install `223e:01d4`. `223e:0365` restores INT 9.
`223e:03e7` **mouse reader (timer hook)**: INT 33h function 3 buttons (& 3): if different from DS:5338 (last): store, **DS:5A0C := cs:0134[b]** (0, 2, 1, 3: bit 0 right, bit 1 left, as `168f:2100` reads) and **DS:5A02 := (DS:5A02 & 0x7F) | cs:013C[b]** (0, 0, 0x80, 0x80 = right button sets bit 7;
note the AND is a WORD operation: it also clears the high byte); INT 33h function 0Bh motion counters (signed) added to DS:5A14 / 5A16; clamp `223e:03ac` (only if DS:5A10 != 0): x 0..0x13F, y 0..0xC7.
`223e:0374` timer hook (keyboard-driven cursor): steps `cs:0112[DS:5A02 & 0xF]` (x) and `cs:0123[...]` (y), signed bytes, shifted left by the low byte of DS:5A0E, added to DS:5A14/5A16, same clamp. **Dead in the CD game**: no table entry of type 2 is installed and the only other writer of 5A02 is the mouse (bit 7), so the nibble is always 0.
Verified (3 seeds x 6000): ISR 18,000/18,000 (all handler types, make/break, translation on/off, reset path 174 + chain 2959 + iret 2867 in seed 7, game table and random tables), table install/clear, cursor keys, mouse reader (3,373 button changes), init/exit (driver / iret stub / null vector).

## Module 112A: key dispatcher, verb popup (verified, `emu_verbs_result.txt`)
`112a:38f4` **in-game key dispatcher** (main loop `1062:0c38`, once per iteration, only if DS:3D54 == 0, DS:2DF2 != 3, DS:2E6D != 4, DS:3D2E == 0, DS:3D50 == 0; otherwise Enter / any left-or-right click while text is shown -> `168f:1f9f`):
`60BE := 5A06`; **code word**: `DS:54C` = 7 words 2E 14 23 16 26 23 16 (C T H U L H U on the AZERTY positions), counter DS:55A: key equal to the next word -> counter++ and finish (wait for release); any other non-zero key resets the counter; when the counter is 7 and no key is down
the next call prints the text at DS:9E3 (**"Test OK"**) with `256f:0091(10, 10, work screen far pointer DS:5E82/5E84, ds:9E3)` and resets the counter (a debug / cheat leftover; 1,427 prints in the sequence test; its effect beyond the text is not in this routine).
If DS:5A0C bit 0 (right button) the key becomes 0x0F (Tab). `key - 0x0F` through a 25-entry table (> 0x18: return without waiting):
| scan | key | action |
|---|---|---|
| 0F | Tab / right button | verb popup `112a:2e01` |
| 14 | T | DS:60E4 := 1 (talk / use flag, see actors.md) |
| 16 | U | `112a:2788` use the selected inventory item (below) |
| 17 | I | cursor shape 1, show cursor, `112a:24bd` (not read; comet: journal) |
| 18 | O | cursor shape 1, show cursor, `112a:2998` (1,128 bytes, not read; comet: inventory) |
| 19 | P | `168f:05d4` (397 bytes, not read; comet: pause) |
| 1C | Enter | `168f:1f9f`: DS:60C4 := 1, DS:3D50 := 0 (text off), `1f04:01d4` (not read), wait until the mouse button (game running) or the key is released |
| 20 | D | cursor shape 1, show cursor, `112a:1e9e` (741 bytes, not read; comet: main menu) |
| 22 | G | DS:60DA := 1 (take) |
| 26 | L | DS:60E2 := 1 (look) |
| 27 | M (AZERTY position) | `112a:37bf` map gate (below) |
After every handled key `112a:0006` waits until DS:5A0C == 0, DS:5A06 == 0, DS:5A04 == 0 (three spin loops; run for real with scripted releases: same state and same number of loop-head evaluations).
`112a:2788` use item: every flag DS:392A[i] (256 words; 1 = item present, 2 = in use) equal to 2 becomes 1, then the selected item (DS:55E, -1 none) with flag 1 becomes 2. `112a:38ce` sets all 256 flags to 1.
`112a:3873` (end of every main-loop iteration): if the selected flag is < 1 step down to the previous flag >= 1 (or DS:55E := -1); then if flag 0 is 2: `112a:24bd`, flag 0 := 1.
`112a:37bf` **map gate**: `112a:001c` (stop sample), then nothing unless DS:3D50, 2E28, 3D54, byte 4626 are 0 and DS:3B2A[DS:4270] != 1, [4272] not 1 or 2; then **chapter DS:2DF2 == 0 and scene DS:2DF8 in 0..0x16, 0x1E..0x34 or 0x3C..0x52, or chapter 6 and scene 0..0x16**: `112a:32e2` (the map screen, 1,244 bytes, not read), DS:392A := 1.
Its AX at return is whatever the last callee left (not a defined result): the popup treats non-zero as "leave" (see below).
`112a:04c7(verb, byte)` **verb bar redraw**: draw_element(0) with the empty bar then element `verb + 1` (both `207c:0483` at DS:5DB4/5DB6), then if flag DS:392A[DS:55E] < 1 reselect: **DS:55E := 0 if flag 0 > 0, else an endless loop in the original (a hang that normal play never reaches: flag 0 is always 1)**;
then `112a:03a1(55E, 0xC4, 0x0E, byte, DS:5DAA, DS:5DAC)` draws the highlighted item (animated by the byte). The hang is counted as "both hang" in the tests (529 / 490 / 492 of 6000 for the bar alone: the real code really never returns).
`112a:2e01` **verb popup** (7 verbs, DS:562 = highlighted verb; rectangles DS:6FE, 10-byte rows x1, y1, x2, y2, id, first 7 used, hit test `1f95:000f` inclusive): stop sample, DS:5DAE++ (a "menu open" depth), wait released, hide cursor, save the screen (`24cb:000e` twice),
cursor shape 1, show cursor; loop: counter byte++, hover = hit test of the mouse (DS:5A14/5A16): if found DS:562 := hover; redraw `04c7(562, counter)`; present (`2546:0109`); if no input go on. Input:
right button -> leave (result 2); left button on a verb -> that verb's key; **left/right arrow (DS:5A04 bit 4 / 8): DS:562 -1 / +1 with wrap 0 <-> 6, and if the mouse is on the old verb its x is shifted by the difference of the two rectangles' x1 (the wrap shifts by x1[6] - x1[0])**;
key = (mouse result) else DS:5A06. Keys: 14 T -> flag 60E4, 22 G -> flag 60DA, 26 L -> flag 60E2 (each also selects the verb and redraws, then closes), 16 U -> `2788`, 18 O -> `2998`, 27 M -> `37bf`, 20 D -> `1e9e` (select, redraw, present, call; **the popup closes when the call returns non-zero**; `2788` always closes),
1C Enter -> the highlighted verb (no redraw), 01 / 0F (Esc / Tab) -> leave. After each action wait released. Leaving: DS:5DAE--, reload the background (`1b34:1547`).
Verb order = verbs 0..6 = T G U L O M D. **Quirk**: the redraws in the key branches call `04c7` with ONE argument; its byte parameter is then the stale local 6 (the harness reproduces it).
Verified (3 seeds x 6000): dispatcher 18,000/18,000 + code-word sequences 18,000/18,000, wait loop 18,000/18,000, verb bar, popup (5,903 / 5,922 / 5,903 of 6,000 identical, the other 97 / 78 / 97 runs hang in the original AND the model), small routines 18,000/18,000. Stubs (arguments compared, effect not run): `112a:001c`, `0006` (popup test), `03a1`, `2788/2998/37bf/1e9e` (scripted return values), `207c:0483`, `24cb:000e`, `2546:0109` (applies the scripted mouse / key changes), `1b34:1547`, `2282:041b`, `1062:01a1`, `256f:0091`.

## Cursor module 2282 (state functions verified, drawing read only)
Software cursor, 16 x 16, run-length coded shape, drawn by a timer hook. State in the code segment: cs:00 busy, 02/04 drawn x,y, 06/08 rows/width of the saved pixels, 0A/0C far pointer to them on the screen, 0E/10 last x,y, 12/14 far pointer of the drawn screen, 16/18 far pointer of the shape, **1A visible flag (0xFF)**, 1B..11A saved pixels, 21B copy of a custom shape (256 words).
`2282:041b(index, far ptr)` set shape: returns the old shape pointer in DX:AX; index low byte 0xFF -> nothing; index 0 -> copy 256 words from the far pointer to cs:21B and use it (AX returns CS here); else far pointer `DS:5978 + 4 * (index - 1)`; if the cursor is visible force a redraw (cs:0E, 10 := FFFF).
`2282:0485(far ptr)`: **segment word 0 = show** (if hidden: cs:0E, 10, 14 := 0, copy the mouse position DS:5A14/16, flag := FF); **segment non-zero = hide** (if visible: flag := 0, and if the screen segment DS:59F6 equals cs:14 call `0650` = put the saved rows back). `1062:01a1(a, b)` = the same only if DS:5DA8 == 1 and DS:5DA6 bit 0.
So `1062:01a1(0, 0x40)` (hide) / `(0, 0)` (show) bracket every direct screen drawing (popup, frame flip). `2282:04ed` install: flag 0, timer hook `2282:06e7`, DS:5A22/24 := 2282:0530, DS:5A26/28 := 2282:0543 (hooks called around frame drawing; read, not run).
`2282:06e7` (timer): if visible and not busy: copy the mouse position, compare with the drawn state, restore the old pixels (`0650`), save the pixels under the new place (`0689`: up to 16 x 16, clipped at x > 0x130, y > 0xB8), draw the shape (`0796`: rows of (skip, count words, count bytes) triples; a clipped variant `07E0` goes through a buffer): read, **not run**.
Verified 3 x 3000: `041b` (shape / shape 0 / 0xFF / 0x1FF), `0485` show / hide with restored pixels (screen segment compared), `1062:01a1`, `04ed`.

## Scene-start helpers (verified, `emu_scenestart_result.txt`)
- `1b34:0ccd(direction)` scrolling transition, `1b34:0d47` (= direction -1: **the new picture comes in from the right, the screen slides left**; used for arrival from the east side / direction 2 in `168f:1559`) and `1b34:0d52` (direction 0: from the left, direction 4):
  `24cb:000e` copy, then 8 strips of 40 pixels (offset 0, 0x28 .. 0x118): shift the work screen by 40 (`2004:001b` left / `2004:0059` right), copy 40 columns of the saved background (DS:5E82) into the freed edge (`2004:0096(width, off)`: columns off.. to the right edge; `2004:00dd(width, off)`: columns 320 - off - width .. to the left edge),
  present (`2546:0109`), `168f:05d4` (not read; probably the pause / input poll). The four `2004` primitives move whole 320-byte rows through `REP MOVSW`; the row start table DS:0000 (y * 320) is read only for its first entry. All verified for random widths; the engine needs width 40 only.
- `1b34:1547` background reload = `2436:000c(DS:4232, DS:4234, DS:2E14, DS:5E82, DS:5E84)` (arguments compared).
- `168f:1f2e` inserts the used (+0x1A != 0), visible (+0x32 != 0) actors 0..10 into the depth list with their y (low byte) in number order: 18,000/18,000 against the model with `168f:08c6` and the memmove run for real (wrong model with `<` instead of `<=`: 541 of 600 differ).
- **Zoom effect** (script ops 0x33 / 0x34; DS:3D46 = mode 1/2/3 -> `2004:0322` 2x / `2004:02A9` 3x / `2004:0236` 4x, called by the frame flip with the centre DS:2E1E, DS:2E20): source window around the centre **(x - half window, y - half window clamped to the screen)** read from the work screen (DS:59F0), written as a full 320 x 200 picture, **sequentially from row 0**, to the display buffer (DS:59F4):
  2x: 160 x 100 window, start x - 0x50 (max 0x9F), y - 0x50 (max 0x63), every pixel twice, every row twice; 3x: 106 x 66 window, start x - 0x35 (max 0xD5), y - 0x32 (max 0x85), 3x3 pixels, 2 spare columns repeat the last pixel, the last two rows black; 4x: 80 x 50, start x - 0x28 (max 0xEF), y - 0x2C (max 0x95), 4x4 pixels.
  Verified 3 x 300 random centres (also negative / huge): whole 64 KB display and work buffers identical. The CD scripts hold 30 zoom commands (0x33 twice, 0x34 28 times, modes 0..3, mode 0 = off).
- **Dissolve** (the consumer of `DS:3D5C`, answering the open question of Step 29): `2004:0190` clears 3D5C and copies the work screen (DS:59F2 segment) to the display (DS:59F6) in 7 phases (start byte 0..6), **every 7th byte, 9,142 bytes per phase**, after waiting two vertical retraces (`2546:00e0`) before each phase.
  Called by the frame flip `1b34:0003` when `3D5C == 1`, no zoom (3D46 == 0) and no fade (DS:6084 == 0), between hiding and showing the cursor. Verified 3 x 150 (identical, 14 waits).

## Frame flip `1b34:0003` (read, not run; the end of every tick)
Order: sample / music housekeeping (`1d54:02f1`, `04a4`, `05e6`), the special palettes of chapter 9 / 5 / 0 (copies between DS:5D92.. and DS:5E5E..), then: if `3D5C == 1`, no zoom, no fade: hide cursor, **dissolve**, show cursor;
`168f:0000` (frame pacing, see 168f_2100.md); if DS:6084 == 1 palette fade in (`18dd:0942`) / 2 fade out (`18dd:0A75`); zoom mode 0 -> `2546:0109` present; modes 1/2/3 -> hide cursor, zoom with the centre, present. Not verified: the palette branches and the fade calls.

## Not done / open
- `112a:2998` (inventory screen), `112a:24bd`, `112a:1e9e` (menus), `112a:32e2` (map), `168f:05d4`, `112a:03a1` (draws the highlighted verb: reads sprite section 2 of a vector file), `2282:0689/0796/07E0` (cursor drawing) and `1b34:0003` are read only partly or not run.
- Which label the key at scan 0x27 really carries on a French keyboard: the handler is the map gate (`37bf`); I assume it is the "M" key (AZERTY position) because all other action keys are letters and comet uses M; not seen on screen.
- What the verb flags mean to the scripts is in actors.md (guesses). The "Test OK" text is the only visible effect of the code word seen.
- The popup's behaviour when `37bf` / `2998` / `1e9e` return depends on their AX (not defined by `37bf`).
- Nothing observed in the running original (DOSBox-X not used).

## Update, Step 31 (26 Nov 2026)
The screens opened by the dispatcher, the pointer drawing and the end-of-tick routine were read and run afterwards: see `screens.md` (inventory 112a:2998, journal 24bd, main menu 1e9e, map 32e2, pause 168f:05d4 and their helpers), `pointer_draw.md` (2282:0530 / 0543 / 06e7, 0650 / 0689 / 0796 / 07e0) and `end_of_tick.md` (1b34:0003).
Still open from the list above: 112a:0cac, 109f, 17d6, 1dbc:0174 (the four main-menu sub-screens: read from data use only), the map gate stays as written (its AX is whatever the last callee left: the map screen itself returns 1).
Correction: "Not done / open" above lists the screens as unread; that is superseded.

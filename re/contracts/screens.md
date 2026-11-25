# The full-screen menus the key dispatcher opens (26 Nov 2026, Step 31)

Method: every routine read from the disassembly (`tools/disasm.py`), a Python model written from the assembly (`tools/screens_model.py`), the REAL routine run in Unicorn (`tools/emu_screens.py`, rig `tools/input_rig.py`)
from fuzzed state and the whole data segment (0xF000 bytes), the data segment AND the ordered log of outside calls (name + arguments, strings by content) compared, input scripted identically for original and model
(the mouse / key / button words DS:5A14, 5A16, 5A0C, 5A06, 5A04 change at every "poll point": the frame presenter 2546:0109 and each spin-loop head), over several seeds.
Results: `re/emu_screens_result.txt`. Wrong models: 11 variants, all caught (two only rarely, the branch is seldom reached). comet was read only afterwards (see the end).
Run for real inside the tests: `112a:0006` wait, `112a:001c` sound stop, `1f95:000f` hit test, the C helpers (itoa 23ce:0008, strcat 2687:000c, block copy 1000:0550), `112a:31be`, `0475`, `0569`, `27da`, `2184`, `245b`, `2399`.
Stubs (arguments compared, effect scripted): drawing (`207c:0483` element, `2529:0014` string, `2529:018e` width, `1b34:0324` colour, `2524:000e` outline), `24cb:000e` copy, `1b34:1547` background reload, `1062:01a1`, `2282:041b`, `2546:0109`,
`112a:03a1` / `04c7`, `18dd:1d03` menu text pointer, `168f:0a97` text loader, sample / voice / EMS leaves (`1fb1:007c`, `00b5`, `1f04:01d4`, `00d9`, `0428`, `0516`, `2238:005b`), and the four main-menu sub-screens (scripted return values).
The width and text stand-ins are arbitrary but deterministic functions shared by stub and model; the real ones were verified in Step 27 (text.md).

## Common frame (all screens)
`DS:5DAE` = "menu depth" (incremented on entry, decremented on exit; 1 = opened straight from the game, 2/3 = opened from the verb popup / main menu). On entry: sound stop (`112a:001c`), depth++, hide cursor (`1062:01a1(0,0x40)`),
if depth == 1 copy the saved scene (DS:5E82/84) to the display, show cursor, wait until released. On exit: depth--, and the background is restored: result 0 (cancel) -> `112a:0569(n)` (restore by depth, below), result 1 (something chosen) -> `1b34:1547` (reload).
`112a:001c`: sample stop (INT F1h), wait while a sample plays, DS:420C := FFFF, voice stop (`1f04:01d4`), map four EMS pages (`1f04:000b(0x15..0x18)` -> `2238:005b`), then **DS:5DB4/5DB6 := the far pointer DS:5E10/5E12 (the icon / interface vector file that every screen draws from)**.
Hit test `1f95:000f(x, y, rects far, count, default)`: 10-byte rows x1, y1, x2, y2, id; inclusive, signed 16-bit; first row wins; verified before (Step 30), also run for real here.
Right button or Esc cancel everywhere; Enter chooses.

## 168f:05d4 pause (key P, scan 0x19)
Returns at once unless DS:5A06 == 0x19. Waits for the key to be released, then writes the 20-byte string at DS:4322 ("Game Paused") **directly to the display screen** (DS:59F4/59F6), centred ((320 - width) / 2, y = 0xB4):
first in colour 0x50 at the eight neighbours in the fixed order (+1,+1) (+1,-1) (+1,0) (-1,0) (0,+1) (0,-1) (-1,+1) (-1,-1), then colour 0x5F at the centre; DS:5A04 := 0; sample stop; voice stop (`1f04:01d4`); then spins until any key, direction key or button is non-zero.
Nothing is redrawn afterwards: the caller's next frame flip overwrites the text. 100/100 per seed identical (pause with the key held, released late, never pressed).

## 112a:2998 inventory (key O; verb popup entry 5)
Builds the list from the 256 item flags DS:392A (only indices 0..254 are looked at): flag >= 1 (signed) -> entry (flag, index). If DS:4210 != 0 the item with that index becomes the selected item DS:55E and DS:4210 := 0.
First visible = 0 if the selected item is among the first 5 else position - 5; selection = its position. Empty list: draw the empty list, any key closes, result 0. Otherwise loop per frame: hit test on the 12 rows at DS:76C
(row 0 = lower scroll arrow id -2 at (160,182)-(170,190), row 1 = upper arrow id -3 at (160,53)-(170,61), then ten text rows x 74..253 height 12 from y = 62, count = min(items - first, 10) + 2): a hit on a text row selects it (index + first);
draw the list (`112a:27da`), animation byte++, present. Input: right button = cancel (result 2); left click on the lower / upper arrow scrolls the selection down / up one (at the edge of the page the first visible item moves);
left click on an item = key U; keys: down / up arrow (DS:5A04 bits 2 / 1) move the selection one step, scrolling at the page edge, and **move the mouse pointer down / up by the row distance** when it was on the selected row; U (scan 0x16): every flag 2 becomes 1, the item becomes the selected item DS:55E and gets flag 2 ("in use"), result 1; Enter (0x1C): same but flag stays, result 1; Esc (1): cancel.
**Key-repeat delay is a busy loop**: while an arrow key is held the code counts a 32-bit counter up to 0x61A80 (400,000 iterations, CPU-speed dependent!) per processed key; a tap shorter than that waits for release instead (`112a:0006`). The engine should use a fixed time.
Returns 1 if an item was chosen (the popup then closes), 0 on cancel, after `1b34:1547` / `112a:0569(4)`.
`112a:27da(count, entries far, first, selected, animation byte)` draws one page: element 0x10 (frame), element 0x34 (up arrow) if first > 0, 0x35 (down arrow) if first + 10 < count; per row i < 10: text from `18dd:1d03(item id)` at x = 0x5F, y = 0x41 + 12i in colour 0x78 at (+1,+1) then 0x77, then the item picture `112a:03a1(id, 0x4A, 0x3D + 12i, animation, DS:5DAA/5DAC)`;
then a highlight rectangle `2524:000e(0x5A, 0x3F + 12 (sel - first), 0xFD, +11, DS:6F2)` whose colour byte DS:6F2 cycles 0x50..0x5F (increments each draw, wraps from 0x60 to 0x50). 150/150 identical x 3 seeds.

## 112a:24bd journal (key I)
Pages: DS:3B2A[DS:4264] = number of the last page unlocked (current = last at entry). Each screen shows two pages (2n + 1 and 2n + 2). `112a:245b(0, page, last)` fades the text in; DS:2E16 := 7 (a text-voice mode) for the duration (`1f04:00d9` = voice load); loop: draw page (`2184`), present;
if the voice mode byte DS:568 is 1 or 2: when the page changed play the voice for it (`1f04:0428(page)`; page 0: voice stop + sound stop), `1f04:0516` (voice tick). Cursor: hit test on the two page rectangles (DS:848: left page (54,46)-(166,189), right (167,46)-(279,189)): left page -> shape pointer DS:A0/A2, right page -> DS:9C/9E, elsewhere shape 1 (arrow).
Left click on the left page = previous page, on the right page = next page; the right arrow key = next page (and when the mouse is on the left page it jumps 0x72 pixels to the right), the left arrow = previous page (mouse 0x72 left); Enter or Esc / right button close (Enter: result 1, other: 0).
Page change = sound stop, fade text out (`245b(1, ...)`), page-turn animation (`2399`), page +- 1, fade in. Exit: voice stop, DS:3D50 := 0, DS:2E16 restored, voice load, restore: `112a:0569(0xB)` or `1b34:1547`.
`112a:2184(page, last, colour)` draws one two-page spread: text of language-file table 2 entry `page` (`168f:0a97`, one entry = both pages: lines, 13 per page, the left page first at x 0x3A, y 0x30 + 10 line, the right page 0x73 to the right, **lines centred within a 0x6A pixel column**, clamped at x = 0), element 0x1E (the book), element 0x25 (the "next" corner) if page < last,
the page numbers "- 2n+1 -" and "- 2n+2 -" at y 0xB4 (colour 0x3A), text colour = argument. `245b` steps that colour 0x40, 0x42, 0x44, 0x46 (fade in, text colour sliding through four palette entries) or 0x48 .. 0x42 (out), one frame each. `2399(forward)`: element 0x1E then page-turn frames 0x26 .. 0x30 (forward) or 0x31 .. 0x27 (back), one frame each, a delay loop of 50 empty iterations (CPU dependent) between; sound stop before and after.
Identical: page 80/80, fade 80/80, turn 80/80, journal 40/40 (rounds x seeds see the result file).

## 112a:1e9e main menu (key D)
Four entries (rectangles DS:744: x 136..184, y 64 / 87 / 110 / 133, height 16, pitch 23) in the order **S (0x1F), L (0x26), T (0x14), X (0x2D)** (scan codes, AZERTY positions; pointer click = same key); highlight `112a:0475(sel)` = element 0xA (background) + element 0xB at (0x89, 0x41 + 0x17 sel). DS:6FC remembers the selection between visits.
Down / up arrows move the selection with wrap 0 <-> 3 and move the mouse pointer by the row distance; Enter opens the selected entry. Entries call (return value must be non-zero to close the menu):
S -> `112a:0cac` (**save game**: 10 slots, selection DS:560, file `ctu0.sav`, read only), L -> `112a:109f` (**load game**: same slots; strings "init.sav" / "ctu0.sav", read only), T -> `112a:17d6` (**options**: the four values DS:2E0E, 2E10, 2E12, 2E18, language DS:564, voice mode byte DS:568 cycling 0, 1, 2; read only; probably music and sample volume, text speed, language), X -> `1dbc:0174` (texts selected by the language DS:564 and a confirmation; probably the quit question: a guess).
Esc / right button: cancel. Exit: wait released, DS:6FC := selection, result = 2 - AX: `112a:0569(6)` if 0 else `1b34:1547`. Identical 40/40 per seed with the four sub-screens as stubs with scripted return values.
`112a:0569(n)` restore by depth: n in 4, 5, 6, 11: depth 1 -> reload, depth 2 -> copy the saved scene to the work screen; n = 7, 8, 9, 10 (highlight 0, 1, 2, 3): depth 3 -> copy, redraw the verb bar (`112a:04c7(6)`), highlight; depth 2 -> copy, highlight; otherwise nothing. 150/150 per seed.

## 112a:32e2 map (key M, gate `112a:37bf`)
Three tables copied from the data segment: 23 pointer positions DS:8F4 (x, y) indexed by the hero's scene (DS:2DF8 reduced by 30 until < 30; **indices 23..29 read on into the next table: harmless but real**), ten place rectangles DS:950 (x1, y1, x2, y2), ten destinations DS:9A0 (chapter, scene). Ten place names = language-file table 2 entries 0x28..0x31.
The pointer starts on the hero's place (**DS:5A14/5A16 are overwritten with it**); every frame: local x clamped to 0x41..0x10C, y to 0x42..0xBA; arrow keys move 8 pixels (clamped). Element 0x32 (the map), if Esc or right button: leave. For each place i (bit i of the story word DS:3B2A[DS:4266] must be set = unlocked) whose rectangle (strict) contains the pointer: the name is drawn above the pointer (`112a:31be`, colours 0x77 / 0x78, pushed left if it would pass x 0x11B), and a click or Enter writes the destination into **DS:2DF4 (next chapter) and DS:2DFA (next scene)** (the variables the tick compares with the current ones, Step 21), adding 6 to the chapter if DS:3B2A[DS:4268] == 1 or (scene - 1) x 30 if DS:3B2A[DS:426A] >= 2 (the three eras), and **scene 0x24 instead in one special case** (hero scene 7 or 8, DS:3B2A[426C] == 2, DS:3B2A[426E] == 0, place not 4, 6, 7). If no place is under the pointer, element 0x33 (the marker) is drawn at the pointer. Returns 1 always (the popup closes). Identical 150/150 per seed (special case forced in half the runs).

## comet (read after the fresh result)
The comet reference tree contains the screens only as header declarations (`comet_gui.h`: kGuiInventory, kGuiJournal, kGuiTownMap, kGuiMainMenu, kGuiOptionsMenu, kGuiSaveMenu, kGuiLoadMenu; the implementation file is not in `reference/comet-sev`): the screen list matches ours, so no behaviour could be compared except `inventory.cpp`:
`buildItems` agrees with `112a:2998` (flag >= 1, first = 0 if fewer than 5 else position - 5, DS:4210 request); the original loops over 255 flags (index 255 never listed), comet over the array size (not visible). Nothing else is claimed.

## Final results (3 seeds x 200 per routine, `re/emu_screens_result.txt`)
Every routine 200/200 identical on all three seeds, except the inventory: 189, 187 and 188 of 200 identical, 0 different, and 11, 13 and 12 runs where the original and the model both hit their limit (neither returned); those runs are counted as agreement of behaviour, not examined further: their cause (a script that never releases a key, or a real endless loop in the original) is not established.

## Not certain / not done
- The inventory runs that neither the original nor the model finished (about 6 %) were not analysed.
- The four sub-screens (save, load, options, the last entry) are read from their data use only and run as stubs; their roles are inferences.
- The voice path (`1f04:0204..0516`) and the sample leaves are stubs; the real text loader and width were verified in Step 27, here only stand-ins.
- Inputs were scripted, not read from a keyboard: ISR and mouse reader were verified in Step 30.
- Nothing seen in the running original. Ghidra names were set afterwards (17 functions, inferred_ prefix); the cursor hooks in module 2282 have no Ghidra function (ledger rows only).

## Correction (26 Nov 2026, Step 32)
The four main-menu sub-screens are no longer stand-ins: save (`112a:0cac`) is NOT read-only, it creates `CTUn.SAV` (3,966 bytes); the fourth entry is the 'RETURN TO DOS ?' confirmation. See `contracts/menus.md`. The voice, sound-stop and EMS leaves are run for real in `contracts/voice.md`; pacing in `contracts/pacing.md`.

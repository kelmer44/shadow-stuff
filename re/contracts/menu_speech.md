# Menu drawing, choice-menu input and the speech-text tick (Step 34, 28 Nov 2026)

Method: read from the disassembly, models in `tools/step34_menu_model.py`, the REAL routines in Unicorn (`tools/emu_step34_menu.py`, rig `tools/input_rig.py`) with the text chain (`1b34:0483`, `03c2`, `0563`, verified in Step 27) and the leaf drawing calls as stand-ins whose arguments are compared and whose results (and the measure routine's side effects on seven globals) are scripted and shared with the model; polling loops read scripted key values through code hooks. Compared after every run: whole data segment (0xF000) and the ordered log of outside calls. 3 seeds x 300 runs per routine (9 routines): **all identical** (`re/emu_step34_menu_result.txt`); 17 wrong models all caught (`re/emu_step34_mutation_result.txt`). The "menu drawing" left open in Step 33 is the **choice menu** (script command `35`), not the main-menu screens (those were run in Step 32).

## `1b34:0caf` frame housekeeping (called every tick by `168f:23cf` and by the clip player)
If DS:3D50 (text up) or byte DS:3D62: speech tick. If DS:3D54 (a choice menu is active): menu update.

## `1b34:0b52` speech-text tick
Speaker = actor record DS:60D4 (`18dd:00ac`). Position = (record +0x1E, +0x20) if +0x1E != -1, else (x, y - DS:5EF0 - 0x32). Unless DS:420E != 0: bubble frame `0563(x - half - pad, y - pad, x + half + pad, y + height)` (half = DS:5EEE, height = DS:5EF0, pad = DS:4600 = 4). Text: `03c2(DS:6086 far, x + 1, y, colour DS:60A6, mode 0)`. Then DS:60C4 (duration) is decremented and, when it is <= 0 (signed), by voice mode (byte DS:568):
- **0 text only:** DS:3D50 := DS:3D52 (more text follows); if so measure the next block (`0483(DS:5E54)`), else reset the text state (`077c`: DS:3D54 := 0, byte DS:3D62 := 0, DS:3D50 := 0).
- **1 text and voice:** same, but when no more text: if no voice piece is pending (DS:427E == 0 and byte DS:4626 == 0) reset; otherwise **keep the text alive**: DS:60C4 := 2, DS:3D50 := 1 (so text stays while the sample plays).
- **2 voice only:** as 1 but the "keep alive" step is absent (the text bubble is still drawn every tick while DS:3D50 is set).
Run against the model 900/900 (all three modes, all four duration cases, more-text both ways, DS:420E both ways).

## `1b34:078e` menu text drawing and `1b34:0966` menu update (script `35`)
Menu rows: DS:5E9A + 10 i = (voice entry word, text far pointer) for i < DS:5E66; drawn from (DS:5E58, DS:5E5A) downwards. Per row (voice modes 0 and 1): colour = cursor colour byte DS:2E70 (0x19 means "animated": 0x16 for unselected rows); the **selected** row (DS:3D56) uses an animated colour: DS:3D4C stepped by DS:3D4E between 0x16 and 0x19 (bounces) when the cursor colour is 0x19, else the colour itself if bit 0 of DS:3D48 is set, else 0x9F. For each row: measure the text, draw the bubble frame `0563(x - 4, y - 4, x + 2 half + 4, y + height)`, draw the text left-aligned (`03c2` mode 1, returns the next y) and store the row's **hit box** at DS:4368 + 10 i: (x - 4, y' - height - 4, x + 2 half + 4, y' + 3, i) where y' is the y returned by the text routine; then y' += DS:45FE (8) for the next row. Voice mode 2 calls `1f04:0579` instead (below).
`0966`: DS:60BC bit 0 = up (if the selection > 0), bit 1 = down (if selection < count - 1), bit 2 = clear the voice-menu memory DS:463C and wait; moving the selection waits for key release (`112a:0006`) and **moves the mouse pointer (DS:5A14/5A16) to the centre of the new row's box** (signed halves, truncating towards zero). When the pointer is active (byte DS:5DA8 == 1) and the selection did not change by keys, `1f95:000f` hit-tests the pointer against the boxes and sets the selection when it finds one. A changed selection resets the colour animation (DS:3D4C := 0x4F, DS:4282 := 0x14). Then draw (`078e`) and the accept routine.
`168f:1fc8` accept: Return (key 0x1C) or mouse left (DS:5A0C bit 1) with a valid selection: in **voice mode 1** say the choice (`18dd:1e18(0, entry word sign-extended, 0xFFFF)`) and while a sample plays tick the voice (`1f04:0516`); then DS:3D54 := 0 (menu over) and wait for the key and then the button to be released. (Selecting in other voice modes just clears the menu.) The chosen row index is the selection DS:3D56, which the script `35` jump reads next tick.

## `1f04:0579` voice-only menu drawing (voice mode 2)
No text: ten at most **lettered buttons**, one per choice, at x = 8, y = 0x10 + 16 i: filled rectangle (colour 0x54) 12 x 12, outline (the selected one in an **animated colour DS:463E** stepping by DS:4640 between 0x52 and 0x5E, others 0x58) and the letter `A`, `B`, ... (DS:4639) in font colour 0x5E. Row boxes DS:4368 as for the text menu. If DS:60B6 >= 0 (a pending first voice) it is played once and cleared; after drawing, when the selection changed (DS:463C) its voice entry is played (`1f04:0428`).

## Small leaves
- `1b34:0f1e`: while DS:3D40 != 0: one line of colour 7 from the hero's head (DS:2E54, DS:2E56 - 0x23, nudged one pixel by the facing DS:5E90) to (DS:5EEC, DS:6082) with +-1 random jitter on both ends (`2004:04e8`, an unread clipped line routine). Called at the end of the layer pass and by the actor drawing. Purpose inferred only (a pointing / targeting line).
- `1b34:10b9`: fill the work screen (0,0)-(320,199) with colour 0 (called by the frame flip).
- `1b34:15f4`: for exit-table rows (DS:3090, 8 bytes, count DS:2DFC) of type 3: rectangle outline (colour 0x78) and a line (colour 0x7F) along the bottom edge: a marker of the exits (caller `168f:23cf`).

## Comparison with comet (read afterwards)
`talktext.cpp updateText` agrees on position (+0x1E/+0x20 or x, y - height - 50), the bubble, the text colour, the duration decrement and the three voice rules (text only; text and voice keep-alive 2; voice only). Differences by reading: comet adds a `floppy` condition and a dialog update (`updateTextDialog`) that the original does not have in this routine; the choice menu (`dialog.cpp`) was not compared line by line. comet's `drawBeam` (ten random-colour segments) is not the original's `0f1e` (one colour-7 line): the two are different effects or comet's is a guess.

## Not certain
- The text chain was a stand-in here (verified separately in Step 27), so the pixels of a menu or a speech bubble were not checked end to end; positions and calls were.
- `2004:04e8` (line with clipping) and the meaning of DS:5EEC/6082 (a target point?) are unread. DS:3D40 was not traced back to its script writer.
- Nothing was seen in the running original.

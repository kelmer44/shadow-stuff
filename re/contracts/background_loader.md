# The background loader as a whole (Step 34, 28 Nov 2026)

`1b34:159a` `confirmed_load_background` (called by the scene start, the script command `3A` and the saved-game loader), run **end to end over the real scenes**: `tools/emu_step34_loader.py`, result `re/emu_step34_loader_result.txt`. Real inside the run: `159a`, `1547`, `1564`, the PAK loaders `2436:000c` and `1ecd:000a`, the file wrappers, the unpacker `23dc:0318`, the DOS memory routines, `2546:00f9`, `24cb:000e` (screen copies), `1b34:1504` (overlay bake, real drawing), `168f:077e`, `2004:01f9`, with an emulated INT 21h (`tools/emu_loader.py` Dos) over the original files. Nothing is stubbed.

## Steps (order as run)
1. `2546:00f9` clear the work screen.
2. `1547`: `2436:000c(name DS:4232 "D0n.PAK", entry DS:2E14, dest DS:5E82/5E84)`: the 64,000-byte RAW goes into the **background buffer** (entry 2 x pair).
3. `1564`: free the previous overlay block (DS:4212/4214) if any (`238f:0067`), load entry DS:2E14 + 1 (the paired VA2) with `1ecd:000a` into a new block; DS:4212/4214 := its far pointer.
4. copy background buffer -> work screen; `1b34:1504` draws element 0 of the overlay at (0,0) on the work screen (the foreground pieces that fill the RAW's colour-0 holes); copy work screen -> background buffer (the **baked** background).
5. If DS:2E22 != 0 ("black screen" flag set by command `25`): `2004:01f9` (below) on the background buffer.
6. If DS:3D30 == 0 (not inside a saved-game load): `168f:077e` builds the zone table.

## `2004:01f9` colour-15 gradient (`inferred_background_gradient_colour15`)
Scans the background buffer **backwards from offset 0xD6FF** in blocks of 640 bytes (two rows), 86 blocks (rows 172 down to about 0): the first block that holds a pixel of colour 0x0F and every block above it recolour their colour-0x0F pixels to dl, which starts at **0xFF** and drops by one per block down to 0xE0 (so a vertical gradient over palette indices 0xE0..0xFF); other pixels are untouched. Only the background buffer changes (the work screen keeps the plain baked picture until the next frame copies the buffer). Purpose inferred (a gradient sky / light for the black-screen state); the palette entries 0xE0..0xFF that give it meaning were not examined.

## `168f:077e` overlay-piece boxes (`inferred_build_overlay_boxes`)
For each command of element 0 of the overlay (8 bytes: type, count, index word, x, y): look up the record (`168f:055d(section = type, entry = index & 0x7FFF)`), take `half = byte[record - 2] / 2`; **pieces with half = 0 are dropped**; otherwise append 4 bytes to the table **DS:3544**: x1 = x/2 - half (type 0) or x/2 (other types), y_top = y - 4 * (((byte[record - 1] >> 4) & 3) + 1), x2 = x/2 + half, y_bottom = y (x in half-pixel units, bytes). DS:3542 := the number of kept pieces. **This is the table of blocking rectangles** that the walking code tests (`1cc6:04b7` `confirmed_collide_blocks`, found by a byte scan for DS:3544 / 3542; script commands `3C` and `44` add to and patch the same table): every foreground piece of a scene that has a non-zero width blocks walking, in addition to the boxes the scripts add. So the scene loader, not the scripts, creates most of the obstacles. Model `zone_table` in `emu_step34_loader.py`; compared on all 155 scenes (170 boxes in total with DS:3D30 == 0; DS:3542 is untouched when DS:3D30 != 0).

## Verified (155 scenes x 2 flag combinations = 310 runs, all identical)
- background buffer = RAW + element 0 drawn at (0,0) by our renderer (which matched the original on all 155 in Step 22), then the gradient model if DS:2E22 != 0;
- work screen = the baked picture (before the gradient);
- DS:4212/4214 point at the paired VA2; its bytes equal `tools/pakdec.py`'s entry **except** for the bitmap section when a mirrored run-coded bitmap was drawn (below);
- the old overlay block is freed; exactly one DOS block (the overlay) is live afterwards: no leak, the scratch blocks of `2436:000c` are freed;
- no data-segment byte outside the modelled words changes except the unpacker's working tables (DS:466C..4B27, 604 bytes that depend on the entry);
- zone table bytes and count equal the model; 3 wrong models (box x1 for non-type-0 pieces, gradient step, missing gradient) caught.

## Finding: a mirrored bitmap draw rewrites the loaded file
In 2 of the 310 runs (D07 pair 15) the overlay's bitmap records differ in memory from the file after the bake: drawing a run-coded bitmap with a mirror request **reverses the record in place and flips its flag**, so the picture is the same on later draws (a second bake leaves memory and screen unchanged) but the data in memory is permanently the mirrored form. This is the in-place reversal found in Step 19, now seen on a real scene. An engine that keeps the pristine bitmap and flips while drawing gives the same pictures.

## Not certain
- DOS memory is emulated (arena 0x8100..0x9F00): a real machine gives other segments; behaviour does not depend on them (checked by the loader tests of earlier steps).
- Failure paths (missing file, no memory) are not exercised here; the file-error hook was cleared.
- `168f:0cb3 / 0c0b` (patching the digits of the three file names) were replaced by writing the digit into the name string.
- Nothing was seen in the running original.

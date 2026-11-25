# VGA palette: loading, DAC programming, fades (read and run 24 Nov 2026)

Evidence: assembly of every routine below + `tools/emu_palette.py` (real routines in Unicorn with UC_HOOK_INSN hooks on OUT/IN, port sequences compared with Python models; 0 differences; a deliberately broken model fails 183 checks, so the test is sensitive). Not observed in DOSBox-X.

## Value conversion (answer: SHIFT, not mask)
`2546:01ad confirmed_set_dac_from_rgb8(far rgb8, start, count)`: `OUT 3C8 = start`, then for each colour three `OUT 3C9` of `byte >> 2` (two SHR). `1d54:0674 confirmed_set_palette(far p)` = that with start 0, count 256: the **only** routine the game uses to program the DAC (18 call sites; 18dd:0a12 calls 2546:01ad directly for 16-colour groups).
The .PAL files hold **8-bit values (0..255)**, the DAC keeps the top 6 bits. Display value for a 24-bit screen: `v6 = b >> 2; rgb = (v6 << 2) | (v6 >> 4)` (standard VGA expansion; the game never does this, it is the monitor). Raw `b` as RGB (what render_va2.py used before) is wrong by at most 3/255.

## Palette tables (DS offsets; each far pointer = off, seg at +2)
| var | meaning | set by |
|---|---|---|
| DS:5E76 | **source palette** (768 B, CTU.PAL first, RES.PAK #5) | 1062:05ef; main/1b34:0003 overwrite its *contents* on scene changes |
| DS:5E5E | **working palette** (768 B, alloc 168f:0ccd, initially a copy of the source) | faded/tinted copies are built here, then DAC-programmed |
| DS:5D96 | saved copy of CTU (768 B, alloc 1062:05ef) | restore point |
| DS:5D9A FLASHBAK.PAL (#6), DS:5D9E CDINTRO.PAL (#7), DS:5D92 PALI0.PAL (#8) | alternates | 1062:05ef |
DS:6096 = fade step (set to 10 by the puzzle, other writers not read); DS:6084 = pending fade request (1 fade in, 2 fade out; consumed by 1b34:0003, cleared by the fades); DS:3D2E = 1 after a fade out, 0 after a fade in (screen black / visible); DS:2E06 = current brightness level (0xFF default, set by 18dd:0154); DS:2E2C = current red level.

## Routines (all emu-compared unless noted)
| addr | name | what |
|---|---|---|
| 2073:000e | `confirmed_scale_palette(src, dst, level, count)` | `dst = (src*level)>>8` per byte (so level 255 gives 254, not 255; level 256 = copy) |
| 2073:0087 | `confirmed_wait_vretrace_2073` | IN 3DA: wait until bit 3 clear, then until set (second copy of 2546:00e0, only caller 18dd:0a12) |
| 18dd:0a12 | `confirmed_fade_palette_group(group, level)` | scale the 16 colours at `group*16` of source into working, wait retrace, program those 16 colours |
| 18dd:0942 | `confirmed_palette_fade_in` | black the DAC (level 0), copy work screen to video (24cb:000e), levels 0, step, ... <255, then 255; clears DS:6084, DS:3D2E |
| 18dd:0a75 | `confirmed_palette_fade_out` | levels 255 down by DS:6096 while >0, then 0; DS:6084=0, DS:3D2E=1 |
| 2004:0415 | `confirmed_palette_tint_red(src, dst, level 0..16)` | R = R + ((R+G+B+100)/4 - R)*level/16 (arithmetic shifts), G, B = x*(16-level)/16 |
| 1d54:0211 | `confirmed_set_red_palette(level)` | DS:2E2C = level, tint source into working, program (script op, comet o1_setRedPalette) |
| 1d54:01b4 | `confirmed_set_white_palette(level)` | b + ((256-b)/16)*level into working, program; at level 16 every multiple of 16 wraps to 0 (a quirk) |
| 18dd:1ef6 / 18dd:1f15 | `inferred_op_set_red/white_palette` | script wrappers (read one script value) |
**Fades have no retrace wait per step**: only 18dd:0a12 reads port 3DA; the full fades just write 768 DAC bytes per step (speed = CPU speed; a port must pace them itself).
**Dead code** (no caller by Ghidra xrefs and by scanning the image for far-call immediates; run once): 2546:0186 (6-bit table, AND 3F), 2546:01f5 (12-bit 0x0RGB words), 2546:01da (single colour; writes data to port **0x2C9**, a typo), 2073:0041 (REP OUTSB of a 6-bit table), 2073:0061 (>>2 in place). Perhaps left over from an earlier version when palettes were 6-bit.
Not read: 168f:1559 (scene change; applies DS:2E06 brightness through scale_palette + set_palette), 1dbc:08f6 (save-game load, same), 18dd:0154 and the scripts that set DS:6084/6096.

## Which palette for what
- **Almost everything uses CTU.PAL** (the default loaded at startup and put back by main/1b34:0003): the D0n RAW backgrounds of normal scenes, the A0n sprites, the puzzle, portraits. Rendered: F00 beach, I30 room, TRAIL00, MORT, LAB1, TATOU (Infogrames logo, white background = index 255 white), F00NIGHT, DECORLEC, I77 look right under CTU.PAL; the other three look wrong (`re/renders/raw_palette_sheet.png`, 10 scenes x 4 palettes).
- **FLASHBAK.PAL** (sepia): main swaps it in when chapter DS:2DF2 == 7 and scene DS:2DF8 == 1 (and DS:0566 == 0), back to CTU at (2, 0x16). Rendering the backgrounds with it gives a clean sepia (the flashback look; confirmed visually, not run).
- **PALI0.PAL / CDINTRO.PAL**: 1b34:0003 swaps PALI0 at (chapter 9, scene 0) (DS:0566 = 3) and CDINTRO at (9, 1) (DS:0566 = 2), CTU back at (5,0) and (0,0). D09 COTE3.RAW (lighthouse) looks like a photograph only under CDINTRO/PALI0, wrong under CTU: chapter 9 = the CD intro. D05 TATOU (logo) is fine with CTU, CDINTRO and PALI0 (differ in the stripes only). **Which of the two goes with which RAW inside chapter 9 is not established**; COTE3 looks best under PALI0 (clean blue sea), CDINTRO is close.
- **VA2 sprites carry no palette**: of 615 files, header section 3 is empty in all and section 2 (600..1000 bytes) is only 768 bytes in 6 files by chance; sprites are pure indices into whatever palette is active. No PAK holds .PAL files except RES.PAK (the "4 .PAL" in A/D PAKs from the first count were these four); 155 D*.PAK entries are the 64,000-byte RAW screens.
- RAW format: 64,000 bytes, row-major 320x200 palette indices, drawn by copying to the work screen (24cb:000e) (confirmed by the rendered pictures; the loader/caller of each RAW not read).
Comparison with comet (after the fresh result): comet-sev keeps `_gamePalette`/`_screenPalette` with `buildPalette` (brightness), `buildRedPalette`, `setWhitePalette`, fade in/out opcodes: same set of operations as found here (red, white/flash, brightness level, fade step); its screen code is not in reference/ so the arithmetic (>>2, (b*level)>>8, the red formula, the wrap quirk) could not be compared.

**Correction 24 Nov 2026 (Step 24):** `DS:6084` / `DS:6096` ARE written by script opcodes 0x5D (fade in, 1 byte = step) and 0x5E (fade out, 1 byte = step) at `18dd:0afc` / `18dd:0b3b`; opcode 0x5F (`18dd:0b10`, group + level) calls `18dd:0a12`. See contracts/scene_loader.md (correction) and COMET_COMPARISON.md. The "fades never start" remark above is withdrawn. Comparison with comet is now done: re/COMET_COMPARISON.md (palette rows).

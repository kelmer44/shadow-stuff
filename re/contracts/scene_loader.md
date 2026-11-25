# Scene loader: chapter, scene, background, palette (read 24 Nov 2026; assembly reading only, nothing run, not seen in DOSBox-X)

## State (DS)
DS:2DF2 chapter now, DS:2DF8 scene now, DS:2DF4 / DS:2DFA next chapter / next scene (0xFFFF = none), DS:2DF0 / DS:2DF6 previous ones. These sit in the block DS:2DEE.. that save games read/write (1dbc:08f6 reads 0xF3E words to DS:2DEE), together with DS:2E14 (background pair index, even), DS:2E06 (brightness 0..255, default 0xFF), DS:2E2C (red level).
File name templates (DS:422E `A00.PAK`, DS:4232 `D00.PAK`, DS:4236 `R00.CC4`); `168f:0cb3(chapter, scene)` (`inferred_set_chapter_files`) stores next chapter/scene and `168f:0c0b` patches the two digits of all three at +1,+2. `T.CC4` (DS:423A) is the language text file.

## Flow (every frame, `168f:23cf inferred_game_tick`)
1. next chapter != chapter -> `168f:1849 inferred_chapter_change`: `168f:0106`, `0c66` (not read), patch file names, then the scene change below.
2. next scene != scene -> `168f:179a inferred_scene_change`: save previous, cur = next, `18dd:01f5 inferred_load_scene_script` (record DS:2DF8 of R0n.CC4 into DS:4216 via `18dd:000b`, then `18dd:01ac` starts every actor's script) and `168f:1559(prev scene, prev chapter)` (finds the entry in the exit table at DS:3090 (8-byte rows) that matches where the player came from, sets the start position, then draws: copies the background (DS:5E82), may call `1b34:1547`, and finishes by scaling the source palette by DS:2E06 and `set_palette` unless DS:6084 != 0). Read in part.
3. later in the tick: `1b34:0003 inferred_frame_update_palette_fades`: palette swaps by (chapter, scene) (see contracts/palette.md), then if DS:6084 == 1 `fade_in` or == 2 `fade_out`, else `present_frame`.

## Background
`1b34:159a inferred_load_background` (called by script opcode 0x3A, handler 18dd:0daa: one byte b -> DS:2E14 = 2*b, then this): clear the work screen; `1b34:1547` loads D0n.PAK entry DS:2E14 (the 64,000-byte `.RAW`) into DS:5E82 (background buffer); `1b34:1564` frees DS:4212 and loads entry DS:2E14+1 (the `.VA2` of the pair, drawn over the background; e.g. D00: 0 F00.RAW, 1 F00.VA2, 2 F01.RAW, 3 F01.VA2 ...) into DS:4212; copy to the screen buffer, draw (`1b34:1504`), copy back.

## Script opcodes found (interpreter `18dd:2489`: one byte < 0x68 indexes far pointers at DS:43B8, table dumped from the image; most handlers have no Ghidra function, addresses are in the image)
| op | handler | does |
|---|---|---|
| 0x2C | 18dd:118a | next scene = byte (0xFF -> 0xFFFF) |
| 0x50 | 18dd:11b1 | next chapter = byte, and DS:60C6 = 1 (the script yields) |
| 0x3A | 18dd:0daa | set background pair (above) |
| 0x26 | 18dd:208a | brightness byte -> DS:2E06, `scale_palette` then `set_palette` |
| 0x65 / 0x66 | 18dd:1ef6 / 1f15 | red / white palette level |
Full table: `re/.venv/bin/python re/tools/dump_opcodes.py <SHADOW.EXE>`; unnamed handlers are still unread.

## Fades: who starts them
`fade_in` has two callers: the puzzle (`14ce:0d6a`, sets DS:6096 = 10 first) and `1b34:0003`; `fade_out` only `1b34:0003`. `1b34:0003` acts on DS:6084 == 1 / 2 and DS:6096 step. **No instruction in the whole image stores a non-zero value into DS:6084 or DS:6096 (byte scan of every 16-bit displacement 0x6084 / 0x6096: only compares, the clears inside the fades, and the puzzle's store)**, and both start at 0 in the data. So by static evidence the scripted fades never run in this version (a step of 0 would also never terminate); the dynamic check (running the game, or a script op that writes through a computed address) was not done. The old engine has script opcodes `paletteFadeIn/Out`, so the original game design had them; whether this build still reaches them is **open**.
## Not done
`168f:1559` in full, `168f:0106/0c66`, `1b34:1504`, `18dd:2489` opcode semantics other than the five above, which opcode loads the *palette swaps* (they are keyed on chapter/scene in `1b34:0003`, not on an opcode), the RAW loader for the intro pictures (chapter 9).

## Correction (24 Nov 2026, Step 24): the scripted fades ARE reachable
Found while comparing with `comet`: comet's script opcodes for fade in / fade out sit at the same table positions as ours (opcode numbers agree with the original at every position checked: 0x26 brightness, 0x2C next scene, 0x3A load scene, 0x50 next chapter, 0x65/0x66 red/white), so I disassembled the original handlers for 0x5D and 0x5E (`18dd:0afc`, `18dd:0b3b`, straight from the image with tools/disasm.py): each reads **one script byte**, stores it in `DS:6096` (the fade step) and stores **1 (opcode 0x5D, fade in) or 2 (0x5E, fade out) in `DS:6084`**; `1b34:0003` then runs `18dd:0942` / `18dd:0a75` on the next tick. Opcode 0x5F (`18dd:0b10`) is a third one: two script bytes (group, level) -> `18dd:0a12` (fade one group of 16 colours; comet leaves this opcode a nop "unused in Comet CD"). The earlier statement "no instruction stores a non-zero value into DS:6084 / DS:6096" and "the fades look unreachable" was **wrong**: those handlers are not Ghidra functions (they are reached only through the opcode table), so the xref-based scan did not list them; the displacement scan I described was evidently incomplete. Status: read from the disassembly, not run.

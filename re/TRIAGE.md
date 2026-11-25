# File triage (24 November 2026)

Method: `re/tools/triage.py`; outputs in `re/triage/`. Layouts were checked against what the reference
engine assumes (`reference/comet-sev/resourcemgr.cpp`); this is a consistency check, not yet proof of
decoded content.

## Releases found
| Folder | What it is | Executable |
|---|---|---|
| `ags/SHADOWCD` | CD release, files dated 1993-94, `SHADOW.EXE` 25 May 1994. Also the *Lovecraft Museum* game (`MUSEUM.EXE`, `MUSEE/`), `INSTALL.EXE`, an "In the Dark 2" demo (`DEMO/INDARK2/AITD2.EXE`) and a Windows `OUTLINE/` set. | Plain MZ, **not packed** |
| `ags/SHADOW` | Spanish floppy-style install (installed to disk), files Feb 1993-Feb 1994. | `SHADOW.COM` (139 B) execs `TATOU.COM` (3.6 KB, holds a file table naming `Info.cc1`, `Config.tat`) which loads `INFO.CC1`/`CTUS.CC1`: packed, **not yet analysed** |

None of the `R00.CC4`/`S.CC4` hashes of either folder appears in the reference engine's detection table.

## Containers (all consistent with the comet layouts)
- **`.PAK`**: dword table at 4*(i+1); entry = `u32 ?, u32 discSize, u32 unpackedSize, u8 type, u8 flags, u16 nameLen, name`.
  All 21 floppy and 23 CD PAK files fit, every entry named, none out of bounds. Types seen: 0 (stored) and
  1 (implode). No other type appears.
- **`.CC4`**: plain dword offset table, monotonic. CD `R00`-`R09` (84, 115, 26, 1, 50, 6, 23, 5, 4, 10 entries).
  Language files: CD has `D/E/I/S/T.CC4`, 11 entries each, 128-153 KB. Floppy has one `S.CC4` with 8
  entries (older layout, 180 KB).
- **`.NAR`** (CD only, `D00`-`D07`, 145 KB to 47 MB): offset tables; `D03` and `D07` start with a header word (8 / 0),
  so the NAR reader must skip zero words as the reference loader does. Content not decoded.
- Differences CD vs floppy: CD adds `A09`, `D09`, `R09`, `SMP.PAK` 1.8 MB (floppy 0.5 MB), bigger `MUS.PAK`/`RES.PAK`; shared
  entries differ only slightly in size, so the CD data is a later revision of the same game.

## SHADOW.EXE (CD)
- MZ, entry 0000:0000, stack 1dfd:0458, 1,661 relocations, 111 distinct segment values referenced.
  Borland Turbo C 1988 runtime. Same for `MUSEUM.EXE` (1,560 relocations, 109 segments): same engine.
- Interrupt anchors (byte-scan upper bounds, may include data): `int 21h` x78, `int 10h` x11, `int 33h` x3,
  `int 67h` x5 (EMS), `int 1ah` x2, `int 16h` x1, `int 2fh` x2. VGA mode 13h set at image+0x154de.
- DOS calls with an immediate AH: open `3d` x2, close `3e`, read `3f` x3, write `40` x5, create `3c`, delete `41`, memory
  `48/49/4a`, `4d` (child return code), `3b` chdir, `19/0e` drive, `2c` time. No immediate `4b` (exec) or `42` (lseek) was
  found, so those are called with AH set some other way (e.g. through the C runtime); the driver names suggest
  exec, but that is an inference.
- Strings: `C:\INFOGRAM\SHADOW.CD\SHADO_CD.CFG`, `RES.PAK`, `INIT.SAV`, `ctu0.sav`, `A0x.PAK`, `D0x.PAK`/`D0x.NAR`,
  `R00.CC4`, `MUS.PAK`, `SMP.PAK`, and drivers `drv_bz/ss/sb/sbd.com`, `adlibm.com`. Sound goes through
  external TSR drivers.

## PAK decompression test (24 Nov, `tools/pakdec.py`)
Fresh decoder written from the public description of PKWARE *implode* (ZIP method 6), not from `comet`.
- Entry data starts at `off + 16 + nameLen` (nameLen is **20 in all 1,658 entries**, field starts with `49 14`, then an
  8.3-style name and 8 bytes not yet understood; first header u32 is 0 except one entry with 4).
- `flags` byte: `0` (1,415 entries) = 2 trees (64-symbol length tree first, then distance tree), 4K window (6 low distance
  bits), min match 2; `6` (40 entries) = 3 trees (256-symbol literal tree first), 8K window (7 bits), min match 3.
  So **bit 2 = literal tree, bit 1 = 8K window**, as in ZIP. Verified by the symbol count of the first stored tree.
- The window starts **zero-filled**: 604 (CD) / 572 (floppy) entries have matches that reach before the first output byte.
- Result: **all 778 compressed CD entries and all 677 floppy entries decode to exactly the header size, and the stream is
  consumed to exactly `discSize` (0 bytes left over in all 1,455)**. Type-0 entries: `discSize == unpackedSize` (106 CD, 97 floppy).
- Sanity of content: decoded `STUBBS0.VA2` starts with a plausible ascending offset table (`10 00 00 00, 30 04 00 00, ...`), which also
  supports the zero-filled window (bytes 1-3 come from a match into the pre-window).
- Agreement with `comet` (`unpack.cpp`, read after the fresh result): same flag bits, bit order, tree order, length escape (63 + 8 bits),
  distance layout, min match, zero-initialised window. Not run: its tree-building code (gunzip-derived) was not executed against the
  files, so identical code assignment is assumed from the identical conventions, not measured.
- Possible `comet` hazard checked and **not triggered by this data**: it copies a match to its end even past the declared size; no
  real entry's last match overshoots (0 of 1,455).
- File types in the archives (by extension in the name field): `.VA2` 1,204 (animations), `.RAW` 301 (images, 64,000 bytes = 320x200),
  `.VOC` 124 (sound), `.ADD` 22, `.PAL` 4, `.PFN` 1, `.TEK` 1, `.$$$` 1. Not yet decoded.
- **Compared with the game's own decoder (24 Nov, `tools/emu_implode.py`, result in `re/emu_implode_result.txt`):** the routine at
  `23dc:0318` (tree builder `23dc:002d`, symbol decoder `23dc:02af`; contracts in `re/contracts/`) was run in Unicorn from the
  MZ image (loaded at paragraph 0x1000 with relocations applied) on every type-1 entry: **778/778 CD and 677/677 floppy outputs
  identical to `pakdec.py`**, max 5.09 million instructions per entry. Status `emu-compared`.
- Limits: it says nothing about what the decoded files mean, and the routine was not observed in the running original (DOSBox-X). It does
  not run off the end of a stream that overshoots its declared size (real data never does), which the original would.

## PAK loaders read (24 Nov): `1ecd:000a` and `2436:000c`
Contracts: `re/contracts/1ecd_000a.md`, `2436_000c.md`, `2315_wrappers.md`. Layout recovered from the code:
entry table at `(index+1)*4`; entry = `u32 X`, [`X-4` extension bytes if `X != 0`], `u32 discSize, u32 unpackedSize, u8 type, u8 flags, u16 nameLen`, name, data.
- `X` is the **length of an optional extension block** (0 in 1,657 of 1,658 entries; 4 in floppy `RES.PAK` #0, a 93,167-byte bundle `TMP3.$$$` whose
  data starts with an offset table of 10 dwords; the CD splits that content into 10 entries). With `X != 0` the loader turns CC4-style offset tables
  (count = first dword / 4) into far pointers `buf + offset`.
- Memory: grabs the largest free DOS block (needs `unpacked + 0x10CC`), type 1 compressed data is read to `buf + unpacked + 0x12C - disc`, scratch
  for the decoder at `buf + unpacked + 0x12C`, then the block is shrunk to the unpacked size. Only types 0 and 1 are handled.
- **Emulated check (`tools/emu_loader.py`, result in `re/emu_loader_result.txt`):** the loader run in Unicorn with an emulated `int 21h`
  (open/read/seek/close/alloc/free/resize): **884/884 CD and 774/774 floppy entries pass** (decoded contents equal `pakdec.py`, decoder called with
  the predicted src/dst/scratch/size/flags, block resized to the unpacked size). The floppy pass ran before the pointer-fix-up check existed; that entry
  (RES.PAK #0) was verified separately: first 7 table entries become exact `buf + offset` far pointers, the 3 filler dwords are converted too (16-bit segment
  arithmetic wraps at 1 MB), data after the table unchanged.
- Limits: not observed in DOSBox-X; failure paths other than "block too small" are not exercised (an open failure appears to fall into the fix-up with
  uninitialised variables; the disc handler `1dbc:0490`, installed by `1062:05ef` at `DS:59F8`, was not read). `2436:000c` was read, not emulated.

## Who calls the loaders (24 Nov, call-site scan + `1062:05ef`, `1062:09d4`)
Every loader call traces upward to `main` (`1062:09d4`, called from the C startup at `1000:0000`). Call sites (name far ptr, index, destination):
| caller | loader | file | index | notes |
|---|---|---|---|---|
| 1062:05ef (10 calls) | 1ecd:000a | `RES.PAK` (via DS:422A) | 0,1,2,4,5,6,7,8,9,3 | resident resources, see contracts/1062_05ef.md |
| 14ce:0524 | 1ecd:000a | `A07.PAK` | 0x18 | (unread caller) |
| 14ce:0524 | 2436:000c | `SMP.PAK` | 0x4B | into shared buffer far ptr DS:5E7E |
| 14ce:0ab7 / 14ce:0d6a | 1ecd:000a | `A05.PAK` / `a05.pak` | 0x12 / 0x13 | |
| 18dd:0737, 18dd:07c9, 1b34:1143 | 2436:000c | `SMP.PAK` | local variables | samples into DS:5E7E |
| 1b34:1564 / 1b34:1547 | 1ecd:000a / 2436:000c | `D00.PAK` (DS:4232, digits patched) | DS:2E14 + 1 | current chapter's file |
| 1d54:006e | 2436:000c | `MUS.PAK` (DS:423E) | parameter | music, dest DS:421E |
| 168f:0410 | 1ecd:000a (3 calls) | caller-supplied | caller-supplied | generic wrapper with a retry path |
The CD `RES.PAK` entries are: 0 CTU.PFN, 1 BULLE.VA2, 2 MARCHE0.VA2, 3 ICONE.VA2, 4 OBJECTS.VA2, 5 CTU.PAL, 6 FLASHBAK.PAL, 7 CDINTRO.PAL, 8 PALI0.PAL, 9 CURSOR.VA2.
The floppy bundle (`TMP3.$$$`) holds the first seven in the same order: sizes 1,120 / 966 / 22,037 (identical to CD), 51,197 / 16,271 (different from CD's 56,808 / 15,759),
768, 768 (two palettes). The CD adds CDINTRO.PAL, PALI0.PAL, CURSOR.VA2.
Limits: all of this comes from reading code and call sites; `14ce:0524` (which makes several of these calls) failed to decompile and is unread.

## Animation (.VA2) format, read from the renderer (24 Nov, `tools/va2.py`, contracts/207c_drawing.md)
The `.VA2` files (1,204 PAK entries) are **vector sprites**: elements made of commands (nested element, bitmap, filled polygon, rectangle, polyline, pixels).
The format was read from the draw routine `207c:0483` and its shape handlers, then checked against the data: **every element of all 615 CD and 589 floppy VA2 files parses
to exactly its slot boundary (10,110 and 9,459 elements, 100%)**. Quirks found by the check: a 2-byte tail word after each element (absent on the last), and
element flags that are 0 in all the data (mirroring is done at draw time: the caller's frame bits 0x8000/0x2000 negate x/y of every point before the position is added; verified by running, contracts/207c_drawing.md "Flip flags"). Command types present: 0, 1, 2 (once), 4, 5, 6, 7, 10; the code also handles 3, 8, 9.
Bitmaps (24 Nov, `tools/va2bitmaps.py`, contracts/rasterisers.md): section 1 holds bitmaps. Type 1 commands use a **run-coded** format (width in 16-pixel units, height, rows of skip/run
records, a flags word before each record); verified on all 406 CD files that use type 1 (5,424 records, each ending exactly where the next begins). The 57 files that use type 10 use a **different
encoding** (routine `210c:0678`, unread); 152 files use neither. Type 10 bitmaps: a delta-coded scanline format read from `210c:0678` and verified (763 of 763 records, 2,680 random streams; contracts/210c_type10.md). Not done: the animation tables (sections 2 and 3), palette use per sprite.

## Open questions (next)
1. Segment map of `SHADOW.EXE` (which segments are code vs data): to be answered once the program is in Ghidra.
2. Floppy executable: unpack `TATOU.COM` / `INFO.CC1` (optional, for version differences).
3. ~~Does comet's implode decoder reproduce all type-1 entries?~~ Done 24 Nov: a fresh decoder reproduces all 1,455
   (see above). Still open: find the game's own decoder in `SHADOW.EXE` and compare it with ours (Unicorn).
4. The 8 unknown bytes at the end of each 20-byte name field, and the one entry whose first header dword is 4.

## Palette (24 Nov 2026, Step 20)
DAC writer 2546:01ad (byte >> 2 into ports 3C8/3C9), only setter 1d54:0674; palette tables DS:5E76 (source), 5E5E (working), 5D96 (saved CTU), 5D9A/5D9E/5D92 (FLASHBAK/CDINTRO/PALI0); fades 18dd:0942/0a75/0a12, tints 2004:0415/1d54:0211/1d54:01b4; all run in Unicorn with OUT/IN hooks (tools/emu_palette.py, 0 differences). Five dead DAC routines. VA2 sprites have no palette; only RES.PAK holds .PAL files (the earlier count of 4 in A/D PAKs was wrong: they are RES.PAK's). Renderer: tools/render_scene.py. Details: contracts/palette.md. Open: which chapter-9 RAW uses CDINTRO vs PALI0; callers of the fade requests (DS:6084 writers); the per-scene brightness DS:2E06.

## Scene loader (24 Nov 2026, Step 21)
Tick 168f:23cf -> chapter change 168f:1849 / scene change 168f:179a -> script record 18dd:01f5, exits and drawing 168f:1559; backgrounds 1b34:159a (D0n.PAK entry DS:2E14 = RAW, +1 = VA2 overlay). Script interpreter 18dd:2489 with a 0x68-entry handler table at DS:43B8; ops 0x2C next scene, 0x50 next chapter, 0x3A background, 0x26 brightness, 0x65/0x66 red/white. DS:6084/6096 (fade request, step) have no storing instruction anywhere in the image: scripted fades look unreachable (open, dynamic check needed). Details: contracts/scene_loader.md.

## Scene layers (24 Nov 2026, Step 22)
D0n.PAK entries come in pairs (even index = 64,000-byte `.RAW`, odd = `.VA2`). The VA2's element 0 is the **overlay**: commands (type 0 nested element, 3 of 180 are type 1 bitmaps; one point each = the anchor; 155 pairs, 69 with an empty element 0) drawn at (0,0) over the RAW at load (`1b34:1504`), result kept in DS:5E82. Per frame: `2004:0126` copy DS:5E82 -> work screen, `168f:0939` seed the depth list (key = low byte of the anchor y, value 0x10), `168f:08c6` insert actors (key = y, value n), `1b34:13e5` draw in list order (actors by `1b34:0f9c`, pieces from element 0). `.ADD`/`.AD` files are in MUS.PAK only (AdLib music). Pak-name caution: `render_va2.load_entry` cuts names at 10 characters (`STRAIL07.RAW` -> `STRAIL07.R`); use `name[2:].split(b'\0')[0]`. Verified: `tools/emu_scene.py` (155 scenes, 0 mismatches), contract `contracts/scene_layers.md`.


**VA2 sections 2 and 3 (Step 23):** section 2 = animation table (3,229 animations / 23,108 records in the 615 CD files, all exact-fit; parser tools/va2anim.py; record = frame, mode<<14|param, dx, dy; modes: 22,940 plain, 23 morph, 145 scaled, 0 rotated). Section 3 is empty in all 615 CD and 589 floppy files. The per-element 2-byte tail word is still unexplained (the animation entries have one too, 0 in all but one case where it is 0xFF).

## Sound and music (24 Nov 2026, Step 25, contracts/sound.md)
| item | result |
|---|---|
| INT F0h | `ADLIBM.COM` (music, signature `IFGM ADLIB` at vector F0h). Wrappers in module 234f (7), music control in 1d54, unload in 2307:0002. Table of 14 handlers (AH even, 0x00..0x1A) read from the file |
| INT F1h | sample drivers (`DRV_*.COM`, same 9-entry table: attach 0, unload 2, detach 4, play 6, stop 8, option 0Ah, status 0Eh). Wrappers in module 1fb1 (`1fb1:0036/0052/006e/007c/00b5`, detect `1fb1:0000`) |
| tick | `234f:0108` = `xor ax,ax; int F0h` is added to the 6-slot hook list of the INT 08h ISR (`236a:00DE`), PIT divisor `DS:59AA` = 0x4DAE = 60.0011 Hz |
| `MUS.PAK` | CD 15 / floppy 7 / museum 2 entries, `ADLM` songs; 195 tracks parse exactly (bank and tracks fill the file); ops 0-5 only |
| `SMP.PAK` | CD 94, floppy 30, museum 1: all single-block 8-bit Creative Voice; longest 63,685 bytes |
| `SHADO_CD.CFG` | existence test only (`1062:01c2`); contents are for something outside the exe. `MUS0.SAV` / `INIT.SAV` are save-game images, not sound |
| finding | voices 6-8 of melodic songs silent through the game's call sequence (AH=6 then AH=4 clears the melodic flag); unconfirmed in the original |



## Scene scripts (25 Nov 2026, Step 26, contracts/scripts.md)
`R00..R09.CC4` entries (84/115/26/1/50/6/23/5/4/10) are **per-scene script records**: u16 offset table (first word/2 = script count) + scripts; loaded by `18dd:01f5` into DS:4216 (max 3000 bytes). Interpreter `18dd:2489` (table DS:43B8, 104 slots), parser `tools/script_parse.py`, check `tools/script_check.py` (`re/script_check_result.txt`): 324 records, **1,835 of 1,835 scripts exact, all end with op 0x02, 6,895 of 6,895 jump targets on instruction starts; Museum 94/94**. `tools/emu_script.py`: the real handlers match the model on 2,653/2,653 random programs (347 skipped, reasons counted). Handlers `18dd:xxxx` are mostly not Ghidra functions; names are in the ledger where functions exist (inferred_op_XX_*), the full address table is in the contract. Language files: **decoded in Step 27** (contracts/text.md, `tools/text_cc4.py`); open: the click flags DS:60E2/60E4, the unused-in-data handlers.

## Text, font and speech drawing (25 Nov, Step 27; contract `contracts/text.md`)
- `.CC4` language files (`D E I S T`; letter patched from DS:6F3[DS:564], T = French): table of tables, each table = string offsets + sentinel + text obfuscated with `byte - 0x54*(rel+j+1)`; strings are `*` + NUL-terminated lines (max 3 per bubble, no word wrap, no control codes). Loader `168f:0a97` run in Unicorn over **15,181 of 15,181** strings of both installs = `tools/text_cc4.py` (`re/emu_textload_result.txt`). Stale junk tail entries exist (I/S table 8, D table 4 header gap, floppy tables 3/5/7).
- Font `CTU.PFN` (RES.PAK #0, floppy identical): 74x9 bit strip + big-endian table (4-bit width, 12-bit bit offset). `2529:0014` draw, `2529:018e` width, `1b34:03c2` block (centre/left, 3 lines, pitch DS:45FE = 8), `1b34:0483` measure/duration, `1b34:0563` speech frame (BULLE.VA2 tiles): all `emu-compared` (`tools/emu_text.py`, `re/emu_text_result.txt`; whole 64 KB screen, thousands of random cases + two mutated fonts; the drawing has **no clipping**). Pictures: `tools/render_text.py` (re/renders/text, ignored).
- Comet: text decoding, width, drawText, drawText3 and setText agree on all real strings (`tools/comet_text_compare.py`, `re/comet_text_compare_result.txt`).

## Actors, walking, collisions, click flags (25 Nov, Step 28; contract `contracts/actors.md`)
- Record layout (11 x 0x34 at DS:2E54): +0 x, +2 y, +4 mode (0 stand / 4 walk), +6 restart/scripted flag, +8 direction (1 N 2 E 3 S 4 W), +0xB sprite kind, +0xC anim, +0xE frame, +0x10 step counter, +0x12 count, +0x14 hold, +0x15/+0x16 box half-width/height, +0x17/+0x18 last collision class/index (8 = collisions off), +0x1A in use, +0x22 walk flags, +0x24/+0x26 target, +0x28/+0x2A saved target, +0x2C.. clip.
- Tick: `2100` input, scripts, `1438` (`120d` per actor, `12f1` for record 10 = talk portrait), `1e9e` (`19d5` step, `1de3` arrival/detour), draw. Walk = `1cc6:0250`; collisions `1cc6:06d0` (033e edges, 05eb exits, 04b7 rects, 03f4 actors); floor table `2004:047e` (quirk: floor[318] = x1 low byte when the polyline ends vertically, 11 of 257 areas).
- Tests: `tools/emu_actor.py` (6000/6000 whole-segment, `re/emu_actor_result.txt`), `tools/emu_actor_mutate.py`, `tools/render_walk.py` (75/75 ticks real vs model); comet comparison `re/comet_actor_compare_result.txt` (one measured difference: the floor-line quirk).

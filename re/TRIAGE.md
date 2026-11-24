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

## Open questions (next)
1. Segment map of `SHADOW.EXE` (which segments are code vs data): to be answered once the program is in Ghidra.
2. Floppy executable: unpack `TATOU.COM` / `INFO.CC1` (optional, for version differences).
3. ~~Does comet's implode decoder reproduce all type-1 entries?~~ Done 24 Nov: a fresh decoder reproduces all 1,455
   (see above). Still open: find the game's own decoder in `SHADOW.EXE` and compare it with ours (Unicorn).
4. The 8 unknown bytes at the end of each 20-byte name field, and the one entry whose first header dword is 4.

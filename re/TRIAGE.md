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

## Open questions (next)
1. Segment map of `SHADOW.EXE` (which segments are code vs data): to be answered once the program is in Ghidra.
2. Floppy executable: unpack `TATOU.COM` / `INFO.CC1` (optional, for version differences).
3. Does `comet`'s implode decoder reproduce all type-1 entries? Needs a decompression pass over every PAK
   (compare unpacked sizes with headers).

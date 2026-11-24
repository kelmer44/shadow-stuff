# Function-by-function analysis of SHADOW.EXE (started 24 November 2026)

Target: `SHADOWCD/SHADOW.EXE`, MS-DOS MZ, real mode, Turbo C 1988 runtime, 134,812 bytes
(image 127,644, 1,661 relocations, entry 0000:0000, no overlay). SHA-256 in `HASHES.txt`.
Findings so far: [TRIAGE.md](TRIAGE.md). Raw tool output: `triage/`.

## Files
- `ledger.json`: one row per function (to be generated once the Ghidra program exists). Hand-edited
  fields: `name`, `status`, `engine`, `notes`. Key = Ghidra `seg:off` for the recorded load base.
- `contracts/<seg_off>.md`: one note per function. `STRUCTS.md`: recovered layouts with a confidence
  marker per field. `SUBSYSTEMS.md`: plain-language map of how subsystems interact.
- `tools/triage.py`: container and MZ triage. `export/` (ignored): decompiled `.c`, `.asm`, `.xrefs`.

## Status ladder (a function only advances with evidence)
`untouched` -> `decompiled` -> `understood` (contract written) -> `ported` / `compared-with-comet`
-> `emu-compared` (original machine code vs port on matched inputs, Unicorn 16-bit) ->
`original-compared` (observed in the running original under DOSBox-X). Runtime/CRT functions: `replaced`.
Extra status for this project: `comet-agrees` / `comet-differs` recorded in `notes` when the sev- code is
compared after the fresh read.

## 16-bit specifics
- Turbo C large/medium model: each object module has its own code segment, so **distinct code
  segments approximate source modules**: use them as clusters.
- Far calls and far pointers: record segment and offset in prototypes; data segment values come
  from relocations. Compiler runtime (`Turbo-C` string at image+0x17c44) is `replaced`.
- Anchors replacing Windows imports: DOS `int 21h` (file I/O, memory), `int 10h` (VGA mode 13h),
  `int 33h` mouse, `int 67h` EMS, timer hook, and the external sound drivers (`DRV_*.COM`,
  `ADLIBM.COM`, started with DOS exec).

## Session protocol
1. Read this file, `STRUCTS.md`, and the ledger rows and contracts of the cluster and its callees.
2. Work bottom-up inside a cluster. Name functions in Ghidra with `inferred_`/`confirmed_` prefixes only
   when the evidence supports it.
3. Write the contract before porting. Unknown stays `unknown`.
4. Compare against `reference/comet-sev` only after the fresh result; record the verdict.
5. Validate externally (Unicorn / DOSBox-X). Record the result and its limits.

## Ghidra program and ledger (24 November 2026)
- Program `SHADOW.EXE` loaded by the MZ loader, language x86:LE:16:Real Mode, **load base segment 1000**.
  111 code blocks `CODE_0..CODE_110` (one per relocation segment) and segment `27c4` = DGROUP (data, strings).
- 556 functions found, in 105 of the 111 code segments. Exported by `tools/export_ghidra.py` into `export/`
  (ignored); the ledger is built by `tools/build_ledger.py` (preserves hand-edited fields).
- **Addresses are aliased in real mode.** Ghidra lists functions at their segment's `seg:off` but writes call
  operands as other aliases of the same physical address (`2000:3957` == `238f:0067`). Always compare **linear
  addresses** (`seg*16+off`). With that, 1,514 call edges resolve with 0 unresolved, 9 indirect calls.
- Ledger depth: 210 leaves, max depth 16 (cycles broken). Software interrupts per function are recorded in `ints`:
  DOS `21h` (48 sites), `F0h`/`F1h` (8 each, non-DOS, probably the sound driver API: unconfirmed), EMS `67h`
  (5, module 2238), multiplex `2fh` (2, module 2216), mouse `33h` (1, 223e:0334), video `10h` (2, module 2546),
  `11h`, `1ah`.
- **Ghidra anomalies to repair before decompiling those:** functions that swallow following code
  (`spills_into` in the ledger): `112a:38f4` (23 segments), `26e0:0087` (17 segments including DGROUP, likely a tail
  of `main` falling through a no-return call), `23ce:00d7`, `23dc:0318`, `26b4:01da`, `276c:0006`.

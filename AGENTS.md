# Shadow of the Comet project direction

Started 24 November 2026. Goal: a complete ScummVM implementation of **Shadow of the Comet**
(Infogrames, 1993; the engine is called "Comet" in ScummVM's history), with the greatest practical
fidelity to the original. Method: function-by-function reverse engineering, the same discipline as the
Tesoro project (`/Users/gabriel/Desktop/source/tesoro`, read its `AGENTS.md` and `re/README.md`
for the model; this project adapts it to 16-bit DOS).

## Evidence and what counts as evidence
- Originals (never modify): `/Users/gabriel/Desktop/ags/SHADOWCD` (CD release, primary: real MZ
  `SHADOW.EXE`, Borland Turbo C 1988, real mode) and `/Users/gabriel/Desktop/ags/SHADOW` (floppy,
  Spanish data files, executable packed behind `SHADOW.COM`/`TATOU.COM`/`*.CC1`: secondary).
  Hashes: `re/HASHES.txt`.
- **Prior art is reference only, not evidence.** `reference/comet-sev/` (sev-'s `comet` branch, Benjamin
  Haisch's 2009-10 engine) and `reference/comet-task-only/` (async refactor). Read them only *after*
  a fresh result exists for the same function or format, then record agreements and disagreements
  and resolve each with evidence from the executable or the running original.
- The user wants the engine **built on top of `comet`** (it is nearly a full game) but **every behaviour
  validated against the original**. So: fresh RE first, compare with `comet` second, fix `comet` where the
  original differs, and mark each validated function in the ledger.
- Separate recovered semantics, original-runtime observations, implementation status and
  approximation. A decoded asset, a finished decompilation or a playable shortcut does not establish
  fidelity.

## Process log (mandatory)
[REVERSEENGINEERING_PROCESS.md](REVERSEENGINEERING_PROCESS.md) is a **learning guide for the user**: it
teaches the reverse engineering process in broad strokes. **Every step of the work (a tool run, a Ghidra
session, a format decoded, a function cluster read, a comparison, a dead end) gets an entry in that file in
the same change that does the work**, using its template (Question / What we did / What we learned /
Not certain). Write for a learner: plain words, explain each term on first use, say *why* the step comes
now, include dead ends, keep it short. Do **not** put hashes, offsets, command lines or tables there;
link to the technical notes (`re/TRIAGE.md`, contracts, ledger) instead. Before ending any turn that did RE
work, check the guide is current. Correct old entries with dated notes; never rewrite them.

## Checklist (mandatory, as in the Tesoro project)
[re/CHECKLIST.md](re/CHECKLIST.md) is generated from `re/ledger.json` (one line per function, grouped by code segment, with an overall
progress table). **Never edit it by hand.** Record every status, name, tier or note change with `re/tools/mark.py` (it regenerates the
checklist), or run `re/tools/make_checklist.py` after a direct ledger edit or after `re/tools/build_ledger.py`. Do not finish a cluster or a turn with
the checklist stale. Ghidra names are set separately (bridge `rename_function_by_address`); the ledger `name` must match.

## Working rules
- Keep task-file inspection within `shadow-stuff`, `ags/SHADOW`, `ags/SHADOWCD`. Ask before touching any
  other location. Scratch work goes in the session scratchpad or `re/` subfolders.
- Python tools run from `re/.venv/bin/python` (Unicorn, Capstone installed). Run scripts that read
  original files with `python3 -I`.
- Ghidra 11.4.2 with the GhidraMCP bridge on `127.0.0.1:8089`; program is `SHADOW.EXE` (SHA-256 in
  `re/HASHES.txt`). Real-mode addresses are `segment:offset`; the ledger key is the address exactly as
  Ghidra shows it for the recorded load base (see `re/README.md`).
- Do not add test hooks to the submitted ScummVM engine. Keep addresses and provenance in research
  notes, not in engine source comments.
- Reference runtime: DOSBox-X (`/opt/homebrew/bin/dosbox-x`, built-in debugger) running the CD
  install; captures in `re/captures/`. Needs the user's go-ahead for each new location it reads.
- Engine work: branch from the user's ScummVM checkout (to be named by the user) into a separate
  working branch; do not edit the user's own branch directly. Port `comet` forward onto current master
  in small reviewable slices.

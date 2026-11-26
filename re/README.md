# Function-by-function analysis of SHADOW.EXE (started 24 November 2026)

Target: `SHADOWCD/SHADOW.EXE`, MS-DOS MZ, real mode, Turbo C 1988 runtime, 134,812 bytes
(image 127,644, 1,661 relocations, entry 0000:0000, no overlay). SHA-256 in `HASHES.txt`.
Findings so far: [TRIAGE.md](TRIAGE.md). Raw tool output: `triage/`.

## Files
- `COMET_COMPARISON.md`: verified row-by-row comparison with sev-'s comet engine and the prioritised list of engine changes (Step 24); `tools/comet_compare.py` + `tools/comet_model.py` (comet transcribed to Python as a test fixture) produce `comet_compare_result.txt`.
- `CHECKLIST.md`: generated from `ledger.json` (`tools/make_checklist.py`); update through `tools/mark.py`, never by hand.
- `ledger.json`: one row per function (to be generated once the Ghidra program exists). Hand-edited
  fields: `name`, `status`, `engine`, `notes`. Key = Ghidra `seg:off` for the recorded load base.
- `contracts/<seg_off>.md`: one note per function. `STRUCTS.md`: recovered layouts with a confidence
  marker per field. `SUBSYSTEMS.md`: plain-language map of how subsystems interact.
- `tools/triage.py`: container and MZ triage. `export/` (ignored): decompiled `.c`, `.asm`, `.xrefs`.
- `tools/pakdec.py`: fresh PAK (implode) decoder and whole-archive test (`test <DIR>`, `extract <PAK> <INDEX> <OUT>`).
- `tools/emu_implode.py`: Unicorn 16-bit harness (loads `SHADOW.EXE` at 0x1000 with relocations, calls a far cdecl routine);
  runs the game's own PAK decoder `23dc:0318` and compares it with `pakdec.py`. Reusable for other routines.
- `tools/emu_loader.py`: runs the PAK loader `1ecd:000a` in Unicorn with an emulated `int 21h` over every real entry and checks contents and memory layout
  (`ONLY=RES.PAK:0` runs one entry). The DOS layer in it is reusable for other routines that touch files or memory.
- `tools/annotate.py`: annotated disassembly (resolved calls and strings) into `annotated/`; `tools/va2.py`: vector-sprite parser/format check; `tools/emu_puzzle.py`, `tools/emu_hittest.py`: Unicorn checks of the puzzle logic and the hit test; `ghidra/DefineDrawHandlers.java`: creates the shape handlers Ghidra missed.
- `tools/type10.py` (decoder of the type-10 bitmaps, from 210c:0678 and its fragments), `tools/emu_type10.py` (real routine vs decoder: all records + fuzzing).
- `tools/render_va2.py`: our own sprite renderer (`re/renders/` output, ignored: game art); `tools/emu_draw.py`: real `207c:0483` vs our renderer (`--all` for every CD sprite).
- `tools/va2anim.py` (section 2 = animation table parser + exact-fit check), `tools/morph.py` (models of 1e68:000d / 207c:06ad), `tools/emu_interp.py` (real morph routines vs the models), `tools/render_morph.py` (factor sequence PNG).
- `tools/disasm.py` (Capstone straight from the file, for code Ghidra has no function for), `tools/emu_raster.py` (primitives vs models in Unicorn), `tools/va2bitmaps.py` (bitmap record format check).
- `tools/emu_palette.py` (palette/DAC routines in Unicorn with OUT/IN hooks vs models), `tools/render_scene.py` (RAW backgrounds under the four palettes, background + sprite composite).
- `tools/emu_scene.py` (the real scene-layer routines in Unicorn on every D0n background: copy, bake, depth list, whole frame with actors; `BREAK=1|2` proves it notices wrong models), `tools/render_layers.py` (RAW + overlay, and a full scene with actors in depth order).
- `tools/voc.py` (Creative Voice parser + WAV export, `test` over every `SMP.PAK`), `tools/adlm.py` (model of the ADLM song format and the ADLIBM sequencer), `tools/emu_adlib.py` (the real `ADLIBM.COM` driver in Unicorn vs the model: events, OPL frequency and instrument registers, the is-playing query; `BREAK=1|2` self-tests), `tools/emu_voc_driver.py` (the real `DRV_BZ.COM` play routine over every sample), `tools/emu_sound_api.py` (the game's own sound wrappers with an INT F0h/F1h hook). `tools/dro_compare.py` (a DOSBox-X `.dro` OPL capture of the running game vs the real driver run). Contract: `contracts/sound.md`.
- `tools/text_cc4.py` (language-file parser: decode, check of every string), `tools/emu_textload.py` (the real loader `168f:0a97` over all 15,181 strings), `tools/emu_text.py` (real font/text/frame routines vs models, `emu_text_result.txt`), `tools/render_text.py` (font sheet and speech bubbles on real backgrounds), `tools/comet_text_compare.py`. Contract: `contracts/text.md`.
- `tools/mark.py`, `tools/make_checklist.py`: record a status/name/tier/note change and regenerate the checklist.
- `tools/export_ghidra.py`, `tools/build_ledger.py`: Ghidra export and ledger (`build_ledger.py` keeps the hand-edited fields `name status engine notes tier`). `ghidra/FixRealModeSwitches.java`: switch repair.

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
- **Ghidra anomalies (corrected the same day).** First reading of `spills_into` flagged six functions. Only two are
  real: `112a:38f4` (a 25-case switch) and `26e0:0087` (Borland's printf engine, 24-case switch). Cause: for
  `JMP word ptr CS:[BX+table]` Ghidra resolves the table in the wrong segment, reads code bytes as entries and follows
  them across 23/17 segments. The other four (`23ce:00d7`, `23dc:0318`, `26b4:01da`, `276c:0006`) are **false alarms**:
  a function's last few bytes legitimately sit in the first paragraph of the next block (block boundaries come from
  relocation values, not from module ends). So `size_bytes` (same-segment span) underestimates those, and **block
  boundary != module boundary** exactly: treat the "segment = module" idea as approximate.
- 20 switch sites exist (`JMP word ptr CS:[BX+x]`, table always right after the jump, bound = preceding
  `CMP reg,imm` + 1); offline check against the file bytes: all 20 tables sane, all targets inside their block.
  Repair script: `ghidra/FixRealModeSwitches.java` (report phase first, repairs after confirmation).
  Also present, not handled: `CALL word ptr CS:[BX+x]` dispatch tables in segments `207c` and `210c`.
- **Repair applied and verified (24 Nov).** `ghidra/FixRealModeSwitches.java` was run in Ghidra. Result: `112a:38f4` body now
  `112a:38f4-112a:3a44`, `26e0:0087` body `26e0:0087-26e0:054f`; the four false alarms were left alone (still listed in
  `spills_into`, correctly). Program now has **559 functions** (+3 found through the real tables: `112a:37bf`, `26e0:004a`,
  `1000:044d`). **Correction:** call edges are **1,208**, not 1,514: the two wrecked functions had been credited with the
  calls of ~25 other segments (~300 phantom edges). Still 0 unresolved targets, 9 indirect calls, max depth 16, 211 leaves.
  Interrupt sites after repair: DOS `21h` 46 (was 48), `F1h` 7 (was 8), `F0h` 8, others unchanged. Pre-repair export and
  ledger are kept locally (`export_before/`, `ledger_before.json`, ignored) for comparison.
- Export pitfall: `export_ghidra.py` takes `--out` relative to the current directory; run it from the project root.
- `tools/player_model.py`, `tools/emu_player.py`, `tools/emu_player_more.py`, `tools/comet_player_compare.py`, `tools/dsrefs.py` (byte scan: which code uses a data-segment word): Step 29, player controller 168f:2100, scene entry 168f:1559, portrait 168f:12f1, reach/hot-spot code. Contract: `contracts/168f_2100.md`.
- `tools/input_rig.py`, `tools/input_model.py`, `tools/emu_input.py`, `tools/emu_verbs.py`, `tools/emu_scenestart.py`, `tools/comet_input_compare.py`: Step 30, input layer (keyboard ISR, key table, mouse reader, key dispatcher, verb popup, cursor state, scene scroll / dissolve / zoom). Contract: `contracts/input_layer.md`; results `emu_input_result.txt`, `emu_verbs_result.txt`, `emu_scenestart_result.txt`, `emu_input_mutation_result.txt`, `comet_input_compare_result.txt`. `tools/add_ledger_rows.py` + `ledger_extra.json`: ledger rows for routines Ghidra has no function for (the ISR and timer hooks); `build_ledger.py` keeps them.
- `tools/screens_model.py`, `tools/screens_common.py`, `tools/emu_screens.py`, `tools/cursor_draw_model.py`, `tools/emu_cursor_draw.py`, `tools/tick_model.py`, `tools/emu_tick.py`: Step 31, the screens behind the dispatcher keys (inventory, journal, main menu, map, pause), the pointer drawing, the end-of-tick routine. Contracts: `contracts/screens.md`, `contracts/pointer_draw.md`, `contracts/end_of_tick.md`; results `emu_screens_result.txt`, `emu_cursor_draw_result.txt`, `emu_tick_result.txt`. `tools/input_rig.py` gained an optional log formatter and a two-register stub return.
- `tools/menus_model.py`, `tools/emu_menus.py`, `tools/dos_vfs.py`, `tools/voice_model.py`, `tools/emu_voice.py`, `tools/emu_pace.py`, `tools/mutation_step32.py`: Step 32, the four main-menu sub-screens (save writes CTUn.SAV), file error hook, spoken text, pacing and timer interrupt. Contracts: `contracts/menus.md`, `voice.md`, `pacing.md`; results `emu_menus_result.txt`, `emu_voice_result.txt`, `emu_pace_result.txt`, `emu_step32_mutation_result.txt`.
- `tools/step33_common.py`, `tools/emu_step33_a.py`, `tools/emu_script_cmds.py`, `tools/step33_cmd_model.py`, `tools/emu_step33_scene.py`, `tools/mutation_step33.py`, `tools/script_cmd_table.py`, `tools/step33_ledger.py`: Step 33, the script commands that call other modules (all 104 slots now run), the six wait routines, the scene-script loader and run-all, the resource-slot routines, the script-record rebasing, the exit wipe and the exit routine. Contracts: `contracts/script_commands.md` (complete table of the 104 commands), `contracts/slots_exit.md`; results `emu_script_cmds_result.txt`, `emu_step33_slots_exit_result.txt`, `emu_step33_scene_result.txt`, `emu_step33_mutation_result.txt` (54 wrong models, all caught). `step33_ledger.py` added ledger rows for the 69 handlers / helpers that Ghidra has no function for; `ledger_before_step33.json` is the ledger as it was.
- `tools/clip_survey.py`, `tools/clip_render.py`, `tools/step34_clip_model.py`, `tools/emu_step34_clip.py`, `tools/emu_step34_clip_real.py`, `tools/step34_menu_model.py`, `tools/emu_step34_menu.py`, `tools/emu_step34_loader.py`, `tools/mutation_step34.py`: Step 34, the effect-clip (cut-scene) player (survey of the 74 uses, our renderer into `re/renders/clips/`, control-flow test, pixel test on the real clips), the choice-menu drawing / speech tick / small leaves, the background loader run over 155 scenes. Contracts: `contracts/clip_player.md`, `contracts/menu_speech.md`, `contracts/background_loader.md`; results `emu_step34_clip_result.txt`, `emu_step34_clip_real_result.txt`, `emu_step34_menu_result.txt`, `emu_step34_loader_result.txt`, `emu_step34_mutation_result.txt`.
- `tools/reach_scan.py`, `tools/reach.py`, `tools/reach_report.py`, `tools/cov_hook.py`, `tools/cov_run.py`, `tools/step35_ledger.py`, `reach_result.json`, `reach_cov/`, `REACHABILITY.md`, `ledger_before_step35.json`: Step 35, which untouched / understood functions are reachable from the program entry (own instruction scan, every indirect call resolved, dynamic coverage of the verified harnesses), classified as runtime / dead / ran-inside-verified-tests / still unread. `step35_ledger.py` writes the verdicts into the ledger through `mark.py` only.
- `tools/emu_step35.py` + `tools/step35_model.py` (present frame 2546:0109, dotted clipped line 2004:04e8), `tools/emu_step35_fx.py` + `tools/step35_fx_model.py` (spark / lightning / noise / counter / caption / animation-frame routines), `tools/emu_step35_tick.py` + `tools/step35_tick_model.py` (game tick, scene / chapter change, animation step, chapter digits), `tools/emu_step35_main.py` + `tools/step35_main_model.py` (the whole main routine), `tools/emu_step35_snd.py` + `tools/step35_snd_model.py` (music wrappers), `tools/mutation_step35.py`: Step 35 read-and-run. Contracts: `contracts/step35_present_and_dotted_line.md`, `step35_effects.md`, `step35_tick_main.md`, `step35_music_wrappers.md`; results `emu_step35_*_result.txt` and `emu_step35_*_mutation_result.txt`.
- `tools/step36_puzzle_model.py`, `tools/emu_step36_puzzle.py` (the whole sliding-puzzle screen 14ce:0524 against a model, real callees, scripted input), `tools/step36_codeword_model.py`, `tools/emu_step36_codeword.py` (the code-word text display 256f:0091 / 00f4 / 000f and the decimal converters 23ce:0056 / 0008), `tools/comet_puzzle_compare.py` (comet's puzzle loop vs the original model), `tools/gap_classify.py`, `tools/gap_routines.py`, `tools/step36_gaps.py`, `tools/step36_ledger.py` (code area without ledger rows: classification, `GAPS.md`, ledger rows through `add_ledger_rows.py` / `mark.py`), `ledger_before_step36.json`: Step 36. Contracts: `contracts/puzzle_screen.md`, `contracts/code_word_display.md`; results `emu_step36_*_result.txt`, `emu_step36_*_mutation_result.txt`, `comet_puzzle_compare_result.txt`; `GAPS.md`.

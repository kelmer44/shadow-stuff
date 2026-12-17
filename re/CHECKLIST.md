# Function checklist

Generated from `ledger.json` by `tools/make_checklist.py`. Update with `tools/mark.py` (see its docstring); never edit by hand.
`[x]` means a reference implementation exists (so far the Python tools in `re/tools/`; later the engine C++) **and** it was compared with the original code. The status says how far a function got: untouched < decompiled < understood < ported < emu-compared < original-compared (`replaced` = a ScummVM service covers it). Names: `confirmed_` = two independent proofs, `inferred_` = read from code.

## Overall (game code: 639 functions)

| Stage | Count | Share |
|---|---|---|
| untouched or later | 639 | 100% |
| decompiled or later | 484 | 75% |
| understood or later | 484 | 75% |
| ported or later | 451 | 70% |
| emu-compared or later | 451 | 70% |
| original-compared or later | 1 | 0% |
| replaced by a ScummVM service | 0 | |

Current counts: untouched 155, understood 33, emu-compared 450, original-compared 1.

## Game code by cluster (one cluster = one code segment)

### Cluster 1000: 4 functions, 4 understood or later, 4 compared

- [x] `1000:0312` FUN_1000_0312 · depth 0 · 130 B · 30 lines · **emu-compared** — Step 34: C far-pointer / long-shift helpers run for real in 168f:0528 / 055d (clip tests)
- [x] `1000:0411` confirmed_crt_long_multiply · depth 0 · 24 B · 6 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: C long multiply (run inside the wipe and the script tests)
- [x] `1000:0451` confirmed_crt_long_divide · depth 0 · 161 B · 54 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: C signed long divide (run inside the wipe)
- [x] `1000:0512` FUN_1000_0512 · depth 0 · 30 B · 9 lines · **emu-compared** — Step 34: C far-pointer / long-shift helpers run for real in 168f:0528 / 055d (clip tests)

### Cluster 1062: 10 functions, 4 understood or later, 2 compared

- [ ] `1062:0001` (no Ghidra function) · depth 0 · 92 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (92 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `1062:007f` FUN_1062_007f · depth 1 · 118 B · 12 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 28 of 65; reached from 1062:05ef (call)
- [ ] `1062:00f6` FUN_1062_00f6 · depth 1 · 52 B · 7 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `1062:01a1` inferred_cursor_show_wrapper · depth 2 · 32 B · 7 lines · **emu-compared** — Step 29: cursor show/hide wrapper (only if DS:5DA8==1 and DS:5DA6 bit0); hooked, args compared | Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: wrapper, only if DS:5DA8 == 1 and DS:5DA6 bit 0
- [ ] `1062:012b` FUN_1062_012b · depth 4 · 117 B · 24 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 29 of 65; reached from 1062:01c2 (call)
- [ ] `1062:005d` FUN_1062_005d · depth 9 · 33 B · 7 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 47 of 65; reached from 1062:01c2 (call)
- [ ] `1062:0587` FUN_1062_0587 · depth 10 · 103 B · 13 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `1062:01c2` inferred_startup_checks · depth 11 · 964 B · 1 lines · **understood** — memory/EMS checks with language messages, existence test of SHADO_CD.CFG (contents never read), 234f:00b3, 230e:0004(60); read, not every branch | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 14 of 65; reached from 1062:09d4 (call)
- [ ] `1062:05ef` inferred_init_resident_resources · depth 14 · 996 B · 105 lines · **understood** — contracts/1062_05ef.md; loads RES.PAK 0-9, needs EMS | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 13 of 65; reached from 1062:09d4 (call)
- [x] `1062:09d4` confirmed_main_loop · depth 15 · 683 B · 90 lines · **emu-compared** — outline only: contracts/1062_09d4.md | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 2000, whole data segment + outside-call log): contracts/step35_tick_main.md; whole routine, all 25 callees stand-ins (start-up checks / resources / puzzle not run here)

### Cluster 1129: 1 functions, 0 understood or later, 0 compared

- [ ] `1129:000f` (no Ghidra function) · depth 0 · 3 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (3 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 112a: 32 functions, 32 understood or later, 32 compared

- [x] `112a:0006` inferred_wait_inputs_released · depth 0 · 21 B · 10 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: three spin loops on DS:5A0C, 5A06, 5A04; run for real with scripted releases
- [x] `112a:01f5` inferred_message_box_timed · depth 0 · 1 B · 25 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md | Step 36: the ledger size (1 byte) is far too small: the real body continues for about 300 bytes past it (gap pieces at 1149:0006 ran inside the Step 32 menu tests)
- [x] `112a:2788` inferred_use_inventory_item · depth 0 · 81 B · 13 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: flags 2->1, selected item -> 2
- [x] `112a:38ce` inferred_enable_all_item_flags · depth 0 · 37 B · 8 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: DS:392A[0..255] := 1
- [x] `112a:0716` inferred_save_slot_scan · depth 1 · 310 B · 45 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `112a:001c` inferred_stop_sound_remap_icons · depth 2 · 61 B · 14 lines · **emu-compared** — Step 31: run for real inside the screen tests (sample / voice / EMS leaves stubbed)
- [x] `112a:00c0` inferred_message_box_wait_key · depth 2 · 308 B · 28 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `112a:03a1` inferred_draw_anim_frame_element · depth 2 · 211 B · 38 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; animation-table frame lookup + draw (callees 168f:055d, 207c:0483 stand-ins)
- [x] `112a:0475` inferred_main_menu_highlight · depth 2 · 81 B · 12 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:084d` inferred_save_slot_list_draw · depth 2 · 299 B · 31 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `112a:0979` inferred_save_name_editor · depth 2 · 204 B · 84 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md | Step 36: the ledger size is too small: the code continues for about 400 bytes (gap pieces at 11ce:0005 .. 11ef:0001 ran inside the Step 32 menu tests)
- [x] `112a:31be` inferred_draw_text_shadow · depth 2 · 291 B · 21 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:005a` inferred_place_date_caption · depth 3 · 101 B · 15 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; string table 2 entry 0x24 = "ILLSMOUTH 1910"
- [x] `112a:0329` inferred_select_language_load_ui_text · depth 3 · 119 B · 16 lines · **emu-compared** — patches letter DS:6F3[lang] (T E S D I = French English Spanish German Italian, DS:564) into the CC4 name template DS:423A, loads tables 0 (DS:60D0, 1000 B) and 1 (DS:60C8, 2200 B) | Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `112a:04c7` inferred_verb_bar_redraw · depth 3 · 161 B · 21 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: redraw verb bar; endless loop in the original if flag 0 <= 0 (never reached in play)
- [x] `112a:1527` inferred_options_draw · depth 3 · 686 B · 1 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `112a:2184` inferred_journal_page_draw · depth 3 · 532 B · 77 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:2399` inferred_journal_page_turn · depth 3 · 193 B · 26 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:27da` inferred_inventory_list_draw · depth 3 · 445 B · 49 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:32e2` inferred_map_screen · depth 3 · 1244 B · 147 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:0569` inferred_menu_restore_background · depth 4 · 428 B · 384 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:245b` inferred_journal_text_fade · depth 4 · 97 B · 18 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:37bf` inferred_map_gate · depth 4 · 179 B · 21 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: opens map screen 32e2 in chapter 0 scenes 0-16h,1E-34h,3C-52h and chapter 6 scenes 0-16h when nothing blocks; AX at exit undefined
- [x] `112a:17d6` inferred_menu_options_screen · depth 5 · 1735 B · 1 lines · **emu-compared** — Step 31: read only: sliders DS:2E0E/2E10/2E12/2E18, language DS:564, voice mode DS:568 0..2; not run | Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: options (music, sample, speed, voice mode, language)
- [x] `112a:2998` inferred_inventory_screen · depth 5 · 1128 B · 189 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:0cac` inferred_menu_save_screen · depth 11 · 1010 B · 137 lines · **emu-compared** — Step 31: read only: 10 save slots (DS:560), writes ctu0.sav; not run | Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: SAVE (creates CTUn.SAV 3966 B), Step 31 'read only' was wrong
- [x] `112a:109f` inferred_menu_load_screen · depth 11 · 1159 B · 157 lines · **emu-compared** — Step 31: read only: slots, reads ctu0.sav / init.sav; not run | Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: LOAD, init.sav at title
- [x] `112a:24bd` inferred_journal_screen · depth 11 · 714 B · 124 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:1e9e` inferred_main_menu · depth 12 · 741 B · 1 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `112a:3873` inferred_fix_selected_item · depth 12 · 90 B · 21 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: step selection back to a flag >= 1; flag 0 == 2 opens 24bd
- [x] `112a:2e01` inferred_verb_popup · depth 13 · 956 B · 1 lines · **emu-compared** — Step 28 (contracts/actors.md): 7-verb popup (DS:562 = verb): left click sets the verb flag (verb0 DS:60E4, verb1 DS:60DA, verb3 DS:60E2) or opens a menu; read only | Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: verb popup, 7 verbs T G U L O M D, arrows move selection and shift the mouse, right button / Esc / Tab leave; stubs for the verb screens
- [x] `112a:38f4` inferred_ingame_key_dispatch · depth 14 · 336 B · 1000 lines · **emu-compared** — Step 28 (contracts/actors.md): scan code dispatch: T -> DS:60E4, G -> DS:60DA, L -> DS:60E2, Tab / right button -> verb popup 112a:2e01; read only | Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_verbs_result.txt: key dispatcher, includes code word C T H U L H U -> text DS:9E3 'Test OK' at (10,10); keys T G L U I O P Enter D M(27) Tab. 3x6000 + sequence test, wrong models caught

### Cluster 11e8: 1 functions, 0 understood or later, 0 compared

- [ ] `11e8:0005` (no Ghidra function) · depth 0 · 18 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (18 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 11ea: 1 functions, 0 understood or later, 0 compared

- [ ] `11ea:0009` (no Ghidra function) · depth 0 · 18 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (18 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 11ec: 1 functions, 0 understood or later, 0 compared

- [ ] `11ec:000d` (no Ghidra function) · depth 0 · 18 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (18 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 14ce: 10 functions, 7 understood or later, 7 compared

- [x] `14ce:044a` confirmed_puzzle_is_solved · depth 0 · 106 B · 15 lines · **emu-compared** — Unicorn 400/400; contracts/14ce_puzzle.md
- [x] `14ce:0005` confirmed_puzzle_draw_tile · depth 2 · 79 B · 8 lines · **emu-compared** — draw_element(board[a][b], (a-1)*24+119+c, (b-1)*24+60+d, sprite) | Step 35 reach: REACHABLE, not yet verified; flow: puzzle minigame; unread priority 2 of 65; reached from 14ce:04b5 (call) | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; supersedes the earlier Step 35 reach note "not yet verified"; callee 207c:0483 stand-in
- [x] `14ce:0055` confirmed_puzzle_draw_finger · depth 2 · 28 B · 5 lines · **emu-compared** — draw_element(0x12, mouse x, mouse y) | Step 35 reach: REACHABLE, not yet verified; flow: puzzle minigame; unread priority 3 of 65; reached from 14ce:04b5 (call) | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; supersedes the earlier Step 35 reach note
- [x] `14ce:0072` confirmed_puzzle_slide_column · depth 3 · 546 B · 40 lines · **emu-compared** — Unicorn 3200/3200 vs model; wrap slots mirrored
- [x] `14ce:0295` confirmed_puzzle_slide_row · depth 3 · 436 B · 40 lines · **emu-compared** — Unicorn 3200/3200 vs model; wrap slots mirrored
- [x] `14ce:04b5` confirmed_puzzle_draw_field · depth 3 · 110 B · 14 lines · **emu-compared** — redraw: bg, frame 0x11, 16 tiles, finger | Step 35 reach: REACHABLE, not yet verified; flow: puzzle minigame; unread priority 5 of 65; reached from 14ce:0524 (call) | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; supersedes the earlier Step 35 reach note; the board / input loop 14ce:0524 is still unread-by-test
- [ ] `14ce:0ab7` FUN_14ce_0ab7 · depth 3 · 53 B · 8 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `14ce:0aed` FUN_14ce_0aed · depth 3 · 636 B · 44 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `14ce:0524` confirmed_puzzle_screen · depth 4 · 1426 B · 1 lines · **emu-compared** — sliding-tile puzzle screen; contracts/14ce_puzzle.md | Step 35 reach: REACHABLE, not yet verified; flow: puzzle minigame; unread priority 4 of 65; reached from 1062:09d4 (call) | Step 36 emu-compared (Unicorn vs python model, 3 seeds x 1500 runs, whole data segment + outside-call log + return value; real callees: memmove, hit test, is_solved, both slides, draw helpers, clip setters): contracts/puzzle_screen.md; returns 2 only if the board was solved at an input event and no Esc / right button came with it
- [ ] `14ce:0d6a` FUN_14ce_0d6a · depth 4 · 820 B · 115 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 15d7: 3 functions, 0 understood or later, 0 compared

- [ ] `15d7:0034` FUN_15d7_0034 · depth 2 · 10 B · 6 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 22 of 65; reached from 1062:005d (call)
- [ ] `15d7:003f` FUN_15d7_003f · depth 8 · 329 B · 63 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 11 of 65; reached from 1062:09d4 (call)
- [ ] `15d7:000f` FUN_15d7_000f · depth 10 · 36 B · 8 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 43 of 65; reached from 1062:01c2 (call)

### Cluster 15ef: 5 functions, 0 understood or later, 0 compared

- [ ] `15ef:0009` (no Ghidra function) · depth 0 · 75 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (75 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `15ef:0054` FUN_15ef_0054 · depth 2 · 97 B · 15 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 32 of 65; reached from 15ef:011b (call)
- [ ] `15ef:00b6` FUN_15ef_00b6 · depth 2 · 90 B · 20 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 33 of 65; reached from 1062:01c2 (call)
- [ ] `15ef:011b` FUN_15ef_011b · depth 3 · 9 B · 5 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 58 of 65; reached from 1062:01c2 (call)
- [ ] `15ef:0125` FUN_15ef_0125 · depth 3 · 98 B · 19 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 31 of 65; reached from 1062:01c2 (call)

### Cluster 1600: 1 functions, 0 understood or later, 0 compared

- [ ] `1600:0001` (no Ghidra function) · depth 0 · 10 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (10 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1607: 4 functions, 0 understood or later, 0 compared

- [ ] `1607:0008` (no Ghidra function) · depth 0 · 53 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (53 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `1607:003d` FUN_1607_003d · depth 1 · 52 B · 14 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `1607:0072` FUN_1607_0072 · depth 9 · 39 B · 9 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 41 of 65; reached from 15d7:000f (call)
- [ ] `1607:009a` FUN_1607_009a · depth 9 · 39 B · 9 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 42 of 65; reached from 15d7:000f (call)

### Cluster 1613: 7 functions, 0 understood or later, 0 compared

- [ ] `1613:0002` (no Ghidra function) · depth 0 · 12 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (12 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `1613:000e` FUN_1613_000e · depth 0 · 5 B · 4 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 64 of 65; reached from 1613:002a (call)
- [ ] `1613:0014` FUN_1613_0014 · depth 0 · 3 B · 4 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 65 of 65; reached from 1613:002a (call)
- [ ] `1613:0018` FUN_1613_0018 · depth 1 · 8 B · 8 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 59 of 65; reached from 1613:0043 (call)
- [ ] `1613:0021` FUN_1613_0021 · depth 1 · 8 B · 8 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 60 of 65; reached from 1613:0043 (call)
- [ ] `1613:002a` FUN_1613_002a · depth 2 · 24 B · 12 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 51 of 65; reached from 1617:0103 (call)
- [ ] `1613:0043` FUN_1613_0043 · depth 2 · 8 B · 6 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 61 of 65; reached from 1617:0103 (call)

### Cluster 1617: 5 functions, 0 understood or later, 0 compared

- [ ] `1617:000c` (no Ghidra function) · depth 0 · 13 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (13 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `1617:0037` FUN_1617_0037 · depth 1 · 127 B · 9 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 27 of 65; reached from 1617:0103 (call)
- [ ] `1617:00b7` FUN_1617_00b7 · depth 1 · 75 B · 12 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 35 of 65; reached from 1617:0103 (call)
- [ ] `1617:0103` FUN_1617_0103 · depth 3 · 369 B · 49 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 24 of 65; reached from 1062:05ef (call)
- [ ] `1617:0275` FUN_1617_0275 · depth 3 · 1290 B · 206 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 1619: 1 functions, 0 understood or later, 0 compared

- [ ] `1619:0008` (no Ghidra function) · depth 0 · 2 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (2 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 168f: 67 functions, 65 understood or later, 64 compared

- [x] `168f:0000` inferred_frame_pace_wait · depth 0 · 28 B · 8 lines · **emu-compared** — Step 29: waits DS:0190 >= 0x23/(DS:2E12+8), clears it; run inside 12f1 test | Step 32 re-run (emu_pace): 35/(speed+8) ticks of the 60.0011 Hz timer; contracts/pacing.md
- [x] `168f:001d` confirmed_swap_words · depth 0 · 39 B · 8 lines · **emu-compared** — Step 28 (contracts/actors.md): swap two words
- [x] `168f:0045` confirmed_slot_find · depth 0 · 67 B · 18 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: slot table DS:3286 (20 x 6 bytes: kind, id, far pointer): index of the slot with this kind and id, 0xFFFF if none; kind and id compared as sign-extended bytes (ids >= 0x80 never match)
- [x] `168f:0089` confirmed_slot_in_use_by_actor · depth 0 · 63 B · 16 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: 1 if any of the 11 actors has +0xB == slot and +0x1A != 0 (it is using the slot)
- [x] `168f:00c9` confirmed_slot_unlink_actors · depth 0 · 60 B · 14 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: actors 1..10 that use the slot: +0xB := 0xFF, +0x1A := 0
- [x] `168f:038b` confirmed_slot_first_empty · depth 0 · 58 B · 16 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: first slot whose far pointer is 0, else 0xFFFF
- [x] `168f:03c6` confirmed_slot_fixed_pointer · depth 0 · 73 B · 16 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: fixed buffers: kind 1 -> DS:609E, 2 -> DS:4212, 3 -> DS:421A (far pointers), else null
- [x] `168f:0c0b` confirmed_patch_chapter_digits · depth 0 · 90 B · 23 lines · **emu-compared** — writes chapter/10 and chapter%10 as ASCII at +1,+2 of the three name templates. Read, not run | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md
- [x] `168f:0f53` confirmed_abs16 · depth 0 · 20 B · 7 lines · **emu-compared** — Step 28 (contracts/actors.md): signed 16-bit abs; exercised by 113b/10dc tests
- [x] `168f:108c` confirmed_actor_set_dir · depth 0 · 42 B · 12 lines · **emu-compared** — Step 28 (contracts/actors.md): set direction + restart flag unless scripted anim (+6==2)
- [x] `168f:10b7` confirmed_actor_set_mode · depth 0 · 36 B · 12 lines · **emu-compared** — Step 28 (contracts/actors.md): set mode (0 stand / 4 walk) + restart flag
- [x] `168f:186c` confirmed_clip_to_target · depth 0 · 126 B · 1 lines · **emu-compared** — Step 28 (contracts/actors.md): never overshoot the target along the walk direction
- [ ] `168f:18eb` FUN_168f_18eb · depth 0 · 103 B · 25 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `168f:1953` confirmed_step_adjust · depth 0 · 129 B · 29 lines · **emu-compared** — Step 28 (contracts/actors.md): walk step bias (DS:2E2A, 2E24, 2E26: always 0 in the CD data)
- [x] `168f:1b29` confirmed_wall_vertex_fwd · depth 0 · 93 B · 20 lines · **emu-compared** — Step 28 (contracts/actors.md): first walk-area vertex ahead (to the right)
- [x] `168f:1b87` confirmed_wall_vertex_back · depth 0 · 104 B · 20 lines · **emu-compared** — Step 28 (contracts/actors.md): first walk-area vertex behind (to the left)
- [x] `168f:1ef4` confirmed_actor_set_position · depth 0 · 57 B · 8 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: actor n: x, y := args, byte +0x19 := 0, word +0x22 := 0
- [x] `168f:0106` confirmed_slots_free_all_unused · depth 1 · 108 B · 23 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: free (DOS) every kind-0 slot buffer except the slot named by DS:2E5F, unlinking its actors first; pointer := 0 (does NOT check whether an actor is using it)
- [x] `168f:0173` confirmed_slot_free_for_actor · depth 1 · 126 B · 21 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: free the kind-0 slot buffer of the actor passed (far pointer), only if no actor is using it
- [x] `168f:01f2` confirmed_slots_free_unused · depth 1 · 112 B · 26 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: free every kind-0 slot buffer that no actor is using
- [x] `168f:0528` confirmed_vector_file_section_ptr · depth 1 · 52 B · 7 lines · **emu-compared** — Step 34: file + dword[4*section]; run for real in the clip tests (palette variant)
- [x] `168f:055d` inferred_vector_file_section_entry · depth 1 · 118 B · 12 lines · **emu-compared** — Step 22: (far file, section, index) -> far pointer to an entry of a section of a VA2 file (0 elements, 2 animation tables); used by the layer code | Step 34: run for real inside the clip player and loader tests
- [x] `168f:09a9` inferred_clear_story_variable_tables · depth 1 · 40 B · 6 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md
- [x] `168f:09d2` inferred_decode_text_bytes · depth 1 · 98 B · 21 lines · **emu-compared** — dest[j] -= 0x54*(rel+j+1) (mod 256); run inside 0a97 over all strings
- [x] `168f:0cb3` confirmed_set_chapter_files · depth 1 · 25 B · 7 lines · **emu-compared** — stores next chapter/scene (DS:2DF4/2DFA) and 168f:0c0b patches the 2 digits of the three file name templates A0n.PAK (DS:422E), D0n.PAK (DS:4232), R0n.CC4 (DS:4236). Read, not run | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md
- [x] `168f:0e85` confirmed_free_far_pointer · depth 1 · 27 B · 5 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: DOS free of a far pointer passed by value; its two writes of 0 only reach its own stack copy (the variable is not cleared)
- [x] `168f:0f3a` confirmed_build_floor_line · depth 1 · 24 B · 6 lines · **emu-compared** — Step 28 (contracts/actors.md): DS:2E04 = count, call 2004:047e(41A8 -> 339E)
- [x] `168f:10dc` confirmed_direction_toward · depth 1 · 94 B · 24 lines · **emu-compared** — Step 28 (contracts/actors.md): 1 N 2 E 3 S 4 W toward a point; 6000/6000
- [x] `168f:113b` confirmed_actor_face_target · depth 1 · 182 B · 46 lines · **emu-compared** — Step 28 (contracts/actors.md): direction from walk axis flags and target
- [x] `168f:11f2` confirmed_actor_stop · depth 1 · 26 B · 8 lines · **emu-compared** — Step 28 (contracts/actors.md): walk flags=0, mode 0
- [x] `168f:16ed` confirmed_exit_rect · depth 1 · 172 B · 23 lines · **emu-compared** — Step 28 (contracts/actors.md): exit row -> rectangle along the floor line
- [x] `168f:2031` confirmed_mouse_direction · depth 1 · 206 B · 27 lines · **emu-compared** — Step 28 (contracts/actors.md): direction from player (feet-14) to mouse; 6000/6000 (non-negative mouse coords) | Step 29: comet-differs: comet uses player y, original y-14 (7.3% of random mouse positions give another direction; comet with y-14: 0/100000 diffs)
- [x] `168f:05d4` inferred_pause_screen · depth 2 · 397 B · 15 lines · **emu-compared** — Step 31: contracts/screens.md; real routine vs model in Unicorn (emu_screens.py), outside calls stubbed (args compared)
- [x] `168f:0762` inferred_random · depth 2 · 27 B · 12 lines · **emu-compared** — n<2 -> 0 else rand() mod n (27b5:0011); used by op 0x4F | Step 29: run inside the portrait test
- [x] `168f:077e` inferred_build_overlay_boxes · depth 2 · 327 B · 60 lines · **emu-compared** — Step 34: builds DS:3544 table (4 bytes per overlay piece) and count DS:3542; 170 boxes compared on real scenes
- [x] `168f:08c6` confirmed_depth_list_insert · depth 2 · 114 B · 18 lines · **emu-compared** — Step 22: sorted insert (key y&0xFF, value actor) after entries with key <= y; emu_scene.py T2 155/155 with random inserts
- [x] `168f:0939` confirmed_depth_list_seed · depth 2 · 111 B · 21 lines · **emu-compared** — Step 22: DS:34DE/34E0 list seeded with (low byte of y, 0x10) per overlay command; emu_scene.py T2 155/155
- [ ] `168f:0a35` inferred_load_text_table · depth 2 · 97 B · 10 lines · **understood** — loads a whole table (UI/object names) and decodes with rel 0; read, not run; caller 112a:0329 | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 15 of 65; reached from 112a:0329 (call)
- [x] `168f:0a97` inferred_load_text_string · depth 2 · 371 B · 41 lines · **emu-compared** — text loader (table,id,dest far)->len; real code run over all 15,181 strings of both installs = tools/text_cc4.py (emu_textload_result.txt); contracts/text.md
- [x] `168f:0c66` confirmed_free_slots_and_vector_file · depth 2 · 20 B · 6 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: free unused slots, free the buffer at DS:4212 (vector file) unconditionally
- [x] `168f:0c7b` confirmed_free_slots_and_vector_file_if_set · depth 2 · 34 B · 9 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: 1b34:077c, free unused slots, free DS:4212 only if set
- [x] `168f:0ea1` confirmed_free_session_buffers · depth 2 · 152 B · 14 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: frees ten session buffers (DS:5E84, 4218, the data segment itself, 60A4, 60C2, 5E60, 5E78, 60CA, 5E8E, 5E80)
- [x] `168f:1f9f` confirmed_dismiss_text · depth 2 · 40 B · 15 lines · **emu-compared** — Step 30: DS:60C4 := 1, 3D50 := 0, 1f04:01d4, wait for button/key release | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md; busy-waits for key / button release
- [x] `168f:0f68` confirmed_actor_set_anim · depth 3 · 112 B · 24 lines · **emu-compared** — Step 28 (contracts/actors.md): frame count, frame 0, anim index, hold flag 0xFF
- [x] `168f:1f2e` inferred_depth_list_insert_actors · depth 3 · 68 B · 13 lines · **emu-compared** — Step 22: for each of 11 actor records with +0x1A and +0x32 set calls 168f:08c6(record y, n); not run directly | Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: actors into depth list: 18000/18000 with the real insert
- [x] `168f:2100` inferred_player_controller · depth 3 · 718 B · 1 lines · **emu-compared** — Step 28 (contracts/actors.md): player input: keyboard direction bits DS:5A04, mouse via 168f:2031, cursor arrows, sets actor 0 mode/direction; read, not run | Step 29: contracts/168f_2100.md. Keys/mouse -> 6098 dir; left button HELD steers like an arrow key (no walk-to-click); turn via 416E then mode 4. emu 6000/6000 x3 seeds whole DS + outside-call log. comet-agrees except mouse reference y (see 2031).
- [x] `168f:0fd9` inferred_actor_init · depth 4 · 178 B · 29 lines · **emu-compared** — Step 28 (contracts/actors.md): zero record, +4 mode, +0x15=4 +0x16=2, +0x1A=0xA; read, not run | Step 29: emu 6000/6000 whole DS
- [x] `168f:120d` confirmed_actor_step_anim · depth 4 · 227 B · 42 lines · **emu-compared** — Step 28 (contracts/actors.md): per-tick frame advance (mode-1 records wait for the step counter)
- [x] `168f:12f1` inferred_portrait_anim_step_and_pace · depth 4 · 326 B · 67 lines · **emu-compared** — Step 28 (contracts/actors.md): actor 10 = talk portrait: same stepping, picks an idle/talk animation when it wraps (comet: updatePortraitAnimation); read, not run | Step 29: ends with the frame pacing wait 168f:0000. emu 6000/6000. comet-differs: talkie mode picks rand(3)+1 in original, rand(3) in comet
- [x] `168f:1438` confirmed_step_all_anims · depth 5 · 71 B · 14 lines · **emu-compared** — Step 28 (contracts/actors.md): calls 120d for actors 0..9 in use, then 12f1 for record 10 | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md
- [x] `168f:1480` confirmed_leave_scene · depth 5 · 216 B · 37 lines · **emu-compared** — Step 28 (contracts/actors.md): player hit an exit: set next scene/chapter, walk off screen
- [x] `168f:1bf0` confirmed_bump_wall · depth 5 · 206 B · 1 lines · **emu-compared** — Step 28 (contracts/actors.md): detour around the walk-area boundary
- [x] `168f:1cbf` confirmed_bump_rect · depth 5 · 168 B · 267 lines · **emu-compared** — Step 28 (contracts/actors.md): detour around a blocking rectangle, random side
- [x] `168f:1559` inferred_find_entry_exit · depth 6 · 403 B · 58 lines · **emu-compared** — Step 28 (contracts/actors.md): after a scene change: find the exit row leading back and place the player; read only | Step 29: emu 6000/6000 whole DS + call log; comet findExitRect agrees (same defaults, last-match direction)
- [x] `168f:1d68` confirmed_actor_bump · depth 6 · 122 B · 24 lines · **emu-compared** — Step 28 (contracts/actors.md): dispatch on collision class
- [x] `168f:1fc8` confirmed_menu_accept · depth 6 · 104 B · 21 lines · **emu-compared** — Step 34: accept (Return / click): voice mode 1 says the choice, waits for the sample, waits for key release
- [x] `168f:19d5` confirmed_actor_try_move · depth 7 · 339 B · 63 lines · **emu-compared** — Step 28 (contracts/actors.md): one walk step: animation record dx,dy, clip, collision, commit
- [x] `168f:1de3` confirmed_actor_after_move · depth 7 · 186 B · 24 lines · **emu-compared** — Step 28 (contracts/actors.md): arrival / axis switch / resume saved target
- [x] `168f:179a` confirmed_scene_change · depth 8 · 174 B · 29 lines · **emu-compared** — cur<-next scene/chapter (DS:2DF6/2DF0 keep the previous), loads the scene's script record (18dd:01f5) and runs 168f:1559(prev scene, prev chapter). Read, not run | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md
- [x] `168f:1e9e` confirmed_move_all_actors · depth 8 · 85 B · 17 lines · **emu-compared** — Step 28 (contracts/actors.md): per-tick mover for the 11 records
- [x] `168f:0263` confirmed_exit_game_with_thanks · depth 9 · 206 B · 27 lines · **emu-compared** — Step 32 read only (stub in tests): ignores its argument, prints text 17 | Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: exit with the thank-you text: sample/voice stop, EMS release, text 0x11, display cursor, exit wipe (colour 0), free buffers, driver shutdown, keyboard hook removed, printf, cd.. via system(), exit(0); the code argument is ignored
- [x] `168f:1849` confirmed_chapter_change · depth 9 · 34 B · 10 lines · **emu-compared** — if DS:2DF4 != -1: 168f:0106, 0c66, 168f:0cb3(next chapter, scene) patches file names, then 168f:179a. Read, not run | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md
- [x] `168f:0332` confirmed_fatal_slot_or_memory · depth 10 · 88 B · 15 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: (0) draws NO SLOT FREE !! (never called with 0) / (1) message box OUT OF MEMORY, then waits for a key and exits with code 7
- [x] `168f:23cf` confirmed_game_tick · depth 10 · 283 B · 67 lines · **emu-compared** — per-frame game update: if DS:2DF4 != DS:2DF2 (next chapter) -> 168f:1849; if DS:2DFA != DS:2DF8 (next scene) -> 168f:179a; then actors, draw, 1b34:0003 (palette swaps, fade requests, frame flip). Read, not run | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 3000, whole data segment + outside-call log): contracts/step35_tick_main.md; all callees stand-ins
- [x] `168f:0410` confirmed_slot_load_with_retry · depth 11 · 115 B · 18 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: load PAK entry with a retry ladder: load; free unused slots + retry; free everything and reload + retry; OUT OF MEMORY exit(7)
- [x] `168f:0484` confirmed_slot_get_or_load · depth 12 · 163 B · 32 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: get-or-load a slot (kind, id): find, else first empty, else free unused and look again; QUIRK: if still none the stores go to DS:3280 (index 0xFFFF * 6); returns a char (AH stale)
- [ ] `168f:0ccd` FUN_168f_0ccd · depth 13 · 439 B · 65 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 23 of 65; reached from 1062:05ef (call)

### Cluster 1758: 1 functions, 0 understood or later, 0 compared

- [ ] `1758:000e` (no Ghidra function) · depth 0 · 21 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (21 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1886: 1 functions, 0 understood or later, 0 compared

- [ ] `1886:0003` (no Ghidra function) · depth 0 · 40 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (40 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 18dd: 143 functions, 143 understood or later, 143 compared

- [x] `18dd:00ac` confirmed_actor_record_ptr · depth 0 · 17 B · 4 lines · **emu-compared** — Step 28 (contracts/actors.md): actor n record = DS:2E54 + 0x34*n | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:00be` inferred_script_reset · depth 0 · 102 B · 18 lines · **emu-compared** — script record n: start/IP = record base + offset word, owner 0, flags 0x20; run through ops 0x1B/0x1D
- [x] `18dd:0125` confirmed_script_clear_actor_busy · depth 0 · 46 B · 11 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: actors 1..10: +0x1A := 0
- [x] `18dd:022a` inferred_script_read_u8 · depth 0 · 23 B · 13 lines · **emu-compared** — read byte at IP, IP++
- [x] `18dd:0242` inferred_script_read_x2 · depth 0 · 27 B · 13 lines · **emu-compared** — read byte, return byte*2 (halved x coordinate)
- [x] `18dd:025e` inferred_script_read_u16 · depth 0 · 32 B · 7 lines · **emu-compared** — read word at IP, IP += 2
- [x] `18dd:027f` inferred_script_skip_opcode · depth 0 · 8 B · 7 lines · **emu-compared** — IP++
- [x] `18dd:0288` inferred_script_jump · depth 0 · 19 B · 9 lines · **emu-compared** — IP = address of the offset word + s16 offset
- [x] `18dd:029c` confirmed_script_compare · depth 0 · 135 B · 0 lines · **emu-compared** — Step 36: row added (Ghidra had no function). Verified earlier: ran inside the 2,653 identical interpreter runs (contracts/scripts.md, emu_script_result.txt)
- [x] `18dd:0323` inferred_script_var_address · depth 0 · 96 B · 14 lines · **emu-compared** — n<1000: far pointer table DS:3D64; 1000..: DS:3B2A; 2000..: DS:392A (16-bit words)
- [x] `18dd:03bc` inferred_script_read_immediate · depth 0 · 91 B · 27 lines · **emu-compared** — tag 0C: byte, else word
- [x] `18dd:0447` confirmed_native_call_1 · depth 0 · 31 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): DS:3D58 := 1, 1d54:02a1(DS:5E62, 5E64, 0x32, 0x1F4); index 1 of the op 0x32 table DS:4554
- [x] `18dd:0466` confirmed_native_call_2 · depth 0 · 7 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): DS:3D5C := 1; index 2 of the op 0x32 table
- [x] `18dd:046d` confirmed_native_call_3 · depth 0 · 41 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): font colour 0x49, "The End" drawn at DS:5E62 / 5E64 on the display screen; index 3 of the op 0x32 table
- [x] `18dd:0496` confirmed_op_1f_set · depth 0 · 52 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x1F
- [x] `18dd:059a` confirmed_op_22_talk_on · depth 0 · 34 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x22
- [x] `18dd:05bc` confirmed_op_23_talk_off · depth 0 · 34 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x23
- [x] `18dd:05de` confirmed_op_0a_if · depth 0 · 75 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x0A
- [x] `18dd:0629` confirmed_native_call_0 · depth 0 · 6 B · 5 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): DS:3D58 := 0; index 0 of the op 0x32 table and the whole body of the op 0x67 handler
- [x] `18dd:0630` confirmed_script_hang_handler · depth 0 · 1 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): bare RETF, IP not advanced, the interpreter loops for ever (instruction limit reached in the run); ops 00 0B 0C 0D 18 31 4B
- [x] `18dd:0631` confirmed_op_58_anim · depth 0 · 67 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x58 (contracts/script_commands.md)
- [x] `18dd:0674` confirmed_op_57_anim_wait · depth 0 · 20 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x57 (contracts/script_commands.md)
- [x] `18dd:0688` confirmed_op_56_wait_click · depth 0 · 54 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x56 (contracts/script_commands.md)
- [x] `18dd:06be` confirmed_op_2d_actor_anim · depth 0 · 90 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x2D (contracts/script_commands.md)
- [x] `18dd:0898` confirmed_op_4f_random · depth 0 · 22 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x4F (contracts/script_commands.md)
- [x] `18dd:08ae` confirmed_op_2f_set_3d5e · depth 0 · 14 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x2F
- [x] `18dd:08bc` confirmed_op_5b_actor_cmd_5b · depth 0 · 95 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x5B (contracts/script_commands.md)
- [x] `18dd:091b` confirmed_op_5c_set_actor_32 · depth 0 · 39 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x5C
- [x] `18dd:0afc` confirmed_op_5d_fade_in · depth 0 · 20 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x5D (contracts/script_commands.md)
- [x] `18dd:0b10` confirmed_op_5f_fade_group · depth 0 · 43 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x5F (contracts/script_commands.md)
- [x] `18dd:0b3b` confirmed_op_5e_fade_out · depth 0 · 20 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x5E (contracts/script_commands.md)
- [x] `18dd:0b4f` confirmed_op_32_native_call · depth 0 · 50 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x32 (contracts/script_commands.md)
- [x] `18dd:0d9f` confirmed_op_37_set_3d3e · depth 0 · 11 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x37
- [x] `18dd:0daa` confirmed_op_3a_background · depth 0 · 23 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x3A (contracts/script_commands.md); callee 1b34:159a stand-in, NOT verified
- [x] `18dd:0dc1` confirmed_op_3b_set_2e2a · depth 0 · 12 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x3B
- [x] `18dd:0dcd` confirmed_op_30_place_at_player · depth 0 · 32 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x30 (contracts/script_commands.md)
- [x] `18dd:0ded` confirmed_op_01_actor_turn_anim · depth 0 · 67 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x01 (contracts/script_commands.md)
- [x] `18dd:0f62` inferred_find_free_hotspot · depth 0 · 58 B · 16 lines · **emu-compared** — first row of DS:32FE (20 rows of 8) with +2 == 0, else NULL
- [x] `18dd:104a` confirmed_op_19_add_hotspot_b · depth 0 · 10 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x19
- [x] `18dd:1054` confirmed_op_54_add_hotspot_w · depth 0 · 11 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x54
- [x] `18dd:105f` confirmed_op_1e_effect_seq · depth 0 · 112 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x1E (contracts/script_commands.md); callee 1b34:10d1 (effect clip player) stand-in, NOT verified
- [x] `18dd:11b1` confirmed_op_50_next_chapter · depth 0 · 20 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x50
- [x] `18dd:11c5` confirmed_op_1a_set_3d60 · depth 0 · 11 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x1A
- [x] `18dd:11d0` confirmed_op_02_end · depth 0 · 16 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x02
- [x] `18dd:11e0` confirmed_op_1b_start_script · depth 0 · 59 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x1B
- [x] `18dd:1288` confirmed_op_03_jump · depth 0 · 9 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x03
- [x] `18dd:1291` confirmed_op_48_anim0_jump · depth 0 · 15 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x48
- [x] `18dd:12a0` confirmed_op_24_walk_to · depth 0 · 104 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x24 (contracts/script_commands.md)
- [x] `18dd:13ab` confirmed_op_04_walk_x · depth 0 · 10 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x04 (contracts/script_commands.md)
- [x] `18dd:13b5` confirmed_op_05_walk_y · depth 0 · 11 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x05 (contracts/script_commands.md)
- [x] `18dd:13c0` confirmed_op_walk_rel_axis · depth 0 · 165 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): ops 0F / 10: walk to player.x + b / player.y + b; marks +0x22 bit 8 / 0x10
- [x] `18dd:1465` confirmed_op_0f_walk_rel_x · depth 0 · 10 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x0F (contracts/script_commands.md)
- [x] `18dd:146f` confirmed_op_10_walk_rel_y · depth 0 · 11 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x10 (contracts/script_commands.md)
- [x] `18dd:147a` confirmed_op_11_walk_rel · depth 0 · 165 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x11 (contracts/script_commands.md)
- [x] `18dd:151f` confirmed_op_47_nop · depth 0 · 5 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x47
- [x] `18dd:1524` confirmed_op_4a_set_actor_0a · depth 0 · 47 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x4A
- [x] `18dd:1553` confirmed_op_51_skip_xbxb · depth 0 · 21 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x51 (contracts/script_commands.md)
- [x] `18dd:1568` confirmed_empty_function · depth 0 · 4 B · 4 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: empty function (op 0x4C helper)
- [x] `18dd:1610` confirmed_op_08_sync · depth 0 · 30 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x08
- [x] `18dd:162e` confirmed_script_read_rect_test · depth 0 · 244 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): ops 0E / 3F / 42: reads x2 b x2 b, stores them in the script record +0xE..+0x14, tests the overlap with the player box (234a:000e)
- [x] `18dd:183e` confirmed_op_0e_if_player_in_rect · depth 0 · 28 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x0E (contracts/script_commands.md)
- [x] `18dd:185a` confirmed_op_3d_if_flag_60e4 · depth 0 · 33 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x3D
- [x] `18dd:187b` confirmed_op_3f_if_flag_60e4_rect · depth 0 · 52 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x3F (contracts/script_commands.md)
- [x] `18dd:18af` confirmed_op_3e_if_flag_60e4_near · depth 0 · 65 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x3E (contracts/script_commands.md)
- [x] `18dd:18f0` confirmed_op_61_if_near · depth 0 · 84 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x61 (contracts/script_commands.md)
- [x] `18dd:1944` confirmed_op_40_if_flag_60e2 · depth 0 · 33 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x40
- [x] `18dd:1965` confirmed_op_42_if_flag_60e2_rect · depth 0 · 52 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x42 (contracts/script_commands.md)
- [x] `18dd:1999` confirmed_op_41_if_flag_60e2_near · depth 0 · 65 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x41 (contracts/script_commands.md)
- [x] `18dd:19da` confirmed_op_43_lightning_bolt_row · depth 0 · 89 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x43 | Step 319: renamed from add_verb_5ef2; row (x1,y1,x2,y2) at DS:5EF2 is drawn as a lightning bolt by 1d54:04a4, not a verb
- [x] `18dd:1a33` confirmed_op_49_set_rect_5e4c · depth 0 · 43 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x49 (contracts/script_commands.md)
- [x] `18dd:1c01` confirmed_op_27_wait_player_out_of_rect · depth 0 · 44 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x27 (contracts/script_commands.md)
- [x] `18dd:1c2d` confirmed_op_28_wait_player_in_rect · depth 0 · 114 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x28 (contracts/script_commands.md)
- [x] `18dd:1ce6` inferred_script_player_free · depth 0 · 19 B · 8 lines · **emu-compared** — DS:2E28=0; DS:2E5A 2->0
- [x] `18dd:1cfa` confirmed_op_13_player_free · depth 0 · 9 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x13
- [x] `18dd:1df1` confirmed_op_45_set_actor_1c · depth 0 · 39 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x45
- [x] `18dd:1e97` confirmed_op_53_set_3d4a · depth 0 · 17 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x53
- [x] `18dd:1ea8` confirmed_op_60_set_text_table · depth 0 · 19 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x60 (contracts/script_commands.md)
- [x] `18dd:208a` confirmed_op_26_brightness · depth 0 · 62 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x26 (contracts/script_commands.md)
- [x] `18dd:20c8` confirmed_script_wait_sync · depth 0 · 92 B · 21 lines · **emu-compared** — flag 8: rendezvous of two scripts | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:2125` confirmed_op_09_sleep · depth 0 · 30 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x09
- [x] `18dd:2143` confirmed_op_55_nop · depth 0 · 5 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x55
- [x] `18dd:2148` confirmed_op_15_set_owner · depth 0 · 17 B · 0 lines · **emu-compared** — Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x15
- [x] `18dd:2159` confirmed_op_5a_set_owner_release · depth 0 · 34 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x5A (contracts/script_commands.md)
- [x] `18dd:217b` confirmed_op_25_black_screen · depth 0 · 16 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x25 (contracts/script_commands.md)
- [x] `18dd:2239` confirmed_script_wait_sleep · depth 0 · 39 B · 20 lines · **emu-compared** — flag 2: counter at +0xA down to 0 | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:2338` confirmed_script_error_screen · depth 0 · 337 B · 0 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): debug screen "WARNING:OVERFLOW DETECTION!" with room and sequence numbers, waits for a key, exit; nothing in the program calls it
- [x] `18dd:000b` confirmed_read_indexed_record · depth 1 · 160 B · 21 lines · **emu-compared** — (name, index, dest, size): file header offset table, seek, read. Read, not run | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0154` confirmed_script_reset_scene_flags · depth 1 · 87 B · 19 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: DS:3D58, 2E06 := 0xFF, 2E2A, click flags, exits count, 3 more words := 0; hot-spot rows inactive
- [x] `18dd:0384` inferred_script_read_var_index · depth 1 · 16 B · 5 lines · **emu-compared** — reads u16 variable number
- [x] `18dd:0a12` confirmed_fade_palette_group · depth 1 · 98 B · 11 lines · **emu-compared** — scale 16 colours at group*16, wait retrace, DAC 16 colours; emu_palette.py identical
- [x] `18dd:0b81` confirmed_op_33_zoom · depth 1 · 60 B · 16 lines · **emu-compared** — script opcode 0x33 zoom (xbb): zoom centre [2E1E]=2*x, [2E20]=b, mode [3D46]=b3 (tick calls 2004:0322/02A9/0236 for modes 1/2/3); old!=0 && new==0 -> [3D38]=1 | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x33 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0bbe` confirmed_op_34_zoom_actor · depth 1 · 84 B · 16 lines · **emu-compared** — script opcode 0x34 zoom_actor (bb): zoom centre = position of actor b; mode [3D46]=b2 | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x34 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0ef1` confirmed_op_17_set_exits · depth 1 · 112 B · 30 lines · **emu-compared** — script opcode 0x17 set_exits (bN5): n=b, then n rows (b,b,b,x,x) -> exit table DS:3090 (8-byte rows); DS:2DFC=n | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x17
- [x] `18dd:0f9d` inferred_script_add_hotspot · depth 1 · 98 B · 27 lines · **emu-compared** — ops 0x19/0x54: fill a free hot-spot row
- [x] `18dd:1000` confirmed_op_62_remove_hotspot · depth 1 · 73 B · 20 lines · **emu-compared** — script opcode 0x62 remove_hotspot (b): DS:32FE rows with id==b and active: clear | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x62
- [x] `18dd:1116` confirmed_op_2a_set_actor_2c · depth 1 · 57 B · 13 lines · **emu-compared** — script opcode 0x2A set_actor_2c (xx): actor[+0x2C]=2*b, [+0x2E]=2*b | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x2A
- [x] `18dd:1150` confirmed_op_2b_set_actor_30 · depth 1 · 57 B · 13 lines · **emu-compared** — script opcode 0x2B set_actor_30 (bb): actor[+0x30]=b, [+0x31]=b | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x2B
- [x] `18dd:118a` confirmed_op_2c_next_scene · depth 1 · 38 B · 13 lines · **emu-compared** — script opcode 0x2C next_scene (b): DS:2DFA = b (0xFF -> 0xFFFF) | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x2C
- [x] `18dd:121b` confirmed_op_1c_stop_script · depth 1 · 42 B · 9 lines · **emu-compared** — script opcode 0x1C stop_script (b): script b flags |= 0x20 | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x1C
- [x] `18dd:1246` confirmed_op_1d_start_scripts · depth 1 · 65 B · 15 lines · **emu-compared** — script opcode 0x1D start_scripts (Z): list of script numbers ended by 0xFF: start each | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x1D
- [x] `18dd:156d` confirmed_op_4c_op4c · depth 1 · 41 B · 10 lines · **emu-compared** — script opcode 0x4C op4c (b): call 18dd:1568(b) (empty), [3D3E]=1, yield | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x4C (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1597` confirmed_op_06_loop · depth 1 · 68 B · 23 lines · **emu-compared** — script opcode 0x06 loop (Rb): counter[+0xC]++; if < b jump else counter=0 and fall through (djnz style) | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x06
- [x] `18dd:15dc` confirmed_op_07_set_pos · depth 1 · 51 B · 10 lines · **emu-compared** — script opcode 0x07 set_pos (xb): place owner at (2*x, y) (168f:1ef4) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x07 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1722` confirmed_actors_near · depth 1 · 283 B · 42 lines · **emu-compared** — box of actor a vs actor b grown by tolerances; uses 234a:000e (read partly) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1a5e` confirmed_op_3c_add_table_3544 · depth 1 · 101 B · 24 lines · **emu-compared** — script opcode 0x3C add_table_3544 (bbbb): entry (b,b,b,b) appended to DS:3544 (count DS:3542) | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x3C
- [x] `18dd:1ac4` confirmed_op_44_patch_table_3544 · depth 1 · 112 B · 22 lines · **emu-compared** — script opcode 0x44 patch_table_3544 (bb): for entries (b1,b2): entry[2]=entry[0] | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x44
- [x] `18dd:1b35` confirmed_script_rect_test · depth 1 · 203 B · 1 lines · **emu-compared** — rect args vs player box via 234a:000e (read) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1d03` confirmed_menu_text_pointer · depth 1 · 69 B · 10 lines · **emu-compared** — text table entry n of the loaded dialogue block (read) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:204e` confirmed_op_46_set_actor_1e · depth 1 · 59 B · 14 lines · **emu-compared** — script opcode 0x46 set_actor_1e (xb): owner [+0x1E]=2*x, [+0x20]=b | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x46
- [x] `18dd:218b` confirmed_script_wait_anim · depth 1 · 64 B · 15 lines · **emu-compared** — flag 4: until last animation frame | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:22f5` confirmed_script_wait_menu · depth 1 · 66 B · 21 lines · **emu-compared** — flag 0x10: after the choice, IP = stored option IP and jump | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0395` inferred_script_read_var_value · depth 2 · 38 B · 7 lines · **emu-compared** — variable number -> its value
- [x] `18dd:0718` confirmed_op_2e_jingle · depth 2 · 30 B · 8 lines · **emu-compared** — script opcode 0x2E jingle (b): music jingle b (1d54:0103) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x2E (contracts/script_commands.md); callee 1d54:0103 stand-in, NOT verified | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0879` confirmed_op_4e_music_volume · depth 2 · 30 B · 8 lines · **emu-compared** — script opcode 0x4E music_volume (b): 1d54:000f(b) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x4E (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0942` confirmed_palette_fade_in · depth 2 · 207 B · 16 lines · **emu-compared** — levels 0, 0..255 step DS:6096, 255; no retrace wait; DS:6084=0, DS:3D2E=0; emu_palette.py identical
- [x] `18dd:0a75` confirmed_palette_fade_out · depth 2 · 134 B · 13 lines · **emu-compared** — levels 255 down by DS:6096, then 0; DS:6084=0, DS:3D2E=1; emu_palette.py identical
- [x] `18dd:0e30` confirmed_op_14_face_player · depth 2 · 98 B · 1 lines · **emu-compared** — script opcode 0x14 face_player (no operands): owner state=0; direction from 168f:10dc toward player; 168f:108c | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x14 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0e93` confirmed_op_16_set_walk_area · depth 2 · 93 B · 1 lines · **emu-compared** — script opcode 0x16 set_walk_area (bN2): n=b, then n pairs (x,b) -> DS:41A8; 168f:0f3a | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x16 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:10cf` confirmed_op_29_actor_release · depth 2 · 70 B · 16 lines · **emu-compared** — script opcode 0x29 actor_release (no operands): owner!=0: [+0x1A]=0; if [+0xB]!=0xFF 168f:0173(actor) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x29 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1c9f` confirmed_op_12_player_control · depth 2 · 70 B · 15 lines · **emu-compared** — script opcode 0x12 player_control (b): b==0: clear [6098], [2E28]=0xF, 168f:11f2(player); else [2E28] |= DS:4570[b] | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x12 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0418` inferred_script_read_value · depth 3 · 46 B · 12 lines · **emu-compared** — value operand: tag 0B variable, 0C byte, else word
- [x] `18dd:0737` confirmed_op_63_sample · depth 3 · 145 B · 28 lines · **emu-compared** — script opcode 0x63 sample (b): play sample b once | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x63 (contracts/script_commands.md); load callee 2436:000c stand-in, NOT verified | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:07c9` confirmed_op_64_sample_repeat · depth 3 · 132 B · 25 lines · **emu-compared** — script opcode 0x64 sample_repeat (bb): play sample b1 repeating, b2 loops | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x64 (contracts/script_commands.md); load callee 2436:000c stand-in, NOT verified | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1ef6` confirmed_op_set_red_palette · depth 3 · 30 B · 8 lines · **emu-compared** — script opcode wrapper: reads one script value, calls 1d54:0211 (comet opcode o1_setRedPalette) | script opcode 0x65 red_palette (b): 1d54:0211(b) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x65 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1f15` confirmed_op_set_white_palette · depth 3 · 30 B · 8 lines · **emu-compared** — script opcode wrapper: reads one script value, calls 1d54:01b4 (comet opcode o1_setWhitePalette) | script opcode 0x66 white_palette (b): 1d54:01b4(b) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x66 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:04ca` confirmed_op_20_add · depth 4 · 51 B · 15 lines · **emu-compared** — script opcode 0x20 add (IV): var += value | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x20
- [x] `18dd:04fe` confirmed_op_38_or · depth 4 · 51 B · 15 lines · **emu-compared** — script opcode 0x38 or (IV): var |= value | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x38
- [x] `18dd:0532` confirmed_op_39_and · depth 4 · 51 B · 15 lines · **emu-compared** — script opcode 0x39 and (IV): var &= value | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x39
- [x] `18dd:0566` confirmed_op_21_sub · depth 4 · 51 B · 15 lines · **emu-compared** — script opcode 0x21 sub (IV): var -= value | Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x21
- [x] `18dd:1d49` confirmed_show_text · depth 4 · 167 B · 31 lines · **emu-compared** — loads string (table DS:2E16+3, id) into DS:60A2 buffer+4 via 168f:0a97, then measure/show; read, not run | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:21cc` confirmed_script_wait_walk · depth 4 · 108 B · 19 lines · **emu-compared** — flag 1: until owner walk status clear | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:2261` confirmed_script_wait_speech · depth 4 · 147 B · 28 lines · **emu-compared** — flag 0x40: speech finished handling | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1308` confirmed_op_walk_axis · depth 5 · 162 B · 33 lines · **emu-compared** — Step 28 (contracts/actors.md): ops 0x04/0x05: walk one coordinate, keep the other; flag 0x01 waits | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1e18` confirmed_say_actor_text · depth 5 · 126 B · 22 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: actor says text: show_text with the actor colour, then the talk animation (or none if 0xFF), flag 0x40 wait, yield
- [x] `18dd:1ff6` confirmed_op_36_say · depth 5 · 87 B · 14 lines · **emu-compared** — script opcode 0x36 say (wb): text w spoken by owner (1d49), [60E8]=b | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x36 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:2489` inferred_run_script · depth 5 · 195 B · 37 lines · **emu-compared** — run one script until it yields; pending waits first, then fetch/dispatch via DS:43B8; whole data segment equal to model (emu_script.py)
- [x] `18dd:01ac` confirmed_init_scene_scripts · depth 6 · 72 B · 14 lines · **emu-compared** — DS:2E02 = first word / 2 = actor count; 18dd:00be per actor (script pointers), clears state, runs 18dd:2489(0). Read, not run | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:0c13` confirmed_op_35_choice_menu · depth 6 · 395 B · 81 lines · **emu-compared** — script opcode 0x35 choice_menu (wxbbMENU): w -> [60B6], x,b -> [5E58],[5E5A], n=b -> [5E66]; then n x (w text, R target); yield flag 0x10 | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x35 (contracts/script_commands.md); draw callee 1b34:078e stand-in, NOT verified | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1ebb` confirmed_op_52_say_actor · depth 6 · 58 B · 15 lines · **emu-compared** — script opcode 0x52 say_actor (bwb): actor b says text w, talk anim b (1e18) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x52 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:254d` confirmed_run_all_scripts · depth 6 · 37 B · 8 lines · **emu-compared** — calls 2489(n) for n = 1..count-1; called from the tick 168f:23cf | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:01f5` confirmed_load_scene_script · depth 7 · 52 B · 12 lines · **emu-compared** — reads record DS:2DF8 (scene) of the R0n.CC4 file (DS:4236) into DS:4216 (3000 B) via 18dd:000b, then 18dd:01ac (init actors from it) or 1dbc:056d when loading a save. Read, not run | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:084e` confirmed_op_4d_music · depth 11 · 42 B · 13 lines · **emu-compared** — script opcode 0x4D music (b): b==0xFF stop (1d54:002c) else play song b (1d54:006e) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x4D (contracts/script_commands.md); play callee 1d54:006e stand-in, NOT verified | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md
- [x] `18dd:1f34` confirmed_op_59_dialogue_line · depth 13 · 193 B · 30 lines · **emu-compared** — script opcode 0x59 dialogue_line (bwbb): speech with actor 0xA (see contract) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): script op 0x59 (contracts/script_commands.md) | Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200): contracts/script_commands.md

### Cluster 1b34: 31 functions, 31 understood or later, 29 compared

- [x] `1b34:036e` confirmed_clip_reset_full_screen · depth 0 · 20 B · 0 lines · **emu-compared** — Step 36: row added. Verified earlier: ran for real in the clip-player tests (contracts/clip_player.md): clip window x 0..319, y 0..199
- [x] `1b34:03ab` confirmed_text_next_line · depth 0 · 22 B · 11 lines · **emu-compared** — pointer after the next NUL
- [x] `1b34:077c` confirmed_text_state_reset · depth 0 · 17 B · 7 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: DS:3D54 := 0, 3D62 := 0, 3D50 := 0
- [x] `1b34:10d1` confirmed_effect_clip_player · depth 0 · 788 B · 0 lines · **emu-compared** — Step 34: contracts/clip_player.md. Real player vs model 900/900 runs (whole DS, call log, 17 wrong models caught) and all 74 CD uses pixel-identical to our renderer (2558 frames, 6 not renderable); palette section path dead in the data
- [x] `1b34:0324` confirmed_set_font_colour · depth 1 · 22 B · 5 lines · **emu-compared** — 2529:011f(DS:5E6C, colour)
- [x] `1b34:033b` confirmed_set_clip_window · depth 1 · 30 B · 7 lines · **emu-compared** — Step 22: (x1,x2,y1,y2) -> 2000:4960 / 2000:4973; exercised in T3 with actor clips
- [x] `1b34:0483` confirmed_measure_text_block · depth 1 · 223 B · 47 lines · **emu-compared** — sets DS:5EEE half width, 5EF0 height, 3D52 more-text flag, 60C4/60E8 duration, 5E54 next pos
- [x] `1b34:10b9` confirmed_fill_work_screen_black · depth 1 · 23 B · 5 lines · **emu-compared** — Step 34: fill_rect 0,0,320,199 colour 0
- [x] `1b34:035a` confirmed_reset_clip_full · depth 2 · 19 B · 5 lines · **emu-compared** — Step 22: clip 0..319 x 0..199 via 1b34:033b; exercised in T3
- [x] `1b34:0382` confirmed_draw_text_line · depth 2 · 40 B · 8 lines · **emu-compared** — (str far, x, y, colour): set colour then 2529:0014 on DS:59F0
- [x] `1b34:0563` confirmed_draw_speech_frame · depth 2 · 536 B · 44 lines · **emu-compared** — 8x8 tile frame of BULLE.VA2 (elements 0-8); call sequence of 207c:0483 compared (callee stubbed)
- [x] `1b34:0d5c` inferred_get_section_table · depth 2 · 24 B · 5 lines · **emu-compared** — Step 22: wrapper over 168f:055d(file, section 2.., index) | Step 23: = 168f:055d(sprite, section 2, entry) | Step 34: run for real inside the clip player and loader tests
- [x] `1b34:0d75` inferred_draw_animation_record · depth 2 · 424 B · 65 lines · **emu-compared** — Step 23: walks an animation record (section 2): mode 0 plain, 1 morph, 2 scaled, 3 rotated; mode 1 run end to end on all real records (224/224); modes 0/2/3 not run
- [x] `1b34:1504` confirmed_draw_overlay_element0 · depth 2 · 66 B · 10 lines · **emu-compared** — Step 22: draws element 0 of DS:4212 at 0,0 if command count != 0 (the foreground pieces over the RAW holes); emu_scene.py T1 155/155
- [x] `1b34:15f4` inferred_draw_exit_box_outlines · depth 2 · 126 B · 22 lines · **emu-compared** — Step 34: outlines for exit rows of type 3 (outline 0x78 + line 0x7F at the bottom edge); debug-looking overlay, caller 168f:23cf
- [x] `1b34:03c2` confirmed_draw_text_block · depth 3 · 192 B · 40 lines · **emu-compared** — <=3 lines, centred (mode 0) or left; pitch DS:45FE (8); returns y; no word wrap in the game: line breaks are NULs in the text
- [x] `1b34:0ccd` inferred_scroll_transition · depth 3 · 121 B · 18 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: 8 strips of 40 px, arg -1 = new picture from the right
- [x] `1b34:0f1e` inferred_draw_target_line · depth 3 · 125 B · 26 lines · **emu-compared** — Step 34: one line colour 7 from the hero's head to (DS:5EEC, DS:6082) +-1 jitter while DS:3D40; purpose inferred
- [x] `1b34:1547` inferred_load_background_raw · depth 3 · 28 B · 7 lines · **emu-compared** — pak_load_entry_into(D0n.PAK DS:4232, entry DS:2E14, DS:5E82) = the 64,000-byte RAW into the background buffer. Read, not run | Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: 2436:000c(4232,4234,2E14,5E82,5E84) arguments compared
- [x] `1b34:1564` confirmed_load_background_overlay · depth 3 · 53 B · 11 lines · **emu-compared** — frees DS:4212, loads entry DS:2E14+1 (the Fnn.VA2 of the pair) into DS:4212. Read, not run | Step 34: run in the end-to-end loader test
- [x] `1b34:0b52` confirmed_speech_text_tick · depth 4 · 348 B · 60 lines · **emu-compared** — per-tick speech: frame + centred text at speaker (x, y-height-50), duration DS:60C4, text/voice mode DS:568; read, not run | Step 34: run vs model 900/900 (text chain stand-ins), contracts/menu_speech.md
- [x] `1b34:0d47` inferred_scroll_transition_from_right · depth 4 · 10 B · 5 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: 0ccd(-1)
- [x] `1b34:0d52` inferred_scroll_transition_from_left · depth 4 · 9 B · 5 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: 0ccd(0)
- [ ] `1b34:0f9c` inferred_draw_actor · depth 4 · 284 B · 37 lines · **understood** — Step 22: actor record -> element via anim table, own clip, draw_element; run inside T3 (930 frames identical) but the record+6==2 branch (1b34:0d75) and the 0f1e branch were not exercised | Step 35 reach: reachable (reached from 1b34:13e5 (call)); ran for real inside verified harness(es): scene (covered by their whole-memory comparisons; no own contract)
- [x] `1b34:159a` confirmed_load_background · depth 4 · 89 B · 16 lines · **emu-compared** — clear work screen, 1b34:1547 (RAW -> DS:5E82), 1b34:1564 (VA2 -> DS:4212), copy to screen, draw 1b34:1504, redraw. Called by script opcode 0x3A. Read, not run | Step 22: clear, RAW -> DS:5E82, VA2 -> DS:4212, copy to work screen, 1b34:1504 bakes element 0, copy back: the baked buffer is the finished background (contracts/scene_layers.md) | Step 34: end to end on 155 real scenes x2 with real loaders and DOS emulation: contracts/background_loader.md
- [x] `1b34:0003` inferred_frame_flip · depth 5 · 800 B · 91 lines · **emu-compared** — per-frame: swaps palettes at chapter/scene numbers (FLASHBAK/PALI0/CDINTRO/CTU), runs fade-in/out when DS:6084 = 1/2, else present_frame. Read, not run | Step 30: contracts/input_layer.md: end-of-tick present: consumes DS:3D5C (dissolve 2004:0190), zoom modes, fades; read, branches not run | Step 31: run in Unicorn (emu_tick.py): every palette branch, fades, dissolve, zoom selection; callees stubbed, args compared. Supersedes 'read, branches not run'
- [x] `1b34:078e` confirmed_draw_menu_text · depth 5 · 471 B · 58 lines · **emu-compared** — menu rows (DS:4368, 10 B each) built from DS:5E9A texts, drawn left-aligned with 03c2 mode 1; read, not run | Step 34: run vs model 900/900; builds the 10-byte row hit boxes at DS:4368
- [x] `1b34:13e5` confirmed_draw_layers · depth 5 · 286 B · 53 lines · **emu-compared** — Step 22: walks the depth list: actors via 1b34:0f9c, overlay pieces via draw_element / bitmap blit; whole frame identical 930/930 (emu_scene.py T3); the 1b34:0f1e tail was not run
- [x] `1b34:0966` confirmed_menu_update · depth 7 · 491 B · 43 lines · **emu-compared** — Step 34: choice-menu keys / mouse / selection, run vs model 900/900
- [x] `1b34:0caf` confirmed_frame_housekeeping · depth 8 · 29 B · 10 lines · **emu-compared** — Step 34: contracts/menu_speech.md: speech tick if DS:3D50 or 3D62, menu update if DS:3D54
- [ ] `1b34:1143` caseD_0 · depth 11 · 673 B · 126 lines · **understood** — Step 33: this Ghidra function starts in the middle of an instruction of inferred_effect_clip_player (1b34:10d1..13e4); boundary wrong | Step 34: not a function: starts inside 1b34:10d1 (confirmed_effect_clip_player) | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 1c9b: 1 functions, 0 understood or later, 0 compared

- [ ] `1c9b:0003` (no Ghidra function) · depth 0 · 25 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (25 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1c9c: 5 functions, 5 understood or later, 5 compared

- [x] `1c9c:004b` inferred_reach_rect · depth 0 · 228 B · 52 lines · **emu-compared** — Step 28 (contracts/actors.md): rectangle in front of the player by facing direction (DS:2E5C) used to find the hot spot to act on; read only | Step 29: emu 6000/6000; comet calcSightRect agrees 0/100000 diffs
- [x] `1c9c:000c` inferred_show_text_timed · depth 2 · 62 B · 15 lines · **emu-compared** — shows string with fixed colour 21 and given duration; read, not run | Step 29: emu 6000/6000 (1d03, 0483 hooked)
- [x] `1c9c:0130` inferred_hover_hotspot · depth 3 · 196 B · 35 lines · **emu-compared** — Step 28 (contracts/actors.md): hot spot under the reach rectangle: highlight DS:3D40, with arg 1 show its text; read only | Step 29: emu 6000/6000 (outside calls hooked)
- [x] `1c9c:01f5` inferred_take_hotspot · depth 3 · 165 B · 24 lines · **emu-compared** — Step 28 (contracts/actors.md): verb flag DS:60DA: type-0 hot spot -> variable 2000+id = 1, hot spot removed, text shown; read only | Step 29: emu 6000/6000 (outside calls hooked)
- [x] `1c9c:029b` inferred_look_hotspot · depth 4 · 10 B · 5 lines · **emu-compared** — Step 28 (contracts/actors.md): verb flag DS:60E2: calls 1c9c:0130(1); read only | Step 29: emu 6000/6000

### Cluster 1cc6: 12 functions, 12 understood or later, 12 compared

- [x] `1cc6:0008` confirmed_equal_flags · depth 0 · 43 B · 9 lines · **emu-compared** — Step 28 (contracts/actors.md): bit0 x equal, bit1 y equal; 6000/6000
- [x] `1cc6:0170` confirmed_clamp_to_walk_area · depth 0 · 177 B · 25 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: clamp a walk target into x 1+w..0x13E-w and below the floor line (table DS:339E) at both ends, y <= 199
- [x] `1cc6:0222` confirmed_save_walk_target · depth 0 · 45 B · 13 lines · **emu-compared** — Step 28 (contracts/actors.md): remember the previous target once
- [x] `1cc6:033e` confirmed_collide_edges · depth 0 · 181 B · 37 lines · **emu-compared** — Step 28 (contracts/actors.md): walk-area line / screen bottom test -> class 1/2
- [x] `1cc6:03f4` confirmed_collide_actors · depth 1 · 194 B · 1 lines · **emu-compared** — Step 28 (contracts/actors.md): other active actors (class 6)
- [x] `1cc6:04b7` confirmed_collide_blocks · depth 1 · 186 B · 1 lines · **emu-compared** — Step 28 (contracts/actors.md): DS:3544 blocking rectangles (class 3)
- [x] `1cc6:0572` inferred_hotspot_hit · depth 1 · 120 B · 29 lines · **emu-compared** — Step 28 (contracts/actors.md): DS:32FE rows type 1: 16x16 box around (x,y) vs a rectangle -> 0x500|row; read only | Step 29: emu 6000/6000
- [x] `1cc6:05eb` confirmed_collide_exits · depth 2 · 228 B · 50 lines · **emu-compared** — Step 28 (contracts/actors.md): exit rows by side (class 4)
- [x] `1cc6:0034` confirmed_filter_walk_dest · depth 3 · 315 B · 33 lines · **emu-compared** — Step 28 (contracts/actors.md): clamp target into the walk area (skipped when touching an exit)
- [x] `1cc6:06d0` confirmed_collide · depth 3 · 149 B · 27 lines · **emu-compared** — Step 28 (contracts/actors.md): combined collision classification
- [x] `1cc6:0250` confirmed_actor_walk_to · depth 4 · 237 B · 43 lines · **emu-compared** — Step 28 (contracts/actors.md): start a walk; returns 0 if already there
- [x] `1cc6:0766` confirmed_collide_react · depth 6 · 160 B · 20 lines · **emu-compared** — Step 28 (contracts/actors.md): store class, player exit -> 1480

### Cluster 1d46: 4 functions, 0 understood or later, 0 compared

- [ ] `1d46:0007` (no Ghidra function) · depth 0 · 19 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (19 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `1d46:0036` FUN_1d46_0036 · depth 0 · 71 B · 14 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `1d46:007e` FUN_1d46_007e · depth 1 · 55 B · 7 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `1d46:00b6` FUN_1d46_00b6 · depth 1 · 56 B · 6 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 1d54: 17 functions, 17 understood or later, 16 compared

- [x] `1d54:0645` confirmed_sub_clamped_at_0x1a · depth 0 · 46 B · 12 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:000f` inferred_music_set_volume · depth 1 · 28 B · 6 lines · **emu-compared** — DS:2E0E=v; command (v,0,0x2000); script op 0x4E; run
- [x] `1d54:002c` inferred_music_stop · depth 1 · 16 B · 5 lines · **emu-compared** — command (0,0,0x40); script op 0x4D with 0xFF; run
- [x] `1d54:0103` confirmed_music_jingle · depth 1 · 79 B · 10 lines · **emu-compared** — script op 0x2E: duck volume to 50 then start SFX n; read | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_music_wrappers.md
- [ ] `1d54:0153` inferred_music_jingle_loop · depth 1 · 79 B · 10 lines · **understood** — twin of 1d54:0103 with flag 0xA0; no callers | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `1d54:03ee` inferred_lightning_bolt · depth 1 · 181 B · 24 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:0614` inferred_energy_counter_tick · depth 1 · 48 B · 10 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; who reads DS:2E6E is unknown
- [x] `1d54:0674` confirmed_set_palette · depth 1 · 24 B · 5 lines · **emu-compared** — set_dac(p,0,256): the only palette setter the game calls; emu_palette.py identical (also on the 4 real PALs)
- [x] `1d54:01b4` confirmed_set_white_palette · depth 2 · 92 B · 14 lines · **emu-compared** — b + ((256-b)/16)*level into DS:5E5E, set_palette; multiples of 16 wrap to 0 at level 16; emu_palette.py identical
- [x] `1d54:0211` confirmed_set_red_palette · depth 2 · 49 B · 7 lines · **emu-compared** — stores level in DS:2E2C, tint of DS:5E76 into DS:5E5E, set_palette; script op 'set red palette' (name from comet opcode, code read here)
- [x] `1d54:04a4` inferred_lightning_tick · depth 2 · 104 B · 23 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:0243` inferred_spark_respawn · depth 3 · 93 B · 17 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:050d` inferred_noise_rect · depth 3 · 216 B · 26 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:02a1` inferred_sparks_start · depth 4 · 79 B · 16 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md; this is script native call 1 (18dd:0447)
- [x] `1d54:02f1` inferred_sparks_tick · depth 4 · 252 B · 42 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:05e6` inferred_noise_rect_from_vars · depth 4 · 29 B · 6 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md
- [x] `1d54:006e` confirmed_music_play · depth 10 · 148 B · 24 lines · **emu-compared** — play MUS.PAK entry n only if the query (0,0,0x10) returns -1:-1; query and commands run | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log + INT F0h registers): contracts/step35_music_wrappers.md

### Cluster 1d57: 1 functions, 0 understood or later, 0 compared

- [ ] `1d57:000d` (no Ghidra function) · depth 0 · 49 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (49 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1d6e: 1 functions, 0 understood or later, 0 compared

- [ ] `1d6e:0003` (no Ghidra function) · depth 0 · 17 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (17 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1db4: 1 functions, 0 understood or later, 0 compared

- [ ] `1db4:0004` (no Ghidra function) · depth 0 · 16 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (16 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1dbc: 11 functions, 10 understood or later, 10 compared

- [ ] `1dbc:000d` (no Ghidra function) · depth 0 · 128 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (128 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [x] `1dbc:056d` confirmed_rebase_script_records · depth 0 · 122 B · 27 lines · **emu-compared** — Step 32 read only | Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: after a saved game was read: every script record gets start := record base + its table offset, IP := start + (old IP - old start), both in the record segment DS:4218
- [x] `1dbc:06ab` inferred_xor_scramble · depth 0 · 52 B · 12 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: byte i ^= 5*(i+1)
- [x] `1dbc:008d` inferred_dialog_frame_draw · depth 1 · 230 B · 12 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `1dbc:05e8` inferred_reload_resource_slots · depth 1 · 117 B · 26 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `1dbc:065e` confirmed_free_resource_slots_and_reload · depth 2 · 76 B · 18 lines · **emu-compared** — Step 32 read only | Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: free ALL kind-0 slot buffers (pointers kept) and reload every slot (memory compaction); only used by 168f:0410
- [x] `1dbc:0a37` inferred_game_state_write · depth 2 · 149 B · 26 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: 3902 B DS:2DEE.. XOR-scrambled
- [x] `1dbc:06e0` confirmed_exit_random_wipe · depth 3 · 533 B · 70 lines · **emu-compared** — Step 32 read only (exit visual effect, random) | Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: exit wipe: 30 passes x 200 rows of black spans (random centre per pass, width grows with the pass number), edges in colour 0x87, drawn straight onto the display, no waiting
- [x] `1dbc:0174` inferred_menu_return_to_dos_confirm · depth 10 · 795 B · 497 lines · **emu-compared** — Step 31: read only: language-dependent texts by DS:564; role (quit?) is a guess; not run | Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: 'RETURN TO DOS ?'
- [x] `1dbc:08f6` inferred_game_state_read · depth 10 · 320 B · 42 lines · **emu-compared** — Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md
- [x] `1dbc:0490` inferred_file_error_prompt_hook · depth 11 · 220 B · 24 lines · **emu-compared** — critical-error/open-failure handler at DS:59F8; two-phase; draws message and waits; read | Step 32 emu-compared (Unicorn vs menus_model, 3 seeds): contracts/menus.md: hook of the file-open wrapper (disc handler)

### Cluster 1e68: 1 functions, 1 understood or later, 1 compared

- [x] `1e68:000d` confirmed_build_morph_element · depth 0 · 1612 B · 1 lines · **emu-compared** — Step 23: builds the merged element (two section-0 elements, A/B points) for 207c:06ad; bytes identical to tools/morph.py on 322 real + 58 fuzz cases

### Cluster 1ecd: 1 functions, 1 understood or later, 1 compared

- [x] `1ecd:000a` inferred_pak_load_entry · depth 2 · 880 B · 99 lines · **emu-compared** — PAK entry loader (name,index)->far ptr; contracts/1ecd_000a.md. Unicorn + emulated int21h: 884/884 CD and 774/774 floppy entries pass (contents, in-place layout, resize); pointer fix-up checked on floppy RES.PAK#0. Not seen in DOSBox-X.

### Cluster 1f04: 12 functions, 10 understood or later, 10 compared

- [x] `1f04:000b` inferred_ems_map_four_pages · depth 1 · 59 B · 9 lines · **emu-compared** — Step 32
- [x] `1f04:0047` inferred_voice_patch_header · depth 1 · 95 B · 18 lines · **emu-compared** — Step 32
- [x] `1f04:00a7` inferred_voice_file_close · depth 1 · 49 B · 9 lines · **emu-compared** — Step 32
- [x] `1f04:01d4` inferred_voice_stop · depth 1 · 47 B · 14 lines · **emu-compared** — Step 32: contracts/voice.md
- [ ] `1f04:0799` FUN_1f04_0799 · depth 1 · 108 B · 14 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `1f04:0204` inferred_voice_load_and_start · depth 2 · 547 B · 88 lines · **emu-compared** — Step 32 (synthetic NAR-shaped files)
- [x] `1f04:0428` inferred_voice_play_entry · depth 3 · 156 B · 29 lines · **emu-compared** — Step 32
- [x] `1f04:04c5` inferred_voice_next_piece · depth 3 · 80 B · 10 lines · **emu-compared** — Step 32
- [ ] `1f04:0806` FUN_1f04_0806 · depth 3 · 121 B · 26 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `1f04:0516` inferred_voice_tick · depth 4 · 98 B · 19 lines · **emu-compared** — Step 32; lip-sync peek byte role unproven
- [x] `1f04:0579` confirmed_voice_only_menu_draw · depth 4 · 543 B · 48 lines · **emu-compared** — Step 34: numbered A,B,C buttons for voice-only mode (DS:568 == 2), plays the voice of the selected choice
- [x] `1f04:00d9` inferred_voice_file_open · depth 10 · 250 B · 36 lines · **emu-compared** — Step 32

### Cluster 1f8c: 5 functions, 2 understood or later, 2 compared

- [ ] `1f8c:0000` (no Ghidra function) · depth 0 · 63 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (63 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [x] `1f8c:0078` inferred_voice_reset_peek_offset · depth 0 · 12 B · 6 lines · **emu-compared** — Step 32
- [x] `1f8c:0085` inferred_voice_peek_byte · depth 0 · 25 B · 4 lines · **emu-compared** — Step 32
- [ ] `1f8c:003f` FUN_1f8c_003f · depth 1 · 35 B · 8 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 45 of 65; reached from 1062:05ef (call)
- [ ] `1f8c:0063` FUN_1f8c_0063 · depth 1 · 20 B · 5 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 20 of 65; reached from 168f:0263 (call)

### Cluster 1f95: 1 functions, 1 understood or later, 1 compared

- [x] `1f95:000f` confirmed_hit_test_rects · depth 0 · 139 B · 21 lines · **emu-compared** — Unicorn: 3336/3336 points incl. edges vs model

### Cluster 1f9e: 1 functions, 0 understood or later, 0 compared

- [ ] `1f9e:000b` FUN_1f9e_000b · depth 7 · 291 B · 41 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 25 of 65; reached from 1062:01c2 (call)

### Cluster 1fb1: 6 functions, 6 understood or later, 5 compared

- [ ] `1fb1:0000` inferred_sample_driver_detect · depth 0 · 53 B · 17 lines · int f1 · **understood** — IFGM check on vector F1h, INT F1h AH=0 -> DS:4664; read | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 37 of 65; reached from 168f:0ccd (call)
- [x] `1fb1:0036` inferred_sample_play_once · depth 0 · 27 B · 11 lines · int f1 · **emu-compared** — INT F1h AH=6 CX=1 ES:SI=VOC image; run with INT hook
- [x] `1fb1:0052` inferred_sample_play_repeat · depth 0 · 27 B · 11 lines · int f1 · **emu-compared** — INT F1h AH=6 CX=count; run with INT hook
- [x] `1fb1:006e` inferred_sample_driver_detach · depth 0 · 13 B · 11 lines · int f1 · **emu-compared** — INT F1h AH=4; run with INT hook
- [x] `1fb1:007c` inferred_sample_stop · depth 0 · 13 B · 11 lines · int f1 · **emu-compared** — INT F1h AH=8; run with INT hook
- [x] `1fb1:00b5` inferred_sample_is_playing · depth 0 · 13 B · 11 lines · int f1 · **emu-compared** — INT F1h AH=0Eh, returns driver AX; run with INT hook

### Cluster 1fb9: 1 functions, 0 understood or later, 0 compared

- [ ] `1fb9:000a` (no Ghidra function) · depth 0 · 21 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (21 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1fbb: 1 functions, 0 understood or later, 0 compared

- [ ] `1fbb:0000` (no Ghidra function) · depth 0 · 21 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (21 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1fbd: 1 functions, 0 understood or later, 0 compared

- [ ] `1fbd:0003` (no Ghidra function) · depth 0 · 16 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (16 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1fbe: 1 functions, 0 understood or later, 0 compared

- [ ] `1fbe:0004` (no Ghidra function) · depth 0 · 15 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (15 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 1fc3: 5 functions, 1 understood or later, 1 compared

- [ ] `1fc3:023d` FUN_1fc3_023d · depth 0 · 122 B · 69 lines · **untouched** — Step 35 reach: reachable (reached from 1fc3:000a (call)); ran for real inside verified harness(es): draw, draw_flips, interp, raster (covered by their whole-memory comparisons; no own contract)
- [ ] `1fc3:02b8` FUN_1fc3_02b8 · depth 0 · 123 B · 69 lines · **untouched** — Step 35 reach: reachable (reached from 1fc3:000a (call)); ran for real inside verified harness(es): draw, draw_flips, interp, raster (covered by their whole-memory comparisons; no own contract)
- [ ] `1fc3:0334` FUN_1fc3_0334 · depth 0 · 113 B · 59 lines · **untouched** — Step 35 reach: reachable (reached from 1fc3:000a (call)); ran for real inside verified harness(es): draw, draw_flips, interp, raster (covered by their whole-memory comparisons; no own contract)
- [ ] `1fc3:03a6` FUN_1fc3_03a6 · depth 0 · 105 B · 59 lines · **untouched** — Step 35 reach: reachable (reached from 1fc3:000a (call)); ran for real inside verified harness(es): draw, draw_flips, interp, raster (covered by their whole-memory comparisons; no own contract)
- [x] `1fc3:000a` confirmed_poly_fill · depth 1 · 562 B · 197 lines · **emu-compared**

### Cluster 2003: 1 functions, 0 understood or later, 0 compared

- [ ] `2003:000f` (no Ghidra function) · depth 0 · 9 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (9 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2004: 18 functions, 13 understood or later, 13 compared

- [ ] `2004:0008` FUN_2004_0008 · depth 0 · 18 B · 4 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 55 of 65; reached from 168f:0ccd (call)
- [x] `2004:001b` inferred_screen_shift_left · depth 0 · 61 B · 28 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: shift work screen left by n
- [x] `2004:0059` inferred_screen_shift_right · depth 0 · 60 B · 31 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: shift right by n (backward MOVSW)
- [x] `2004:0096` inferred_screen_edge_from_bg_right · depth 0 · 70 B · 33 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: (width, off): background columns off.. to the right edge
- [x] `2004:00dd` inferred_screen_edge_from_bg_left · depth 0 · 72 B · 33 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: (width, off): background columns 320-off-width.. to the left edge
- [x] `2004:0126` confirmed_copy_background_to_screen · depth 0 · 50 B · 33 lines · **emu-compared** — Step 22: DS:5E82 -> work screen DS:59F0 (MOVSW path; MOVSD path read only); emu_scene.py T0 155/155
- [ ] `2004:01d8` FUN_2004_01d8 · depth 0 · 32 B · 20 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `2004:01f9` inferred_background_gradient_colour15 · depth 0 · 60 B · 46 lines · **emu-compared** — Step 34: when DS:2E22 != 0 recolours colour-15 pixels of the background buffer into a 0xFF..0xE0 gradient; run on 155 scenes
- [x] `2004:0236` inferred_zoom_4x · depth 0 · 114 B · 58 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: zoom mode 3, 80x50 window
- [x] `2004:02a9` inferred_zoom_3x · depth 0 · 120 B · 85 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: zoom mode 2, 106x66 window, last two rows black
- [x] `2004:0322` inferred_zoom_2x · depth 0 · 95 B · 56 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: zoom mode 1, 160x100 window, 300x3 centres
- [ ] `2004:0382` FUN_2004_0382 · depth 0 · 40 B · 20 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2004:03ab` FUN_2004_03ab · depth 0 · 105 B · 21 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `2004:0415` confirmed_palette_tint_red · depth 0 · 104 B · 30 lines · **emu-compared** — red -> (R+G+B+100)/4 by level/16, green/blue * (16-level)/16; emu_palette.py identical
- [x] `2004:047e` confirmed_floor_line · depth 0 · 105 B · 74 lines · **emu-compared** — Step 28 (contracts/actors.md): polyline -> floor[x] table; quirk: last byte = x1 low byte if last segment vertical; 557/557 incl. all 257 real walk areas
- [x] `2004:04e8` confirmed_draw_dotted_line_clipped · depth 0 · 498 B · 155 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 4000, whole data segment + outside-call log + screen segment, divide faults predicted): contracts/step35_present_and_dotted_line.md; the pointing line is dotted (2 on, 2 off)
- [ ] `2004:06db` FUN_2004_06db · depth 0 · 34 B · 13 lines · int 21 · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 46 of 65; reached from 168f:0ccd (call)
- [x] `2004:0190` inferred_dissolve_transition · depth 1 · 71 B · 30 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: consumer of DS:3D5C: 7 phases every 7th byte, 2 retrace waits each; comet uses stride 6

### Cluster 2019: 1 functions, 0 understood or later, 0 compared

- [ ] `2019:0009` (no Ghidra function) · depth 0 · 55 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (55 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2073: 4 functions, 4 understood or later, 4 compared

- [x] `2073:000e` confirmed_scale_palette · depth 0 · 50 B · 24 lines · **emu-compared** — dst = (src*level)>>8 per byte; level 255 -> 254 not exact copy; emu_palette.py identical
- [x] `2073:0041` confirmed_set_dac_outsb_unused · depth 0 · 31 B · 15 lines · **emu-compared** — dead code: REP OUTSB of a 6-bit table; emu_palette.py
- [x] `2073:0061` confirmed_shift_palette_unused · depth 0 · 37 B · 24 lines · **emu-compared** — dead code: >>2 in place on 256 colours; emu_palette.py
- [x] `2073:0087` confirmed_wait_vretrace_2073 · depth 0 · 17 B · 11 lines · **emu-compared** — IN 3DA until bit3 clear then set; used only by fade_group 18dd:0a12; emu_palette.py identical

### Cluster 207c: 14 functions, 8 understood or later, 8 compared

- [x] `207c:0413` confirmed_patch_flip_code_a · depth 0 · 55 B · 17 lines · **emu-compared** — self-modifying flip patcher | Step 19: flips verified: 34,641 draws identical
- [x] `207c:044b` confirmed_patch_flip_code_b · depth 0 · 55 B · 17 lines · **emu-compared** — self-modifying flip patcher (second routine) | Step 19: flips verified: 34,641 draws identical | second patcher; its sites are in the scaled loop only (rotated ignores flips)
- [x] `207c:06ad` confirmed_draw_element_interpolated · depth 0 · 146 B · 54 lines · **emu-compared** — Step 23: reads the merged buffer from 1e68:000d, not a VA2 section; emu-compared on 23 real morph records + fuzz (contracts/207c_drawing.md)
- [ ] `207c:08f2` inferred_draw_cmd_skip256 · depth 0 · 12 B · 5 lines · **untouched** — Step 35 reach: reachable (reached from 207c:0483 (cs-table)); ran for real inside verified harness(es): draw_flips (covered by their whole-memory comparisons; no own contract)
- [x] `207c:0483` confirmed_draw_element · depth 1 · 135 B · 48 lines · **emu-compared** — vector element draw, contracts/207c_drawing.md; format verified on 20k elements | 12118 draws of the real routine (all 558 non-type-10 CD sprites + puzzle sprite, random positions/clips) identical to our renderer; flip flags and type 10 not covered | Step 19: flip flags 0x8000/0x2000 + element flags 0x10/0x20/0x80 verified: 34,641/34,641 real draws identical (all 615 CD files, 4 flip combos), 2,824 synthetic; mirrored bitmaps >=300 B skipped (work-buffer overrun quirk)
- [x] `207c:050b` confirmed_draw_element_scaled · depth 1 · 147 B · 47 lines · **emu-compared** — 8.8 scale | Step 19: scaled variant 4,268 draws identical incl. flips; no zero-count test (empty element crashes); handlers read stale CS:[12]
- [x] `207c:059f` confirmed_draw_element_rotated · depth 1 · 269 B · 61 lines · **emu-compared** — rotation via sine table DS:4B34 | Step 19: rotated variant identical; flip flags have no effect (no patch sites); same quirks as scaled
- [ ] `207c:07c4` inferred_draw_cmd_polyline · depth 1 · 42 B · 17 lines · **untouched** — Step 35 reach: reachable (reached from 207c:0483 (cs-table)); ran for real inside verified harness(es): draw, draw_flips, interp, step34_clip_real (covered by their whole-memory comparisons; no own contract)
- [ ] `207c:07ef` inferred_draw_cmd_pixels · depth 1 · 41 B · 19 lines · **untouched** — Step 35 reach: reachable (reached from 207c:0483 (cs-table)); ran for real inside verified harness(es): draw, draw_flips, interp, step34_clip_real (covered by their whole-memory comparisons; no own contract)
- [x] `207c:0856` confirmed_draw_cmd_bitmap · depth 1 · 93 B · 29 lines · **emu-compared** — Step 19: type-1 flips verified (x -= width, y += height, index ^= flags)
- [ ] `207c:08b4` inferred_draw_cmd_bitmap2 · depth 1 · 61 B · 21 lines · **untouched** — Step 35 reach: reachable (reached from 207c:0483 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real (covered by their whole-memory comparisons; no own contract)
- [ ] `207c:0740` inferred_draw_cmd_polygon · depth 2 · 63 B · 16 lines · **untouched** — Step 35 reach: reachable (reached from 207c:0483 (cs-table)); ran for real inside verified harness(es): draw, draw_flips, interp, scene (covered by their whole-memory comparisons; no own contract)
- [ ] `207c:0780` inferred_draw_cmd_rect · depth 2 · 67 B · 29 lines · **untouched** — Step 35 reach: reachable (reached from 207c:0483 (cs-table)); ran for real inside verified harness(es): draw, draw_flips, interp, scene (covered by their whole-memory comparisons; no own contract)
- [x] `207c:0819` confirmed_draw_cmd_subelement · depth 2 · 60 B · 19 lines · **emu-compared** — Step 19: nested flip propagation verified (flags ORed, state restored)

### Cluster 210c: 28 functions, 2 understood or later, 1 compared

- [x] `210c:0678` confirmed_blit_bitmap_type10 · depth 0 · 106 B · 44 lines · **emu-compared**
- [ ] `210c:06e3` inferred_blit_bitmap_type10_draw_only · depth 0 · 106 B · 42 lines · **understood** — sibling of 210c:0678 that always draws (mask 0x3C instead of 0x3E); no callers found | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `210c:074e` inferred_type10_fragment_00_draw · depth 0 · 113 B · 58 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:07c0` inferred_type10_fragment_01_draw · depth 0 · 113 B · 58 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0832` inferred_type10_fragment_02_draw · depth 0 · 123 B · 65 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:08ae` inferred_type10_fragment_03_draw · depth 0 · 123 B · 65 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:092a` inferred_type10_fragment_04_draw · depth 0 · 78 B · 39 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0979` inferred_type10_fragment_05_draw · depth 0 · 78 B · 39 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:09c8` inferred_type10_fragment_06_draw · depth 0 · 84 B · 39 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0a1d` inferred_type10_fragment_07_draw · depth 0 · 53 B · 30 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0a53` inferred_type10_fragment_08_draw · depth 0 · 53 B · 30 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0a89` inferred_type10_fragment_09_draw · depth 0 · 70 B · 45 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0ad0` inferred_type10_fragment_10_draw · depth 0 · 70 B · 45 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0b17` inferred_type10_fragment_11_draw · depth 0 · 78 B · 39 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0b66` inferred_type10_fragment_12_draw · depth 0 · 21 B · 19 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0b7c` inferred_type10_fragment_00_skip · depth 0 · 113 B · 22 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0bee` inferred_type10_fragment_01_skip · depth 0 · 113 B · 22 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0c60` inferred_type10_fragment_02_skip · depth 0 · 123 B · 23 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0cdc` inferred_type10_fragment_03_skip · depth 0 · 123 B · 23 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0d58` inferred_type10_fragment_04_skip · depth 0 · 78 B · 17 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0da7` inferred_type10_fragment_05_skip · depth 0 · 78 B · 17 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0df6` inferred_type10_fragment_06_skip · depth 0 · 49 B · 17 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0e4b` inferred_type10_fragment_07_skip · depth 0 · 53 B · 15 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0e81` inferred_type10_fragment_08_skip · depth 0 · 53 B · 15 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0eb7` inferred_type10_fragment_09_skip · depth 0 · 70 B · 24 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0efe` inferred_type10_fragment_10_skip · depth 0 · 70 B · 24 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0f45` inferred_type10_fragment_11_skip · depth 0 · 78 B · 18 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)
- [ ] `210c:0f94` inferred_type10_fragment_12_skip · depth 0 · 10 B · 9 lines · **untouched** — Step 35 reach: reachable (reached from 210c:0678 (cs-table)); ran for real inside verified harness(es): draw_flips, step34_clip_real, type10 (covered by their whole-memory comparisons; no own contract)

### Cluster 21ee: 1 functions, 0 understood or later, 0 compared

- [ ] `21ee:0007` (no Ghidra function) · depth 0 · 36 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (36 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2205: 1 functions, 0 understood or later, 0 compared

- [ ] `2205:000e` (no Ghidra function) · depth 0 · 121 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (121 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 220d: 1 functions, 0 understood or later, 0 compared

- [ ] `220d:000d` (no Ghidra function) · depth 0 · 138 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (138 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2216: 8 functions, 2 understood or later, 0 compared

- [ ] `2216:0008` FUN_2216_0008 · depth 0 · 28 B · 8 lines · int 2f · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 49 of 65; reached from 2216:00e5 (call)
- [ ] `2216:006f` inferred_mscdex_first_cd_drive · depth 0 · 24 B · 14 lines · int 2f · **understood** — int 2Fh AX=1500h; returns first CD drive letter or 0xFFFF | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 18 of 65; reached from 1062:09d4 (call)
- [ ] `2216:0208` FUN_2216_0208 · depth 0 · 23 B · 7 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2216:00e5` FUN_2216_00e5 · depth 1 · 48 B · 15 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 16 of 65; reached from 168f:0263 (call)
- [ ] `2216:0116` FUN_2216_0116 · depth 1 · 78 B · 21 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2216:01b4` inferred_cd_stop_audio_retry · depth 1 · 22 B · 10 lines · **understood** — Step 32 read only (MSCDEX request 0x85, meaning inferred); stub in tests | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 12 of 65; reached from 1dbc:0490 (call)
- [ ] `2216:01cb` FUN_2216_01cb · depth 1 · 60 B · 15 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2216:0165` FUN_2216_0165 · depth 2 · 78 B · 16 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 2218: 1 functions, 0 understood or later, 0 compared

- [ ] `2218:0005` (no Ghidra function) · depth 0 · 74 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (74 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 221e: 1 functions, 0 understood or later, 0 compared

- [ ] `221e:0008` (no Ghidra function) · depth 0 · 93 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (93 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2238: 6 functions, 2 understood or later, 1 compared

- [ ] `2238:0000` (no Ghidra function) · depth 0 · 48 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (48 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `2238:0030` FUN_2238_0030 · depth 0 · 8 B · 7 lines · int 67 · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 62 of 65; reached from 1062:05ef (call)
- [ ] `2238:0039` FUN_2238_0039 · depth 0 · 6 B · 8 lines · int 67 · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 63 of 65; reached from 1062:01c2 (call)
- [ ] `2238:0040` FUN_2238_0040 · depth 0 · 13 B · 8 lines · int 67 · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 57 of 65; reached from 1062:05ef (call)
- [ ] `2238:004e` inferred_ems_release_handle · depth 0 · 12 B · 8 lines · int 67 · **understood** — Step 32 read only | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 21 of 65; reached from 168f:0263 (call)
- [x] `2238:005b` inferred_ems_map_page · depth 0 · 18 B · 7 lines · int 67 · **emu-compared** — Step 32 via INT 67h hook

### Cluster 223e: 10 functions, 10 understood or later, 10 compared

- [x] `223e:01d4` inferred_keyboard_isr · depth 0 · 223 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: keyboard ISR INT 9: key table cs:000E types 1-4, translate table cs:0144 when DS:5A20, last key DS:5A06 cleared by any release, Ctrl+Alt+Del -> FFFF:0000, chain via 5A0A. 18000/18000, 7 wrong models caught | Step 36: a tail of this routine lies past the ledger size (gap piece at 2269:0003 ran in the input tests)
- [x] `223e:02d3` inferred_key_table_install · depth 0 · 41 B · 17 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: installs (scan, word) triplets from a far pointer up to scan 0; CD game installs only 4 arrow keys from DS:B4
- [x] `223e:0365` inferred_keyboard_hook_remove · depth 0 · 14 B · 7 lines · int 21 · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: restore INT 9 vector
- [x] `223e:0374` inferred_key_cursor_hook · depth 0 · 13 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: timer hook, keys move the cursor (dead in the CD game: no type-2 key installed)
- [x] `223e:0381` inferred_key_cursor_step · depth 0 · 43 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: helper of 0374
- [x] `223e:03ac` inferred_cursor_clamp · depth 0 · 59 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: clamp DS:5A14/16 to 0..319 / 0..199 if DS:5A10
- [x] `223e:03e7` inferred_mouse_poll_hook · depth 0 · 64 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: timer hook: INT 33h fn 3 buttons -> DS:5A0C (0,2,1,3) and 5A02 bit 7; fn 0Bh motion -> 5A14/16
- [x] `223e:0427` inferred_key_table_clear · depth 0 · 24 B · 13 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: zero cs:000E..010D
- [x] `223e:0303` inferred_keyboard_hook_install · depth 2 · 48 B · 14 lines · int 21 · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: timer hook 0374, save INT 9, install 01d4
- [x] `223e:0334` inferred_input_init · depth 3 · 48 B · 12 lines · int 33 · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared (whole DS + call log); see re/emu_input_result.txt: INT 33h presence (vector not null, first byte != CF) -> reset + mouse timer hook 03e7; then always 0303

### Cluster 226d: 1 functions, 0 understood or later, 0 compared

- [ ] `226d:000d` (no Ghidra function) · depth 0 · 6 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (6 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2282: 11 functions, 11 understood or later, 11 compared

- [x] `2282:041b` inferred_cursor_set_shape · depth 0 · 104 B · 42 lines · **emu-compared** — Step 29: cursor shape select (0xFF none, 0 = far pointer arg copied into the cursor, n = DS:5978 table); hooked, args compared | Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: cursor set shape (returns old pointer in DX:AX; idx 0 copies 256 words to cs:21B)
- [x] `2282:0530` inferred_cursor_hook_before_flip · depth 0 · 19 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md: cursor hooks / timer draw, read not run | Step 31: contracts/pointer_draw.md; real routines vs model (emu_cursor_draw.py), whole data segment + cs state + 3 screens
- [x] `2282:0543` inferred_cursor_hook_after_flip · depth 0 · 60 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md: cursor hooks / timer draw, read not run | Step 31: contracts/pointer_draw.md; real routines vs model (emu_cursor_draw.py), whole data segment + cs state + 3 screens
- [x] `2282:057f` inferred_pointer_draw_on_display · depth 0 · 53 B · 0 lines · **emu-compared** — Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md, emu_cursor_draw_result.txt)
- [x] `2282:05b4` inferred_pointer_hook_draw_work · depth 0 · 156 B · 0 lines · **emu-compared** — Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md)
- [x] `2282:0650` inferred_cursor_restore_background · depth 0 · 56 B · 32 lines · **emu-compared** — Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: put the saved 16x16 pixels back
- [x] `2282:0689` inferred_pointer_save_under · depth 0 · 94 B · 0 lines · **emu-compared** — Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md)
- [x] `2282:06e7` inferred_cursor_timer_draw · depth 0 · 175 B · 0 lines · **emu-compared** — Step 30: contracts/input_layer.md: cursor hooks / timer draw, read not run | Step 31: contracts/pointer_draw.md; real routines vs model (emu_cursor_draw.py), whole data segment + cs state + 3 screens
- [x] `2282:0796` inferred_pointer_draw_shape · depth 0 · 188 B · 0 lines · **emu-compared** — Step 36: row added. Verified in Step 31 (contracts/pointer_draw.md)
- [x] `2282:0485` inferred_cursor_show_hide · depth 1 · 103 B · 18 lines · **emu-compared** — b==0 show at mouse pos, else hide | Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: segment word 0 = show, non-zero = hide (restores saved pixels via 0650)
- [x] `2282:04ed` inferred_cursor_install_hooks · depth 2 · 66 B · 12 lines · **emu-compared** — software cursor: pre/post flip hooks 2282:0530/0543 | Step 30: contracts/input_layer.md; emu-compared; see re/emu_scenestart_result.txt: install cursor timer hook 06e7, DS:5A22/26 hooks 0530/0543

### Cluster 2307: 1 functions, 1 understood or later, 0 compared

- [ ] `2307:0002` inferred_unload_sound_drivers · depth 1 · 109 B · 16 lines · int f0,f1 · **understood** — INT F0h AX=0E00h and INT F1h AX=0200h if IFGM present; called by 15d7:0034 | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 30 of 65; reached from 15d7:0034 (call)

### Cluster 230e: 3 functions, 2 understood or later, 0 compared

- [ ] `230e:0004` inferred_fps_hook_install · depth 0 · 46 B · 15 lines · int 21 · **understood** — hooks INT 08h to copy frame counter DS:5A1E to DS:59A6 every DS:59A8 interrupts | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 39 of 65; reached from 1062:01c2 (call)
- [ ] `230e:0033` FUN_230e_0033 · depth 0 · 23 B · 7 lines · int 21 · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 19 of 65; reached from 168f:0263 (call)
- [ ] `230e:004b` inferred_fps_timer_hook · depth 0 · 43 B · 0 lines · **understood** — Step 36: row added. INT 08h chain hook: calls the old handler, counts DS:59A8 down; start-up / platform glue (replaced by ScummVM). Not run

### Cluster 2315: 12 functions, 5 understood or later, 5 compared

- [x] `2315:0006` inferred_file_seek · depth 0 · 42 B · 15 lines · int 21 · **emu-compared** — returns 0/-1 not position; contracts/2315_wrappers.md | Step 32 run over DOS emulation (emu_menus/emu_voice)
- [x] `2315:0031` inferred_file_open · depth 0 · 222 B · 78 lines · int 11,21 · **emu-compared** — contracts/2315_wrappers.md; exercised via emu_loader | Step 32 run over DOS emulation
- [x] `2315:0114` inferred_file_write · depth 0 · 124 B · 39 lines · int 21 · **emu-compared** — Step 32 run over DOS emulation
- [x] `2315:0191` inferred_file_read · depth 0 · 124 B · 39 lines · int 21 · **emu-compared** — 48000-byte chunks, returns count; contracts/2315_wrappers.md | Step 32 run over DOS emulation (emu_menus/emu_voice)
- [ ] `2315:020e` FUN_2315_020e · depth 0 · 10 B · 11 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2315:0219` FUN_2315_0219 · depth 0 · 19 B · 14 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `2315:022d` inferred_file_close · depth 0 · 25 B · 12 lines · int 21 · **emu-compared** — contracts/2315_wrappers.md | Step 32 run over DOS emulation (emu_menus/emu_voice)
- [ ] `2315:0345` FUN_2315_0345 · depth 0 · 24 B · 12 lines · int 21 · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2315:0247` FUN_2315_0247 · depth 1 · 50 B · 17 lines · int 21 · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2315:027a` FUN_2315_027a · depth 1 · 52 B · 17 lines · int 21 · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2315:02af` FUN_2315_02af · depth 1 · 72 B · 19 lines · int 21 · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `2315:02f8` FUN_2315_02f8 · depth 1 · 76 B · 19 lines · int 21 · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 234a: 1 functions, 1 understood or later, 1 compared

- [x] `234a:000e` confirmed_boxes_overlap · depth 0 · 65 B · 16 lines · **emu-compared** — Step 28 (contracts/actors.md): inclusive rectangle overlap test; 6000/6000 vs model

### Cluster 234f: 8 functions, 8 understood or later, 5 compared

- [x] `234f:0005` inferred_music_command · depth 0 · 45 B · 11 lines · int f0 · **emu-compared** — INT F0h AH=0Ah (cx,si,dx); wrapper run in Unicorn with INT hook (tools/emu_sound_api.py); contracts/sound.md
- [x] `234f:0033` inferred_music_sfx_command · depth 0 · 45 B · 11 lines · int f0 · **emu-compared** — INT F0h AH=0Ch; run with INT hook
- [x] `234f:0061` confirmed_music_sfx_start · depth 0 · 81 B · 26 lines · int f0 · **emu-compared** — SFX n via AH=0Ch DX=0x4D2 per set bit; read only | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log + INT F0h registers + code-segment bytes): contracts/step35_music_wrappers.md; SELF-MODIFYING: its 3rd argument is stored into the immediate of its own later mov dx
- [ ] `234f:0108` inferred_music_tick_hook · depth 0 · 9 B · 0 lines · **understood** — Step 36: row added. push ax,dx; xor ax,ax; int F0h (music driver tick, 60 Hz): contracts/sound.md. Platform glue
- [x] `234f:0170` inferred_music_load_sfx_bank · depth 0 · 41 B · 11 lines · int f0 · **emu-compared** — INT F0h AH=8, stores far ptr CS:[1..4]; run with INT hook; no callers
- [x] `234f:019a` inferred_music_load_song · depth 0 · 35 B · 11 lines · int f0 · **emu-compared** — INT F0h AH=6 then AH=4; run with INT hook; AH=4 clears the melodic flag (sound.md 2.3)
- [ ] `234f:00b3` inferred_music_driver_init · depth 2 · 84 B · 18 lines · int f0 · **understood** — IFGM check on vector F0h, CS:[0]=1, registers tick hook 234f:0108 (236a:016f), AH=2, AH=10h; read | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 34 of 65; reached from 1062:01c2 (call)
- [ ] `234f:0111` inferred_music_driver_shutdown · depth 2 · 36 B · 10 lines · int f0 · **understood** — removes tick hook (236a:01c0), AH=4; read | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 17 of 65; reached from 168f:0263 (call)

### Cluster 2362: 1 functions, 0 understood or later, 0 compared

- [ ] `2362:0006` (no Ghidra function) · depth 0 · 58 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (58 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 236a: 11 functions, 11 understood or later, 3 compared

- [ ] `236a:0030` inferred_default_tick_hook · depth 0 · 1 B · 0 lines · **understood** — Step 36: row added. A bare RETF, the default per-tick hook in DS:59AC
- [x] `236a:0031` inferred_timer_set_divisor · depth 0 · 25 B · 9 lines · **emu-compared** — PIT mode 3 divisor from DS:59AA | Step 32 run (PIT divisor DS:59AA)
- [x] `236a:00de` inferred_timer_isr · depth 0 · 122 B · 0 lines · **emu-compared** — Step 32 run: counts DS:0190, hook lists, chain every 4th tick
- [ ] `236a:0186` inferred_timer_hook_insert · depth 0 · 36 B · 19 lines · **understood** — first free of 6 slots at CS:0x16.. | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 44 of 65; reached from 236a:016f (call)
- [ ] `236a:01d5` inferred_timer_hook_remove_entry · depth 0 · 44 B · 19 lines · **understood** — clears the matching slot | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 40 of 65; reached from 236a:01c0 (call)
- [ ] `236a:0202` inferred_timer_restore · depth 0 · 48 B · 11 lines · **understood** — restores INT 08h and the PIT divisor | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 38 of 65; reached from 2569:0045 (call)
- [x] `236a:004b` inferred_timer_install · depth 1 · 145 B · 47 lines · int 21 · **original-compared** — INT 08h ISR 236a:00DE, PIT divisor DS:59AA=0x4DAE = 60.0011 Hz; up to 6 hooks; chains BIOS every 4th | 60 Hz music tick observed: DOSBox-X OPL capture of the intro matches the real driver run, 20/20 key-ons, max 1 ms over 13.7 s (tools/dro_compare.py)
- [ ] `236a:0158` inferred_timer_hook_add · depth 1 · 22 B · 5 lines · **understood** — adds far hook (list shared with 236a:016f) | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 10 of 65; reached from 223e:0334 (call)
- [ ] `236a:016f` inferred_timer_hook_add_b · depth 1 · 22 B · 5 lines · **understood** — same list; used for the music tick 234f:0108 | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 52 of 65; reached from 234f:00b3 (call)
- [ ] `236a:01ab` inferred_timer_hook_remove · depth 1 · 20 B · 5 lines · **understood** — no callers | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 53 of 65; reached from 2282:05b4* (call)
- [ ] `236a:01c0` inferred_timer_hook_remove_b · depth 1 · 20 B · 5 lines · **understood** — called by 234f:0111 | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 54 of 65; reached from 234f:0111 (call)

### Cluster 238d: 1 functions, 1 understood or later, 1 compared

- [x] `238d:0004` confirmed_rng_shift_register · depth 0 · 30 B · 14 lines · **emu-compared** — Step 35 emu-compared (Unicorn vs python model, 3 seeds x 1500, whole data segment + outside-call log): contracts/step35_effects.md

### Cluster 238f: 4 functions, 3 understood or later, 3 compared

- [ ] `238f:0003` (no Ghidra function) · depth 0 · 6 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (6 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [x] `238f:000a` inferred_dos_alloc · depth 0 · 92 B · 19 lines · int 21 · **emu-compared** — FFFF:FFFF = largest block; contracts/2315_wrappers.md | Step 34: run for real inside the background-loader test (alloc largest block / resize / add .PAK)
- [x] `238f:0067` confirmed_dos_free · depth 0 · 23 B · 11 lines · int 21 · **emu-compared** — contracts/2315_wrappers.md | Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: DOS INT 21h AH=49h free of a segment (returns 0xFFFF on success)
- [x] `238f:007f` inferred_dos_resize · depth 0 · 67 B · 15 lines · int 21 · **emu-compared** — contracts/2315_wrappers.md | Step 34: run for real inside the background-loader test (alloc largest block / resize / add .PAK)

### Cluster 239b: 1 functions, 0 understood or later, 0 compared

- [ ] `239b:0004` FUN_239b_0004 · depth 0 · 29 B · 8 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 48 of 65; reached from 1062:01c2 (call)

### Cluster 239d: 1 functions, 0 understood or later, 0 compared

- [ ] `239d:0002` (no Ghidra function) · depth 0 · 23 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (23 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 239e: 1 functions, 0 understood or later, 0 compared

- [ ] `239e:000a` (no Ghidra function) · depth 0 · 245 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (245 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23ae: 1 functions, 0 understood or later, 0 compared

- [ ] `23ae:0001` (no Ghidra function) · depth 0 · 15 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (15 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23af: 1 functions, 0 understood or later, 0 compared

- [ ] `23af:0005` (no Ghidra function) · depth 0 · 15 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (15 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23b0: 1 functions, 0 understood or later, 0 compared

- [ ] `23b0:0006` (no Ghidra function) · depth 0 · 19 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (19 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23b2: 1 functions, 0 understood or later, 0 compared

- [ ] `23b2:0005` (no Ghidra function) · depth 0 · 5 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (5 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23b3: 1 functions, 0 understood or later, 0 compared

- [ ] `23b3:0009` (no Ghidra function) · depth 0 · 5 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (5 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23b4: 1 functions, 0 understood or later, 0 compared

- [ ] `23b4:000a` (no Ghidra function) · depth 0 · 215 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (215 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23c5: 1 functions, 0 understood or later, 0 compared

- [ ] `23c5:0002` (no Ghidra function) · depth 0 · 31 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (31 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 23c7: 1 functions, 1 understood or later, 1 compared

- [x] `23c7:0001` inferred_add_default_extension · depth 0 · 118 B · 36 lines · **emu-compared** — contracts/2315_wrappers.md | Step 34: run for real inside the background-loader test (alloc largest block / resize / add .PAK)

### Cluster 23ce: 3 functions, 2 understood or later, 2 compared

- [ ] `23ce:00d7` FUN_23ce_00d7 · depth 0 · 8 B · 14 lines · **untouched** — Step 35 reach: reachable (reached from 23ce:0008 (call)); ran for real inside verified harness(es): screens (covered by their whole-memory comparisons; no own contract) | Step 36: the digit helper is 21 bytes, not 8 (gap piece at 23db:000f ran in the screens tests)
- [x] `23ce:0008` confirmed_int_to_decimal_text · depth 1 · 77 B · 17 lines · **emu-compared** — Step 35 reach: reachable (reached from 256f:0148* (call)); ran for real inside verified harness(es): screens (covered by their whole-memory comparisons; no own contract) | Step 36 emu-compared (3 seeds x 2000): contracts/code_word_display.md
- [x] `23ce:0056` confirmed_long_to_decimal_text · depth 1 · 128 B · 36 lines · **emu-compared** — Step 35 reach: REACHABLE, not yet verified; flow: debug / code-word display; unread priority 7 of 65; reached from 256f:0148* (call) | Step 36 emu-compared (3 seeds x 2000: pointer, text, whole data segment; "*Overflow*" above 655,359): contracts/code_word_display.md

### Cluster 23dc: 3 functions, 3 understood or later, 3 compared

- [x] `23dc:002d` confirmed_implode_build_tree · depth 0 · 641 B · 149 lines · **emu-compared** — tree builder, see contracts/23dc_002d.md
- [x] `23dc:02af` confirmed_implode_decode_symbol · depth 0 · 104 B · 44 lines · **emu-compared** — symbol decoder, see contracts/23dc_02af.md
- [x] `23dc:0318` confirmed_pak_implode · depth 1 · 656 B · 185 lines · **emu-compared** — PAK type-1 implode decoder; contracts/23dc_0318.md; Unicorn: 778/778 CD + 677/677 floppy identical to tools/pakdec.py. Callers 1ecd:000a, 2436:000c.

### Cluster 2436: 2 functions, 1 understood or later, 1 compared

- [ ] `2436:032c` FUN_2436_032c · depth 1 · 304 B · 32 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `2436:000c` confirmed_pak_load_entry_into · depth 2 · 799 B · 85 lines · **emu-compared** — same as 1ecd:000a into a caller buffer, temp scratch block; contracts/2436_000c.md. Read only, not emulated. | Step 34: run for real (with the file wrappers and unpacker) in the background-loader test on 155 RAW entries: contents equal to tools/pakdec.py

### Cluster 247b: 3 functions, 3 understood or later, 1 compared

- [ ] `247b:01b0` inferred_set_clip_x · depth 0 · 18 B · 7 lines · **understood** — Step 35 reach: reachable (reached from 14ce:0295 (call)); ran for real inside verified harness(es): scene, step34_clip_real, step34_loader (covered by their whole-memory comparisons; no own contract)
- [ ] `247b:01c3` inferred_set_clip_y · depth 0 · 18 B · 7 lines · **understood** — Step 35 reach: reachable (reached from 14ce:0072 (call)); ran for real inside verified harness(es): puzzle, scene, step34_clip_real, step34_loader (covered by their whole-memory comparisons; no own contract)
- [x] `247b:01d6` inferred_blit_runcoded_bitmap · depth 0 · 822 B · 342 lines · **emu-compared** — run-coded bitmap blit; format verified on 5424 records; draw not emulated; contracts/rasterisers.md | run-coded bitmap blit incl. mirror and clipping, exercised through 207c:0483 (12118 draws identical)

### Cluster 24cb: 2 functions, 1 understood or later, 1 compared

- [x] `24cb:000e` inferred_copy_screen · depth 0 · 23 B · 18 lines · **emu-compared** — copy 64000 bytes far->far | Step 34: run for real inside the clip player and loader tests
- [ ] `24cb:0026` FUN_24cb_0026 · depth 0 · 48 B · 20 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 24d0: 1 functions, 0 understood or later, 0 compared

- [ ] `24d0:0008` FUN_24d0_0008 · depth 0 · 81 B · 37 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 24d5: 2 functions, 2 understood or later, 2 compared

- [x] `24d5:000a` confirmed_draw_line · depth 0 · 563 B · 170 lines · **emu-compared** — Unicorn 4000/4000; Cohen-Sutherland + Bresenham
- [x] `24d5:023e` confirmed_draw_hline · depth 0 · 104 B · 35 lines · **emu-compared** — Unicorn 4000/4000

### Cluster 24ff: 2 functions, 1 understood or later, 1 compared

- [ ] `24ff:000a` (no Ghidra function) · depth 0 · 31 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (31 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [x] `24ff:002a` confirmed_fill_rect · depth 0 · 144 B · 47 lines · **emu-compared** — Unicorn 4000/4000; strict x2>x1,y2>y1 quirk

### Cluster 250a: 4 functions, 2 understood or later, 2 compared

- [x] `250a:000d` confirmed_plot_pixel · depth 0 · 69 B · 11 lines · **emu-compared** — Unicorn 4000/4000, clip window
- [ ] `250a:0053` FUN_250a_0053 · depth 0 · 68 B · 11 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `250a:0098` FUN_250a_0098 · depth 0 · 41 B · 6 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `250a:00c2` confirmed_set_draw_colour · depth 0 · 11 B · 5 lines · **emu-compared** — Unicorn 4000/4000 (with plot)

### Cluster 2516: 3 functions, 3 understood or later, 2 compared

- [x] `2516:000e` confirmed_bitmap_width_pixels · depth 0 · 71 B · 17 lines · **emu-compared** — bitmap width in pixels; verified through draws
- [x] `2516:0056` confirmed_bitmap_height · depth 0 · 64 B · 15 lines · **emu-compared** — bitmap record height; used by mirror-Y of type 1, verified through draws
- [ ] `2516:0097` inferred_bitmap_size · depth 0 · 85 B · 25 lines · **understood** — width and height via pointers; read only, no caller in the draw path | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine

### Cluster 2524: 1 functions, 1 understood or later, 1 compared

- [x] `2524:000e` confirmed_rect_outline · depth 1 · 69 B · 13 lines · **emu-compared** — Unicorn 4000/4000

### Cluster 2529: 4 functions, 4 understood or later, 3 compared

- [x] `2529:0014` confirmed_font_draw_string · depth 0 · 195 B · 69 lines · **emu-compared** — NO clipping, flat row table at SS:0; whole 64KB compared, 3000 random + 2 mutated fonts
- [x] `2529:011f` confirmed_font_set · depth 0 · 91 B · 19 lines · **emu-compared** — set font far ptr + colour; parses .PFN header; patches 2529's own code
- [ ] `2529:017b` inferred_font_set_spacing · depth 0 · 18 B · 6 lines · **understood** — writes the two advance immediates (space 2, gap 1); no caller anywhere | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `2529:018e` confirmed_font_string_width · depth 0 · 67 B · 32 lines · **emu-compared** — sum(width+1), width 0 -> 3

### Cluster 2536: 2 functions, 0 understood or later, 0 compared

- [ ] `2536:0007` (no Ghidra function) · depth 0 · 2 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (2 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `2536:000f` (no Ghidra function) · depth 0 · 64 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (64 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2546: 11 functions, 11 understood or later, 7 compared

- [ ] `2546:0005` inferred_default_cursor_hook · depth 0 · 1 B · 0 lines · **understood** — Step 36: row added. A bare RETF, the default of the cursor hooks DS:5A22 / 5A26
- [ ] `2546:0006` inferred_video_init · depth 0 · 176 B · 44 lines · int 10 · **understood** — mode 13h, clip window, row-offset table; also INT24h and sound-driver detection (partly read) | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 26 of 65; reached from 2569:0003 (call)
- [ ] `2546:00b7` inferred_int24_critical_error_handler · depth 0 · 24 B · 0 lines · **understood** — Step 36: row added. INT 24h handler returns failure to DOS. Platform glue, not run
- [ ] `2546:00cf` inferred_video_restore_mode · depth 0 · 16 B · 7 lines · int 10 · **understood** — restores saved video mode | Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 56 of 65; reached from 2569:0045 (call)
- [x] `2546:00e0` confirmed_wait_vretrace · depth 0 · 24 B · 12 lines · **emu-compared** — waits for start of vertical retrace (port 3DAh bit 3) | Step 35 emu-compared inside the present-frame test (port 3DAh read sequence and count compared, 3 seeds x 4000): contracts/step35_present_and_dotted_line.md
- [x] `2546:00f9` inferred_clear_work_screen · depth 0 · 15 B · 15 lines · **emu-compared** — zero 64000 B at DS:59F0 | Step 34: run for real inside the clip player and loader tests
- [x] `2546:0186` confirmed_set_dac_rgb6_unused · depth 0 · 38 B · 22 lines · **emu-compared** — dead code (no caller): 6-bit table, AND 3F; emu_palette.py
- [x] `2546:01ad` confirmed_set_dac_from_rgb8 · depth 0 · 44 B · 18 lines · **emu-compared** — DAC writer: OUT 3C8=start, 3 x OUT 3C9 per colour = file byte >> 2; tools/emu_palette.py identical
- [x] `2546:01da` confirmed_set_dac_single_buggy_unused · depth 0 · 26 B · 9 lines · **emu-compared** — dead code: writes colour data to port 0x2C9 (typo for 0x3C9); emu_palette.py
- [x] `2546:01f5` confirmed_set_dac_rgb444_unused · depth 0 · 61 B · 22 lines · **emu-compared** — dead code: 12-bit 0x0RGB words; emu_palette.py
- [x] `2546:0109` confirmed_present_frame · depth 1 · 49 B · 28 lines · **emu-compared** — frame flip: hook, wait vretrace, copy 64000 B to VGA, hook, frame counter; contracts/2546_video.md | Step 35 emu-compared (Unicorn vs python model, 3 seeds x 4000, whole data segment + outside-call log + both screen segments): contracts/step35_present_and_dotted_line.md

### Cluster 2559: 1 functions, 0 understood or later, 0 compared

- [ ] `2559:000b` (no Ghidra function) · depth 0 · 75 B · 0 lines · **untouched** — Step 36 gap scan: code with no ledger row before (75 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.

### Cluster 2569: 2 functions, 0 understood or later, 0 compared

- [ ] `2569:0045` FUN_2569_0045 · depth 1 · 25 B · 7 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 50 of 65; reached from 15d7:0034 (call)
- [ ] `2569:0003` FUN_2569_0003 · depth 2 · 65 B · 16 lines · **untouched** — Step 35 reach: REACHABLE, not yet verified; flow: start-up / shut-down / drivers; unread priority 36 of 65; reached from 15d7:000f (call)

### Cluster 256f: 8 functions, 6 understood or later, 6 compared

- [x] `256f:000f` confirmed_text_clip_rows · depth 0 · 64 B · 30 lines · **emu-compared** — Step 35 reach: REACHABLE, not yet verified; flow: debug / code-word display; unread priority 9 of 65; reached from 256f:0091 (call) | Step 36 emu-compared inside the 256f:0091 test (signed flags model, 2 x font-row skip quirk): contracts/code_word_display.md
- [x] `256f:0050` confirmed_text_opaque_on · depth 0 · 8 B · 0 lines · **emu-compared** — Step 36 emu-compared: %N handler (draw loop writes background pixels again)
- [x] `256f:0058` confirmed_text_transparent_on · depth 0 · 8 B · 0 lines · **emu-compared** — Step 36 emu-compared: %I handler (patches the draw loop so background pixels are skipped)
- [ ] `256f:0060` FUN_256f_0060 · depth 0 · 18 B · 6 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `256f:00f4` confirmed_text_draw_char_8x8 · depth 0 · 83 B · 41 lines · **emu-compared** — Step 35 reach: REACHABLE, not yet verified; flow: debug / code-word display; unread priority 8 of 65; reached from 256f:0091 (call) | Step 36 emu-compared inside the 256f:0091 test: contracts/code_word_display.md
- [x] `256f:0148` confirmed_text_format_letter_handlers · depth 0 · 530 B · 0 lines · **emu-compared** — Step 36 emu-compared: the % letter handlers B C D F H I L N S U W and the no-op letters, table at DS:5A44 (contracts/code_word_display.md); nothing in the game uses them (the one call has no %)
- [ ] `256f:0073` FUN_256f_0073 · depth 1 · 29 B · 5 lines · **untouched** — Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [x] `256f:0091` confirmed_text_format_draw · depth 1 · 98 B · 48 lines · **emu-compared** — Step 35 reach: REACHABLE, not yet verified; flow: debug / code-word display; unread priority 6 of 65; reached from 112a:38f4 (call) | Step 36 emu-compared (3 seeds x 2000 random format strings + the real "Test OK" call, picture + data segment + code-segment scratch bytes + registers): contracts/code_word_display.md

### Cluster 268b: 1 functions, 1 understood or later, 1 compared

- [x] `268b:000e` inferred_c_strlen · depth 0 · 26 B · 15 lines · **emu-compared** — Step 32 run inside the screens

### Cluster 268d: 1 functions, 1 understood or later, 1 compared

- [x] `268d:0009` inferred_c_strcmp_prefix · depth 0 · 49 B · 32 lines · **emu-compared** — Step 32 run inside the screens

### Cluster 2690: 1 functions, 1 understood or later, 1 compared

- [x] `2690:000b` inferred_c_strcpy · depth 0 · 40 B · 28 lines · **emu-compared** — Step 32 run inside the screens

### Cluster 2693: 1 functions, 1 understood or later, 1 compared

- [x] `2693:0004` inferred_c_memcpy · depth 0 · 37 B · 25 lines · **emu-compared** — Step 32 run inside voice header

### Cluster 2699: 1 functions, 1 understood or later, 1 compared

- [x] `2699:000f` inferred_memmove_far · depth 1 · 83 B · 50 lines · **emu-compared** — overlap-safe far memmove | Step 32 run (far palette copies)

### Cluster 2768: 1 functions, 1 understood or later, 1 compared

- [x] `2768:0001` confirmed_crt_abs · depth 0 · 15 B · 7 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: abs

### Cluster 27b5: 1 functions, 1 understood or later, 1 compared

- [x] `27b5:0011` confirmed_crt_rand · depth 1 · 39 B · 8 lines · **emu-compared** — Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: Turbo C rand: seed (DS:5D6A) * 0x015A4E35 + 1, returns bits 16..30

## Runtime (tier `runtime`)

110 functions set aside as C runtime or library code. They are not ported one by one: mark `replaced` when a ScummVM service covers them or `understood` when the game depends on their exact behaviour.

- [ ] `1000:0000` entry · 264 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: 
- [ ] `1000:010d` inferred_c_exit · 31 B · **understood** — Borland C exit(): flushes, then AH=4Ch int 21h (read from asm) | Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:01af (call)
- [ ] `1000:012f` FUN_1000_012f · 66 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (call)
- [ ] `1000:0172` FUN_1000_0172 · 44 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:010d (call)
- [ ] `1000:019f` FUN_1000_019f · 6 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (ds-pointer)
- [ ] `1000:01a6` FUN_1000_01a6 · 0 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (ds-pointer)
- [ ] `1000:01a7` FUN_1000_01a7 · 7 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:01af (call)
- [ ] `1000:01af` FUN_1000_01af · 31 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (tail-jump)
- [ ] `1000:01d0` FUN_1000_01d0 · 249 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (call)
- [ ] `1000:025e` FUN_1000_025e · 39 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:01d0 (call)
- [ ] `1000:02ce` FUN_1000_02ce · 67 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (call)
- [x] `1000:0395` confirmed_far_ptr_add_long · 14 B · **emu-compared** — Borland runtime helper: far pointer DX:AX += long CX:BX, result normalised (read from asm, exercised by the loader emulation) | Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: far pointer + long, normalised (run inside 18dd:1d03)
- [ ] `1000:03a6` FUN_1000_03a6 · 27 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0395 (tail-jump)
- [ ] `1000:03c2` inferred_far_ptr_sub_long · 14 B · **understood** — far pointer minus long, shares code with 0395 | Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1ecd:000a (call)
- [ ] `1000:03d2` FUN_1000_03d2 · 29 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:03c2 (tail-jump)
- [ ] `1000:03f0` FUN_1000_03f0 · 32 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2699:000f (call)
- [ ] `1000:044d` FUN_1000_044d · 0 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `1000:04f4` FUN_1000_04f4 · 29 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `1000:0531` inferred_long_shr · 30 B · **understood** — unsigned 32-bit shift right by CL (DX:AX) | Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1062:01c2 (call)
- [ ] `1000:0550` FUN_1000_0550 · 25 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 168f:05d4 (call)
- [ ] `1000:0570` FUN_1000_0570 · 176 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15d7:003f (call)
- [ ] `1042:000a` inferred_crt_write_fatal_message · 36 B · **understood** — Step 36: row added. Borland run-time: writes a message to stderr (INT 21h AH=40h; entries 000a / 000f: 'Divide error' / 'Abnormal program termination' strings) and jumps to the exit; reached through the divide-error vector in the data. Replaced by ScummVM
- [ ] `1fb1:00e3` inferred_dos_set_drive · 21 B · **understood** — INT 21h AH=0Eh | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `1fb1:00f9` inferred_dos_get_cwd · 21 B · **understood** — INT 21h AH=47h drive 0 | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `1fb1:010f` inferred_dos_chdir · 26 B · **understood** — INT 21h AH=3Bh; AX=1 ok / 0 error | Step 35 reach: UNREACHABLE - no call, jump, pointer, table row or hook reaches it (whole-image byte scan too); dead code, not needed by the engine
- [ ] `25a4:000a` FUN_25a4_000a · 56 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0570 (call)
- [ ] `25a4:0045` FUN_25a4_0045 · 0 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25a8:0006 (ds-far)
- [ ] `25a8:0006` FUN_25a8_0006 · 50 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:0000 (ledger)
- [ ] `25a8:0039` FUN_25a8_0039 · 46 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `25ae:0008` FUN_25ae_0008 · 20 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1000:02ce (call)
- [ ] `25ae:001d` FUN_25ae_001d · 103 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25ae:0209 (call)
- [ ] `25ae:0085` FUN_25ae_0085 · 175 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25ae:0209 (call)
- [ ] `25ae:0135` FUN_25ae_0135 · 109 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25ae:0209 (call)
- [ ] `25ae:01a3` FUN_25ae_01a3 · 101 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25ae:0209 (call)
- [ ] `25ae:0209` FUN_25ae_0209 · 270 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25ae:0008 (call)
- [ ] `25df:0008` FUN_25df_0008 · 141 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25df:00df (call)
- [ ] `25df:0098` FUN_25df_0098 · 70 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2735:0136 (call)
- [ ] `25df:00df` FUN_25df_00df · 122 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25ae:01a3 (call)
- [ ] `25f4:000a` FUN_25f4_000a · 31 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25df:0008 (call)
- [ ] `25f6:000a` FUN_25f6_000a · 28 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25f6:003d (call)
- [ ] `25f6:0029` FUN_25f6_0029 · 17 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25f6:003d (call)
- [ ] `25f6:003d` FUN_25f6_003d · 364 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f9e:000b (call)
- [ ] `2610:000a` FUN_2610_000a · 76 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25f6:003d (call)
- [ ] `2615:0007` FUN_2615_0007 · 75 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2615:0055 (call)
- [ ] `2615:0055` FUN_2615_0055 · 141 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 262e:0009 (call)
- [ ] `2615:00e3` FUN_2615_00e3 · 112 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `262a:0004` FUN_262a_0004 · 44 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25f6:003d (call)
- [ ] `262d:0001` FUN_262d_0001 · 23 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b4:001f (call)
- [ ] `262e:0009` FUN_262e_0009 · 321 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b4:001f (call)
- [ ] `2642:000b` FUN_2642_000b · 48 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f9e:000b (call)
- [ ] `2645:000c` FUN_2645_000c · 37 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25f6:003d (call)
- [ ] `2648:0002` (no Ghidra function) · 20 B · **untouched** — Step 36 gap scan: code with no ledger row before (20 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `264b:000c` FUN_264b_000c · 196 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f9e:000b (call)
- [ ] `2658:0001` FUN_2658_0001 · 31 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f9e:000b (call)
- [ ] `265a:0001` FUN_265a_0001 · 357 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26a3:0004 (call)
- [ ] `2670:0007` FUN_2670_0007 · 75 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b4:01da (call)
- [ ] `2675:0003` FUN_2675_0003 · 44 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2670:0007 (call)
- [ ] `2678:0000` FUN_2678_0000 · 129 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `2678:0084` FUN_2678_0084 · 44 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `2678:00b1` FUN_2678_00b1 · 31 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `2678:00d1` FUN_2678_00d1 · 42 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `2687:000c` FUN_2687_000c · 65 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 112a:2184 (call)
- [ ] `2695:000a` FUN_2695_000a · 37 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 168f:09a9 (call)
- [ ] `2695:0030` FUN_2695_0030 · 30 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `2699:0063` FUN_2699_0063 · 31 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `26a1:0003` FUN_26a1_0003 · 32 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 25f6:003d (call)
- [ ] `26a3:0004` FUN_26a3_0004 · 231 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b4:01da (call)
- [ ] `26b1:000c` FUN_26b1_000c · 35 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1062:09d4 (call)
- [ ] `26b4:0000` FUN_26b4_0000 · 30 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b4:01da (call)
- [ ] `26b4:001f` FUN_26b4_001f · 417 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b4:01da (call)
- [ ] `26b4:01c1` FUN_26b4_01c1 · 24 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `26b4:01da` FUN_26b4_01da · 229 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b1:000c (taken)
- [ ] `26e0:000b` FUN_26e0_000b · 40 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `26e0:0036` FUN_26e0_0036 · 18 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 26b1:000c (call)
- [ ] `26e0:004a` FUN_26e0_004a · 12 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `26e0:0057` FUN_26e0_0057 · 7 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `26e0:0060` FUN_26e0_0060 · 38 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `26e0:0087` FUN_26e0_0087 · 1224 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `2734:000f` (no Ghidra function) · 6 B · **untouched** — Step 36 gap scan: code with no ledger row before (6 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `2735:000d` FUN_2735_000d · 17 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15d7:003f (call)
- [ ] `2735:001f` FUN_2735_001f · 158 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2735:021b (call)
- [ ] `2735:00be` FUN_2735_00be · 119 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2735:021b (call)
- [ ] `2735:0136` FUN_2735_0136 · 228 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2735:02e7 (call)
- [ ] `2735:021b` FUN_2735_021b · 203 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2735:02e7 (call)
- [ ] `2735:02e7` FUN_2735_02e7 · 73 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2735:000d (call)
- [ ] `2769:0001` (no Ghidra function) · 18 B · **untouched** — Step 36 gap scan: code with no ledger row before (18 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `2769:001d` FUN_2769_001d · 8 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1062:01c2 (call)
- [ ] `2769:0026` inferred_dos_select_drive · 15 B · **understood** — AH=0Eh; returns AL with AH cleared | Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1062:09d4 (call)
- [ ] `276c:0006` FUN_276c_0006 · 328 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15d7:003f (call)
- [ ] `2780:000e` (no Ghidra function) · 2 B · **untouched** — Step 36 gap scan: code with no ledger row before (2 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `2781:000f` FUN_2781_000f · 32 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f9e:000b (call)
- [ ] `2784:0000` FUN_2784_0000 · 114 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15d7:003f (call)
- [ ] `2784:0073` FUN_2784_0073 · 11 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15d7:003f (call)
- [ ] `278b:000f` (no Ghidra function) · 13 B · **untouched** — Step 36 gap scan: code with no ledger row before (13 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `278c:000c` FUN_278c_000c · 17 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f8c:003f (call)
- [ ] `278c:001e` FUN_278c_001e · 16 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 1f8c:003f (call)
- [ ] `278e:000f` FUN_278e_000f · 51 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15ef:0125 (call)
- [ ] `278e:0043` FUN_278e_0043 · 156 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 278e:000f (call)
- [ ] `279c:0000` (no Ghidra function) · 45 B · **untouched** — Step 36 gap scan: code with no ledger row before (45 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `279c:0031` FUN_279c_0031 · 99 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15ef:00b6 (call)
- [ ] `27a5:0005` FUN_27a5_0005 · 164 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15ef:0054 (call)
- [ ] `27a5:004c` FUN_27a5_004c · 0 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 27a5:0005 (call)
- [ ] `27af:000a` FUN_27af_000a · 41 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 168f:2031 (call)
- [ ] `27b2:0004` FUN_27b2_0004 · 43 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15ef:00b6 (call)
- [ ] `27b5:0000` (no Ghidra function) · 17 B · **untouched** — Step 36 gap scan: code with no ledger row before (17 bytes). No call, jump, far pointer, table row or hook refers to it from reachable code and no verified test ran it: dead as far as the executable can say. Not read.
- [ ] `27b8:0009` FUN_27b8_0009 · 28 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 278e:000f (call)
- [ ] `27ba:0006` FUN_27ba_0006 · 55 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 15d7:003f (call)
- [ ] `27bd:000e` FUN_27bd_000e · 57 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), reachable: reached from 2307:0002 (call)
- [ ] `27c4:6f91` caseD_0 · 374 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called
- [ ] `27c4:7109` FUN_27c4_7109 · 746 B · **untouched** — Step 35 reach: Borland runtime / C start-up (library block 25a4.. or segment 1000), never called

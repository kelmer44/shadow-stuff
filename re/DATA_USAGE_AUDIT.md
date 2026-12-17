# Data the game never reaches, and what it means for the engine (Step 317, 17 December 2026)

Question: which graphics, animations, sounds, songs, text lines, voice lines and items sit in the data files without any script (or, where
known, any original code) using them, and does the engine have errors or gaps on the data side?

**Method.** Every scene script of the CD (R00..R09) and the floppy (R00..R08) was parsed with `tools/script_parse.py`; the resource
operands were collected and compared with what the archives hold. `tools/data_usage_audit.py` reproduces every number below
(`data_usage_audit_result.txt` is its output). Original code that loads data on its own (puzzle, constellation sheet, diary voice, slide
sound) was taken from `contracts/` and from call-site scans of `SHADOW.EXE`. Engine side: `engines/comet` of `scummvm-shadow` read,
not changed. **Evidence level: static (scripts + executable reading). Nothing was run or observed in the original for this step.**

"Unreferenced" = no script operand names it. It is a *candidate for unused*, not proof: code outside the scripts can still load it, and
the lists below say where that was checked.

## 1. Unused material

### Sprites and clips (`A0n.PAK`, vector animation files)
Only entries that are not `DUMMY.VA2` placeholders are listed (the dummies are empty slots: 40 bytes).

| File | Entry | Name | Note |
|---|---|---|---|
| A00 | 7 | DEWART0.VA2 | no script loads it (a different Dewart sprite is used) |
| A00 | 45 | DINGDONG.VA2 | |
| A00 | 84 | OBEDWH01.VA2 | |
| A00 | 90 | BATDOOR4.VA2 | the other three BATDOOR clips (1-3) are used |
| A01 | 54 / 55 | PILULE.VA2 / SECRET.VA2 | |
| A01 | 83 | BLAST2.VA2 | BLAST (71) is used, BLAST2 is not |
| A01 | 103 | FIRE.VA2 | |
| A02 | 45 | SKYNT12.VA2 | the other SKYNT sprites are used |
| A04 | 20 | SERTTEA.VA2 | CD only (the floppy uses it) |
| A06 | 23 / 36 | CARTER3.VA2 / F01CORD.VA2 | |
| A07 | 22 | BRI.VA2 | |
| A09 | 3 | DOSSIER.VA2 (88,532 bytes unpacked) | the largest unused sprite; CD only |
| A05 | 19 | STAR.VA2 | **not unused**: the constellation sheet code loads A05 18 and 19 (engine `comet_gui.cpp`). On the floppy entry 18 is `PRO.TEK` (the protection data), on the CD a dummy |
| A07 | 24 | GRID.VA2 | **not unused**: the sliding-puzzle code loads it (`contracts/puzzle_screen.md`) |

Clips (script 0x1E): 13 + 16 + 1 + 6 + 3 + 1 distinct entries are played. For a clip file the animation inside is chosen by the script too;
files that are used only as clips and have several animations of which one is played (for example `TURNKEY` 1 of 3, `GIVE` 1 of 4,
`BOOKBURN` 1 of 4) have the rest unused. That list is long and low value, it is in the scratch output of this step, not here.
Animations of actor sprites were **not** audited (walking, idle and talk animations are chosen by engine rules, not only by script operands).

### Backgrounds (`D0n.PAK`, RAW + VA2 pairs)
Every real background of every chapter is selected by at least one script, with two exceptions:
- **D09 pair 4, `PLAG0001.RAW`**: no script selects it (`PLAG0002.RAW` is used). A complete 64,000-byte picture of the beach, CD only. Not checked whether the intro code loads it by itself.
- Pairs `D02` 4, 12, 20, `D05` 4, `D07` 4 are pairs of two `DUMMY.VA2` (empty slots, nothing lost).

### Samples (`SMP.PAK`)
CD (94 samples): **C11, C16, C18, C22, K2B, K37B, K27, K26, J3** (entries 10, 15, 17, 21, 20, 85, 87, 88, 91) are never played by a script or a
clip. Sizes 6 to 48 KB; J3 (48 KB) and K2B (42 KB) are the largest. Sample 75 (`K19C`) is played by the puzzle code, not unused.
Floppy (30 samples): entries 10, 15, 17, 19 (`C41`), 21 unused, 20 and 28 are dummies. C11, C16, C18, C22 are unused on both releases.

### Songs (`MUS.PAK`)
CD: **`SHAD11.ADD`, `SHAD12.ADD`, `SHAD12B.ADD`, `SHAD12C.ADD`** (entries 9, 10, 12, 14) are never started (0 uses of the jingle command 0x2E
and of 0x4D with those numbers). The three SHAD12 files are 1,539 bytes each (same size, probably variants of one piece: not compared); SHAD11 is 3,576 bytes.
The floppy has 7 songs and uses all of them. Music is started only from scripts (`1d54:006e` has one caller, `18dd:084e`), so these four cannot be reached in the original either.

### Text and voice
Lines of the language file that no script can show (union over every table a scene could select, so this is a *lower bound* of the truly
unused lines; the CD English file; the other languages have the same table sizes):

| Table / voice file | Strings | Never referenced | Of which have a recorded voice line |
|---|---|---|---|
| 3 / D00.NAR | 807 | 63 (most are empty `*`) | **333** "Perfect! Now, I'll set my camera up on this makeshift tripod.", **515** "Nobody!", **528** "A fine fire. He can't be far away.", **620** "The calvary at last... How inspiring to be walking in BOLESKINE's footsteps", **650** "Do not forget, PARKER. In 2 nights...", **714** "Well, thank you kindly." |
| 4 / D01.NAR | 490 | 7 (all empty) | none |
| 5 / D02.NAR | 750 | 40 (most empty) | **333** "Yes, I know about it. I've come to buy some photographic plates.", **335** "There you go. The price hasn't changed. Thank you and good day.", **340** "Thank you and goodbye." (a photo-plate shop exchange that was cut) |
| 6, 7 / D03, D04 | 2, 14 | 0 | |
| 8 / D05.NAR | 14 | 7 | **2** "Fthagn CTHULHU ha, ha, ha...", **7** "It's entirely up to you, but given Sir Boleskine's condition...", **8** "You smell like they do, Doctor!", **9** "Hmm, excuse me, my things...", **10** "I understand.", **11** "You have their smell, Doctor, damn you..." |

- The tripod line (D00 333) goes with item 29 *Tripod*, which no script sets, tests or places: a **cut tripod scene** (the diary still says the tripod was forgotten).
- Tables **9 and 10** (20 and 50 strings) are exact copies of tables 0 and 2 (the system messages and the diary / map names). No script ever sets the text-table value 6 or 7 (`0x60`), the only way to reach them; the diary reads table 2, and its voice file `D07.NAR` is opened by the diary code itself. Nothing is lost.
- Table 0 (global strings): strings 2 "Get", 3 "Use", 4 "Impossible to take this!", 5 "There is nothing to take!", 6 "There is nothing to see!" are not read by the engine; the demo used string 5 (`DEMO_ANALYSIS.md`); whether the CD original reads them was not checked. Strings 9-18 are start-up and hardware error texts for the original's own message box; the engine replaces that layer.
- The diary and map tables (table 2 ids 31-35 are `*`, five empty diary pages) match `D07.NAR` having 5 zero entries.

### Items (table 1, 121 names)
No script sets, tests or places: **29 Tripod, 54 Developed plate, 86 / 87 / 88 Arrow**. Items 38 and 99 are tested but never set by a script; 0, 74, 118, 119, 120 are set but never tested (benign: engine rules or end-of-game flags).

### Story variables and branches
- Tested, never written by any script: 2038, 2099 (items, see above) and the engine variables 0, 33, 34.
- Written, never tested: 1002, 1012, 1051, 1084, 1099, 2000, 2074, 2118, 2119, 2120 (bookkeeping).
- Branches that look impossible from the scripts alone: `1009 == 2` in chapter 7 scene 3 (script 0, offset 0x45; script 5, 0x183) when 1009 is only ever set to 0 or 1; `1052 == 3` in chapter 0 scene 21 (0xAE) when 1052 is only set to 4. **Not settled**: the initial value of each variable (`INIT.SAV`) was not checked.
- Hot-spot command 0x54 (word-id hot spot) is **never used** in the 1,835 CD scripts; the engine's `addSceneItem2` is correctly dead.

## 2. Errors and gaps in the engine found by this pass

| # | Weight | Finding | Evidence |
|---|---|---|---|
| E1 | low, latent | **A script asks for sprite entries the archive does not have.** Chapter 2 scene 20, script 0 (when story variable 1116 equals 3) and script 10 load `A02.PAK` entries **52 and 51**; the CD file has 51 entries (0..50), the floppy 50 (0..49). In the engine `PakResourceLoader::load` ends the game with `error("No entry ...")`. The original's loader (`2436:000c`) does no range check; it seeks to `(index+1)*4`, reads whatever dword lies there and goes on. Variable 1116 becomes 3 only in chapter 8 scene 3 (the epilogue), so the branch is very probably unreachable in normal play, but the engine would **abort** where the original would read garbage and carry on. Decide: reproduce the original (not possible safely) or fail softly (skip the load, keep the actor without a sprite) | read: scripts of both releases; engine `resourcemgr.cpp:61`; `2436:0044..006e` |
| E2 | low | **Voice-only mode, line without a recording**: the engine stays silent and shows nothing (`NarResourceLoader` "A missing line is silent"). The original shows its box "No Sample for the following Text" and the line number (a development leftover, `1f04:0428`). Up to **43** (D00), **61** (D01) and **203** (D02) real text lines have no recording (upper bound: the union attribution over-counts D02). In text-only and text+voice mode nothing changes. Pure presentation difference, probably wanted | read: `contracts/voice.md`, `talktext.cpp`, NAR tables |
| E3 | none (info) | The engine loads A05 18 and 19, A07 24 and SMP 75 itself. Floppy A05 entry 18 is named `PRO.TEK` (protection data), the CD's is a dummy; whether the engine's sheet loader handles both as the original does was **not re-checked here** | read |

No other data-side error was found: every background pair, sample and song index named by a script exists in the archives
(only the two sprite ids above and the stop value 255 are out of range), and all text ids named by the scripts exist in their table (checked per table with the union attribution; ids past a table's end in the loose count belong to the other candidate table).

## 3. Actor animations and object / zone interactions (second pass, Step 318)
Tools: `re/tools/animation_audit.py`, `re/tools/item_interaction_audit.py`; results in `re/animation_audit_result.txt` and `re/item_interaction_audit_result.txt` (CD and floppy). Same static method as above: scripts only.

**Animations.** For every actor sprite a script loads (op 0x5B, kind 0) the audit follows which animation numbers the owner is asked to play (ops 0x01, 0x2D, 0x57, 0x58, 0x52, and clips 0x1E) and compares them with the animation count in the sprite's section 2.
- **No out-of-range animation request, CD or floppy** (339 / 328 actor sprites, 40 clip sprites). The only hits of the first runs were artefacts of the scan (a sprite loaded in one branch was assumed in the next); a branch-aware pass removes them. So the engine's fallback to animation 0 for a bad index (`actor.cpp`) is never reached by script data.
- **Animations no script asks for** (candidates, not proof): the code itself picks standing 0-3, walking 4-7 and the portrait talk animations, so those are excluded. Beyond that, 129 of 339 CD actor sprites have at least one animation number no script asks for. The clearest cases are sprites shared by several chapters, where the union over all chapters still leaves gaps: CARTER2 (hero, 34 animations) never plays 22, 25 and 29; CARTER3 15; CAT 8; DERLETH0 9, 10, 11, 13; DOG 9-12; ELLENGI0 12, 13; JED0 10-12; MISKAKA0 17; OBJ00 11, 13, 16, 17; WEST0 13; WILBUR0 8-10; ALLENZ0 8; AMDEWAR0 9, 10; GRILLE 9; DESCEND 4. Some of these may be played by code (talk lists of speaking actors, scripted portrait use); that needs a log from the running original to settle.
- Clips: 40 clip sprites, none asked for an animation that does not exist; per-chapter lists of never-played clip animations are in the result file.

**Items and zones.** Item n is variable 2000+n (0 none, 1 inventory, 2 "in use"). A type-0 hot spot is an item picked up by the take verb.
- Obtainable items that no script ever reacts to when used (`== 2` never tested): Notebook (0), Rubbed drawing (7), Lens (16), Second and First statue (48, 49), Open parcel (74), Arrow (85), Can of nitroglycerine (99), Exposed plates (118-120). Several of these are used by the engine (the notebook opens the diary, the lens is the look verb), so this is a list to check, not a list of faults.
- Obtained but never tested, consumed or removed by any script: Notebook (0), Open parcel (74), Exposed plates (118, 119, 120).
- Items placed as hot spots that scripts never remove (the take verb removes them): 18 items, listed in the result file; this is normal, not a defect.
- Scenes with hot spots but no look or use/talk test (only pick-ups): ch0 sc31; ch1 sc4, 111, 112, 113; ch2 sc6, 8, 14; ch4 sc6, 14, 37, 45; ch6 sc6.

### 3b. Object-on-zone answers and op 0x43 (Step 319)
Tool: `re/tools/item_zone_audit.py`, result `re/item_zone_audit_result.txt` (CD and floppy; one line per item with the scenes, zone guard and effects of each answer).
- **How an answer works.** The use verb sets the chosen item's variable to 2 (engine `inventory.cpp`); a script answers with `if item == 2`, usually guarded by "player inside rectangle R" (ops 0E / 3F / 42) or by proximity. 104 items have at least one answer; none has an answer branch without an effect (every branch sets a variable, speaks, animates or changes scene). 273 of the 349 answers on the CD have no zone guard (global answers, for example the chemicals, plates, books and statues in the darkroom and library scenes); the zoned ones (rectangle given per row in the result file) are the pick-and-place cases (key, skulls, statues, rope, bar, feather, ball, handle, stick, pin, gems).
- **Obtained, answered nowhere:** the same 11 items as in section 3 (notebook 0, rubbed drawing 7, lens 16, statues 48/49, open parcel 74, arrow 85, nitroglycerine 99, exposed plates 118-120). The notebook is answered by the program (it opens the diary when its variable is 2); for the others no script and, as far as read, no engine code answers a use.
- **Answered only in chapters before the item is obtained** (to check, since chapters are not played in numeric order and my "obtained" test only counts `set 1` and hot spots): Key 31 (answered ch0 sc7, obtained ch1 sc8), Lighted candle 76 (answered ch0 sc55, obtained ch2 sc23), Diamond 106 (answered ch2 sc25, obtained ch8 sc3).
- **Not covered:** the per-pair truth table (which of the 121 items is accepted by which rectangle and what happens with a wrong item), because the answer for the wrong item is the *absence* of a branch and the default reply comes from the engine; that needs a run.
- **Op 0x43 is not a verb row.** The ledger and `script_parse.py` call it `add_verb_5ef2`, but `18dd:19da` appends an (x1, y1, x2, y2) row to DS:5EF2 and the end-of-tick routine `1d54:04a4` draws it as a lightning bolt for one frame (contracts/step35_effects.md). It is used 15 times, all in chapter 7 scene 4 (the gem room: bolts from (85, 115) to each exit, and a long zigzag in scripts 2 and 6). The engine reads the same four operands (`o1_addBeam`) and draws a ten-segment jittered line for one frame, as the original does. Differences left: the original uses its own random generator for the jitter and discards one number per segment (cosmetic); the "flash value" the original updates after the bolts is read by nothing else in the program (only that routine touches DS:3D3A), so there is nothing to port. The ledger (`confirmed_op_43_lightning_bolt_row`), `script_parse.py` and the two script contracts were renamed afterwards (Step 320).

## 4. What was not done
- The per-pair truth table of item against zone (wrong-item replies), and whether code plays the animations listed in section 3 (both need a log from the running original or the engine).
- Text attribution is a union per scene (a scene's script 0 picks the text table from a story variable); an exact per-day attribution needs a path-sensitive run of the scripts.
- Other languages (D, E, I, T) were checked only for table sizes, not line by line.
- The Museum disc (D06.NAR, its own A00/D00) was not part of this pass.
- Floppy text tables do not follow the CD's table order, so the floppy text numbers in `data_usage_audit_result.txt` are not meaningful; floppy graphics, samples and songs are.
- Nothing was changed in the engine or in the ledger.

## 5. Extracted material
`re/unused_material/` (made by `re/tools/extract_unused.py`): 14 sprites (raw `.VA2` plus a PNG sheet of every frame; colours use the CTU palette because the sprite's scene palette is not stored with it), the unused background `PLAG0001.RAW` (a plain orange-to-white dither gradient, 4 palettes; it looks like a fade or wipe asset), 9 samples as WAV, 4 songs as raw `.ADD`, 15 unused voiced lines as WAV with `voice/lines.txt`, and `unused_items.txt`.

## 6. Is any of it worth restoring? (Step 321, assessment, nothing implemented)
Initial state read from INIT.SAV (decoded with the save's XOR): CD and floppy start with every item at 0 except the notebook, so impossible branches are not explained by an initial value.
- **Likely original bugs (dead branches, same behaviour in the engine because the data is identical):** `1009` is set to 1 and then tested `== 2` in ch7 sc3 script 5 (the opening of an exit, plus a door sound and animation), and nothing else writes 1009; `1052 == 3` in ch0 sc21 script 0 (an extra actor) is never true because 1052 only takes 0 and 4. Whether the ch7 sc3 exit is really unreachable in the original, or the scene is entered another way, was not run.
- **Cut-content candidates:** the D05 doctor exchange (lines 7-11) sits between used lines and reads as one conversation; the D00 tripod line pairs with item 29 and the diary remark; D02 333/335/340 look like a purchase path in the photo-plate shop. No script reaches them and where they would go is a guess.
- **Not content:** the dither background, the lip-sync frame sheets and the spare sprites have no place to go; the three 1539-byte songs look like variants of one tune.

# The effect-clip (cut-scene) player `1b34:10d1` (Step 34, 28 Nov 2026)

`confirmed_effect_clip_player(entry, anim, background word, repetitions)`, far, cdecl; called only by script command `1E` (`18dd:105f`, 74 uses in the CD scripts). Ghidra has no function at its start (the one it lists at `1b34:1143` starts inside it). 788 bytes, `1b34:10d1..13e4`.
Method: read from the disassembly (`tools/disasm.py`), Python model `tools/step34_clip_model.py`, REAL routine in Unicorn (`tools/emu_step34_clip.py`, rig `tools/input_rig.py`, stand-ins for the outside calls) and the REAL routine with the real drawing code on every real use (`tools/emu_step34_clip_real.py`) against our own renderer (`tools/clip_render.py`, built from the verified Step 19-23 pieces). Survey of the data: `tools/clip_survey.py`. Results `re/emu_step34_clip_result.txt`, `re/emu_step34_clip_real_result.txt`, wrong models `re/emu_step34_mutation_result.txt` (MUT 1..17 and 21..23).

## What a clip is
- **File:** entry `entry` of the **chapter's sprite pack `A0n.PAK`** (name pointer DS:422E/4230; the chapter digits are the scene loader's). It is an ordinary vector file (`.VA2`) with the **four-section header** (first dword 0x10: elements, bitmaps, animation table, empty). All 40 distinct clip files of the CD data have it. A file whose first dword is **0x14** (five sections; section 4 = a **palette**, fetched with `168f:0528(4, file)`) would get that palette set at the first presented frame and the saved game palette (DS:5E5E/5E60) put back at the end; **no shipped file (615 CD + 55 Museum vector files) has a fifth section, so the palette path is dead in the data** (it was run on synthetic five-section copies of six real clips: pointer, contents, order and restore behave as read).
- **Animation:** `anim` selects an animation of section 2 (`1b34:0d5c` = `168f:055d(2, anim, file)`); the player reads its record count (byte 1) and the record array (+2) as in the actors (contracts/207c_drawing.md): record = (frame word, mode and parameter, dx, dy); position of record r = (0,0) plus the sum of dx, dy of records 0..r; modes 0 plain, 1 morph towards the next record, 2 scaled, 3 rotated.
- **Frames:** one **presented frame = one record**; a morph record (mode 1) repeats until its counter wraps (`1b34:0d75` returns the new counter, 0 when finished; the player then does not advance: `f--` before the common `f++`). Everything is drawn at the screen origin with the clip window reset to the full screen (`1b34:036e`), the background buffer copied in first.

## Parameters (script `1E`: `bbwbbS3`: entry, anim, background word w, repetitions, record count n, then n three-byte records)
Background word `w` (signed 16-bit):
| w | background of the clip | in the data |
|---|---|---|
| 0 | black (`2546:00f9` clears the work screen) | 13 uses |
| < 0 | element `-w` of the clip file drawn at (0,0) | none |
| 1..0x7CFF | element `w` of the scene's own overlay file DS:4212/4214 at (0,0) | none |
| 0x7D00 | **keep the screen**: `24cb:000e` copies the displayed screen (DS:59F4/59F6) into the work screen | **61 uses** |
| 0x7D01..0x7FFF | nothing drawn (the work screen stays as it is) | none |
The work screen is then copied into the background buffer (DS:5E82/5E84); every frame copies the background buffer back first. **A clip with w = 0x7D00 is therefore drawn over whatever is on the screen, actors included**, and the engine must grab the displayed frame (comet has this as a TODO).
Repetitions: signed word compare (`0xFFFE` = no loop); data: 1 (54 uses), 2, 3, 5, 10.

## Per presented frame (order exactly as run)
copy background buffer to the work screen; draw record f (`1b34:0d75(file, table, f, counter, 0, 0, count)`); **`168f:0000` pacing wait** (so one frame = one game tick: 15/20/30/60 per second by the speed setting, default 30); `1b34:0caf` (speech-text tick / menu update: contracts/menu_speech.md); first frame only: set the clip palette (five-section files only); **present** (`2546:0109`); sound trigger (below); `168f:05d4` pause screen (key P); read the last key (DS:5A06):
- **Return (0x1C): skip** the rest of the clip and of all repetitions (frame := count, repetition := repetitions), and dismiss any speech text (`168f:1f9f`) if DS:3D50;
- **Esc (1): the quit question** (`1dbc:0174`), the clip goes on if the answer is no.
Before the first repetition and each repetition the player also calls the pacing wait once (`168f:0000`), so a repetition costs `count + 1` ticks.
Start: sample stop, voice stop, dismiss text, clip window reset. End: free the clip file (`238f:0067`), restore the game palette if a clip palette was set, reset the text state if text was up (`1b34:077c`), **reload the scene's RAW background into the background buffer** (`1b34:1547`, plain RAW: the baked foreground pieces are not redone here) and copy it to the work screen.

## Sound records
The `n` three-byte records after the operands are skipped by the script command (`18dd:105f` leaves the pointer in DS:60DC/60DE and advances the script by 3n). Meaning of the bytes, **resolved in Step 34 from the code and the data**:
- byte 0 of the **first** record = SMP.PAK entry loaded once before the loop (through EMS pages 0..3 into the far buffer DS:5E7E; skipped if it equals DS:420C = the last loaded sample; value sign-extended);
- byte 1 of each record = the **frame (record) number** at which the sample plays: at the first loop iteration whose frame equals it, after the present, and only if the sample volume DS:2E10 is not 0 (`1fb1:0036`, "play once"); the count of records is decremented and the next record's byte 1 is read;
- byte 0 of later records and **byte 2 of every record are read into dead locals and never used** (the sample that plays is always the first record's).
In the data: 23 uses have one record, 51 have none; byte 2 is 0 in all; no clip has two records. Trigger records (sample, frame): (3,3), (16,11), (81,0), (82,31), (70,12), (39,1), (11,4), (68,1), (90,0), (45,1), (69,2), (83,0). A trigger frame at or beyond the record count of the animation never plays (82,31 on a 1-record animation).  The trigger also repeats **per repetition** (the pointer is reset each repetition) and, because the frame number stays equal while a morph repeats, a trigger on a morph record fires at the first iteration only (count 1).

## Verified
- **Control flow** (`emu_step34_clip.py`): REAL player vs model, 3 seeds x 300 random runs: whole data segment (0xF000), the clip memory and the ordered log of 25 kinds of outside calls identical in 900 of 900 (all five background cases, header 0x10 / 0x14 / 0x10014, 0..3 records, sign-extended sample bytes, volume 0, Return and Esc keys, morph repeats, negative repetitions). 17 deliberately wrong models were all caught.
- **Pixels** (`emu_step34_clip_real.py`): real player with the real drawing on **all 74 uses** (40 clip files, 48 distinct animations): every presented frame equals our rendering: 2,564 frames, **2,558 identical, 0 different, 6 not renderable by the model** (a polygon whose rows are covered by one edge table only: the original draws from stale tables, here `FALL00.VA2` record 11 in 6 uses) and 4 frames of `PIL.VA2` animation 0 (records 37..40 name element 23 = one past the element table) where the original draws nothing and so does the model. Sample trigger positions of the original = expected in all 23 uses with records. Three wrong renderers (wrong background, one repetition less, a blank first frame) were caught.
- Rendered frames: `re/renders/clips/` (contact sheets of every used clip).

## Not certain / not done
- The displayed screen at the moment of a `w = 0x7D00` clip is the scene's background with baked overlay in the test (no actors, no cursor); in the game it is whatever was last presented.
- Clip timing is derived from the pacing contract (pacing.md), not measured in the running original. Nothing was seen in DOSBox-X.
- The scene-overlay background (`0 < w < 0x7D00`) and negative `w` were run only with stand-ins (no data uses them). The palette path never occurs in the data.
- `FALL00.VA2` record 11 depends on stale rasteriser tables: the exact pixels are unknown to the model.
- Stand-ins (verified in earlier steps): loader `168f:0410`, sample / voice / EMS / SMP loader, palette setter, pause screen, quit question.
- Reads of the record bytes past the last record happen in the original (the pointer is read one record further after the last trigger only if count remains); not exercised beyond the random runs.

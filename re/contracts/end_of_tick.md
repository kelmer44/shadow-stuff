# The end-of-tick routine 1b34:0003 (26 Nov 2026, Step 31)

Run for real in Unicorn (`tools/emu_tick.py`, model `tools/tick_model.py`, 3 seeds x 4000, whole data segment and the ordered log of outside calls compared, `re/emu_tick_result.txt`); 5 of 5 wrong models caught. Callees are stubs (arguments compared, their own tests are in palette.md, input_layer.md, 168f_2100.md).
Order, every game tick:
1. If DS:3D58 == 1: DS:60AC--; if still > 0 (signed) call `1d54:02f1` (sample fade housekeeping), else DS:3D58 := 0. If DS:3D42 call `1d54:04a4`; if DS:60D8 call `1d54:05e6`; if DS:3D3E: clear it and call `1b34:10b9`.
2. **Special palettes** (DS:2DF2 chapter, DS:2DF8 scene, DS:566 state; palettes are 0x300-byte buffers, copies by `2699:000f`): 
   chapter 9 scene 0 and state 0: copy DS:5D96 -> 5E76 (the live palette), 5E76 -> 5D92, 5E5E -> 5D92 (the 5D92 buffer receives both: the second overwrites the first), clear the work screen, present, set palette from 5E76, state := 3;
   chapter 9 scene 1 and state 3: 5E76 -> 5D9E, 5E5E -> 5D9E, clear, present, set palette, state := 2;
   chapter 5 scene 0 and state 2 or 3: 5E76 -> 5D96, 5E5E -> 5D96, clear, present, set palette, state := 0;
   chapter 0 scene 0 and state != 0: same two copies into 5D96, set palette (no clear / present), state := 0.
   (Which buffer is which palette is in palette.md; the copy directions here are the recorded argument order: destination first.)
3. If DS:3D5C == 1 and no zoom (DS:3D46 == 0) and no fade (DS:6084 == 0): hide cursor, dissolve `2004:0190`, show cursor.
4. **Frame pacing** `168f:0000` (always).
5. DS:6084 == 1: hide cursor, palette fade in `18dd:0942`, show cursor; == 2: fade out `18dd:0A75`; (any other value of DS:6084 behaves like 0, except that the dissolve in step 3 needs exactly 0) else zoom mode DS:3D46: 0 present `2546:0109`; 1 / 2 / 3: hide cursor, zoom 2x / 3x / 4x around DS:2E1E, 2E20, show cursor, **no separate present** (the zoom routines write the display); any other mode value: nothing at all.
   Note: with a fade active (DS:6084 1 or 2) this routine does not call the presenter itself: the fade routines run instead (whether they present is in palette.md).
Not covered: the callees' own effects on memory (they are stubs here), real timing, and the pacing routine's wait.

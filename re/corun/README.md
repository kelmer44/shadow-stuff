# Co-run: the real original and the real engine on the same start, tick by tick (Step 136)

**Original side** (`corun_rig.py`, `corun_orig.py`): the real `SHADOW.EXE` code in Unicorn, run from its real main routine `1062:09d4` after the real start-up checks (`1062:01c2`, resident resources `1062:05ef`). Only the machine around it is emulated: DOS files (the real game folder, by base name), DOS memory (INT 21h 48 / 49 / 4A), EMS (INT 67h), MSCDEX (INT 2Fh), mouse (INT 33h), video BIOS, the retrace port, the timer counter (one count per pass of the game's pacing wait), the keyboard and mouse words (written by the script at the game's poll points and at every presented frame). No game routine is stubbed. At every present (`2546:0109`) a snapshot is taken: tick counter, chapter and scene, hero position, the 256 story variables (hash), the screen (video memory, hash).

**Engine side** (`port_tests/src/h2/kind_corun.cpp`): `CometEngine::run()` written out (same objects, same order; minus the music-device probe and the debugger console that the null backend cannot have), then the engine's own intro and game loop, with the virtual clock (it advances 1 ms at every clock reading because `Screen::paletteFadeCore` busy-waits on the clock) and a hook on every full-screen copy that takes the same snapshot.

**Compare** (`corun_compare.py`): by tick number, last presented frame of each tick on each side. `corun_pixels.py` (needs the frame dumps: env `CORUN_DUMP=dir CORUN_DUMP_FROM=n CORUN_DUMP_N=m` on both sides) says how many pixels differ per tick and where.

Run (project venv, from `re/corun`):
```
../.venv/bin/python corun_orig.py 620 /tmp/o.txt
printf "id=c1\tkind=corun\tdir=/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW\tlang=E\tframes=600\tout=/tmp/e.txt\n" > /tmp/c.cases
(cd ../port_tests/build/h2 && PORT_NOFORK=1 ./port_h2 /tmp/c.cases /tmp/c.res)
python3 corun_compare.py /tmp/o.txt /tmp/e.txt
```
Two things the original side needs to be right, found the hard way: (1) the video memory is read at the START of the present routine, which is before the new frame is copied, so the picture of frame i is read at frame i + 1; (2) the language comes from the configuration file `SHADO_CD.CFG` (`100`, language byte 0 French / 1 English, ...), which the game copies into DS:62AA; without a real file the game runs in French.

Limits: the original's free DOS memory is 0x37D0..0x9F00 paragraphs (about 426 KB; the game's check passes); the input script is empty (no key, no click); the DOS time is fixed; only the CD game, English text, no sound or music on either side. Results: `../corun_result.txt`.

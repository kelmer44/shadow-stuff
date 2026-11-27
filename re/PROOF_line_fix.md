# Proof: the line fix (rows P012 to P014) changes real pixels (27 Nov 2026)

**Picture:** `re/renders/line_fix.png` (git-ignored like every render: it is made from game data). Left: the line drawing of one real sprite
(`SERTTEA.VA` element 6 in `A04.PAK`, its polyline and outline commands only) by the ORIGINAL game's line routine `24d5:000a`, run in Unicorn. Middle: the same
lines by the engine BEFORE the fix (the committed `graphics.cpp`, ScummVM's generic line). Right: where the old engine differs (red = drawn only by the old engine,
blue = in the original but missing in the old engine, grey = the same). 113 lines, 28 of them differ, 55 pixels differ; the changed engine matches the original in all 64,000 pixels.
The sprite was chosen because many of its lines differ: it shows the effect, it is not typical.

**Numbers on all real data** (`re/port_real_data_draw_result.txt`): of the 112,566 line segments in the CD's 615 sprite files that the test draws, the committed engine draws
19,771 (17.6 %, 886 of 5,580 distinct shapes) differently from the original; the changed engine 0. 10 of 3,012 real rectangles have zero width or height.

**Regenerate everything, one command** (needs the harness, `re/.venv`, ffmpeg; run it while the engine checkout's committed `graphics.cpp` is still the OLD one, otherwise
"old" and "new" are the same): `re/port_tests/make_line_proof.sh`. Pieces: `gen/gen_realdraw.py`, `gen/compare_real.py`, `gen/gen_linepic.py`, `gen/compose_linepic.py`,
`mutants/graphics_head.py` (the committed file as an alternative build), `PORT_DUMP` in `src/kind_draw.cpp`.

**Limits:** lines drawn from the screen centre (rounding depends on the vector, not the position); lines longer than 150 x 90 (1,045) left out; the clip-window part (P013)
is not shown here and was not measured on real data.

## The fill-rectangle part is nearly invisible on real data (27 Nov 2026)
Only 10 of the 3,012 real rectangle commands have zero width or height (the case the fix changes), and drawing each of their 9 elements alone gives 10 differing pixels in total
(`gen/gen_rectpic.py`, picture `re/renders/rect_fix.png`, tracked like `line_fix.png`): e.g. `SERTTEA.VA` element 13, pixels (44, 121..123): the original shows the dark colour 20 left by an earlier
command, the old engine painted the rectangle's colour 21 over it. The correctness against the original is proven on the primitive (2,822 cases), but the effect on the game is a handful of pixels.


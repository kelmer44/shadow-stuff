#!/bin/zsh
# One command for the whole H1 harness: build, make the case files, run the unchanged engine, compare, run the mutants.
#   ./run.sh [CD game dir] [floppy game dir] [SHADOW.EXE]
# Writes re/port_implode_result.txt and re/port_implode_mutation_result.txt (plus the raw files under build/).
set -e
HERE=${0:A:h}
CD=${1:-/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW}
FL=${2:-/Users/gabriel/Desktop/ags/SHADOW}
RE=${HERE:h}
cd $HERE
./build.sh mutants
mkdir -p build/results
[[ -e build/cases/implode.cases ]] || python3 -I gen/gen_implode.py $CD $FL

./build/port_h1 build/cases/implode.cases build/results/implode.res
set +e
python3 -I gen/compare.py implode build/results/implode.res \
  "port H1 implode: engine DecompressImplode::decompress (unpack.cpp, unchanged) vs pakdec.py (proven identical to the game's 23dc:0318 by emu_implode_result.txt), every imploded entry of the CD and floppy PAKs" \
  --out $RE/port_implode_result.txt
real=$?
set -e

: > $RE/port_implode_mutation_result.txt
typeset -A TITLE
TITLE[implode_order]="mutant implode_order: distance expression evaluated in the other C++ order (high part before the low bits)"
TITLE[implode_minlen]="mutant implode_minlen: minimum match length 3 in both modes"
for m in implode_order implode_minlen; do
  ./build/port_h1_mut_$m build/cases/implode.cases build/results/implode_mut_$m.res
  python3 -I gen/compare.py implode build/results/implode_mut_$m.res "$TITLE[$m]" --expect-fail \
    | tee -a $RE/port_implode_mutation_result.txt
done
# ---- drawing primitives (kind=draw): engine graphics.cpp vs the original's routines run in Unicorn (needs re/.venv with unicorn and SHADOW.EXE)
EXE=${3:-$CD:h/SHADOW.EXE}
[[ -e build/cases/draw.cases ]] || $RE/.venv/bin/python gen/gen_draw.py $EXE 300
./build/port_h1 build/cases/draw.cases build/results/draw.res
set +e
python3 -I gen/compare.py draw build/results/draw.res \
  "port H1 draw: engine CometSurface primitives (graphics.cpp, unchanged) vs the original routines of SHADOW.EXE run in Unicorn (tools/emu_raster.py): pixel, hline, line, fill rect, rect outline, polygon, each with the full screen and with a smaller clip window" \
  --out $RE/port_draw_result.txt
set -e
: > $RE/port_draw_mutation_result.txt
typeset -A DT
DT[draw_plot]="mutant draw_plot: putPixel accepts x == 320"
DT[draw_polyclip]="mutant draw_polyclip: polygon right clip at the exclusive edge"
DT[draw_polyerr]="mutant draw_polyerr: polygon edge error starts at 0"
DT[draw_hline_win]="mutant draw_hline_win: horizontal line ignores the right edge of the window"
DT[draw_line_err]="mutant draw_line_err: line error starts at 0"
DT[draw_line_collapse]="mutant draw_line_collapse: collapsed line drawn as a point"
DT[draw_rect_strict]="mutant draw_rect_strict: one pixel wide rectangles are filled"
DT[draw_frame_right]="mutant draw_frame_right: right side of the outline one pixel left"
DT[poly_noguard]="mutant poly_noguard: polygon edge table written without the row bound"
for m in draw_plot draw_polyclip draw_polyerr draw_hline_win draw_line_err draw_line_collapse draw_rect_strict draw_frame_right poly_noguard; do
  [[ -x build/port_h1_mut_$m ]] || { echo "mutant $m skipped (needs an engine patch that is not applied)" | tee -a $RE/port_draw_mutation_result.txt; continue; }
  ./build/port_h1_mut_$m build/cases/draw.cases build/results/draw_mut_$m.res
  python3 -I gen/compare.py draw build/results/draw_mut_$m.res "$DT[$m]" --expect-fail --baseline build/results/draw.res \
    | tee -a $RE/port_draw_mutation_result.txt
done
set +e

# ---- run-coded (type 10) bitmaps (kind=rle): engine drawAnimationCelRle on every type-10 record of the CD sprite files; original routine 210c:0678 as oracle for the centred ones
[[ -e build/cases/rle.cases ]] || $RE/.venv/bin/python gen/gen_rle.py $CD
./build/port_h1 build/cases/rle.cases build/results/rle.res
set +e
python3 -I gen/compare.py rle build/results/rle.res \
  "port H1 rle: engine CometSurface::drawAnimationCelRle (graphics.cpp) on every type-10 bitmap record of the CD sprite files: centred (the original routine 210c:0678 in Unicorn is the oracle) and at random positions that put part of the bitmap off the screen (expected = the decoder model with writes outside the 64,000-byte screen dropped), with a guard area around the screen" \
  --out $RE/port_rle_result.txt
set -e
: > $RE/port_rle_mutation_result.txt
typeset -A RT
RT[rle_nohigh]="mutant rle_nohigh: bitmap run fill without the upper bound"
RT[rle_nolow]="mutant rle_nolow: bitmap run fill without the lower bound"
for m in rle_nohigh rle_nolow; do
  [[ -x build/port_h1_mut_$m ]] || { echo "mutant $m skipped (needs an engine patch that is not applied)" | tee -a $RE/port_rle_mutation_result.txt; continue; }
  ./build/port_h1_mut_$m build/cases/rle.cases build/results/rle_mut_$m.res
  python3 -I gen/compare.py rle build/results/rle_mut_$m.res "$RT[$m]" --expect-fail --baseline build/results/rle.res \
    | tee -a $RE/port_rle_mutation_result.txt
done
set +e

# ---- PAK entry loading (kind=pak): engine PakResourceLoader::load; real entries + synthetic PAKs with extension headers, original loader as oracle
[[ -e build/cases/pak.cases ]] || $RE/.venv/bin/python gen/gen_pak.py $EXE $CD $FL
./build/port_h1 build/cases/pak.cases build/results/pak.res
set +e
python3 -I gen/compare.py pak build/results/pak.res \
  "port H1 pak: engine PakResourceLoader::load (resourcemgr.cpp) on every entry of the CD and floppy PAKs, plus synthetic PAKs whose entry header has an extension block (the original loader 1ecd:000a, run in Unicorn, is the oracle for those)" \
  --out $RE/port_pak_result.txt
set -e
: > $RE/port_pak_mutation_result.txt
typeset -A PT
PT[pak_skipx]="mutant pak_skipx: extension block skipped by X bytes instead of X-4"
PT[pak_noskip]="mutant pak_noskip: extension block not skipped (the engine before the P003 fix)"
for m in pak_skipx pak_noskip; do
  ./build/port_h1_mut_$m build/cases/pak.cases build/results/pak_mut_$m.res
  python3 -I gen/compare.py pak build/results/pak_mut_$m.res "$PT[$m]" --expect-fail --baseline build/results/pak.res \
    | tee -a $RE/port_pak_mutation_result.txt
done
set +e

# ---- font drawing (kind=font): engine FontResource::drawText on real strings inside and across the screen edges; original routine 2529:0014 as oracle for the inside group
[[ -e build/cases/font.cases ]] || $RE/.venv/bin/python gen/gen_font.py $EXE 3000
./build/port_h1 build/cases/font.cases build/results/font.res
set +e
python3 -I gen/compare.py font build/results/font.res \
  "port H1 font: engine FontResource::drawText (resource.cpp) on 3,000 real strings: inside the screen (the original routine 2529:0014 in Unicorn is the oracle) and across each edge (expected = the same drawing clipped to the screen), with a guard area around the buffer" \
  --out $RE/port_font_result.txt
set -e
: > $RE/port_font_mutation_result.txt
typeset -A FT
FT[font_clipbottom]="mutant font_clipbottom: row 200 is written"
FT[font_clipleft]="mutant font_clipleft: column -1 is written"
for m in font_clipbottom font_clipleft; do
  ./build/port_h1_mut_$m build/cases/font.cases build/results/font_mut_$m.res
  python3 -I gen/compare.py font build/results/font_mut_$m.res "$FT[$m]" --expect-fail --baseline build/results/font.res \
    | tee -a $RE/port_font_mutation_result.txt
done
set +e

if [[ -f ${SCUMMVM_SHADOW:-/Users/gabriel/Desktop/source/scummvm-shadow}/engines/comet/pacing.h ]]; then
# ---- pacing arithmetic (kind=pace): engine pacing.h vs the original pacing routines run in Unicorn (CD 168f:0000, floppy regulator), a 70.086 Hz retrace clock and the music tick
[[ -e build/cases/pace.cases ]] || $RE/.venv/bin/python gen/gen_pace.py
./build/port_h1 build/cases/pace.cases build/results/pace.res
set +e
python3 -I gen/compare.py pace build/results/pace.res \
  "port H1 pace: engine pacing.h (header only, unchanged): milliseconds of one pacing wait and of one game tick for both versions and speeds -3..40 against the ORIGINAL routines run in Unicorn (CD wait 168f:0000, passed twice per CD tick as counted in Step 87; floppy regulator 13f2:1fa3 in a closed loop), the default speeds, the next retrace of a 70.086 Hz clock against a step-by-step definition, and the output samples used by song ticks at mixer rates 8,000..96,000 Hz against exact integer arithmetic with the game's PIT divisor" \
  --out $RE/port_pace_result.txt
set -e
: > $RE/port_pace_mutation_result.txt
typeset -A PC
PC[pace_speed]="mutant pace_speed: the CD wait uses speed + 7"
PC[pace_round]="mutant pace_round: timer milliseconds cut off instead of rounded"
PC[pace_floppy_round]="mutant pace_floppy_round: retrace milliseconds cut off instead of rounded"
PC[pace_floppy_row]="mutant pace_floppy_row: floppy row 12 settles to 5 retraces"
PC[pace_default]="mutant pace_default: the CD starts at speed 0"
PC[pace_cd_once]="mutant pace_cd_once: the CD tick passes the wait once"
PC[pace_clamp]="mutant pace_clamp: speed 0 treated as 1"
PC[pace_retrace]="mutant pace_retrace: next retrace rounded down"
PC[pace_retrace_rate]="mutant pace_retrace_rate: retrace clock at 60 Hz"
PC[pace_music_nocarry]="mutant pace_music_nocarry: left-over sample part dropped between song ticks"
PC[pace_music_fixed]="mutant pace_music_fixed: fixed 375 samples per song tick (the engine before the fix)"
for m in ${(k)PC}; do
  ./build/port_h1_mut_$m build/cases/pace.cases build/results/pace_mut_$m.res
  python3 -I gen/compare.py pace build/results/pace_mut_$m.res "$PC[$m]" --expect-fail --baseline build/results/pace.res \
    | tee -a $RE/port_pace_mutation_result.txt
done
set +e

fi

# ---- H2: the REAL engine (every engine file, unchanged) on ScummVM's null backend: kind=text3, Screen::drawText3 vs the original block routine 1b34:03c2
./build_h2.sh mutants
[[ -e build/cases/text3.cases ]] || $RE/.venv/bin/python gen/gen_text3.py $EXE 1500
./build/h2/port_h2 build/cases/text3.cases build/results/text3.res
set +e
python3 -I gen/compare.py text3 build/results/text3.res \
  "port H2 text3: the real engine's Screen::drawText3 (screen.cpp, unchanged; font loaded by the engine's own resource manager from RES.PAK) on 1,500 text blocks of real game lines (centred, left aligned, and with control codes of width 0), against the ORIGINAL block routine 1b34:03c2 run in Unicorn; group left_zero = mode 1 with the original's stale stack word 0 (original draws nothing, engine always draws: known, a design decision)" \
  --out $RE/port_text3_result.txt
set -e
: > $RE/port_text3_mutation_result.txt
typeset -A XT
XT[text3_clamp]="H2 mutant text3_clamp: right clamp 317 instead of 316"
XT[text3_left]="H2 mutant text3_left: left clamp 2 instead of 3"
XT[text3_pitch]="H2 mutant text3_pitch: line advance 9 instead of 8"
XT[text3_width]="H2 mutant text3_width: a space counts 2 in the text width"
for m in text3_clamp text3_left text3_pitch text3_width; do
  ./build/h2/port_h2_mut_$m build/cases/text3.cases build/results/text3_mut_$m.res
  python3 -I gen/compare.py text3 build/results/text3_mut_$m.res "$XT[$m]" --expect-fail --baseline build/results/text3.res \
    | tee -a $RE/port_text3_mutation_result.txt
done
set +e

# ---- H2: kind=scriptop: script ops 0x11 (walk to hero + signed offsets) and 0x61 (near test of the script OWNER) on the real engine vs the original interpreter in Unicorn
[[ -e build/cases/scriptop.cases ]] || $RE/.venv/bin/python gen/gen_scriptop.py 1500
./build/h2/port_h2 build/cases/scriptop.cases build/results/scriptop.res
set +e
python3 -I gen/compare.py scriptop build/results/scriptop.res \
  "port H2 scriptop: the real engine's handlers for script ops 0x11 and 0x61 (script.cpp, scene.cpp, actor.cpp) on 1,500 random game states each, against the ORIGINAL interpreter 18dd:2489 with its real handlers run in Unicorn (the Step 33 harness; the Step 33 model agrees with it on every state)" \
  --out $RE/port_scriptop_result.txt
set -e
: > $RE/port_scriptop_mutation_result.txt
typeset -A SO
SO[scriptop_unsignedx]="H2 mutant scriptop_unsignedx: op 0x11 x offset unsigned"
SO[scriptop_unsignedy]="H2 mutant scriptop_unsignedy: op 0x11 y offset unsigned"
SO[scriptop_hero]="H2 mutant scriptop_hero: op 0x61 tests the hero, not the owner"
SO[scriptop_clamp]="H2 mutant scriptop_clamp: left clamp deltaX instead of deltaX + 1"
SO[scriptop_near]="H2 mutant scriptop_near: proximity box one pixel wider"
for m in scriptop_unsignedx scriptop_unsignedy scriptop_hero scriptop_clamp scriptop_near; do
  ./build/h2/port_h2_mut_$m build/cases/scriptop.cases build/results/scriptop_mut_$m.res
  python3 -I gen/compare.py scriptop build/results/scriptop_mut_$m.res "$SO[$m]" --expect-fail --baseline build/results/scriptop.res \
    | tee -a $RE/port_scriptop_mutation_result.txt
done
set +e

# compiler sensitivity of the unchanged engine file: same cases, unpack.cpp built at -O0 / -O2 / -O3
SV=${SCUMMVM_SHADOW:-/Users/gabriel/Desktop/source/scummvm-shadow}
SVB=${SCUMMVM_BUILD:-/Users/gabriel/Desktop/source/scummvm-shadow-build}
[[ -f $SVB/config.h ]] || SVB=$SV
FLG=(-std=c++11 -g -DHAVE_CONFIG_H -fno-operator-names -DMACOSX -DPOSIX -DHAS_FSEEKO_OFFT_64 -DSDL_BACKEND -DUSE_SDL2 -D_THREAD_SAFE -Wno-undefined-var-template -Isrc -I$SVB -I$SV -I$SV/engines -I/usr/local/include/SDL2 -I/usr/local/include)
LIBS=($SVB/graphics/libgraphics.a $SVB/common/libcommon.a $SVB/common/formats/libformats.a)
mkdir -p build/opt
: > $RE/port_implode_optlevels_result.txt
for O in O0 O2 O3; do
  g++ $FLG -$O -c $SV/engines/comet/unpack.cpp -o build/opt/unpack_$O.o 2>/dev/null
  g++ build/obj/stubs.o build/obj/runner.o build/obj/kind_implode.o build/opt/unpack_$O.o $LIBS -o build/opt/port_$O
  ./build/opt/port_$O build/cases/implode.cases build/results/implode_$O.res 2>/dev/null
  python3 -I gen/compare.py implode build/results/implode_$O.res "unchanged engine unpack.cpp compiled with -$O (Apple clang)" | tee -a $RE/port_implode_optlevels_result.txt
done
echo "real engine exit status of the comparison: $real (0 = all identical)"

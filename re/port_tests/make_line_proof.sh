#!/bin/zsh
# Regenerates the proof picture of the line fix (rows P012 to P014) and the real-data numbers behind it, from scratch:
#   ./make_line_proof.sh [CD game dir]
# Needs the harness build (build.sh), re/.venv with unicorn, ffmpeg. Writes re/port_real_data_draw_result.txt and re/renders/line_fix.png (git-ignored: game art).
# The "old engine" is the COMMITTED graphics.cpp (git HEAD of the engine checkout) built by build.sh mutants as port_h1_mut_graphics_head; run it before
# the changed lines are committed, otherwise HEAD already contains them and old == new.
set -e
HERE=${0:A:h}; RE=${HERE:h}
CD=${1:-/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW}
cd $HERE
./build.sh mutants > /dev/null
$RE/.venv/bin/python gen/gen_realdraw.py $CD
mkdir -p build/results build/linepic/old build/linepic/new
./build/port_h1 build/cases/realline.cases build/results/realline_new.res 2>/dev/null
./build/port_h1_mut_graphics_head build/cases/realline.cases build/results/realline_old.res 2>/dev/null
python3 -I gen/compare_real.py "engine BEFORE (committed HEAD)" build/results/realline_old.res "engine NOW (working tree)" build/results/realline_new.res
$RE/.venv/bin/python gen/gen_linepic.py $CD
PORT_DUMP=build/linepic/new ./build/port_h1 build/cases/linepic.cases build/results/linepic_new.res 2>/dev/null
PORT_DUMP=build/linepic/old ./build/port_h1_mut_graphics_head build/cases/linepic.cases build/results/linepic_old.res 2>/dev/null
python3 -I gen/compose_linepic.py
ffmpeg -v error -y -i $RE/renders/line_fix.ppm $RE/renders/line_fix.png
echo "picture: $RE/renders/line_fix.png"

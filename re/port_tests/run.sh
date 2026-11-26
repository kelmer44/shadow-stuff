#!/bin/zsh
# One command for the whole H1 harness: build, make the case files, run the unchanged engine, compare, run the mutants.
#   ./run.sh [CD game dir] [floppy game dir]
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
# compiler sensitivity of the unchanged engine file: same cases, unpack.cpp built at -O0 / -O2 / -O3
SV=${SCUMMVM_SHADOW:-/Users/gabriel/Desktop/source/scummvm-shadow}
SVB=${SCUMMVM_BUILD:-/Users/gabriel/Desktop/source/scummvm-shadow-build}
[[ -f $SVB/config.h ]] || SVB=$SV
FLG=(-std=c++11 -g -DMACOSX -DPOSIX -DHAS_FSEEKO_OFFT_64 -DSDL_BACKEND -DUSE_SDL2 -D_THREAD_SAFE -Wno-undefined-var-template -Isrc -I$SVB -I$SV -I$SV/engines -I/usr/local/include/SDL2 -I/usr/local/include)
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

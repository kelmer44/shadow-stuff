#!/bin/zsh
# Builds the H1 runner in re/port_tests/build/ . Never touches the ScummVM checkout: it only reads its headers,
# compiles its .cpp files (unchanged) into OUR build folder, and links its already built libraries read-only.
#
#   ./build.sh            builds build/port_h1            (engine sources unchanged)
#   ./build.sh mutants    also builds the deliberately wrong variants build/port_h1_mut_*  (see mutants/*.py)
set -e
HERE=${0:A:h}
SV=${SCUMMVM_SHADOW:-/Users/gabriel/Desktop/source/scummvm-shadow}
# built libraries and the generated config.h: an out-of-tree build (default) or, failing that, the checkout itself
SVB=${SCUMMVM_BUILD:-/Users/gabriel/Desktop/source/scummvm-shadow-build}
[[ -f $SVB/config.h ]] || SVB=$SV
B=$HERE/build
mkdir -p $B/obj $B/mut

# same defines / include roots as the checkout's own build (config.mk), plus our src/ folder
FL=(-std=c++11 -g -O1 -DMACOSX -DPOSIX -DHAS_FSEEKO_OFFT_64 -DSDL_BACKEND -DUSE_SDL2 -D_THREAD_SAFE -Wno-undefined-var-template
    -I$HERE/src -I$SVB -I$SV -I$SV/engines -I/usr/local/include/SDL2 -I/usr/local/include)
LIBS=($SVB/graphics/libgraphics.a $SVB/common/libcommon.a $SVB/common/formats/libformats.a)

# engine files compiled UNCHANGED, straight from the checkout. Add a file here when a routine needs it.
ENGINE=(unpack graphics)

for f in $ENGINE; do
  [[ $B/obj/$f.o -nt $SV/engines/comet/$f.cpp ]] || g++ $FL -c $SV/engines/comet/$f.cpp -o $B/obj/$f.o
done
for f in stubs runner kind_implode; do
  [[ $B/obj/$f.o -nt $HERE/src/$f.cpp && $B/obj/$f.o -nt $HERE/src/harness.h ]] || g++ $FL -c $HERE/src/$f.cpp -o $B/obj/$f.o
done

link() {  # link <output> <engine objects...>
  local out=$1; shift
  g++ $B/obj/stubs.o $B/obj/runner.o $B/obj/kind_implode.o "$@" $LIBS -o $out
}
link $B/port_h1 $B/obj/unpack.o $B/obj/graphics.o
echo "built $B/port_h1"

if [[ ${1:-} == mutants ]]; then
  for m in $HERE/mutants/*.py; do
    name=${m:t:r}                                  # e.g. implode_order
    python3 -I $m $SV/engines/comet $B/mut/$name   # writes the patched copy of the engine file(s) into build/mut/<name>/
    objs=()
    for src in $B/mut/$name/*.cpp; do
      g++ $FL -c $src -o ${src%.cpp}.o; objs+=(${src%.cpp}.o)
    done
    # a mutant replaces the engine object of the same name; every other engine object stays the real one
    keep=()
    for o in $B/obj/unpack.o $B/obj/graphics.o; do
      [[ -e $B/mut/$name/${o:t} ]] || keep+=($o)
    done
    link $B/port_h1_mut_$name $keep $objs
    echo "built $B/port_h1_mut_$name"
  done
fi

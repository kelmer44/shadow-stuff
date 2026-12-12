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
FL=(-std=c++11 -g -O1 -DHAVE_CONFIG_H -fno-operator-names -DMACOSX -DPOSIX -DHAS_FSEEKO_OFFT_64 -DSDL_BACKEND -DUSE_SDL2 -D_THREAD_SAFE -Wno-undefined-var-template -fno-access-control
    -I$HERE/src -I$SVB -I$SV -I$SV/engines -I/usr/local/include/SDL2 -I/usr/local/include)

# compile flags are part of every object: when they change (build.sh / build_h2.sh edited) all objects are rebuilt
echo "$FL" > $B/flags.new
cmp -s $B/flags.new $B/flags.cur 2>/dev/null || { find $B/obj -name '*.o' -delete 2>/dev/null; mv $B/flags.new $B/flags.cur; }
LIBS=($SVB/graphics/libgraphics.a $SVB/audio/libaudio.a $SVB/common/libcommon.a $SVB/common/formats/libformats.a $SVB/common/compression/libcompression.a -lz)

# engine files compiled UNCHANGED, straight from the checkout. Add a file here when a routine needs it.
ENGINE=(unpack graphics resourcemgr resource)

for f in $ENGINE; do
  [[ $B/obj/$f.o -nt $SV/engines/comet/$f.cpp ]] || g++ $FL -c $SV/engines/comet/$f.cpp -o $B/obj/$f.o
done
KINDLIST=(kind_implode kind_draw kind_pak kind_font kind_rle)
if [[ -f $SV/engines/comet/pacing.h ]]; then KINDLIST+=(kind_pace); else echo "note: pacing.h is not in the engine checkout (stashed?): the pace tests are skipped"; fi
for f in stubs codec_stubs runner $KINDLIST; do
  [[ $B/obj/$f.o -nt $HERE/src/$f.cpp && $B/obj/$f.o -nt $HERE/src/harness.h && $B/obj/$f.o -nt $SV/engines/comet/pacing.h && $B/obj/$f.o -nt $HERE/src/guarded.h ]] || g++ $FL -c $HERE/src/$f.cpp -o $B/obj/$f.o
done

KINDS=($KINDLIST)
link() {  # link <output> <kind and engine objects...>
  local out=$1; shift
  g++ $B/obj/stubs.o $B/obj/codec_stubs.o $B/obj/runner.o "$@" $LIBS -o $out
}
realkinds=(); for k in $KINDS; do realkinds+=($B/obj/$k.o); done
link $B/port_h1 $realkinds $B/obj/unpack.o $B/obj/graphics.o $B/obj/resourcemgr.o $B/obj/resource.o
echo "built $B/port_h1"

if [[ ${1:-} == mutants ]]; then
  for m in $HERE/mutants/[a-z]*.py; do
    name=${m:t:r}                                  # e.g. implode_order
    [[ $# -lt 2 || " ${@:2} " == *" $name "* ]] || continue     # ./build.sh mutants name1 name2: only those
    rc=0
    python3 -I $m $SV/engines/comet $B/mut/$name || rc=$?   # writes the patched copy of the engine file(s) into build/mut/<name>/
    if [[ $rc == 3 ]]; then rm -f $B/port_h1_mut_$name; echo "skipped mutant $name (see above)"; continue; fi   # status 3 = needs an engine patch that is not applied
    [[ $rc == 0 ]] || exit $rc
    objs=()
    for src in $B/mut/$name/*.cpp; do
      g++ -I$B/mut/$name $FL -c $src -o ${src%.cpp}.o; objs+=(${src%.cpp}.o)
    done
    # a mutant replaces the engine object of the same name; every other engine object stays the real one
    keep=()
    for o in $B/obj/unpack.o $B/obj/graphics.o $B/obj/resourcemgr.o $B/obj/resource.o; do
      [[ -e $B/mut/$name/${o:t} ]] || keep+=($o)
    done
    kinds=()                                        # a mutant may also replace a kind object (header-only mutants carry their own kind)
    for k in $KINDS; do
      [[ -e $B/mut/$name/$k.o ]] || kinds+=($B/obj/$k.o)
    done
    link $B/port_h1_mut_$name $kinds $keep $objs
    echo "built $B/port_h1_mut_$name"
  done
fi

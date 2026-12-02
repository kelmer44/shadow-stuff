#!/bin/zsh
# build/h2/port_h2_walk: the H2 runner with kind=walk. Needs ./build_h2.sh first (reuses its objects). Only shadow.cpp is recompiled, with the random
# call renamed. The extra binaries port_h2_walk_<name> hold TEMPORARY patched COPIES of engine files (mutants_walk.py), used only to attribute
# differences; the engine checkout is never edited.
set -e
HERE=${0:A:h}
SV=${SCUMMVM_SHADOW:-/Users/gabriel/Desktop/source/scummvm-shadow}
SVB=${SCUMMVM_BUILD:-/Users/gabriel/Desktop/source/scummvm-shadow-build}
[[ -f $SVB/config.h ]] || SVB=$SV
B=$HERE/build/h2
W=$B/walk
mkdir -p $W
FL=(${=$(<$B/flags.cur)})
RN=(-DgetRandomNumber=h2_getRandomNumber)
g++ $FL $RN -c $SV/engines/comet/shadow.cpp -o $W/shadow.o
g++ $FL $RN -c $HERE/src/h2/kind_walk.cpp -o $W/kind_walk.o
LIBS=($SVB/engines/libengines.a $SVB/gui/libgui.a $SVB/backends/libbackends.a $SVB/video/libvideo.a $SVB/image/libimage.a $SVB/math/libmath.a
      $SVB/graphics/libgraphics.a $SVB/audio/libaudio.a $SVB/common/libcommon.a $SVB/common/formats/libformats.a $SVB/common/compression/libcompression.a -lz)
link() {   # $1 = output, $2 = directory with replacement objects (may be empty)
	local objs=() o n
	# the object list is the one build_h2.sh links (build/h2/obj may hold stale objects of other kinds)
	local names=(${=$(grep -E '^(ENGINE|HARNESS)=' $HERE/build_h2.sh | sed -E 's/^[A-Z]+=\((.*)\)$/\1/')} runner codec_stubs)
	for o in $B/obj/${^names}.o; do
		n=${o:t}
		[[ $n == shadow.o || $n == kind_walk.o ]] && continue
		if [[ -n $2 && -e $2/$n ]]; then objs+=($2/$n); else objs+=($o); fi
	done
	g++ $objs $W/shadow.o $W/kind_walk.o $LIBS -o $1 2> $W/link.log || { grep -vE 'deprecated|^ld: warning' $W/link.log | head -20; exit 1; }
}
link $B/port_h2_walk ""
for name in p106 p107 p108 end all no_p106 no_p107 no_p108 no_end; do
	python3 -I $HERE/mutants_walk.py $SV/engines/comet $W/$name $name
	for src in $W/$name/*.cpp; do g++ $FL -I$SV/engines/comet -c $src -o ${src%.cpp}.o; done
	link $B/port_h2_walk_$name $W/$name
done
echo "built $B/port_h2_walk and patched copies"

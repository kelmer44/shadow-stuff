#!/bin/zsh
# Builds the H2 runner, build/port_h2: the REAL engine (every engine .cpp, unchanged, straight from the checkout) on ScummVM's null backend.
# H1 (build.sh, port_h1) keeps its faked system; the two never share a binary because H1 defines g_system itself.
#   ./build_h2.sh
set -e
HERE=${0:A:h}
SV=${SCUMMVM_SHADOW:-/Users/gabriel/Desktop/source/scummvm-shadow}
SVB=${SCUMMVM_BUILD:-/Users/gabriel/Desktop/source/scummvm-shadow-build}
[[ -f $SVB/config.h ]] || SVB=$SV
B=$HERE/build/h2
mkdir -p $B/obj

FL=(-std=c++11 -g -O1 -DHAVE_CONFIG_H -fno-operator-names -DMACOSX -DPOSIX -DHAS_FSEEKO_OFFT_64 -DSDL_BACKEND -DUSE_SDL2 -D_THREAD_SAFE -Wno-undefined-var-template -fno-access-control
    -I$HERE/src -I$HERE/src/h2 -I$SVB -I$SV -I$SV/engines -I/usr/local/include/SDL2 -I/usr/local/include)

# compile flags are part of every object: when they change (build.sh / build_h2.sh edited) all objects are rebuilt
echo "$FL" > $B/flags.new
cmp -s $B/flags.new $B/flags.cur 2>/dev/null || { find $B/obj -name '*.o' -delete 2>/dev/null; mv $B/flags.new $B/flags.cur; }

# music.cpp and kind_music.cpp are compiled with the four OPL emulator entry points renamed (h2_*): the music kind records the chip writes with its own
# versions instead of running ScummVM's emulator. Only symbol names change; the engine source is the checkout's, unchanged.
OPLX=(-DOPLWriteReg=h2_OPLWriteReg -DOPLDestroy=h2_OPLDestroy -DYM3812UpdateOne=h2_YM3812UpdateOne -DmakeAdLibOPL=h2_makeAdLibOPL)

# any engine header newer than an object forces a rebuild of that object (a class layout change must reach every file that includes it)
NEWEST_H=$(ls -t $SV/engines/comet/*.h | head -1)

# every engine file except the detection plugin, unchanged (metaengine: saves are written and listed through it)
ENGINE=(actor animationmgr comet comet_gui console dialog graphics input inventory metaengine music resource resourcemgr saveload scene screen script shadow talktext unpack)
for f in $ENGINE; do
  X=(); [[ $f == music ]] && X=($OPLX)
  [[ $B/obj/$f.o -nt $SV/engines/comet/$f.cpp && $B/obj/$f.o -nt $NEWEST_H ]] || g++ $FL $X -c $SV/engines/comet/$f.cpp -o $B/obj/$f.o
done
HARNESS=(h2_stubs lib_stubs fixture kind_engine kind_text3 kind_scriptop kind_playerin kind_portrait kind_dismiss kind_text kind_textdur kind_map kind_quitkey kind_popup kind_puzzle kind_protection kind_options kind_music kind_quitcd kind_palette kind_hit kind_screenfx kind_elemdraw kind_morph kind_initsav kind_floor kind_puzzleclip kind_journalarrow kind_menuarrow kind_optionsrows kind_voicemode kind_language kind_effectframes kind_puzzlecd kind_caption kind_blockrects kind_invdraw kind_blockhit kind_bubble kind_heroregen kind_slots kind_choicemenu kind_lipsync kind_walkboxdump kind_saveui kind_mainmenu kind_inventory kind_verbbar kind_optloop kind_journal kind_maploop kind_corun kind_exitwipe kind_narstream kind_samplegate kind_portraitprobe kind_musicwav)
for f in $HARNESS; do
  X=(); [[ $f == kind_music ]] && X=($OPLX)
  [[ $B/obj/$f.o -nt $HERE/src/h2/$f.cpp && $B/obj/$f.o -nt $HERE/src/h2/fixture.h && $B/obj/$f.o -nt $HERE/src/h2/uiharness.h && $B/obj/$f.o -nt $HERE/src/harness.h && $B/obj/$f.o -nt $NEWEST_H ]] || g++ $FL $X -c $HERE/src/h2/$f.cpp -o $B/obj/$f.o
done
# Engine::loadGameState sits between the load screen and the save manager, and the checkout builds engine.cpp without exceptions: the fixture ends a case
# by throwing from the save manager, which must cross that frame, so the harness compiles the same engine.cpp with exceptions (the checkout's file, unchanged)
[[ $B/obj/engine_base.o -nt $SV/engines/engine.cpp ]] || g++ $FL -fexceptions -c $SV/engines/engine.cpp -o $B/obj/engine_base.o
[[ $B/obj/runner.o -nt $HERE/src/runner.cpp ]] || g++ $FL -c $HERE/src/runner.cpp -o $B/obj/runner.o
[[ $B/obj/codec_stubs.o -nt $HERE/src/codec_stubs.cpp ]] || g++ $FL -c $HERE/src/codec_stubs.cpp -o $B/obj/codec_stubs.o

LIBS=($SVB/engines/libengines.a $SVB/gui/libgui.a $SVB/backends/libbackends.a $SVB/video/libvideo.a $SVB/image/libimage.a $SVB/math/libmath.a
      $SVB/graphics/libgraphics.a $SVB/audio/libaudio.a $SVB/common/libcommon.a $SVB/common/formats/libformats.a $SVB/common/compression/libcompression.a -lz)
objs=(); for f in $ENGINE $HARNESS runner codec_stubs engine_base; do objs+=($B/obj/$f.o); done
# lib_stubs.cpp stands in for the image / font / network / plugin code the libraries refer to and no test calls (a call aborts the case)
g++ $objs $LIBS -o $B/port_h2 2> $B/link.log || { grep -vE 'deprecated|^ld: warning' $B/link.log | head -30; exit 1; }
echo "built $B/port_h2"

# deliberately wrong variants of ONE engine file each (mutants_h2/*.py patch a copy into build/h2/mut/<name>/); the real object is replaced in the link
if [[ ${1:-} == mutants ]]; then
  for m in $HERE/mutants_h2/[a-z]*.py; do
    name=${m:t:r}
    [[ $# -lt 2 || " ${@:2} " == *" $name "* ]] || continue     # ./build_h2.sh mutants name1 name2: only those
    rc=0; python3 -I $m $SV/engines/comet $B/mut/$name || rc=$?
    if [[ $rc == 3 ]]; then rm -f $B/port_h2_mut_$name; echo "skipped mutant $name"; continue; fi
    [[ $rc == 0 ]] || exit $rc
    mobjs=()
    for src in $B/mut/$name/*.cpp; do X=(); [[ ${src:t:r} == music ]] && X=($OPLX); g++ $FL $X -I$B/mut/$name -c $src -o ${src%.cpp}.o; mobjs+=(${src%.cpp}.o); done
    kobjs=()
    for f in $ENGINE $HARNESS runner codec_stubs engine_base; do
      [[ -e $B/mut/$name/$f.o ]] || kobjs+=($B/obj/$f.o)
    done
    g++ $kobjs $mobjs $LIBS -o $B/port_h2_mut_$name 2> $B/link_$name.log || { grep -vE 'deprecated|^ld: warning' $B/link_$name.log | head; exit 1; }
    echo "built $B/port_h2_mut_$name"
  done
fi


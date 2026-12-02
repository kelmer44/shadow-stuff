#!/bin/bash
# probe.sh <target> <seconds> [replay file] [record file]: muted run in a window, own config and save folder
here=$(cd "$(dirname "$0")" && pwd)
d=$(mktemp -d); cp "$here/test.ini" "$d/s.ini"
export COMET_FAST=1 COMET_REPLAY="$3"; [ -n "$4" ] && export COMET_RECORD="$4"
SDL_AUDIODRIVER=dummy \
  perl -e 'alarm shift; exec @ARGV' "$2" "$here/build/scummvm" -c "$d/s.ini" --savepath="$d" "$1" > "$d/log" 2>&1
grep -E "autoplay|rror|ssert" "$d/log" | head -40

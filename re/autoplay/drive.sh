#!/bin/bash
# drive.sh [-t target] [-s seconds] [-r] [-l] [-q] <route file> [output dir]
# Runs a route in the harness build and exits 0 only if every command succeeded.
# Opens a window, muted, and runs as fast as the machine goes; -r runs at the game's own speed.
# A route that passes leaves a checkpoint saved game in checkpoints/; -q starts an "include X" from X's
# checkpoint instead of playing X again (run without -q to check the whole way).
# -l is a live session: append commands to the file while it runs; a failed one does not end it.
here=$(cd "$(dirname "$0")" && pwd)
target=comet-cd-en seconds=900 fast=1
while getopts t:s:rlq o; do
  case $o in t) target=$OPTARG ;; s) seconds=$OPTARG ;; r) fast= ;; l) export COMET_DRIVE_LIVE=1 ;; q) quick=1 ;; *) sed -n 2,8p "$0"; exit 2 ;; esac
done
shift $((OPTIND - 1))
[ -f "$1" ] || { sed -n 2,8p "$0"; exit 2; }
route=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
out=${2:-$(mktemp -d)}
mkdir -p "$out/saves"
cp "$here/test.ini" "$out/s.ini"
# "include X" stands for the commands of routes/X.route, less its shot, save and quit lines
expand() {
  while IFS= read -r line; do
    case $line in
      "include "*)
        save="$here/checkpoints/${line#include }.$target"
        if [ -n "$quick" ] && [ -f "$save" ]; then
          cp "$save" "$out/saves/$target.001"
          printf 'intro\nidle\nload 1\nticks 40\nidle\n'
          continue
        fi
        expand "$here/routes/${line#include }.route" | grep -vE "^(shot|save|quit)" ;;
      *) printf '%s\n' "$line" ;;
    esac
  done < "$1"
}
if [ -z "$COMET_DRIVE_LIVE" ]; then
  # every route ends by saving its checkpoint
  expand "$route" | awk '$0 == "# nosave" { nosave = 1 } $1 == "quit" && !nosave { print "idle"; print "save 9" } { print }' > "$out/route"
  route=$out/route
fi
[ -n "$fast" ] && export COMET_FAST=1
cd "$out" || exit 2	# relative screenshot names land here
# the default renderer: the software one (surfacesdl) often failed at start-up with a fatal error box
SDL_AUDIODRIVER=dummy COMET_DRIVE="$route" \
  perl -e 'alarm shift; exec @ARGV' "$seconds" "$here/build/scummvm" -c "$out/s.ini" --savepath="$out/saves" "$target" > "$out/log" 2>&1
status=$?
grep -E "^(drive|state):|rror|ssert" "$out/log"
echo "output: $out (exit $status)"
name=$(basename "${1%.route}")
if [ -f "$out/saves/$target.009" ] && ! grep -q "^drive: FAIL" "$out/log"; then
  mkdir -p "$here/checkpoints"
  cp "$out/saves/$target.009" "$here/checkpoints/$name.$target"
fi
[ $status = 0 ] && ! grep -q "^drive: FAIL" "$out/log" && grep -q "^drive: ok [0-9]* quit" "$out/log"

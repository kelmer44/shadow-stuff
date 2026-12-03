#!/bin/bash
# drive.sh [-t target] [-s seconds] [-r] [-l] <route file> [output dir]
# Runs a route in the harness build and exits 0 only if every command succeeded.
# Opens a window, muted, and runs as fast as the machine goes; -r runs at the game's own speed.
# -l is a live session: append commands to the file while it runs; a failed one does not end it.
here=$(cd "$(dirname "$0")" && pwd)
target=comet-cd-en seconds=300 fast=1
while getopts t:s:rl o; do
  case $o in t) target=$OPTARG ;; s) seconds=$OPTARG ;; r) fast= ;; l) export COMET_DRIVE_LIVE=1 ;; *) sed -n 2,6p "$0"; exit 2 ;; esac
done
shift $((OPTIND - 1))
[ -f "$1" ] || { sed -n 2,6p "$0"; exit 2; }
route=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
out=${2:-$(mktemp -d)}
mkdir -p "$out/saves"
cp "$here/test.ini" "$out/s.ini"
[ -n "$fast" ] && export COMET_FAST=1
cd "$out" || exit 2	# relative screenshot names land here
# Now and then the window fails to draw at start-up and the game never begins: if no command has run
# after 15 seconds, start it again, up to four times.
for attempt in 1 2 3 4; do
  SDL_AUDIODRIVER=dummy COMET_DRIVE="$route" \
    perl -e 'alarm shift; exec @ARGV' "$seconds" "$here/build/scummvm" -c "$out/s.ini" --savepath="$out/saves" --gfx-mode=surfacesdl "$target" > "$out/log" 2>&1 &
  pid=$!
  ( sleep 15; grep -qE "^drive: (ok|FAIL)" "$out/log" || kill $pid ) > /dev/null 2>&1 &
  watch=$!
  wait $pid
  status=$?
  pkill -P $watch 2>/dev/null; kill $watch 2>/dev/null; wait $watch 2>/dev/null
  grep -qE "^drive: (ok|FAIL)" "$out/log" && break
  echo "the game did not start (attempt $attempt)"
done
grep -E "^(drive|state):|rror|ssert" "$out/log"
echo "output: $out (exit $status)"
[ $status = 0 ] && ! grep -q "^drive: FAIL" "$out/log" && grep -q "^drive: ok [0-9]* quit" "$out/log"

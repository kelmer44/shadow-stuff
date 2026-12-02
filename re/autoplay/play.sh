#!/bin/bash
# play.sh record|replay cd|floppy <route file> [fast]
here=$(cd "$(dirname "$0")" && pwd)
case "$1" in record) var=COMET_RECORD ;; replay) var=COMET_REPLAY ;; *) sed -n 2p "$0"; exit 1 ;; esac
case "$2" in cd) target=comet-cd-es ;; floppy) target=comet-es ;; *) sed -n 2p "$0"; exit 1 ;; esac
[ -n "$3" ] || { sed -n 2p "$0"; exit 1; }
if [ "$1" = record ] && [ -e "$3" ]; then echo "$3 exists, not overwriting it"; exit 1; fi
route=$(cd "$(dirname "$3")" && pwd)/$(basename "$3")
[ "$4" = fast ] && export COMET_FAST=1
export "$var=$route"
mkdir -p "$here/saves"
[ -e "$here/saves/play.ini" ] || cp "$here/test.ini" "$here/saves/play.ini"
exec "$here/build/scummvm" -c "$here/saves/play.ini" --savepath="$here/saves" "$target"

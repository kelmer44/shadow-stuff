#!/bin/zsh
# usage: ./run.sh cd | floppy
cd "${0:A:h}" || exit 1
exec /opt/homebrew/bin/dosbox-x -conf shadow_${1:?cd or floppy}.conf -fastlaunch

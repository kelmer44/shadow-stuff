#!/bin/zsh
cd "${0:A:h}" || exit 1
/opt/homebrew/bin/dosbox-x -conf shadow_floppy.conf -fastlaunch

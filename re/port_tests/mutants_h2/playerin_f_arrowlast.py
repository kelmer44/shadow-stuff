#!/usr/bin/env python3
"""H2 mutant playerin_f_arrowlast: an arrow press replaces the last key (Enter is forgotten). Mutation check of kind=playerin (floppy group)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\t\t_lastKey = event.kbd.keycode;', '\t\t\t_lastKey = event.kbd.keycode;\n\t\telse if (bits != 0)\n\t\t\t_lastKey = event.kbd.keycode;', 'playerin_f_arrowlast', "input.cpp")

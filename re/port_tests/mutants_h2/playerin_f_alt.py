#!/usr/bin/env python3
"""H2 mutant playerin_f_alt: the floppy's second set of arrow keys (grave, backslash, keypad minus and plus) is ignored. Mutation check of kind=playerin (floppy)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('		case Common::KEYCODE_BACKQUOTE:\n			return 1;\n', '		case Common::KEYCODE_BACKQUOTE:\n			return 0;\n', 'playerin_f_alt', "input.cpp")

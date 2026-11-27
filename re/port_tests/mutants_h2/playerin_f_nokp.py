#!/usr/bin/env python3
"""H2 mutant playerin_f_nokp: keypad 8 is not 'up'. Mutation check of kind=playerin (floppy group)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('case Common::KEYCODE_KP8:', 'case Common::KEYCODE_F15:', 'playerin_f_nokp', "input.cpp")

#!/usr/bin/env python3
"""H2 mutant enter_lastkey: the CD button flag ignores the latched Return. Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("return _returnLatched || _leftButton || _rightButton;", "return _leftButton || _rightButton;", "enter_lastkey", "input.cpp")

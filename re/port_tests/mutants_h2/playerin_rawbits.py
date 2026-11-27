#!/usr/bin/env python3
"""H2 mutant playerin_rawbits: the mouse is only read when no key bit is set (not when the keys give no direction). Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""if (!_mouseWalking && keyWalkDirection == 0) {""", """if (!_mouseWalking && _arrowDirection == 0) {""", "playerin_rawbits", "input.cpp")

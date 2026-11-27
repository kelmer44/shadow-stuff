#!/usr/bin/env python3
"""H2 mutant playerin_table: west never steers by mouse. Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""_mouseCursorDirection >= 1 && _mouseCursorDirection <= 4""", """_mouseCursorDirection >= 1 && _mouseCursorDirection <= 3""", "playerin_table", "input.cpp")

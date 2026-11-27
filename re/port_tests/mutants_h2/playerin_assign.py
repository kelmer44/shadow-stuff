#!/usr/bin/env python3
"""H2 mutant playerin_assign: the right arrow replaces the other arrows (the engine before the P035 fix). Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""_keyDirection |= bits;""", """_keyDirection = bits;""", "playerin_assign", "input.cpp")

#!/usr/bin/env python3
"""H2 mutant playerin_rbutton: the right button also steers. Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""_mouseWalking = _leftButton;""", """_mouseWalking = _leftButton || _rightButton;""", "playerin_rbutton", "input.cpp")

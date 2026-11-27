#!/usr/bin/env python3
"""H2 mutant playerin_y: mouse direction measured from the player's y, not y - 14 (before the P034 fix). Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""mainActor->_y - 14,""", """mainActor->_y,""", "playerin_y", "input.cpp")

#!/usr/bin/env python3
"""H2 mutant playerin_signed: the player's y minus 14 kept signed (no unsigned distance above y = 14). Mutation check of kind=playerin."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""const uint16 px = fromX, py = fromY, mx = toX, my = toY;""", """const uint16 px = fromX, mx = toX, my = toY; const int16 py = fromY;""", "playerin_signed", "input.cpp")

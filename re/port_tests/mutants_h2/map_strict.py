#!/usr/bin/env python3
"""H2 mutant map_strict: place rectangles are inclusive (P052). Mutation check of kind=map."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('x > r.x1 && x < r.x2 && y > r.y1 && y < r.y2', 'x >= r.x1 && x <= r.x2 && y >= r.y1 && y <= r.y2', 'map_strict', "comet_gui.cpp")

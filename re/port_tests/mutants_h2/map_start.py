#!/usr/bin/env python3
"""H2 mutant map_start: start positions 23 to 29 read the wrong table words (P006). Mutation check of kind=map."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\tconst int16 *words = &kMapRects[0].x1;', '\t\tconst int16 *words = &kMapRects[1].x1;', 'map_start', "comet_gui.cpp")

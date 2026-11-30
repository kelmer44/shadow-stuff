#!/usr/bin/env python3
"""H2 mutant effframes_rowslide: a row slide moves 3 pixels a frame: 8 frames instead of 12. Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		_puzzleTiles[5][rowIndex] = _puzzleTiles[1][rowIndex];
		for (int xOffs = 0; xOffs < 24; xOffs += 2) {''', '''		_puzzleTiles[5][rowIndex] = _puzzleTiles[1][rowIndex];
		for (int xOffs = 0; xOffs < 24; xOffs += 3) {''', 'effframes_rowslide', "comet_gui.cpp")

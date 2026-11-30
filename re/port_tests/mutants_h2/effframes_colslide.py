#!/usr/bin/env python3
"""H2 mutant effframes_colslide: a column slide takes 13 frames. Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		_puzzleTiles[columnIndex][0] = _puzzleTiles[columnIndex][4];
		for (int yOffs = 0; yOffs < 24; yOffs += 2) {''', '''		_puzzleTiles[columnIndex][0] = _puzzleTiles[columnIndex][4];
		for (int yOffs = 0; yOffs < 26; yOffs += 2) {''', 'effframes_colslide', "comet_gui.cpp")

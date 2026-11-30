#!/usr/bin/env python3
"""H2 mutant effframes_fadeone: the text fade steps the colour by 1 (8 frames). Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	const int incr = turnDirection ? +2 : -2;''', '''	const int incr = turnDirection ? +1 : -1;''', 'effframes_fadeone', "comet_gui.cpp")

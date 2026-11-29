#!/usr/bin/env python3
"""H2 mutant map_special: the special scene 36 also applies to place 4. Mutation check of kind=map."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('place != 6 && place != 7 && place != 4)', 'place != 6 && place != 7)', 'map_special', "comet_gui.cpp")

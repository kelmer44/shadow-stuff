#!/usr/bin/env python3
"""H2 mutant puzzleclip_rowend: row slides keep the original's inclusive 215 / 319 as exclusive limits (the engine before the fix). Mutation check of kind=puzzleclip."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''last = tilesMoving ? 216 : 320;''', '''last = tilesMoving ? 215 : 319;''', 'puzzleclip_rowend', "comet_gui.cpp")

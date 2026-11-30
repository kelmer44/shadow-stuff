#!/usr/bin/env python3
"""H2 mutant puzzleclip_colend: column slides keep the original's inclusive 156 / 199 as exclusive limits (the engine before the fix). Mutation check of kind=puzzleclip."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''last = tilesMoving ? 157 : 200;''', '''last = tilesMoving ? 156 : 199;''', 'puzzleclip_colend', "comet_gui.cpp")

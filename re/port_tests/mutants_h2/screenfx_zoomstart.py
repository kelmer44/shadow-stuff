#!/usr/bin/env python3
"""H2 mutant screenfx_zoomstart: the window start ignores the half window (the engine before the fix). Mutation check of kind=screenfx."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''int start = (int16)(centre - half);''', '''int start = (int16)centre;''', 'screenfx_zoomstart', "screen.cpp")

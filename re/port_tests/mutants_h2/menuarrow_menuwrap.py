#!/usr/bin/env python3
"""H2 mutant menuarrow_menuwrap: the main menu shift at the wrap is one row. Mutation check of kind=menuarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	newY = y + mainMenuRects[next].y - mainMenuRects[selected].y;''', '''	newY = y + (down ? 23 : -23);''', 'menuarrow_menuwrap', "comet_gui.cpp")

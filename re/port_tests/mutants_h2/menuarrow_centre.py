#!/usr/bin/env python3
"""H2 mutant menuarrow_centre: the pointer jumps to the centre of the verb's rectangle (the engine before the fix). Mutation check of kind=menuarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	newX = x + commandBarRects[moveSelection(selected, direction)].x - commandBarRects[selected].x;''', '''	newX = commandBarRects[moveSelection(selected, direction)].x + 17;''', 'menuarrow_centre', "comet_gui.cpp")

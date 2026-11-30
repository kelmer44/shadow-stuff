#!/usr/bin/env python3
"""H2 mutant menuarrow_nowrap: the verb bar shift ignores the wrap: Right from the last verb moves the pointer one verb to the right. Mutation check of kind=menuarrow."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	newX = x + commandBarRects[moveSelection(selected, direction)].x - commandBarRects[selected].x;''', '''	newX = x + direction * 45;''', 'menuarrow_nowrap', "comet_gui.cpp")

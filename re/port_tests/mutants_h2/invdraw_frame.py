#!/usr/bin/env python3
"""H2 mutant invdraw_frame: the selection frame starts at the row's top (no row above it). Mutation check of kind=invdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''const int selectionY = yadd + (currentItem - firstItem) * itemHeight - 1;''', '''const int selectionY = yadd + (currentItem - firstItem) * itemHeight;''', 'invdraw_frame', "comet_gui.cpp")

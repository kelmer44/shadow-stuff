#!/usr/bin/env python3
"""H2 mutant quitcd_strict: a button does not include its edges. Mutation check of kind=quitcd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''x >= quitButtons[i].x && x <= quitButtons[i].x2 && y >= quitButtons[i].y && y <= quitButtons[i].y2''', '''x > quitButtons[i].x && x < quitButtons[i].x2 && y > quitButtons[i].y && y < quitButtons[i].y2''', 'quitcd_strict', "comet_gui.cpp")

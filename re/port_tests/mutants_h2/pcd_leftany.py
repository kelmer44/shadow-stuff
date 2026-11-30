#!/usr/bin/env python3
"""H2 mutant pcd_leftany: a left click slides wherever it is (not only over an arrow). Mutation check of kind=puzzlecd."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''else if (left && hit >= 0 && hit < 16)''', '''else if (left)''', 'pcd_leftany', "comet_gui.cpp")

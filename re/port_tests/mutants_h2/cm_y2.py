#!/usr/bin/env python3
"""H2 mutant cm_y2: the row box ends at the text line, not 3 below it (the engine before P046). Mutation check of kind=choicemenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('dialogItem.rect.y2 = y + 3;', 'dialogItem.rect.y2 = y;', 'cm_y2', "dialog.cpp")

#!/usr/bin/env python3
"""H2 mutant sv_emptysave: a save with an empty name is written (the old rule: only the load screen refuses an empty slot). Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (saveLoadMenuStatus == 1 && _savegames[selectedItem].description.size() == 0)\n\t\t\tsaveLoadMenuStatus = 0;', 'if (saveLoadMenuStatus == 1 && !_asSaveMenu && _savegames[selectedItem].description.size() == 0)\n\t\t\tsaveLoadMenuStatus = 0;', 'sv_emptysave', "comet_gui.cpp")

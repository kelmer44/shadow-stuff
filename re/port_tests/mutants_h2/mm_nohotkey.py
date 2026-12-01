#!/usr/bin/env python3
"""H2 mutant mm_nohotkey: the hotkey S does not move the remembered selection. Mutation check of kind=mainmenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('mainMenuAction = _mainMenuSelectedItem = kMMASave;', 'mainMenuAction = kMMASave;', 'mm_nohotkey', "comet_gui.cpp")

#!/usr/bin/env python3
"""H2 mutant mm_nohotkeyx: the hotkey X does not move the remembered selection. Mutation check of kind=mainmenu."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('mainMenuAction = _mainMenuSelectedItem = kMMAQuit;', 'mainMenuAction = kMMAQuit;', 'mm_nohotkeyx', "comet_gui.cpp")

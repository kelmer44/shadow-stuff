#!/usr/bin/env python3
"""H2 mutant inv_noquirk: a click after an arrow key is read once (the original's repeat counter quirk is not copied). Mutation check of kind inventory."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\t\trepeatCounterFull = true;', '\t\t\trepeatCounterFull = false;', 'inv_noquirk', "comet_gui.cpp", needs="the click quirk patch, re/pending_engine/inventory_click_quirk_P099.patch")

#!/usr/bin/env python3
"""H2 mutant invdraw_noopt: the option 'Intuitive inventory arrows' has no effect. Mutation check of kind=invdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('const bool intuitiveArrows = ConfMan.hasKey("invert_inventory_arrows") && ConfMan.getBool("invert_inventory_arrows");', 'const bool intuitiveArrows = false;', 'invdraw_noopt', "comet_gui.cpp")

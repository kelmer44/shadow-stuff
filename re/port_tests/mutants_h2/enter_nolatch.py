#!/usr/bin/env python3
"""H2 mutant enter_nolatch: the key handling does not remember Return (the engine before the Step 184 fix). Check: the map X scenario of kind=corun no longer confirms."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("\t\t_input->dispatchReturnKey();\n", "", "enter_nolatch", "shadow.cpp")

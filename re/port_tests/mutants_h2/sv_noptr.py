#!/usr/bin/env python3
"""H2 mutant sv_noptr: the pointer does not move with the selection. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (pointerDeltaY != 0)\n\t\t\t\t\t_vm->warpMouseTo', 'if (false)\n\t\t\t\t\t_vm->warpMouseTo', 'sv_noptr', "comet_gui.cpp")

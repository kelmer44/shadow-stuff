#!/usr/bin/env python3
"""H2 mutant sv_nobeep: no bell when a save is refused for an empty name. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_asSaveMenu)\n\t\t\t\t_vm->beep();', 'if (false)\n\t\t\t\t_vm->beep();', 'sv_nobeep', "comet_gui.cpp")

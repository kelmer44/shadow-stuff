#!/usr/bin/env python3
"""H2 mutant sv_beepload: the load screen also beeps on an empty slot. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_asSaveMenu)\n\t\t\t\t_vm->beep();', '_vm->beep();', 'sv_beepload', "comet_gui.cpp")

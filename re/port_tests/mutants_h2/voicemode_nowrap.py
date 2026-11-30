#!/usr/bin/env python3
"""H2 mutant voicemode_nowrap: the mode stops at 2 instead of going round. Mutation check of kind=voicemode."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	return mode + 1 > 2 ? 0 : mode + 1;''', '''	return mode + 1 > 2 ? 2 : mode + 1;''', 'voicemode_nowrap', "comet_gui.cpp")

#!/usr/bin/env python3
"""H2 mutant voicemode_stay: the mode never changes (the engine before the fix). Mutation check of kind=voicemode."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	return mode + 1 > 2 ? 0 : mode + 1;''', '''	return mode;''', 'voicemode_stay', "comet_gui.cpp")

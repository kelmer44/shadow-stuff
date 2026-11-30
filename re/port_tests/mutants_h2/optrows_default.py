#!/usr/bin/env python3
"""H2 mutant optrows_default: The default button of the music row sets 7, not 8. Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (defaultButton) o.music = 8;', 'if (defaultButton) o.music = 7;', 'optrows_default', "comet_gui.cpp")

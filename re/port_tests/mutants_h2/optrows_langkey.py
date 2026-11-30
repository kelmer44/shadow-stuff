#!/usr/bin/env python3
"""H2 mutant optrows_langkey: Left / Right on the language row act as a click (go round, no stop at the ends). Mutation check of kind=optionsrows."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('step > 0 ? kLanguageRight : kLanguageLeft', 'kLanguageClick', 'optrows_langkey', "comet_gui.cpp")

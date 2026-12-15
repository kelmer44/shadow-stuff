#!/usr/bin/env python3
"""H2 mutant language_clickstay: a click does not go round after the last language. Mutation check of kind=language."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''			next = next == kLangItalian ? kLangFrench : next + 1;''', '''			next = next == kLangItalian ? kLangItalian : next + 1;''', 'language_clickstay', "comet_gui.cpp")

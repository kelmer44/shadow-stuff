#!/usr/bin/env python3
"""H2 mutant language_leftwrap: Left never goes round to the last language. Mutation check of kind=language."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''			next = next == kLangFrench ? kLangItalian : next - 1;''', '''			next = next == kLangFrench ? kLangFrench : next - 1;''', 'language_leftwrap', "comet_gui.cpp")

#!/usr/bin/env python3
"""H2 mutant options_lang: Right moves the language row to an unavailable language. Mutation check of kind=options."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\t\t\t\twhile (!languageAvailable[o.language]) {', '\t\t\t\twhile (false) {', 'options_lang', 'comet_gui.cpp')

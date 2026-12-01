#!/usr/bin/env python3
"""H2 mutant sv_keepold: the editor keeps the old name and appends to it. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('\tCommon::String description;\n\tCommon::KeyCode key = firstKey;', '\tCommon::String description = _savegames[savegameIndex].description;\n\tCommon::KeyCode key = firstKey;', 'sv_keepold', "comet_gui.cpp")

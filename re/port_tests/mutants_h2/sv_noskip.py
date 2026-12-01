#!/usr/bin/env python3
"""H2 mutant sv_noskip: the load screen arrows do not skip the empty rows. Mutation check of kinds saveui / loadui."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('} while (!_asSaveMenu && anySaved && _savegames[selectedItem].description.size() == 0);', '} while (false && anySaved);', 'sv_noskip', "comet_gui.cpp")

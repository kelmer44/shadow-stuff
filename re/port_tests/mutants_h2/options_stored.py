#!/usr/bin/env python3
"""H2 mutant options_stored: the text speed is stored as the shown position (the engine before P089: mirrored). Mutation check of kind=options."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('	return 2 - position;', '	return position;', 'options_stored', "comet_gui.cpp")

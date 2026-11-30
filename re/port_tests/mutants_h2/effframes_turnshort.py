#!/usr/bin/env python3
"""H2 mutant effframes_turnshort: the page turn stops one frame early going back. Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	const uint last = turnDirection ? 49 : 38;''', '''	const uint last = turnDirection ? 49 : 39;''', 'effframes_turnshort', "comet_gui.cpp")

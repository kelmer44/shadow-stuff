#!/usr/bin/env python3
"""H2 mutant protection_count: a wrong answer only counts once (never reaches three). Mutation check of kind=protection."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	} else {
		wrong++;
	}''', '''	} else {
		wrong = 1;
	}''', 'protection_count', "comet_gui.cpp")

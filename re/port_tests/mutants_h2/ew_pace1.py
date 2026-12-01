#!/usr/bin/env python3
"""H2 mutant ew_pace1: one pass per refresh. Mutation check of kind exitwipe."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''kPassesPerRefresh = 5''', '''kPassesPerRefresh = 1''', 'ew_pace1', "shadow.cpp")

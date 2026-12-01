#!/usr/bin/env python3
"""H2 mutant hr_cap: the hero regains life up to 99 instead of stopping at 99. Mutation check of kind=heroregen."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_life > 0 && _life < 99)', 'if (_life > 0 && _life < 100)', 'hr_cap', 'actor.cpp')

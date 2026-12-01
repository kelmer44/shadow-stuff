#!/usr/bin/env python3
"""H2 mutant hr_zero: a hero at life 0 also regains. Mutation check of kind=heroregen."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_life > 0 && _life < 99)', 'if (_life >= 0 && _life < 99)', 'hr_zero', 'actor.cpp')

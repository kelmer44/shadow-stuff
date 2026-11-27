#!/usr/bin/env python3
"""H2 mutant playerin_f_release: releasing one direction key clears all of them. Mutation check of kind=playerin (floppy group)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('_keyDirection &= ~bits;', '_keyDirection = 0;', 'playerin_f_release', "input.cpp")

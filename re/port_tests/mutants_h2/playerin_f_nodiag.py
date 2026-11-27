#!/usr/bin/env python3
"""H2 mutant playerin_f_nodiag: Home is only 'up', not up + left. Mutation check of kind=playerin (floppy group)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('return 1 | 4;', 'return 1;', 'playerin_f_nodiag', "input.cpp")

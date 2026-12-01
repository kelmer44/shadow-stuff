#!/usr/bin/env python3
"""H2 mutant hr_period: every 1,024 ticks instead of 512. Mutation check of kind=heroregen."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if ((_gameLoopCounter & 0x1FF) == 0) {\n\t\tActor *mainActor', 'if ((_gameLoopCounter & 0x3FF) == 0) {\n\t\tActor *mainActor', 'hr_period', 'shadow.cpp')

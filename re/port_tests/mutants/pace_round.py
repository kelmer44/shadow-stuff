#!/usr/bin/env python3
"""H1 mutant pace_round: timer milliseconds cut off instead of rounded. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('kTimerDivisor * 1000 + kTimerClockHz / 2)', 'kTimerDivisor * 1000)', 'pace_round')

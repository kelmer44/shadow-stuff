#!/usr/bin/env python3
"""H1 mutant pace_floppy_round: retrace milliseconds cut off instead of rounded. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('1000000 + kRetraceMilliHz / 2)', '1000000)', 'pace_floppy_round')

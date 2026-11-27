#!/usr/bin/env python3
"""Mutant 'pace_retrace': the next retrace is rounded down to a whole millisecond instead of up. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing("(k * 1000 + kPacingRetraceHz - 1) / kPacingRetraceHz", "(k * 1000) / kPacingRetraceHz", 'pace_retrace')

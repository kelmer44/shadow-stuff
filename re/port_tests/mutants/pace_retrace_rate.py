#!/usr/bin/env python3
"""Mutant 'pace_retrace_rate': the retrace clock runs at 60 Hz instead of 70. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing("const uint32 kPacingRetraceHz = 70;", "const uint32 kPacingRetraceHz = 60;", 'pace_retrace_rate')

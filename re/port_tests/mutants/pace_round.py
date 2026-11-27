#!/usr/bin/env python3
"""Mutant 'pace_round': the tick length in milliseconds is cut off instead of rounded to the nearest. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing("(ticks * kPacingTimerDivisor * 1000 + kPacingTimerClockHz / 2) / kPacingTimerClockHz", "(ticks * kPacingTimerDivisor * 1000) / kPacingTimerClockHz", 'pace_round')

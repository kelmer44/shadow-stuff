#!/usr/bin/env python3
"""Mutant 'pace_music_nocarry': the left-over part of a sample is thrown away between song ticks. Mutation check of kind=pace, music cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing("carry = (uint32)(total % kPacingTimerClockHz);", "carry = 0;", 'pace_music_nocarry')

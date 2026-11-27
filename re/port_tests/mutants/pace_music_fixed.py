#!/usr/bin/env python3
"""Mutant 'pace_music_fixed': the song tick is a fixed 375 samples (the engine before the fix). Mutation check of kind=pace, music cases."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing("return (uint32)(total / kPacingTimerClockHz);", "return 375;", 'pace_music_fixed')

#!/usr/bin/env python3
"""H1 mutant pace_music_nocarry: left-over sample part dropped between song ticks. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('carry = (uint32)(total % kTimerClockHz);', 'carry = 0;', 'pace_music_nocarry')

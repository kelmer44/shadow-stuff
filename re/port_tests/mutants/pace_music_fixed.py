#!/usr/bin/env python3
"""H1 mutant pace_music_fixed: fixed 375 samples per song tick (the engine before the fix). Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('return (uint32)(total / kTimerClockHz);', 'return 375;', 'pace_music_fixed')

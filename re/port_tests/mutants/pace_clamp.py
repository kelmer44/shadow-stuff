#!/usr/bin/env python3
"""H1 mutant pace_clamp: speed 0 is treated as 1 (wrong lower clamp). Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('speed = CLIP(speed, 0, 15);', 'speed = CLIP(speed, 1, 15);', 'pace_clamp')

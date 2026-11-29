#!/usr/bin/env python3
"""H1 mutant pace_speed: the CD wait uses speed + 7. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('(35 / (speed + 8))', '(35 / (speed + 7))', 'pace_speed')

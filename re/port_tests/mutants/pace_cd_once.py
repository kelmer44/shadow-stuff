#!/usr/bin/env python3
"""H1 mutant pace_cd_once: the CD tick passes the wait once (the single-wait reading before Step 87). Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('floppy ? 1 : 2', '1', 'pace_cd_once')

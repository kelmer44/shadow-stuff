#!/usr/bin/env python3
"""H1 mutant pace_default: the CD starts at speed 0. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('return floppy ? 13 : 8;', 'return floppy ? 13 : 0;', 'pace_default')

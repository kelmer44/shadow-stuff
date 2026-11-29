#!/usr/bin/env python3
"""H1 mutant pace_floppy_row: floppy row 12 settles to 5 retraces instead of 6. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('{ 37, 25, 18, 15, 12, 11, 10, 9, 8, 7, 7, 6, 6, 5, 5, 5 }', '{ 37, 25, 18, 15, 12, 11, 10, 9, 8, 7, 7, 6, 5, 5, 5, 5 }', 'pace_floppy_row')

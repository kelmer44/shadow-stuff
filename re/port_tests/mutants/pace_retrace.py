#!/usr/bin/env python3
"""H1 mutant pace_retrace: next retrace rounded down. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('(k * 1000000 + kRetraceMilliHz - 1) / kRetraceMilliHz', '(k * 1000000) / kRetraceMilliHz', 'pace_retrace')

#!/usr/bin/env python3
"""H1 mutant pace_retrace_rate: retrace clock at 60 Hz. Mutation check of kind=pace."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch_pacing
patch_pacing('const uint32 kRetraceMilliHz = 70086;', 'const uint32 kRetraceMilliHz = 60000;', 'pace_retrace_rate')

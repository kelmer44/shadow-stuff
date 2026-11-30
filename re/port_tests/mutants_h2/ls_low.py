#!/usr/bin/env python3
"""H2 mutant ls_low: silence starts at 0x7F instead of 0x7E. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('data[offset] >= 0x7E', 'data[offset] >= 0x7F', 'ls_low', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

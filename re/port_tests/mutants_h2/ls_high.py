#!/usr/bin/env python3
"""H2 mutant ls_high: silence ends at 0x81 instead of 0x80. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('data[offset] <= 0x80', 'data[offset] <= 0x81', 'ls_high', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

#!/usr/bin/env python3
"""H2 mutant ls_wrap: the position wraps at 0x10000 instead of 0x8000. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('(ticks * 870 - 1) % 0x8000 + 1', '(ticks * 870 - 1) % 0x10000 + 1', 'ls_wrap', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

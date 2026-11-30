#!/usr/bin/env python3
"""H2 mutant ls_tick: the timer runs at 18 Hz. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('* 1193182 / 65536000;', '* 18 / 1000;', 'ls_tick', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

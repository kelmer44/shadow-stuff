#!/usr/bin/env python3
"""H2 mutant ls_header: the position is counted from the start of the sample data, not the header. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('const uint32 offset = piece * pieceSize + position;', 'const uint32 offset = piece * pieceSize + position - headerSize;', 'ls_header', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

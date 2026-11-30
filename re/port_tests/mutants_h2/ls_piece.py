#!/usr/bin/env python3
"""H2 mutant ls_piece: a piece of 0x10000 bytes. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('const uint32 headerSize = 0x20, pieceSize = 0xFFDF;', 'const uint32 headerSize = 0x20, pieceSize = 0x10000;', 'ls_piece', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

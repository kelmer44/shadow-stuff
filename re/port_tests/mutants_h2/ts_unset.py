#!/usr/bin/env python3
"""H2 mutant ts_unset: the text speed is not taken from the configuration when the talk text object is made (the engine before P103: it read 0 until the options screen was closed with OK). Mutation check of the co-run (kind=corun) and of the text speed check of the harness."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('_textSpeed = ConfMan.hasKey("text_speed") ? CLIP(ConfMan.getInt("text_speed"), 0, 2) : 1;', '_textSpeed = 0;', 'ts_unset', "talktext.cpp")

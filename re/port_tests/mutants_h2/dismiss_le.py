#!/usr/bin/env python3
"""H2 mutant dismiss_le: the debounce uses <= (the engine before the F027 fix). Mutation check of kind=dismiss."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('_textDuration < _textOriginalDuration - 3', '_textDuration <= _textOriginalDuration - 3', 'dismiss_le', "talktext.cpp")

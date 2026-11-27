#!/usr/bin/env python3
"""H2 mutant dismiss_nodebounce: Enter cuts the text at once, with no debounce. Mutation check of kind=dismiss."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (_textDuration > 1 && _textDuration < _textOriginalDuration - 3)', 'if (_textDuration > 1)', 'dismiss_nodebounce', "talktext.cpp")

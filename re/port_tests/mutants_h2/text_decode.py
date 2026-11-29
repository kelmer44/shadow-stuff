#!/usr/bin/env python3
"""H2 mutant text_decode: the text decryption key restarts one position early. Mutation check of kind=text."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('_data[i] = _data[i] - 0x54 * (i + 1);', '_data[i] = _data[i] - 0x54 * i;', 'text_decode', "resource.cpp")

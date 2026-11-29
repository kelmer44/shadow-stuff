#!/usr/bin/env python3
"""H2 mutant textdur_speed: the slow text speed adds a third instead of half. Mutation check of kind=textdur."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('		return duration / 2 + duration;', '		return duration / 3 + duration;', 'textdur_speed', "talktext.cpp")

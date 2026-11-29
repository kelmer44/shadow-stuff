#!/usr/bin/env python3
"""H2 mutant music_startdrum: the default frequency of drum voice 7 is wrong at the start of a song. Mutation check of kind=music."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	setupChannelFrequency(7, 7, 0x40, 0);''', '''	setupChannelFrequency(7, 8, 0x40, 0);''', 'music_startdrum', "music.cpp")

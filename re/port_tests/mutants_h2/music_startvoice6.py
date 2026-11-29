#!/usr/bin/env python3
"""H2 mutant music_startvoice6: voice 6 gets a default drum frequency at the start of a song (the engine's old percussion-only start). Mutation check of kind=music."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	setupChannelFrequency(8, 0, 0x40, 0);
	setupChannelFrequency(7, 7, 0x40, 0);''', '''	setupChannelFrequency(8, 0, 0x40, 0);
	setupChannelFrequency(7, 7, 0x40, 0);
	setupChannelFrequency(6, 0, 0x40, 0);''', 'music_startvoice6', "music.cpp")

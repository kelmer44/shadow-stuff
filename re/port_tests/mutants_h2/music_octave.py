#!/usr/bin/env python3
"""H2 mutant music_octave: the second drum voice loses the octave bits of the note. Mutation check of kind=music."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		param1 |= al;
''', '', 'music_octave', "music.cpp")

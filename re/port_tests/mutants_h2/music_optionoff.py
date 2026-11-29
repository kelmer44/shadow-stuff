#!/usr/bin/env python3
"""H2 mutant music_optionoff: the option does nothing. Mutation check of kind=music."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	_allVoices = ConfMan.hasKey("music_all_voices") && ConfMan.getBool("music_all_voices");''', '''	_allVoices = false;''', 'music_optionoff', "music.cpp")

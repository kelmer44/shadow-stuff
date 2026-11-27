#!/usr/bin/env python3
"""H2 mutant portrait_silent: no silent mouth while no speech plays. Mutation check of kind=portrait."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""if (!_talkieSpeechPlaying)
				_portraitTalkAnimNumber = 0;""", """""", "portrait_silent", "talktext.cpp")

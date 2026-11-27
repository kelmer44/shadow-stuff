#!/usr/bin/env python3
"""H2 mutant portrait_talkie10: the pause also ends at 10 in a voice-over mode (the engine before this fix). Mutation check of kind=portrait."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""if (_portraitTalkCounter == 1)
				_portraitTalkCounter = 0;
		} else""", """if (_portraitTalkCounter == 1 || _portraitTalkCounter == 10)
				_portraitTalkCounter = 0;
		} else""", "portrait_talkie10", "talktext.cpp")

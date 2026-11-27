#!/usr/bin/env python3
"""H2 mutant portrait_reset10: pause ends one step early in mode 0. Mutation check of kind=portrait."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch("""} else if (_portraitTalkCounter == 10) {""", """} else if (_portraitTalkCounter == 9) {""", "portrait_reset10", "talktext.cpp")

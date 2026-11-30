#!/usr/bin/env python3
"""H2 mutant ls_portrait: the silence rule acts on the portrait actor even when no portrait is on screen (the engine as first written: it crashed in the game). Mutation check of kind=lipsync."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('portraitActor->_life != 0 && portraitActor->_animationSlot >= 0 &&\n\t\t', '', 'ls_portrait', "talktext.cpp", needs="the lip sync patch, re/pending_engine/lipsync_P047.patch")

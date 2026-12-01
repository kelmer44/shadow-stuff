#!/usr/bin/env python3
"""H2 mutant mb_width: the box is 2 pixels narrower. Mutation check of kind msgbox."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''x2 = x1 + width + 20''', '''x2 = x1 + width + 18''', 'mb_width', "comet_gui.cpp", needs="the save message patch, re/pending_engine/save_messages_P058.patch")

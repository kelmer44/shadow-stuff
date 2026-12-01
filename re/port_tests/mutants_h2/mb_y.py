#!/usr/bin/env python3
"""H2 mutant mb_y: the box one row lower. Mutation check of kind msgbox."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''y1 = 0x55, y2 = 0x73;''', '''y1 = 0x56, y2 = 0x73;''', 'mb_y', "comet_gui.cpp", needs="the save message patch, re/pending_engine/save_messages_P058.patch")

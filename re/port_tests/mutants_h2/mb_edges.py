#!/usr/bin/env python3
"""H2 mutant mb_edges: light and dark edges swapped. Mutation check of kind msgbox."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''vm->_screen->drawLine(x1, y1, x2, y1, 0x15);''', '''vm->_screen->drawLine(x1, y1, x2, y1, 0x11);''', 'mb_edges', "comet_gui.cpp", needs="the save message patch, re/pending_engine/save_messages_P058.patch")

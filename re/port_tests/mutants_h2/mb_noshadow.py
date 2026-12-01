#!/usr/bin/env python3
"""H2 mutant mb_noshadow: no text shadow. Mutation check of kind msgbox."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''vm->_screen->setFontColor(0x78);''', '''vm->_screen->setFontColor(0x77);''', 'mb_noshadow', "comet_gui.cpp", needs="the save message patch, re/pending_engine/save_messages_P058.patch")

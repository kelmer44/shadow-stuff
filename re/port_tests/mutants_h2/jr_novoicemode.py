#!/usr/bin/env python3
"""H2 mutant jr_novoicemode: the journal plays the page voice in every voice mode (the old behaviour). Mutation check of kind journal."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('if (pageNumber > 0 && _vm->_talkText->getTalkieMode() != 0)', 'if (pageNumber > 0)', 'jr_novoicemode', "comet_gui.cpp")

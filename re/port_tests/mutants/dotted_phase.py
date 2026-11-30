#!/usr/bin/env python3
"""H1 mutant dotted_phase: the dotted pattern starts one dot late. Mutation check of kind=draw, primitive dotted."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('''DottedLineData dottedLineData = {this, 1};''', '''DottedLineData dottedLineData = {this, 0};''', 'dotted_phase', needs='the parked dotted-line patch (re/pending_engine/dotted_line_P022.patch)')

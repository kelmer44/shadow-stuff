#!/usr/bin/env python3
"""H1 mutant dotted_err0: the dotted line's error term starts at zero instead of half the length. Mutation check of kind=draw, primitive dotted."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('''int error = lenX >> 1;''', '''int error = 0;''', 'dotted_err0', needs='the parked dotted-line patch (re/pending_engine/dotted_line_P022.patch)')

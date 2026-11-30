#!/usr/bin/env python3
"""H1 mutant dotted_threeon: the dotted line draws three pixels and skips one. Mutation check of kind=draw, primitive dotted."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _mk import patch
patch('''if ((++dottedLineData->_dotCounter) & 2)''', '''if ((++dottedLineData->_dotCounter) & 3)''', 'dotted_threeon', needs='the parked dotted-line patch (re/pending_engine/dotted_line_P022.patch)')

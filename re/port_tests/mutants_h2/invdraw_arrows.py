#!/usr/bin/env python3
"""H2 mutant invdraw_arrows: the two scroll arrows are swapped (the old behaviour). Mutation check of kind=invdraw."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''	if (firstItem > 0)
		drawIcon(intuitiveArrows ? 53 : 52);
	if (firstItem + kMaxItemsOnScreen < items.size())
		drawIcon(intuitiveArrows ? 52 : 53);''', '''	if (firstItem > 0)
		drawIcon(intuitiveArrows ? 52 : 53);
	if (firstItem + kMaxItemsOnScreen < items.size())
		drawIcon(intuitiveArrows ? 53 : 52);''', 'invdraw_arrows', "comet_gui.cpp")

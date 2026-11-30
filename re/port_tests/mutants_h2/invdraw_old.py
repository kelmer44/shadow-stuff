#!/usr/bin/env python3
"""H2 mutant invdraw_old: the inventory page as the engine drew it before P049 (text one pixel right, shadow offset the other way, arrows swapped). Used for the demo image and as a mutation check of kind=invdraw."""
import sys; from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
t = (src / "comet_gui.cpp").read_text()
a = """		const int itemX = xadd + 21, itemY = yadd + 1 + itemHeight * itemIndex;
		_vm->_screen->setFontColor(120);
		_vm->_screen->drawText(itemX + 1, itemY + 1, itemName);
		_vm->_screen->setFontColor(119);
		_vm->_screen->drawText(itemX, itemY, itemName);"""
b = """		const int itemX = xadd + 21, itemY = yadd + itemHeight * itemIndex;
		_vm->_screen->setFontColor(120);
		_vm->_screen->drawText(itemX, itemY, itemName);
		_vm->_screen->setFontColor(119);
		_vm->_screen->drawText(itemX + 1, itemY + 1, itemName);"""
c = """	if (firstItem > 0)
		drawIcon(intuitiveArrows ? 53 : 52);
	if (firstItem + kMaxItemsOnScreen < items.size())
		drawIcon(intuitiveArrows ? 52 : 53);"""
d = """	if (firstItem > 0)
		drawIcon(intuitiveArrows ? 52 : 53);
	if (firstItem + kMaxItemsOnScreen < items.size())
		drawIcon(intuitiveArrows ? 53 : 52);"""
assert t.count(a) == 1 and t.count(c) == 1, "engine text changed: update this mutant"
out.mkdir(parents=True, exist_ok=True)
(out / "comet_gui.cpp").write_text(t.replace(a, b).replace(c, d))

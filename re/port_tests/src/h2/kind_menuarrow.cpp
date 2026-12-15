// kind=menuarrow : the REAL engine's pointer position after an arrow key moves the selection of the verb bar, the main menu or the inventory
// (GuiCommandBar / GuiMainMenu / GuiInventory ::getPointerFollowingSelection).
#include <stdio.h>
#include <string>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"

static void kindMenuArrow(const Case &c, Result &r) {
	const std::string menu = c.str("menu"), key = c.str("key");
	int x = (int)c.num("x"), y = (int)c.num("y"), nx = x, ny = y;
	int sel = (int)c.num("sel");
	if (menu == "verb")
		Comet::GuiCommandBar::getPointerFollowingSelection(sel, key == "right" ? +1 : -1, x, y, nx, ny);
	else if (menu == "menu")
		Comet::GuiMainMenu::getPointerFollowingSelection(sel, key == "down", x, y, nx, ny);
	else if (menu == "inventory")
		Comet::GuiInventory::getPointerFollowingSelection(key == "down", sel, (int)c.num("first"), (int)c.num("count"), x, y, nx, ny);
	else
		throw std::runtime_error("unknown menu " + menu);
	// the original clamps the pointer to the screen every tick
	if (nx < 0) nx = 0;
	if (nx > 319) nx = 319;
	if (ny < 0) ny = 0;
	if (ny > 199) ny = 199;
	char b[32];
	snprintf(b, sizeof b, "%d,%d", nx, ny);
	r.set("out", b);
}

static struct Reg { Reg() { registerKind("menuarrow", kindMenuArrow); } } reg;

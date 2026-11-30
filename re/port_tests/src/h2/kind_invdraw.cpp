// kind=invdraw : the REAL engine's inventory page (GuiInventory::drawInventory) on the real font, icon sprite, item sprites and item names; the screen hashed with x < 92 cleared.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/comet_gui.h"
#undef protected
#include "comet/comet.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "common/config-manager.h"
#include "engines/util.h"

static void kindInvDraw(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename("E.cc4");
	vm->_screen->loadFont("RES.PAK", 0);
	vm->_iconSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 3);
	vm->_inventoryItemSprites = vm->_animationMan->loadAnimationResource("RES.PAK", 4);
	vm->_inventoryItemNames = vm->_textReader->loadTextResource(1);
	memset(vm->_screen->getPixels(), 0, 64000);
	Common::Array<uint16> items;
	std::string idents = c.str("idents");
	if (idents != "-") {
		size_t i = 0;
		while (i < idents.size()) {
			size_t j = idents.find(',', i);
			if (j == std::string::npos) j = idents.size();
			items.push_back((uint16)atoi(idents.substr(i, j - i).c_str()));
			i = j + 1;
		}
	}
	if (c.has("invert"))
		ConfMan.setBool("invert_inventory_arrows", c.num("invert") != 0);      // the option "Intuitive inventory arrows"
	Comet::GuiInventory gui(vm);
	gui._selectionColor = (byte)c.num("colour");
	gui.drawInventory(items, (uint)c.num("first"), (uint)c.num("sel"), 0);
	byte *px = (byte *)vm->_screen->getPixels();
	if (c.has("out")) {
		FILE *f = fopen(c.str("out").c_str(), "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		f = fopen((c.str("out") + ".pal").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
	}
	for (int y = 0; y < 200; y++)
		memset(px + y * 320, 0, 92);
	r.set("out", hex64(fnv1a64(px, 64000)));
	r.setNum("colour", gui._selectionColor);
}

static struct Reg { Reg() { registerKind("invdraw", kindInvDraw); } } reg;

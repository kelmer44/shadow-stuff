// kind=msgbox : the REAL engine's save / load message box (GuiSaveLoadMenu::drawMessageBox) on the real font and language file, a random-filled screen, the whole screen hashed.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/comet_gui.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "engines/util.h"

static void kindMsgBox(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	std::string lang = c.str("lang");
	Comet::CometEngine *vm = fixtureEngine(false, lang.c_str());
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename((lang + ".cc4").c_str());
	vm->_screen->loadFont("RES.PAK", 0);
	byte *px = (byte *)vm->_screen->getPixels();
	uint32 s = (uint32)c.num("fill");
	for (int i = 0; i < 64000; i++) { s = s * 1103515245u + 12345u; px[i] = (byte)(s >> 16); }
	if (c.has("black"))
		memset(px, 0, 64000);
	vm->_screen->setClipRect(0, 0, 320, 200);
	Comet::GuiSaveLoadMenu::drawMessageBox(vm, vm->_textReader->getString(0, (uint)c.num("line")));
	r.set("out", hex64(fnv1a64(px, 64000)));
	if (c.has("dump")) {
		FILE *f = fopen(c.str("dump").c_str(), "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		f = fopen((c.str("dump") + ".pal").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
	}
}

static struct Reg { Reg() { registerKind("msgbox", kindMsgBox); } } reg;

// kind=caption : the REAL engine's place / date caption (CometEngine::drawTextIllsmouth) on the real font and language file, the whole screen hashed.
#define FORBIDDEN_SYMBOL_ALLOW_ALL   // the demo writes a plain file
#include <stdlib.h>
#include <string.h>
#include <string>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "engines/util.h"

static void kindCaption(const Case &c, Result &r) {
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
	memset(vm->_screen->getPixels(), 0, 64000);
	vm->_scriptVars[11] = (int16)c.num("counter");
	vm->drawTextIllsmouth();
	r.set("out", hex64(fnv1a64((const uint8_t *)vm->_screen->getPixels(), 64000)));
	r.setNum("counter", vm->_scriptVars[11]);
	int minx = 999, maxx = -1, miny = 999, maxy = -1;
	const byte *px = (const byte *)vm->_screen->getPixels();
	for (int i = 0; i < 64000; i++)
		if (px[i]) { minx = MIN(minx, i % 320); maxx = MAX(maxx, i % 320); miny = MIN(miny, i / 320); maxy = MAX(maxy, i / 320); }
	if (c.has("out")) {
		FILE *f = fopen(c.str("out").c_str(), "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		f = fopen((c.str("out") + ".pal").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
	}
	r.setNum("minx", minx);
	r.setNum("maxx", maxx);
	r.setNum("miny", miny);
	r.setNum("maxy", maxy);
}

static struct Reg { Reg() { registerKind("caption", kindCaption); } } reg;

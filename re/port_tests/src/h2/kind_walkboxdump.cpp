// kind=walkboxdump : demo. A real scene of the CD (background, overlay pieces, the walk boxes the engine builds from them) drawn the way the engine draws it with the console
// command walkBoxes (Scene::drawDebugWalkBoxes); the 320 x 200 screen and the game palette are written to files.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/scene.h"
#undef protected
#include "comet/comet.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"

static void kindWalkBoxDump(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	std::string pak = c.str("pak");
	int index = (int)c.num("index");
	Comet::ScreenResource *background = new Comet::ScreenResource();
	vm->_res->loadFromPak(background, pak.c_str(), index);
	vm->_screen->copyFromScreenResource(background);
	Comet::AnimationResource *overlay = vm->_animationMan->loadAnimationResource(pak.c_str(), index + 1);
	if (overlay->getElementCount() > 0)
		vm->_screen->drawAnimationElement(overlay, 0, 0, 0);
	Comet::Scene scene(vm);
	scene.initBlockingRectsFromAnimation(overlay);
	memset(scene._boundsMap, 0, sizeof(scene._boundsMap));
	scene.drawDebugWalkBoxes();
	FILE *f = fopen(c.str("out").c_str(), "wb");
	fwrite(vm->_screen->getPixels(), 1, 64000, f);
	fclose(f);
	byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
	f = fopen((c.str("out") + ".pal").c_str(), "wb");
	fwrite(pal, 1, 768, f);
	fclose(f);
	r.setNum("rects", (long long)scene._blockingRects.size());
}

static struct Reg { Reg() { registerKind("walkboxdump", kindWalkBoxDump); } } reg;

// kind=bubble : the REAL engine's speech / menu frame (CometEngine::drawBubble) on the real bubble sprite. 'out' = the screen the engine draws; 'ref' = the screen
// made by drawing the tile calls (element, x, y) that the original's frame routine really made, in the same order, with the engine's own element drawing.
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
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

static void kindBubble(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_bubbleSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 1);
	byte *px = (byte *)vm->_screen->getPixels();
	memset(px, 0, 64000);
	vm->drawBubble((int)c.num("x1"), (int)c.num("y1"), (int)c.num("x2"), (int)c.num("y2"));
	r.set("out", hex64(fnv1a64(px, 64000)));
	memset(px, 0, 64000);
	std::string calls = c.str("calls");
	size_t i = 0;
	while (i < calls.size()) {
		size_t j = calls.find(';', i);
		if (j == std::string::npos) j = calls.size();
		int e, x, y;
		if (sscanf(calls.substr(i, j - i).c_str(), "%d:%d:%d", &e, &x, &y) == 3)
			vm->_screen->drawAnimationElement(vm->_bubbleSprite, e, x, y);
		i = j + 1;
	}
	r.set("ref", hex64(fnv1a64(px, 64000)));
}

static struct Reg { Reg() { registerKind("bubble", kindBubble); } } reg;

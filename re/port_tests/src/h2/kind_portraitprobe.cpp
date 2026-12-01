// kind=portraitprobe : frame counts of the animations of one animation resource (RES.PAK-style PAK entry) through the real engine loader.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/animationmgr.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "engines/util.h"

static void kindPortraitProbe(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	initGraphics(320, 200);
	vm->_res = new Comet::ResourceManager();
	vm->_animationMan = new Comet::AnimationManager(vm);
	Comet::AnimationResource *anim = vm->_animationMan->loadAnimationResource(c.str("pak").c_str(), (int)c.num("index"));
	std::string counts;
	const uint n = anim->getFrameListCount();
	for (uint i = 0; i < n && i < 16; i++) {
		char b[32];
		snprintf(b, sizeof b, "%s%d", i ? "," : "", (int)anim->getFrameList(i)->getFrameCount());
		counts += b;
	}
	r.setNum("lists", (int)n);
	r.set("counts", counts);
}

static struct Reg { Reg() { registerKind("portraitprobe", kindPortraitProbe); } } reg;

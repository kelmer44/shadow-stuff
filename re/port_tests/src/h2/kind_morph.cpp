// kind=morph : the REAL engine drawing one morph record of an animation (Screen::drawAnimation, draw mode 1) onto a screen, and the interpolation step it returns.
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "common/memstream.h"
#include "comet/comet.h"
#include "comet/screen.h"
#include "comet/resource.h"

static void kindMorph(const Case &c, Result &r) {
	static Comet::CometEngine *vm = 0;
	if (!vm) {
		fixtureStart("/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW");
		vm = fixtureEngine(false, "S");
	}
	std::vector<uint8_t> &data = fileBytes(c.str("sprite"));
	Common::MemoryReadStream stream(&data[0], (uint32)data.size());
	Comet::AnimationResource animation;
	animation.load(stream);
	Comet::Screen screen(vm);
	memset(screen.getPixels(), 0, 64000);
	screen.setClipRect(0, 0, 320, 200);
	Comet::AnimationFrameList *frameList = animation.getFrameList((int)c.num("anim"));
	int step = screen.drawAnimation(&animation, frameList, (int)c.num("record"), (int)c.num("counter"), (int)c.num("x"), (int)c.num("y"), (int)c.num("frames"));
	r.set("out", hex64(fnv1a64((const uint8_t *)screen.getPixels(), 64000)));
	r.setNum("ret", step);
	if (c.has("dump")) {
		std::string d;
		char b[4];
		for (int i = 0; i < 64000; i++) { snprintf(b, sizeof b, "%02x", ((const uint8_t *)screen.getPixels())[i]); d += b; }
		r.set("dump", d);
	}
}

static struct Reg { Reg() { registerKind("morph", kindMorph); } } reg;

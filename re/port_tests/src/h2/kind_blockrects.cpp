// kind=blockrects : the REAL engine's walking blocking rectangles built from a scene overlay (Scene::initBlockingRectsFromAnimation).
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "common/memstream.h"
#define protected public
#include "comet/scene.h"
#undef protected
#include "comet/comet.h"
#include "comet/resource.h"

static void kindBlockRects(const Case &c, Result &r) {
	std::vector<uint8_t> &data = fileBytes(c.str("file"));
	Common::MemoryReadStream stream(&data[0], (uint32)data.size());
	Comet::AnimationResource animation;
	animation.load(stream);
	Comet::Scene scene(0);
	scene.initBlockingRectsFromAnimation(&animation);
	static const char hex[] = "0123456789abcdef";
	std::string out;
	for (uint i = 0; i < scene._blockingRects.size(); i++) {
		const Common::Rect &rc = scene._blockingRects[i];
		const int v[4] = { rc.left / 2, rc.top, rc.right / 2, rc.bottom };
		for (int k = 0; k < 4; k++) {
			out += hex[(v[k] >> 4) & 15];
			out += hex[v[k] & 15];
		}
	}
	r.setNum("count", (long long)scene._blockingRects.size());
	r.set("out", out);
}

static struct Reg { Reg() { registerKind("blockrects", kindBlockRects); } } reg;

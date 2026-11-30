// kind=blockhit : which blocking box of a scene overlay the REAL engine's collision test hits for a list of actor rectangles (Scene::checkCollisionWithBlockingRects).
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "common/memstream.h"
#include "comet/scene.h"
#include "comet/comet.h"
#include "comet/resource.h"

static void kindBlockHit(const Case &c, Result &r) {
	std::vector<uint8_t> &data = fileBytes(c.str("file"));
	Common::MemoryReadStream stream(&data[0], (uint32)data.size());
	Comet::AnimationResource animation;
	animation.load(stream);
	Comet::Scene scene(0);
	scene.initBlockingRectsFromAnimation(&animation);
	std::string probes = c.str("probes"), out;
	size_t i = 0;
	while (i < probes.size()) {
		size_t j = probes.find(';', i);
		if (j == std::string::npos) j = probes.size();
		int v[4] = { 0, 0, 0, 0 };
		sscanf(probes.substr(i, j - i).c_str(), "%d,%d,%d,%d", &v[0], &v[1], &v[2], &v[3]);
		Common::Rect rect(v[0], v[1], v[2], v[3]), obstacle;
		uint16 hit = scene.checkCollisionWithBlockingRects(rect, obstacle);
		char b[16];
		snprintf(b, sizeof b, "%s%d", out.empty() ? "" : ",", hit ? COLLISION_INDEX(hit) : -1);
		out += b;
		i = j + 1;
	}
	r.set("out", out);
}

static struct Reg { Reg() { registerKind("blockhit", kindBlockHit); } } reg;

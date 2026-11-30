// kind=floor : the REAL engine's floor table from a walk-area polyline (Scene::initBounds -> initBoundsMap), read back through Scene::sync.
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "common/memstream.h"
#include "common/serializer.h"
#include "comet/comet.h"
#include "comet/scene.h"

static std::vector<uint8_t> fromHex(const std::string &s) {
	std::vector<uint8_t> v;
	for (size_t i = 0; i + 1 < s.size(); i += 2) v.push_back((uint8_t)strtol(s.substr(i, 2).c_str(), 0, 16));
	return v;
}

static void kindFloor(const Case &c, Result &r) {
	static Comet::CometEngine *vm = 0;
	static Comet::Scene *scene = 0;
	if (!vm) {
		fixtureStart("/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW");
		vm = fixtureEngine(false, "S");
		scene = new Comet::Scene(vm);
	}
	// stale table bytes first, through the scene's own load: no exits, no bounds, no items, no rectangles, then the 320 bytes
	std::vector<uint8_t> stale = fromHex(c.str("stale"));
	if (stale.size() != 320) throw std::runtime_error("stale is not 320 bytes");
	std::vector<uint8_t> blob(4, 0);
	blob.insert(blob.end(), stale.begin(), stale.end());
	Common::MemoryReadStream in(&blob[0], (uint32)blob.size());
	Common::Serializer ls(&in, 0);
	scene->sync(ls);
	// the polyline: count, then (x / 2, y) bytes
	std::vector<uint8_t> poly;
	std::string s = c.str("pts");
	size_t i = 0;
	while (i < s.size()) {
		size_t j = s.find(';', i);
		if (j == std::string::npos) j = s.size();
		int x, y;
		if (sscanf(s.substr(i, j - i).c_str(), "%d,%d", &x, &y) != 2) throw std::runtime_error("bad point");
		poly.push_back((uint8_t)(x / 2));
		poly.push_back((uint8_t)y);
		i = j + 1;
	}
	poly.insert(poly.begin(), (uint8_t)(poly.size() / 2));
	scene->initBounds(&poly[0]);
	Common::MemoryWriteStreamDynamic out(DisposeAfterUse::YES);
	Common::Serializer ss(0, &out);
	scene->sync(ss);
	// the table is the last 320 bytes of the scene's state
	std::string hex;
	char b[4];
	for (uint32 k = out.size() - 320; k < out.size(); k++) { snprintf(b, sizeof b, "%02x", out.getData()[k]); hex += b; }
	r.set("out", hex);
}

static struct Reg { Reg() { registerKind("floor", kindFloor); } } reg;

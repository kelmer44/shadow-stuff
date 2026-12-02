// kind=walk : the REAL engine's walking (Actors::updateAnimations / updateMovement, Scene geometry, op 0x24 handler) driven for many ticks on a scene taken
// from the game, one actor state line per tick. Linked only into build/h2/port_h2_walk (build_walk.sh): shadow.cpp and this file are compiled with
// getRandomNumber renamed to h2_getRandomNumber, defined here as the ORIGINAL generator, so detour sides agree and only logic differs.
#include <stdlib.h>
#include <stdio.h>
#include <string>
#include <vector>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "common/random.h"
#define protected public
#include "comet/scene.h"
#include "comet/actor.h"
#undef protected
#include "comet/comet.h"
#include "comet/script.h"
#include "comet/animationmgr.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"

static uint32_t g_seed;
uint Common::RandomSource::h2_getRandomNumber(uint max) {
	g_seed = g_seed * 0x015A4E35u + 1;
	return ((g_seed >> 16) & 0x7FFF) % (max + 1);
}

static std::vector<uint8_t> unhex(const std::string &h) {
	std::vector<uint8_t> v;
	for (size_t i = 0; i + 1 < h.size(); i += 2) v.push_back((uint8_t)strtol(h.substr(i, 2).c_str(), 0, 16));
	return v;
}

static void kindWalk(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_scene = new Comet::Scene(vm);
	vm->_script = new Comet::ScriptInterpreter(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_animationMan = new Comet::AnimationManager(vm);
	Comet::AnimationSlot *slot = vm->_animationMan->getAnimationSlot(0);
	slot->anim = vm->_animationMan->loadAnimationResource("RES.PAK", 2);
	slot->animationType = 0;
	g_seed = (uint32_t)c.num("seed");

	std::vector<uint8_t> bounds = unhex(c.str("bounds")), exits = unhex(c.str("exits")), blocks = unhex(c.str("blocks"));
	vm->_scene->initBounds(&bounds[0]);
	vm->_scene->initExits(&exits[0]);
	vm->_scene->_blockingRects.clear();
	for (size_t i = 1; i + 3 < blocks.size(); i += 4)
		vm->_scene->addBlockingRect(blocks[i] * 2, blocks[i + 1], blocks[i + 2] * 2, blocks[i + 3]);

	std::vector<uint8_t> acts = unhex(c.str("acts"));        // per actor: index x(2) y(2) dir hw hh
	for (int i = 0; i < 11; i++) { vm->_actors->getActor(i)->_life = 0; vm->_actors->getActor(i)->_animationSlot = -1; }
	std::vector<int> used;
	for (size_t i = 0; i + 7 < acts.size(); i += 8) {
		const uint8_t *p = &acts[i];
		Comet::Actor *a = vm->_actors->getActor(p[0]);
		used.push_back(p[0]);
		a->_x = p[1] | (p[2] << 8); a->_y = p[3] | (p[4] << 8);
		a->_direction = p[5]; a->_deltaX = p[6]; a->_deltaY = p[7];
		a->_directionAdd = 0; a->_status = 0; a->_walkStatus = 0; a->_collisionType = 0; a->_collisionIndex = 0; a->_value6 = 0;
		a->_walkDestX = a->_walkDestY = a->_savedWalkDestX = a->_savedWalkDestY = 0;
		a->_clipX1 = 0; a->_clipX2 = 319; a->_life = 10; a->_animationSlot = 0;
		a->setAnimationIndex(p[5] - 1);
	}

	// orders: "tick:actor:x2:y" separated by ','
	std::vector<std::vector<int> > orders;
	std::string o = c.str("orders");
	for (size_t at = 0; at < o.size();) {
		size_t end = o.find(',', at); if (end == std::string::npos) end = o.size();
		std::vector<int> f(4);
		if (sscanf(o.substr(at, end - at).c_str(), "%d:%d:%d:%d", &f[0], &f[1], &f[2], &f[3]) != 4) throw std::runtime_error("bad order");
		orders.push_back(f); at = end + 1;
	}

	std::string trace;
	int ticks = (int)c.num("ticks");
	for (int t = 0; t < ticks; t++) {
		for (size_t k = 0; k < orders.size(); k++) {
			if (orders[k][0] != t) continue;
			byte prog[3] = { 0x24, (byte)orders[k][2], (byte)orders[k][3] };
			Comet::Script *s = new Comet::Script(vm->_script);
			s->code = prog; s->ip = 0; s->actorIndex = orders[k][1]; s->status = 0;
			vm->_script->_yield = false;
			s->readByte();
			(*vm->_script->_opcodes[0x24])(s);
		}
		vm->_actors->updateAnimations();
		vm->_actors->updateMovement();
		for (size_t u = 0; u < used.size(); u++) {
			Comet::Actor *a = vm->_actors->getActor(used[u]);
			bool saved = (a->_walkStatus & 4) != 0;
			char b[200];
			snprintf(b, sizeof(b), "%s%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d,%d", u ? "/" : "", used[u], a->_x, a->_y, a->_directionAdd,
			         a->_direction, a->_animIndex, a->_animFrameIndex, a->_collisionType, a->_collisionIndex, a->_walkStatus,
			         a->_walkDestX, a->_walkDestY, saved ? a->_savedWalkDestX : 0, saved ? a->_savedWalkDestY : 0, a->_clipX1, a->_clipX2,
			         a->_status);
			trace += b;
		}
		trace += ";";
		if (c.num("endtick") == t) break;
	}
	r.set("trace", trace);
}

static struct Reg { Reg() { registerKind("walk", kindWalk); } } reg;

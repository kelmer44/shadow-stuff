// kind=slots : the REAL engine's animation slot manager (AnimationManager::getAnimationResource, Actor::loadSprite / unloadSprite, purgeAnimationSlots) driven by a sequence of the operations
// the game's script commands make, on real animation files of the CD (A00.PAK). Reports, after every operation, what each actor ends up with, what stays loaded and what each request returned.
//   get K I A   the script command 'load actor sprite' (o1_loadActorSprite, run as it is) for actor A: kind K (0 = file I of the module's animation file, 1 = hero sprite, 2 = scene decoration), id I
//   rel A       the command 'release actor' (free the actor's slot when nothing uses it)
//   busy A B    actor A becomes busy (B = 1) / idle (B = 0)
//   purge       the scene change: free every slot but the hero's
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <algorithm>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/script.h"
#include "comet/scene.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "engines/util.h"

static std::string snapshot(Comet::CometEngine *vm) {
	std::string s;
	char buf[64];
	for (uint a = 0; a < 11; a++) {
		Comet::Actor *actor = vm->_actors->getActor(a);
		int slot = actor->_animationSlot;
		if (slot >= 0 && slot < (int)Comet::kAnimationSlotCount && vm->_animationMan->getAnimation(slot)) {
			Comet::AnimationSlot *sl = vm->_animationMan->getAnimationSlot(slot);
			snprintf(buf, sizeof(buf), "%s%d:%d/%d", a ? "," : "", sl->animationType, sl->fileIndex, actor->_life != 0 ? 1 : 0);
		} else {
			snprintf(buf, sizeof(buf), "%s-/%d", a ? "," : "", actor->_life != 0 ? 1 : 0);
		}
		s += buf;
	}
	std::vector<std::string> loaded;
	for (uint i = 0; i < Comet::kAnimationSlotCount; i++)
		if (vm->_animationMan->getAnimation(i)) {
			Comet::AnimationSlot *sl = vm->_animationMan->getAnimationSlot(i);
			snprintf(buf, sizeof(buf), "%d:%d", sl->animationType, sl->fileIndex);
			loaded.push_back(buf);
		}
	std::sort(loaded.begin(), loaded.end());
	s += "|";
	for (size_t i = 0; i < loaded.size(); i++)
		s += (i ? "," : "") + loaded[i];
	return s;
}

static void kindSlots(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_screen = new Comet::Screen(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_scene = new Comet::Scene(vm);
	vm->_script = new Comet::ScriptInterpreter(vm);
	vm->_animPakName = "A00.PAK";
	int loadOp = -1;
	for (uint k = 0; k < vm->_script->_opcodeNames.size(); k++)
		if (vm->_script->_opcodeNames[k] == "o1_loadActorSprite") loadOp = (int)k;
	if (loadOp < 0) throw std::runtime_error("no load actor sprite command");
	vm->_heroSprite = new Comet::AnimationResource();
	vm->_sceneDecorationSprite = new Comet::AnimationResource();
	for (uint a = 0; a < 11; a++) {
		Comet::Actor *actor = vm->_actors->getActor(a);
		actor->_animationSlot = -1;
		actor->_life = 0;
	}
	std::string ops = c.str("ops"), out;
	size_t i = 0;
	while (i < ops.size()) {
		size_t j = ops.find(';', i);
		if (j == std::string::npos) j = ops.size();
		std::string op = ops.substr(i, j - i);
		i = j + 1;
		char name[16];
		int p1 = 0, p2 = 0, p3 = 0;
		int n = sscanf(op.c_str(), "%15s %d %d %d", name, &p1, &p2, &p3);
		std::string w = name;
		if (w == "get" && n == 4) {
			// the real script command 'load actor sprite' (animation kind from the engine's own variable, file index from the program)
			byte code[2] = { (byte)p2, 0 };
			Comet::Script script(vm->_script);
			script.code = code;
			script.ip = 0;
			script.actorIndex = p3;
			vm->_animationType = p1;
			(*vm->_script->_opcodes[loadOp])(&script);
		} else if (w == "rel" && n == 2) {
			vm->_actors->getActor(p1)->unloadSprite();
		} else if (w == "busy" && n == 3) {
			vm->_actors->getActor(p1)->_life = p2 ? 10 : 0;
		} else if (w == "purge") {
			vm->_animationMan->purgeAnimationSlots();
		}
		out += (out.empty() ? "" : ";") + snapshot(vm);
	}
	r.set("states", out);
}

static struct Reg { Reg() { registerKind("slots", kindSlots); } } reg;

// kind=scriptop : one script command of the REAL engine (ScriptInterpreter handler, scene, actors, all unchanged) on a state taken from the original.
//   op 0x11 -> reports the destination the actor got (Actor::_walkDestX / _walkDestY) and whether the script yielded
//   op 0x61 -> reports where the instruction pointer ended (the program is [op b1 b2 b3 rel16][set var A][set var B], the jump goes to the second block)
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#define protected public          // the engine keeps the floor table of the scene in a protected member; the test writes it directly
#include "comet/scene.h"
#undef protected
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/script.h"

static std::vector<uint8_t> unhex(const std::string &h) {
	std::vector<uint8_t> v;
	for (size_t i = 0; i + 1 < h.size(); i += 2) v.push_back((uint8_t)strtol(h.substr(i, 2).c_str(), 0, 16));
	return v;
}

static void kindScriptOp(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_scene = new Comet::Scene(vm);
	vm->_script = new Comet::ScriptInterpreter(vm);

	std::vector<uint8_t> acts = unhex(c.str("acts")), bounds = unhex(c.str("bounds")), prog = unhex(c.str("prog"));
	if (acts.size() != 66 || bounds.size() != 320) throw std::runtime_error("bad state size");
	for (int i = 0; i < 11; i++) {
		Comet::Actor *a = vm->_actors->getActor(i);
		const uint8_t *p = &acts[i * 6];
		a->_x = (int16)(p[0] | (p[1] << 8));
		a->_y = (int16)(p[2] | (p[3] << 8));
		a->_deltaX = p[4];
		a->_deltaY = p[5];
		a->_collisionType = Comet::kCollisionDisabled;      // no second filter in Actor::startWalking: the destination stays what the handler computed
		a->_walkStatus = 0;
		a->_status = 0;
	}
	for (int i = 0; i < 320; i++) vm->_scene->_boundsMap[i] = bounds[i];

	Comet::Script *s = new Comet::Script(vm->_script);
	s->code = &prog[0];
	s->ip = 0;
	s->actorIndex = (int16)c.num("owner");
	vm->_script->_yield = false;

	int op = s->readByte();
	if (op != c.num("op")) throw std::runtime_error("program does not start with its opcode");
	(*vm->_script->_opcodes[op])(s);

	Comet::Actor *owner = vm->_actors->getActor((uint)c.num("owner"));
	r.setNum("x", (uint16)owner->_walkDestX);
	r.setNum("y", (uint16)owner->_walkDestY);
	r.setNum("ip", s->ip);
	r.setNum("yield", vm->_script->_yield ? 1 : 0);
}

static struct Reg { Reg() { registerKind("scriptop", kindScriptOp); } } reg;

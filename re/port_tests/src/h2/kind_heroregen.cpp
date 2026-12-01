// kind=heroregen : CometEngine::updateHeroLife() of the REAL engine: the hero regains one point of life every 512 game ticks while it is between 1 and 98.
#include <stdlib.h>
#include <string>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/actor.h"

static void kindHeroRegen(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	Comet::Actor *hero = vm->_actors->getActor(0);
	hero->_life = (int16)c.num("life");
	vm->_gameLoopCounter = (int)c.num("counter");
	vm->updateHeroLife();
	r.setNum("life", (int16)hero->_life);
}

static struct Reg { Reg() { registerKind("heroregen", kindHeroRegen); } } reg;

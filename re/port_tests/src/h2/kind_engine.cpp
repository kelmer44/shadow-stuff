// kind=engine : smoke test of the fixture: the real CometEngine is constructed on the null system and answers questions it can answer
// from its constructor alone (game id, floppy flag, language, game speed default).
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include <stdexcept>

static void kindEngine(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(c.num("floppy") != 0, c.str("lang").c_str());
	r.setNum("gameid", vm->getGameID());
	r.setNum("floppy", vm->isFloppy() ? 1 : 0);
	r.setNum("lang", (int)vm->getLanguage());
	r.setNum("speed", vm->_gameSpeed);
	r.setNum("actors", vm->_actors ? 1 : 0);
}

static struct Reg { Reg() { registerKind("engine", kindEngine); } } reg;

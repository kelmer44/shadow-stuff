// kind=initsav : the REAL engine importing the original INIT.SAV of either version (CometEngine::importOriginalSave) and the state it ends up with, written by each
// subsystem's own sync() (the engine's save layout), hashed per part.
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
#include "comet/actor.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "comet/scene.h"
#include "comet/script.h"
#include "comet/talktext.h"

static std::string hexOf(const byte *p, uint n) {
	std::string d;
	char b[4];
	for (uint i = 0; i < n; i++) { snprintf(b, sizeof b, "%02x", p[i]); d += b; }
	return d;
}

template<class F> static std::string part(F f) {
	Common::MemoryWriteStreamDynamic out(DisposeAfterUse::YES);
	Common::Serializer s(0, &out);
	f(s);
	return hexOf(out.getData(), out.size());
}

static void kindInitSav(const Case &c, Result &r) {
	static Comet::CometEngine *vm = 0;
	if (!vm) {
		fixtureStart("/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW");
		vm = fixtureEngine(false, "S");
		// the subsystems CometEngine::run() creates and the import fills (the fixture only runs the constructor)
		vm->_script = new Comet::ScriptInterpreter(vm);
		vm->_scene = new Comet::Scene(vm);
		vm->_animationMan = new Comet::AnimationManager(vm);
		vm->_talkText = new Comet::TalkText(vm);
		vm->_input = new Comet::Input(vm);
	}
	std::vector<uint8_t> &data = fileBytes(c.str("save"));
	Common::MemoryReadStream in(&data[0], (uint32)data.size());
	r.setNum("ok", vm->importOriginalSave(in) ? 1 : 0);
	r.set("actors", part([&](Common::Serializer &s) { vm->_actors->sync(s); }));
	r.set("anims", part([&](Common::Serializer &s) { vm->_animationMan->sync(s); }));
	r.set("scene", part([&](Common::Serializer &s) { vm->_scene->sync(s); }));
	r.set("scripts", part([&](Common::Serializer &s) { vm->_script->syncScripts(s); }));
	r.set("inv", part([&](Common::Serializer &s) { vm->_inventory.sync(s); }));
	r.set("vars", part([&](Common::Serializer &s) { vm->syncScriptVars(s); }));
	r.set("misc", part([&](Common::Serializer &s) { vm->syncModuleSceneInfo(s); vm->syncPaletteInfo(s); uint16 bg = vm->_backgroundFileIndex; s.syncAsUint16LE(bg); }));
}

static struct Reg { Reg() { registerKind("initsav", kindInitSav); } } reg;

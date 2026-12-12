// kind=samplegate : CometEngine::playSample (script, clip and puzzle samples) with the sample volume of the options screen set by the case: is the sample started, which sample is loaded.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/talktext.h"
#include "common/config-manager.h"
#include "audio/mixer.h"
#include "engines/util.h"

static void kindSampleGate(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	initGraphics(320, 200);
	vm->_res = new Comet::ResourceManager();
	vm->_soundResource = new Comet::SoundResource();
	vm->_talkText = new Comet::TalkText(vm);
	vm->_currSoundResourceIndex = -1;
	ConfMan.setInt("sfx_volume", (int)c.num("volume"));
	vm->syncSoundSettings();	// the game reads the volume from the mixer, which the options screen updates the same way
	vm->playSample((int)c.num("sample"), (int)c.num("loops"));
	r.setNum("started", vm->_mixer->isSoundHandleActive(vm->_sampleHandle) ? 1 : 0);
	r.setNum("loaded", vm->_currSoundResourceIndex);
}

static struct Reg { Reg() { registerKind("samplegate", kindSampleGate); } } reg;

// NOT BUILT (the engine patch it tests is parked: re/pending_engine/lipsync_P047.patch; build_h2.sh leaves it out).
// kind=lipsync : the REAL engine's voice silence rule (TalkText::isVoiceSilent) on a real voice sample of the CD, loaded the way TalkText::playVoice loads it.
#include <stdlib.h>
#include <string>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/talktext.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"

static void kindLipSync(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_res = new Comet::ResourceManager();
	vm->_soundResource = new Comet::SoundResource();
	if (c.has("portrait")) {
		// The game does not always show a portrait while somebody talks: a voice playing at a silent moment with no portrait on screen must leave the portrait actor alone
		vm->_talkText = new Comet::TalkText(vm);
		vm->_talkText->setTalkieMode(1);
		vm->_talkText->setVoiceFileIndex((int)c.num("file"));
		vm->_talkText->playVoice((int)c.num("index"));
		vm->_system->delayMillis((uint)c.num("ms"));
		Comet::Actor *portrait = vm->_actors->getActor(Comet::kActorPortrait);
		portrait->_animIndex = 7;
		vm->_talkText->updateTalkAnims();
		r.setNum("playing", vm->_talkText->isSpeechPlaying() ? 1 : 0);
		r.setNum("anim", portrait->_animIndex);
		return;
	}
	vm->_res->loadFromNar(vm->_soundResource, c.str("nar").c_str(), (int)c.num("index"));
	r.setNum("closed", Comet::TalkText::isVoiceSilent(vm->_soundResource->getData(), vm->_soundResource->getSize(), (uint32)c.num("ms")) ? 1 : 0);
}

static struct Reg { Reg() { registerKind("lipsync", kindLipSync); } } reg;

// kind=lipsync : the REAL engine's voice silence rule (TalkText::isVoiceSilent) on a real voice sample of the CD, loaded the way TalkText::playVoice loads it, and
// (portrait cases) TalkText::updateTalkAnims on a voice that the mixer is playing, optionally with the mixer paused half way, as ScummVM's menu does.
#include <stdlib.h>
#include <string>
#include <stdexcept>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/actor.h"
#include "comet/talktext.h"
#include "comet/animationmgr.h"
#include "audio/mixer_intern.h"
#include "common/system.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"

// The fixture's null mixer does not keep the clock's pace, so the voice is mixed here: 20 ms of samples (441 frames at 22050 Hz) for every 20 ms of virtual time.
static void playFor(Comet::CometEngine *vm, uint ms) {
	byte buffer[441 * 4];
	Audio::MixerImpl *mixer = static_cast<Audio::MixerImpl *>(vm->_mixer);
	while (ms > 0) {
		const uint step = ms < 20 ? ms : 20;
		if (step == 20)
			mixer->mixCallback(buffer, sizeof(buffer));
		vm->_system->delayMillis(step);
		ms -= step;
	}
}

static void kindLipSync(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	vm->_res = new Comet::ResourceManager();
	vm->_soundResource = new Comet::SoundResource();
	if (c.has("portrait")) {
		// The game does not always show a portrait while somebody talks: a voice playing at a silent moment with no portrait on screen must leave the portrait actor alone
		vm->_mixer->stopAll();
		vm->_system->delayMillis(100);	// the mixer takes time 0 for "nothing mixed yet"
		vm->_talkText = new Comet::TalkText(vm);
		vm->_talkText->setTalkieMode(1);
		vm->_talkText->setVoiceFileIndex((int)c.num("file"));
		vm->_talkText->playVoice((int)c.num("index"));
		Comet::Actor *portrait = vm->_actors->getActor(Comet::kActorPortrait);
		if (c.num("visible", 0)) {
			vm->_animationMan = new Comet::AnimationManager(vm);
			vm->_animPakName = "A00.PAK";
			portrait->_life = 1;
			portrait->_animationSlot = vm->_animationMan->getAnimationResource(Comet::kAnimationTypeLocal, 0);
		}
		const uint ms = (uint)c.num("ms"), pause = (uint)c.num("pause", 0);
		const uint first = ms / 2 / 20 * 20;	// whole blocks, so that nothing is left unmixed before the pause
		playFor(vm, first);
		if (pause) {
			vm->_mixer->pauseAll(true);
			vm->_system->delayMillis(pause);
			vm->_mixer->pauseAll(false);
		}
		playFor(vm, ms - first);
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

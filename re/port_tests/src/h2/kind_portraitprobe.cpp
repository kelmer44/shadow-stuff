// kind=portraitprobe : frame counts of the animations of one animation resource (RES.PAK-style PAK entry) through the real engine loader.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/animationmgr.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "engines/util.h"

static void kindPortraitProbe(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(false, "E");
	initGraphics(320, 200);
	vm->_res = new Comet::ResourceManager();
	vm->_animationMan = new Comet::AnimationManager(vm);
	Comet::AnimationResource *anim = vm->_animationMan->loadAnimationResource(c.str("pak").c_str(), (int)c.num("index"));
	std::string counts;
	const uint n = anim->getFrameListCount();
	for (uint i = 0; i < n && i < 16; i++) {
		char b[32];
		snprintf(b, sizeof b, "%s%d", i ? "," : "", (int)anim->getFrameList(i)->getFrameCount());
		counts += b;
	}
	if (c.has("list")) {		// the frames of one list: element:flags(hex):parameter
		Comet::AnimationFrameList *fl = anim->getFrameList((int)c.num("list"));
		std::string fr;
		for (uint i = 0; i < fl->getFrameCount(); i++) {
			char b[64];
			snprintf(b, sizeof b, "%s%d:m%d:%d", i ? "," : "", (int)fl->getFrame(i)->getElementIndex(), (int)fl->getFrame(i)->getDrawMode(), (int)fl->getFrame(i)->getMaxInterpolationStep());
			fr += b;
		}
		r.set("frames", fr);
		r.setNum("elements", (int)anim->getElementCount());
		r.setNum("cels", (int)anim->getCelCount());
	}
	if (c.has("scan")) {		// every frame of every list that names an element the resource does not have: list.frame:element:mode
		std::string bad;
		int frames = 0, count = 0, morphNext = 0;
		const int elements = (int)anim->getElementCount();
		for (uint li = 0; li < n; li++) {
			Comet::AnimationFrameList *fl = anim->getFrameList(li);
			for (uint i = 0; i < fl->getFrameCount(); i++) {
				frames++;
				Comet::AnimationFrame *f = fl->getFrame(i);
				// the interpolated mode also fetches the element of the frame after this one
				if (f->getDrawMode() == 1 && i + 1 < fl->getFrameCount() && (int)fl->getFrame(i + 1)->getElementIndex() >= elements)
					morphNext++;
				if ((int)f->getElementIndex() >= elements) {
					if (++count <= 200) {
						char b[64];
						snprintf(b, sizeof b, "%s%u.%u:%d:%d", bad.empty() ? "" : ",", li, i, (int)f->getElementIndex(), (int)f->getDrawMode());
						bad += b;
					}
				}
			}
		}
		// pieces of an element that name another element or a bitmap the resource does not have
		int commands = 0, badSub = 0, badCel = 0;
		std::string subs;
		const int cels = (int)anim->getCelCount();
		for (int e = 0; e < elements; e++) {
			Comet::AnimationElement *el = anim->getElement(e);
			for (uint k = 0; k < el->getCommandCount(); k++) {
				Comet::AnimationCommand *cmd = el->getCommand(k);
				commands++;
				int ref = -1;
				if (cmd->_cmd == Comet::kActElement && (int)(cmd->getArgAsInt16() & 0x0FFF) >= elements) { badSub++; ref = cmd->getArgAsInt16() & 0x0FFF; }
				if (cmd->_cmd == Comet::kActCelSprite && (int)(cmd->getArgAsInt16() & 0x0FFF) >= cels) { badCel++; ref = cmd->getArgAsInt16() & 0x0FFF; }
				if (cmd->_cmd == Comet::kActCelRle && (int)(cmd->getArgAsInt16() & 0x3FFF) >= cels) { badCel++; ref = cmd->getArgAsInt16() & 0x3FFF; }
				if (ref >= 0 && subs.size() < 200) {
					char b[64];
					snprintf(b, sizeof b, "%s%d.%u>%d", subs.empty() ? "" : ",", e, k, ref);
					subs += b;
				}
			}
		}
		r.setNum("commands", commands);
		r.setNum("badsub", badSub);
		r.setNum("badcel", badCel);
		r.set("subs", subs);
		r.setNum("frames_total", frames);
		r.setNum("badcount", count);
		r.setNum("morphnext", morphNext);
		r.setNum("elements", elements);
		r.set("bad", bad);
	}
	r.setNum("lists", (int)n);
	r.set("counts", counts);
}

static struct Reg { Reg() { registerKind("portraitprobe", kindPortraitProbe); } } reg;

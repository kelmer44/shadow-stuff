// kind=corun : the REAL engine run from a cold start (CometEngine::run: intro, title, game loop) on the null backend with a scripted input and the virtual clock; at every presented
// frame a snapshot is taken: the tick counter, the chapter and scene, the hero's position, the 256 story variables (hash) and the picture (hash). The original does the same from its real
// main routine in Unicorn (corun/corun_orig.py); corun/corun_compare.py lines the two up by tick number.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <string>
#include <vector>
#include "harness.h"
#include "fixture.h"
#include "common/savefile.h"
#include "common/memstream.h"
#define protected public
#include "comet/comet.h"
#undef protected
#include "comet/actor.h"
#include "comet/inventory.h"
#include "comet/screen.h"
#include "comet/pacing.h"
#include "comet/script.h"
#include "comet/input.h"
#include "comet/dialog.h"
#include "comet/scene.h"
#include "comet/script.h"
#include "comet/talktext.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/graphics.h"
#include "comet/comet_gui.h"
#include "graphics/cursorman.h"
#include "engines/util.h"
#include "common/config-manager.h"
#include "common/textconsole.h"
#include <new>
#include <unistd.h>

// CometEngine::run() written out: the same objects and start values, in the same order, minus what the null backend cannot have (the music device probe and the debugger console).
// The tail (intro, title, game loop) is the engine's own code.
static int voiceMode = -1, textSpeedSet = -1;
static int loadSlot = -1;
static Comet::CometEngine *errVm = nullptr;
static bool errHandler(const char *msg);
static std::string loadFile, importFile;
static int blockInputValue = -1;	// case key `block`: blocked-input value set after an import
static int selectItem = -1;
static std::string itemsSet;	// "index:status;..." applied after loading
static int heroX = -1, heroY = -1;
static std::string varsSet;	// script variables "index:value;..." (index without the 1000), applied after loading
static int saveAt = -1;	// at this frame the engine saves the game as <target>.000 in the sandbox
static bool reenter = false;	// enter the loaded scene afresh (scripts start over); herox / heroy are then applied at frame 5
static void runLikeEngine(Comet::CometEngine *vm) {
	using namespace Comet;
	initGraphics(320, 200);
	ConfMan.registerDefault("text_speed", 1);
	ConfMan.registerDefault("copy_protection", true);
	ConfMan.registerDefault("game_speed", pacingDefaultGameSpeed(vm->isFloppy()));
	vm->_gameSpeed = CLIP(ConfMan.getInt("game_speed"), 0, 15);
	vm->_systemMouseCursor = new SystemMouseCursor();
	vm->_screen = new Screen(vm);
	vm->_dialog = new Dialog(vm);
	vm->_script = new ScriptInterpreter(vm);
	vm->_scene = new Scene(vm);
	vm->_animationMan = new AnimationManager(vm);
	vm->_res = new ResourceManager();
	vm->_input = new Input(vm);
	vm->_talkText = new TalkText(vm);
	vm->_textReader = new TextReader(vm);
	Common::String langText;
	langText += CometEngine::languageLetter(vm->getLanguage());
	langText += ".cc4";
	vm->_textReader->setTextFilename(langText.c_str());
	vm->_gui = new Gui(vm);
	if (voiceMode >= 0) vm->_talkText->setTalkieMode(voiceMode);
	if (textSpeedSet >= 0) vm->_talkText->setTextSpeed(textSpeedSet);
	vm->_soundResource = new SoundResource();
	vm->_currSoundResourceIndex = -1;
	vm->_gameLoopCounter = 0;
	vm->_textColorFlag = 0;
	vm->_prevModuleNumber = -1;
	vm->_currentModuleNumber = -1;
	vm->_moduleNumber = 0;
	vm->_prevSceneNumber = -1;
	vm->_currentSceneNumber = -1;
	vm->_sceneNumber = 0;
	vm->_clearScreenRequest = false;
	vm->_paletteRedness = 0;
	vm->_paletteStatus = 0;
	vm->_animationType = 0;
	vm->_itemInSight = false;
	vm->_sceneDecorationSprite = NULL;
	vm->_loadgameRequested = false;
	vm->_portraitTalkCounter = 0;
	vm->_portraitTalkAnimNumber = 0;
	vm->_verbs.clear();
	vm->_inventory.clear();
	vm->_nextTickMillis = 0;
	vm->_retraceBase = vm->_system->getMillis();
	vm->initSystemVars();
	vm->_isSaveAllowed = true;
	vm->_startupModuleNumber = 9;
	vm->_startupSceneNumber = 0;
	vm->initAndLoadGlobalData();
	CursorMan.showMouse(true);
	vm->setMouseCursor(0);
	// the start: a saved game (case key `loadslot`), else the intro (unless boot_param is 1), then the game loop
	if (loadSlot >= 0 && importFile.empty()) {
		const Common::String name = Common::String::format("%s.%03d", vm->getTargetName().c_str(), loadSlot);
		if (!loadFile.empty()) {		// copy a real save (already compressed) into the sandbox after start-up
			FILE *in = fopen(loadFile.c_str(), "rb");
			Common::OutSaveFile *o = g_system->getSavefileManager()->openForSaving(name, false);
			char buf[4096];
			size_t n;
			while (in && o && (n = fread(buf, 1, sizeof buf, in)) > 0)
				o->write(buf, n);
			if (o) { o->finalize(); delete o; }
			if (in) fclose(in);
		}
		errVm = vm;
		Common::setErrorHandler(errHandler);
		vm->loadgame(name.c_str());
		if (selectItem >= 0) vm->_inventory.selectItem(selectItem);
		{
			int i, v, n;
			for (const char *q = itemsSet.c_str(); sscanf(q, "%d:%d%n", &i, &v, &n) == 2; q += n + (q[n] == ';'))
				vm->_inventory.setStatus(i, v);
		}
		{
			int i, v, n;
			for (const char *q = varsSet.c_str(); sscanf(q, "%d:%d%n", &i, &v, &n) == 2; q += n + (q[n] == ';'))
				vm->_scriptVars[i] = v;
		}
		if (reenter) vm->_currentSceneNumber = -1;
		else if (heroX >= 0) vm->_actors->getActor(0)->setPosition(heroX, heroY);
		fprintf(stderr, "LOADED %s module %d scene %d\n", name.c_str(), vm->_currentModuleNumber, vm->_currentSceneNumber);
	} else if (!importFile.empty()) {		// an original-format save, read by the engine's importer
		errVm = vm;
		Common::setErrorHandler(errHandler);
		FILE *in = fopen(importFile.c_str(), "rb");
		static byte raw[3966];
		const size_t n = in ? fread(raw, 1, sizeof raw, in) : 0;
		if (in) fclose(in);
		Common::MemoryReadStream stream(raw, n);
		if (!vm->importOriginalSave(stream))
			fprintf(stderr, "IMPORT FAILED\n");
		const int nextModule = vm->_moduleNumber, nextScene = vm->_sceneNumber;	// finishLoadedState overwrites them with the current ones
		vm->finishLoadedState();
		vm->setModuleAndScene(nextModule, nextScene);
		if (selectItem >= 0) vm->_inventory.selectItem(selectItem);
		if (blockInputValue >= 0) vm->_input->setBlockedInput(blockInputValue);
		loadSlot = 0;
	} else if (ConfMan.getInt("boot_param") != 1) {
		vm->introMainLoop();
		vm->_input->waitForKeys();
		if (vm->_currentModuleNumber == 9)
			vm->_sceneNumber = 9;
	} else {
		vm->_moduleNumber = 9;
		vm->_sceneNumber = 9;
		vm->_input->waitForKeys();
	}
	if (loadSlot < 0) {
		vm->_screen->clear();
		vm->_screen->update();
	}
	if (!vm->shouldQuit())
		vm->cometMainLoop();
}

namespace {
Comet::CometEngine *theVm = nullptr;
int framesWanted = 0;
std::string out;
int frameNo = 0;
int firstTextSpeed = -999;
std::string rgbHash;
std::string elemDump;
unsigned long long fnv(const unsigned char *p, size_t n) {
	unsigned long long h = 1469598103934665603ULL;
	for (size_t i = 0; i < n; i++) { h ^= p[i]; h *= 1099511628211ULL; }
	return h;
}
void onFrame(const unsigned char *px) {
	Comet::CometEngine *vm = theVm;
	char b[256];
	if (frameNo == 0) firstTextSpeed = vm->_talkText->getTextSpeed();
	Comet::Actor *hero = vm->_actors ? vm->_actors->getActor(0) : nullptr;
	snprintf(b, sizeof b, "%d,%d,%d,%d,%d,%d,%016llx,%016llx\n", frameNo, (int)vm->_gameLoopCounter, vm->_currentModuleNumber, vm->_currentSceneNumber,
		hero ? hero->_x : -1, hero ? hero->_y : -1, fnv((const unsigned char *)vm->_scriptVars, sizeof vm->_scriptVars), fnv(px, 64000));
	std::string sc;
	for (int n = 0; n < vm->_script->_scriptCount && n < 17; n++) {
		Comet::Script *sp = vm->_script->_scripts[n];
		char t[64];
		snprintf(t, sizeof t, "%s%d:%d:%d:%d", n ? ";" : "", n, (int)sp->ip, (int)sp->status, (int)sp->loopCounter);
		sc += t;
	}
	if (elemDump.empty() && vm->_gameLoopCounter == 113) {
		Comet::Actor *a2 = vm->_actors->getActor(2);
		Comet::AnimationResource *res = vm->_animationMan->getAnimation(a2->_animationSlot);
		for (int e2 = 0; e2 < 20 && e2 < (int)res->getElementCount(); e2++) {
			Comet::AnimationElement *el = res->getElement(e2);
			char u[64];
			snprintf(u, sizeof u, "el%d(w%d,h%d):", e2, (int)el->getWidth(), (int)el->getHeight());
			elemDump += u;
			for (uint k = 0; k < el->getCommandCount(); k++) {
				snprintf(u, sizeof u, "%d/%d ", (int)el->getCommand(k)->_cmd, (int)el->getCommand(k)->_points.size());
				elemDump += u;
			}
			elemDump += "\n";
		}
	}
	std::string ac;
	for (int n = 0; n < 11; n++) {
		Comet::Actor *a = vm->_actors->getActor(n);
		if (!a->_life) continue;
		char t[160];
		snprintf(t, sizeof t, "%s%d:%d:%d:%d:%d:%d:%d:%d:%d:%d:%d", ac.empty() ? "" : ";", n, (int)a->_x, (int)a->_y, (int)a->_animIndex, (int)a->_animFrameIndex, (int)a->_interpolationStep, (int)a->_status, (int)a->_clipX1, (int)a->_clipY1, (int)a->_clipX2, (int)a->_clipY2);
		ac += t;
		if (n == 2 && a->_animationSlot >= 0) {
			Comet::AnimationFrame *fr = vm->getAnimationFrame(a->_animationSlot, a->_animIndex, a->_animFrameIndex);
			char u[64];
			snprintf(u, sizeof u, "|mode%d:el%d:maxi%d", (int)fr->getDrawMode(), (int)fr->getElementIndex(), (int)fr->getMaxInterpolationStep());
			ac += u;
		}
	}
	{
		const unsigned char *pal = fixturePalette();
		unsigned long long h = 1469598103934665603ULL;
		for (int i = 0; i < 64000; i++) {
			const unsigned char *c3 = pal + px[i] * 3;
			for (int k2 = 0; k2 < 3; k2++) { h ^= c3[k2]; h *= 1099511628211ULL; }
		}
		char rb[64];
		long psum = 0;
		for (int i = 0; i < 768; i++) psum += pal[i];
		snprintf(rb, sizeof rb, ",%016llx,%ld", h, psum);
		rgbHash = rb;
	}
	out += b;
	out.insert(out.size() - 1, "," + sc + "," + ac + rgbHash);
	if (getenv("CORUN_DUMP") && frameNo >= atoi(getenv("CORUN_DUMP_FROM") ? getenv("CORUN_DUMP_FROM") : "0") && frameNo < atoi(getenv("CORUN_DUMP_N") ? getenv("CORUN_DUMP_N") : "40")) {
		char fn[512];
		snprintf(fn, sizeof fn, "%s/e_%04d.bin", getenv("CORUN_DUMP"), frameNo);
		FILE *f = fopen(fn, "wb");
		fwrite(px, 1, 64000, f);
		fclose(f);
	}
	if (getenv("CORUN_TRACE")) fputs(b, stderr);
	if (reenter && heroX >= 0 && frameNo == 5) vm->_actors->getActor(0)->setPosition(heroX, heroY);
	if (frameNo == saveAt)
		vm->savegame(Common::String::format("%s.000", vm->getTargetName().c_str()).c_str(), "MAPA ENTER");
	if (getenv("CORUN_ITEMS")) {
		static std::string last;
		char t[160];
		snprintf(t, sizeof t, "scene %d i4=%d i6=%d i7=%d i8=%d v69=%d hero %d,%d v14=%d v15=%d v37=%d", vm->_currentSceneNumber, vm->_inventory.getStatus(4), vm->_inventory.getStatus(6), vm->_inventory.getStatus(7), vm->_inventory.getStatus(8), vm->_scriptVars[69], hero ? hero->_x : -1, hero ? hero->_y : -1, vm->_scriptVars[14], vm->_scriptVars[15], vm->_scriptVars[37]);
		if (last.substr(0, 40) != std::string(t).substr(0, 40)) fprintf(stderr, "tick %d %s\n", frameNo, t);
		last = t;
	}
	if (getenv("CORUN_BLOCKED")) {
		static int last = -1;
		const int v = vm->_input->getBlockedInput();
		if (v != last && hero)
			fprintf(stderr, "frame %d blocked %d hero %d,%d scene %d,%d\n", frameNo, v, hero->_x, hero->_y, vm->_currentModuleNumber, vm->_currentSceneNumber);
		last = v;
	}
	if (++frameNo >= framesWanted) throw FixtureStop();
}
}

static bool errHandler(const char *msg) {
	fprintf(stderr, "ENGINE ERROR: %s\n", msg);
	if (errVm && errVm->_animationMan) {
		fprintf(stderr, "module %d scene %d anim pak %s\n", errVm->_currentModuleNumber, errVm->_currentSceneNumber, errVm->_animPakName.c_str());
		for (int k = 0; k < Comet::kAnimationSlotCount; k++) {
			Comet::AnimationSlot *sl = errVm->_animationMan->getAnimationSlot(k);
			if (sl->fileIndex >= 0)
				fprintf(stderr, "slot %d type %d file %d loaded %d\n", k, (int)sl->animationType, (int)sl->fileIndex, sl->anim ? 1 : 0);
		}
	}
	_exit(97);
	return true;
}

static void kindCorun(const Case &c, Result &r) {
	Common::setErrorHandler(errHandler);
	fixtureStart(c.str("dir"));
	if (c.has("savedir")) fixtureSaveDir(c.str("savedir"));
	loadSlot = c.has("loadslot") ? (int)c.num("loadslot") : -1;
	importFile = c.has("import") ? c.str("import") : std::string();
	selectItem = c.has("select") ? (int)c.num("select") : -1;
	itemsSet = c.has("items") ? c.str("items") : std::string();
	heroX = c.has("herox") ? (int)c.num("herox") : -1;
	heroY = c.has("heroy") ? (int)c.num("heroy") : -1;
	varsSet = c.has("vars") ? c.str("vars") : std::string();
	reenter = c.has("reenter");
	saveAt = c.has("saveat") ? (int)c.num("saveat") : -1;
	loadFile = c.has("loadfile") ? c.str("loadfile") : std::string();
	theVm = fixtureEngine(c.has("floppy"), c.str("lang").c_str());
	blockInputValue = c.has("block") ? (int)c.num("block") : -1;
	framesWanted = (int)c.num("frames");
	textSpeedSet = c.has("textspeed") ? (int)c.num("textspeed") : -1;
	voiceMode = c.has("voice") ? (int)c.num("voice") : -1;
	ConfMan.setInt("boot_param", c.has("boot") ? c.num("boot") : 0);
	fixtureClockAutoAdvance(1);
	fixtureFrameHook(onFrame);
	// `keys`: scripted input after the load, "ms,type,keycode;..." with times relative to the start (type 0 down, 1 up)
	if (c.has("keys")) {
		std::vector<FixtureEvent> ev;
		const std::string k = c.str("keys");
		const char *s = k.c_str();
		unsigned t; int ty, code, n;
		while (sscanf(s, "%u,%d,%d%n", &t, &ty, &code, &n) == 3) {
			int ascii = 0, m = 0;
			if (sscanf(s + n, ",%d%n", &ascii, &m) == 1)	// optional: what the keyboard would type
				n += m;
			FixtureEvent e = { fixtureNow() + t, ty, code, 0, 0, ascii };
			ev.push_back(e);
			s += n;
			if (*s == ';') s++;
		}
		fixtureScriptEvents(ev);
	}
	std::string res = "ok";
	try {
		runLikeEngine(theVm);
	} catch (const FixtureStop &) {
	} catch (const FixtureHang &) {
		res = "hang";
	}
	fixtureFrameHook(nullptr);
	FILE *f = fopen(c.str("out").c_str(), "w");
	fwrite(out.data(), 1, out.size(), f);
	fclose(f);
	r.set("end", res);
	if (getenv("CORUN_ELEMS")) fputs(elemDump.c_str(), stderr);
	r.setNum("frames", frameNo);
	r.setNum("textspeed_at_first_frame", firstTextSpeed);
	{
		alignas(16) static char raw[sizeof(Comet::TalkText)];
		memset(raw, 0xAA, sizeof raw);
		Comet::TalkText *fresh = new (raw) Comet::TalkText(theVm);
		r.setNum("textspeed_fresh_poisoned", fresh->getTextSpeed());
	}
}

static struct Reg { Reg() { registerKind("corun", kindCorun); } } reg;

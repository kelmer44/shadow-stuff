// kind=saveui : the REAL engine's save screen (GuiSaveLoadMenu::run, the whole loop) driven by scripted keys and mouse on the virtual clock
// (the loop driver of Step 127), with real save files in a sandbox directory. Observed: the value run() returns and the save files left behind
// (file number and description). The original's behaviour for the same scenario comes from the REAL routine 112a:0cac in Unicorn (gen_saveui.py).
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include <unistd.h>
#include <dirent.h>
#include <sys/stat.h>
#include "harness.h"
#include "fixture.h"
#define protected public
#include "comet/comet_gui.h"
#undef protected
#include "comet/comet.h"
#include "common/config-manager.h"
#include "common/events.h"
#include "common/savefile.h"
#include "common/system.h"
#include "comet/screen.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "comet/animationmgr.h"
#include "comet/input.h"
#include "comet/actor.h"
#include "comet/scene.h"
#include "comet/script.h"
#include "comet/talktext.h"
#include "engines/util.h"

namespace {
std::vector<std::string> split(const std::string &s, char sep) {
	std::vector<std::string> out;
	size_t i = 0;
	while (i <= s.size()) {
		size_t j = s.find(sep, i);
		if (j == std::string::npos) j = s.size();
		if (j > i) out.push_back(s.substr(i, j - i));
		i = j + 1;
	}
	return out;
}
void rmTree(const std::string &dir) {
	if (DIR *d = opendir(dir.c_str())) {
		while (struct dirent *e = readdir(d))
			if (e->d_name[0] != '.') unlink((dir + "/" + e->d_name).c_str());
		closedir(d);
	}
}
}

// steps (';' separated): K<keycode>,<ascii> one key press and release; C<x>,<y> move + left click; R<x>,<y> move + right click; M<x>,<y> move only.
static void kindSaveUi(const Case &c, Result &r) {
	std::string sandbox = c.str("sandbox") + "/" + c.str("id");
	mkdir(c.str("sandbox").c_str(), 0755);
	mkdir(sandbox.c_str(), 0755);
	rmTree(sandbox);
	fixtureStart(c.str("dir"));
	fixtureSaveDir(sandbox);
	Comet::CometEngine *vm = fixtureEngine(false, c.str("lang").c_str());
	vm->_screen = new Comet::Screen(vm);
	vm->_animationMan = new Comet::AnimationManager(vm);
	vm->_res = new Comet::ResourceManager();
	vm->_input = new Comet::Input(vm);
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename((c.str("lang") + ".cc4").c_str());
	vm->_script = new Comet::ScriptInterpreter(vm);
	vm->_scene = new Comet::Scene(vm);
	vm->_talkText = new Comet::TalkText(vm);
	vm->_screen->loadFont("RES.PAK", 0);
	vm->_iconSprite = vm->_animationMan->loadAnimationResource("RES.PAK", 3);
	initGraphics(320, 200);

	// existing saves: "slot:description" separated by ';' (the slot number is the file number)
	std::vector<std::string> pre = split(c.has("files") ? c.str("files") : "", ';');
	for (size_t i = 0; i < pre.size(); i++) {
		size_t colon = pre[i].find(':');
		int slot = atoi(pre[i].substr(0, colon).c_str());
		std::string desc = pre[i].substr(colon + 1);
		char fn[64];
		snprintf(fn, sizeof fn, "%s.%03d", vm->getTargetName().c_str(), slot);
		vm->savegame(fn, desc.c_str());
	}

	std::vector<FixtureEvent> ev;
	unsigned t0 = fixtureNow();
	unsigned t = t0 + 300;
	std::vector<std::string> steps = split(c.str("steps"), ';');
	for (size_t i = 0; i < steps.size(); i++) {
		int a = 0, b = 0;
		sscanf(steps[i].c_str() + 1, "%d,%d", &a, &b);
		if (steps[i][0] == 'K') {
			FixtureEvent d = { t, 0, a, 0, 0, b }, u = { t + 120, 1, a, 0, 0, 0 };
			ev.push_back(d); ev.push_back(u);
		} else if (steps[i][0] == 'M') {
			FixtureEvent m = { t, 2, 0, a, b, 0 };
			ev.push_back(m);
		} else {
			bool left = steps[i][0] == 'C';
			FixtureEvent m = { t, 2, 0, a, b, 0 }, d = { t + 40, left ? 3 : 5, 0, a, b, 0 }, u = { t + 160, left ? 4 : 6, 0, a, b, 0 };
			ev.push_back(m); ev.push_back(d); ev.push_back(u);
		}
		t += 600;
	}
	fixtureScriptEvents(ev);

	Comet::GuiSaveLoadMenu menu(vm);
	menu.setAsSaveMenu(c.num("save") != 0);
	menu.setTitleMode(c.has("title") && c.num("title") != 0);
	int ret = menu.run();
	r.setNum("ret", ret);
	r.setNum("endstep", (int)((fixtureNow() - t0 - 300) / 600));

	Common::StringArray names = g_system->getSavefileManager()->listSavefiles("*");
	std::vector<std::string> sorted;
	for (size_t i = 0; i < names.size(); i++) sorted.push_back(names[i].c_str());
	for (size_t i = 0; i < sorted.size(); i++)
		for (size_t j = i + 1; j < sorted.size(); j++)
			if (sorted[j] < sorted[i]) std::swap(sorted[i], sorted[j]);
	std::string files;
	for (size_t i = 0; i < sorted.size(); i++) {
		Common::InSaveFile *in = g_system->getSavefileManager()->openForLoading(sorted[i].c_str());
		if (!in) continue;
		Comet::CometEngine::SaveHeader h;
		if (vm->readSaveHeader(in, false, h) == Comet::CometEngine::kRSHENoError) {
			if (!files.empty()) files += ";";
			const std::string &fn = sorted[i];
			files += fn.substr(fn.size() >= 3 ? fn.size() - 3 : 0) + ":" + h.description.c_str();
		}
		delete in;
	}
	r.set("files", files);
}

static struct Reg { Reg() { registerKind("saveui", kindSaveUi); } } reg;

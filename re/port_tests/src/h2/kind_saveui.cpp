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
#include "uiharness.h"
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
#include "engines/metaengine.h"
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
			if (strcmp(e->d_name, ".") && strcmp(e->d_name, "..")) unlink((dir + "/" + e->d_name).c_str());
		closedir(d);
	}
}
}

// steps (';' separated): K<keycode>,<ascii> one key press and release; C<x>,<y> move + left click; R<x>,<y> move + right click; M<x>,<y> move only.
static std::string readAll(const std::string &name) {
	std::string out;
	Common::InSaveFile *in = g_system->getSavefileManager()->openForLoading(name.c_str());
	if (!in) return out;
	byte buf[4096];
	uint32 n;
	while ((n = in->read(buf, sizeof buf)) > 0) out.append((const char *)buf, n);
	delete in;
	return out;
}

static unsigned char lastFrame[64000];
static void keepFrame(const unsigned char *px) { memcpy(lastFrame, px, 64000); }

static void kindSaveUi(const Case &c, Result &r) {
	std::string sandbox = c.str("sandbox") + "/" + c.str("id");
	mkdir(c.str("sandbox").c_str(), 0755);
	mkdir(sandbox.c_str(), 0755);
	rmTree(sandbox);
	fixtureStart(c.str("dir"));
	fixtureSaveDir(sandbox);
	Comet::CometEngine *vm = uiSetup(c);
	vm->_inventory._itemStatus[255] = 0;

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

	// the saved state changes after the files were made, so that saving a slot again can be told from leaving it alone
	vm->_inventory._itemStatus[255] = 7;
	std::vector<std::string> beforeNames;
	std::vector<std::string> beforeData;
	{
		Common::StringArray bn = g_system->getSavefileManager()->listSavefiles("*");
		for (size_t i = 0; i < bn.size(); i++) { beforeNames.push_back(bn[i].c_str()); beforeData.push_back(readAll(bn[i].c_str())); }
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

	if (!c.num("save")) fixtureSaveOpenLimit((int)pre.size());
	if (c.has("out")) fixtureFrameHook(keepFrame);       // the last picture the screen drew, for the demo images
	Comet::GuiSaveLoadMenu menu(vm);
	menu.setAsSaveMenu(c.num("save") != 0);
	menu.setTitleMode(c.has("title") && c.num("title") != 0);
	int ret = -1;
	try {
		ret = menu.run();
	} catch (const FixtureLoad &) {
		ret = 1;		// the screen accepted a slot; run() returns 1 after a load that succeeds
	} catch (const FixtureHang &) {
		r.setNum("hang", 1);
	}
	std::vector<std::string> loadReq = fixtureLoadRequests();
	fixtureSaveOpenLimit(1000000000);
	if (c.has("out")) {
		FILE *f = fopen(c.str("out").c_str(), "wb");
		fwrite(lastFrame, 1, 64000, f);
		fclose(f);
		byte *pal = vm->_res->loadRawFromPak("RES.PAK", 5);
		f = fopen((c.str("out") + ".pal").c_str(), "wb");
		fwrite(pal, 1, 768, f);
		fclose(f);
	}
	r.setNum("ret", ret);
	r.setNum("beeps", vm->_beepCount);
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
		ExtendedSavegameHeader h;
		if (MetaEngine::readSavegameHeader(in, &h)) {
			if (!files.empty()) files += ";";
			const std::string &fn = sorted[i];
			files += fn.substr(fn.size() >= 3 ? fn.size() - 3 : 0) + ":" + h.description.c_str();
		}
		delete in;
	}
	r.set("files", files);
	{
		std::vector<std::string> lr = loadReq;
		std::string ls;
		for (size_t i = 0; i < lr.size(); i++) { if (!ls.empty()) ls += ";"; ls += lr[i].substr(lr[i].size() >= 3 ? lr[i].size() - 3 : 0); }
		r.set("loaded", ls);
	}
	std::string touched;
	for (size_t i = 0; i < sorted.size(); i++) {
		std::string data = readAll(sorted[i]);
		bool same = false;
		for (size_t j = 0; j < beforeNames.size(); j++)
			if (beforeNames[j] == sorted[i] && beforeData[j] == data) same = true;
		if (!same) {
			if (!touched.empty()) touched += ";";
			touched += sorted[i].substr(sorted[i].size() >= 3 ? sorted[i].size() - 3 : 0);
		}
	}
	r.set("touched", touched);
}

static struct Reg { Reg() { registerKind("saveui", kindSaveUi); } } reg;

// kind=mainmenu : the REAL engine's main menu (GuiMainMenu::run, whole loop) driven by scripted keys and mouse, the three sub-screens replaced by stubs that
// log which one was entered and return scripted values. Observed: the order of sub-screens entered, the value run() returns, the selection kept afterwards.
// Original: the REAL routine 112a:1e9e in Unicorn with the same stubbed sub-screens (gen_mainmenu.py).
#include "uiharness.h"
#include <new>

namespace {
std::string order;
std::vector<int> retsS, retsL, retsT;
size_t posS, posL, posT;
int next(std::vector<int> &v, size_t &p) { return p < v.size() ? v[p++] : 0; }
std::vector<int> ints(const std::string &s) { std::vector<int> o; std::vector<std::string> p = uiSplit(s, ','); for (size_t i = 0; i < p.size(); i++) o.push_back(atoi(p[i].c_str())); return o; }
struct StubSave : Comet::GuiSaveLoadMenu {
	StubSave(Comet::CometEngine *vm) : Comet::GuiSaveLoadMenu(vm) {}
	int run() { order += "S"; return next(retsS, posS); }
};
struct StubLoad : Comet::GuiSaveLoadMenu {
	StubLoad(Comet::CometEngine *vm) : Comet::GuiSaveLoadMenu(vm) {}
	int run() { order += "L"; return next(retsL, posL); }
};
struct StubOptions : Comet::GuiOptionsMenu {
	StubOptions(Comet::CometEngine *vm) : Comet::GuiOptionsMenu(vm) {}
	int run() { order += "T"; return next(retsT, posT); }
};
}

static unsigned char lastFrame[64000];
static void keepFrame(const unsigned char *px) { memcpy(lastFrame, px, 64000); }

static void kindMainMenu(const Case &c, Result &r) {
	Comet::CometEngine *vm = uiSetup(c);
	vm->_gui = new Comet::Gui(vm);
	// Gui::run picks the page from its own members: a save page for kGuiSaveMenu and the same member for kGuiLoadMenu, so the two stubs are told apart by the mode flag
	struct Both : Comet::GuiSaveLoadMenu {
		Both(Comet::CometEngine *vm) : Comet::GuiSaveLoadMenu(vm) {}
		int run() { if (_asSaveMenu) { order += "S"; return next(retsS, posS); } order += "L"; return next(retsL, posL); }
	};
	delete vm->_gui->_guiSaveLoadMenu;
	vm->_gui->_guiSaveLoadMenu = new Both(vm);
	delete vm->_gui->_guiOptionsMenu;
	vm->_gui->_guiOptionsMenu = new StubOptions(vm);
	order.clear(); posS = posL = posT = 0;
	retsS = ints(c.has("retsS") ? c.str("retsS") : ""); retsL = ints(c.has("retsL") ? c.str("retsL") : ""); retsT = ints(c.has("retsT") ? c.str("retsT") : "");
	if (c.has("sel")) vm->_gui->_guiMainMenu->_mainMenuSelectedItem = c.num("sel");
	uiScript(c.str("steps"));
	int ret = -1, hang = 0;
	if (c.has("out")) fixtureFrameHook(keepFrame);       // the last picture the menu drew, for the demo images
	try { ret = vm->_gui->run(Comet::kGuiMainMenu); } catch (const FixtureHang &) { hang = 1; }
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
	r.setNum("hang", hang);
	r.set("order", order);
	r.setNum("sel", vm->_gui->_guiMainMenu->_mainMenuSelectedItem);
	// the value of the selection member right after construction (is it initialised?)
	alignas(16) static char raw[sizeof(Comet::GuiMainMenu)];
	memset(raw, 0xAA, sizeof raw);
	Comet::GuiMainMenu *fresh = new (raw) Comet::GuiMainMenu(vm);
	r.setNum("freshsel", fresh->_mainMenuSelectedItem);
}

static struct Reg { Reg() { registerKind("mainmenu", kindMainMenu); } } reg;

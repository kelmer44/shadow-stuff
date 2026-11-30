// kind=verbbar : the REAL engine's verb bar (Gui::run(kGuiCommandBar) -> handleCommandBar, whole loop) driven by scripted keys and mouse; inventory and main menu pages are
// stubs that log the entry and return scripted values; the map verb is not used. Observed: talk / get / look requests, order of pages entered, whether the item was
// marked 'to use', the selected verb kept. Original: the REAL routine 112a:2e01 in Unicorn (gen_verbbar.py).
#include "uiharness.h"

namespace {
std::string order;
std::vector<int> retsI, retsM;
size_t posI, posM;
int nextv(std::vector<int> &v, size_t &p) { return p < v.size() ? v[p++] : 0; }
std::vector<int> ints(const std::string &s) { std::vector<int> o; std::vector<std::string> p = uiSplit(s, ','); for (size_t i = 0; i < p.size(); i++) o.push_back(atoi(p[i].c_str())); return o; }
struct StubInv : Comet::GuiInventory {
	StubInv(Comet::CometEngine *vm) : Comet::GuiInventory(vm) {}
	int run() { order += "I"; return nextv(retsI, posI); }
};
struct StubMenu : Comet::GuiMainMenu {
	StubMenu(Comet::CometEngine *vm) : Comet::GuiMainMenu(vm) {}
	int run() { order += "M"; return nextv(retsM, posM); }
};
}

static void kindVerbBar(const Case &c, Result &r) {
	Comet::CometEngine *vm = uiSetup(c);
	vm->_gui = new Comet::Gui(vm);
	delete vm->_gui->_guiInventory;
	vm->_gui->_guiInventory = new StubInv(vm);
	delete vm->_gui->_guiMainMenu;
	vm->_gui->_guiMainMenu = new StubMenu(vm);
	order.clear(); posI = posM = 0;
	retsI = ints(c.has("retsI") ? c.str("retsI") : ""); retsM = ints(c.has("retsM") ? c.str("retsM") : "");
	vm->_gui->_guiCommandBar->_commandBarSelectedItem = c.num("sel");
	vm->_inventory._itemStatus[5] = 1;
	vm->_inventory._currentItem = 5;
	uiScript(c.str("steps"));
	int ret = -1, hang = 0;
	try { ret = vm->_gui->run(Comet::kGuiCommandBar); } catch (const FixtureHang &) { hang = 1; }
	r.setNum("ret", ret);
	r.setNum("hang", hang);
	r.set("order", order);
	r.setNum("talk", vm->_verbs.isTalkRequested());
	r.setNum("get", vm->_verbs.isGetRequested());
	r.setNum("look", vm->_verbs.isLookRequested());
	r.setNum("used", vm->_inventory._itemStatus[5] == 2);
	r.setNum("sel", vm->_gui->_guiCommandBar->_commandBarSelectedItem);
}

static struct Reg { Reg() { registerKind("verbbar", kindVerbBar); } } reg;

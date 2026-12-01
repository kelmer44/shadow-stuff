// kind=inventory : the REAL engine's inventory page (GuiInventory::run, whole loop) driven by scripted keys and mouse. Observed: the value run() returns, the item selected
// afterwards, the item statuses (1 = held, 2 = to be used). Original: the REAL routine 112a:2998 in Unicorn (gen_inventory.py).
#include "uiharness.h"
#include <set>

static void kindInventory(const Case &c, Result &r) {
	Comet::CometEngine *vm = uiSetup(c);
	vm->_gui = new Comet::Gui(vm);
	std::vector<std::string> items = uiSplit(c.has("items") ? c.str("items") : "", ',');
	for (size_t i = 0; i < items.size(); i++) vm->_inventory._itemStatus[atoi(items[i].c_str())] = 1;
	if (c.has("cur")) vm->_inventory._currentItem = c.num("cur");
	if (c.has("req")) vm->_inventory._itemIndex = c.num("req");
	uiScript(c.str("steps"), c.has("hold") ? c.num("hold") : 120);
	int ret = -1, hang = 0;
	try { ret = vm->_gui->run(Comet::kGuiInventory); } catch (const FixtureHang &) { hang = 1; }
	r.setNum("ret", ret);
	r.setNum("hang", hang);
	r.setNum("cur", vm->_inventory._currentItem);
	std::string st;
	for (int i = 0; i < 256; i++)
		if (vm->_inventory._itemStatus[i] != 0) {
			if (!st.empty()) st += ";";
			char b[32]; snprintf(b, sizeof b, "%d:%d", i, vm->_inventory._itemStatus[i]);
			st += b;
		}
	r.set("itemstat", st);
}

static struct Reg { Reg() { registerKind("inventory", kindInventory); } } reg;

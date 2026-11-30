// kind=maploop : the REAL engine's CD town map (GuiTownMap::run, whole loop) driven by scripted keys and mouse. Observed: whether a place was chosen and the module / scene it
// leads to, and where the cursor ended. Original: the REAL routine 112a:32e2 (gen_maploop.py).
#include "uiharness.h"
#include "common/array.h"

static void kindMapLoop(const Case &c, Result &r) {
	Comet::CometEngine *vm = uiSetup(c);
	vm->_gui = new Comet::Gui(vm);
	std::vector<std::string> vars = uiSplit(c.str("vars"), ',');       // script variables 0.. as "i=value" pairs separated by ','
	for (size_t i = 0; i < vars.size(); i++) {
		int idx = 0, val = 0;
		sscanf(vars[i].c_str(), "%d=%d", &idx, &val);
		vm->_scriptVars[idx] = (int16)val;
	}
	vm->_sceneNumber = c.num("scene");
	vm->_moduleNumber = 0x7777;
	uiScript(c.str("steps"), 16, 1500);
	int ret = -1, hang = 0;
	try { ret = vm->_gui->run(Comet::kGuiTownMap); } catch (const FixtureHang &) { hang = 1; }
	r.setNum("ret", ret);
	r.setNum("hang", hang);
	r.setNum("chosen", vm->_moduleNumber != 0x7777);
	r.setNum("module", vm->_moduleNumber);
	r.setNum("scene", vm->_sceneNumber);
	r.setNum("px", vm->_input->getMouseX());
	r.setNum("py", vm->_input->getMouseY());
}

static struct Reg { Reg() { registerKind("maploop", kindMapLoop); } } reg;

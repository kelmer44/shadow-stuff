// kind=journal : the REAL engine's journal / diary page loop (GuiJournal::handleReadBook) driven by scripted keys and mouse. Observed: the value run() returns, the pointer
// where it ended (arrow keys move it), and whether the page voice was started (the NAR loader marks _currSoundResourceIndex). Original: the REAL routine 112a:24bd (gen_journal.py).
#include "uiharness.h"

static void kindJournal(const Case &c, Result &r) {
	Comet::CometEngine *vm = uiSetup(c);
	vm->_gui = new Comet::Gui(vm);
	vm->_scriptVars[1] = c.num("pages");
	vm->_talkText->setTalkieMode(c.num("voice"));
	vm->_currSoundResourceIndex = 99;
	uiScript(c.str("steps"), 120, 2500);
	int ret = -1, hang = 0;
	try { ret = vm->_gui->run(Comet::kGuiJournal); } catch (const FixtureHang &) { hang = 1; }
	r.setNum("ret", ret);
	r.setNum("hang", hang);
	r.setNum("px", vm->_input->getMouseX());
	r.setNum("py", vm->_input->getMouseY());
	r.setNum("voiced", vm->_currSoundResourceIndex == -1);
}

static struct Reg { Reg() { registerKind("journal", kindJournal); } } reg;

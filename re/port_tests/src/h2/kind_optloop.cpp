// kind=optloop : the REAL engine's CD options screen (GuiOptionsMenu::run, whole loop) driven by scripted keys and mouse. Observed: the value run() returns, and what the
// screen left behind: music / sample volume steps (ConfMan / 17), game speed, language index, voice mode, the row kept. Original: the REAL routine 112a:17d6 (gen_optloop.py).
#include "uiharness.h"
#include "audio/mixer.h"

static void kindOptLoop(const Case &c, Result &r) {
	Comet::CometEngine *vm = uiSetup(c);
	vm->_gui = new Comet::Gui(vm);
	ConfMan.setInt("music_volume", c.num("music") * 17);
	ConfMan.setInt("sfx_volume", c.num("sample") * 17);
	ConfMan.setInt("game_speed", c.num("speed"));
	ConfMan.setInt("text_speed", c.num("text"));
	vm->_talkText->setTalkieMode(c.num("voice"));
	vm->_gui->_guiOptionsMenu->_optionsMenuSelectedItem = c.num("sel");
	uiScript(c.str("steps"), c.has("hold") ? c.num("hold") : 120);
	int ret = -1, hang = 0;
	try { ret = vm->_gui->run(Comet::kGuiOptionsMenu); } catch (const FixtureHang &) { hang = 1; }
	r.setNum("ret", ret);
	r.setNum("hang", hang);
	r.setNum("music", ConfMan.getInt("music_volume") / 17);
	r.setNum("sample", ConfMan.getInt("sfx_volume") / 17);
	r.setNum("speed", ConfMan.getInt("game_speed"));
	r.setNum("lang", Comet::GuiOptionsMenu::languageIndexOf(vm->getLanguage()));
	r.setNum("voice", vm->_talkText->getTalkieMode());
	r.setNum("sel", vm->_gui->_guiOptionsMenu->_optionsMenuSelectedItem);
}

static struct Reg { Reg() { registerKind("optloop", kindOptLoop); } } reg;

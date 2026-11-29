// kind=text : every string of one table of a language file (S.CC4 ...) as the REAL engine's TextReader / CC4 loader gives it, hashed.
#include <stdlib.h>
#include <string>
#include <vector>
#include <stdexcept>
#include <stdio.h>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/resourcemgr.h"

static void kindText(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	Comet::CometEngine *vm = fixtureEngine(c.num("floppy") != 0, "S");
	vm->_res = new Comet::ResourceManager();
	vm->_textReader = new Comet::TextReader(vm);
	vm->_textReader->setTextFilename(c.str("file").c_str());
	const std::string lens = c.str("lens");
	std::vector<uint8_t> all;
	size_t i = 0;
	unsigned idx = 0;
	while (i < lens.size()) {
		size_t j = lens.find(',', i);
		if (j == std::string::npos) j = lens.size();
		int len = atoi(lens.substr(i, j - i).c_str());
		const uint8_t *s = vm->_textReader->getString((uint)c.num("table"), idx++);
		all.insert(all.end(), s, s + len);
		i = j + 1;
	}
	r.set("fnv", hex64(fnv1a64(all.empty() ? NULL : &all[0], all.size())));
	r.setNum("count", idx);
}

static struct Reg { Reg() { registerKind("text", kindText); } } reg;

// kind=narstream : the REAL engine's load of one spoken-text entry (NarResourceLoader + SoundResource::makeAudioStream): the samples it would play, counted and hashed.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdlib.h>
#include <string.h>
#include <string>
#include <vector>
#include "harness.h"
#include "fixture.h"
#include "comet/comet.h"
#include "comet/resource.h"
#include "comet/resourcemgr.h"
#include "audio/audiostream.h"

static void kindNarStream(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));
	fixtureEngine(false, "E");
	Comet::ResourceManager res;
	Comet::SoundResource sound;
	res.loadFromNar(&sound, c.str("file").c_str(), (int)c.num("index"));
	Audio::SeekableAudioStream *stream = sound.makeAudioStream();
	if (!stream) {
		r.setNum("null", 1);
		r.setNum("samples", 0);
		r.set("hash", "0");
		return;
	}
	r.setNum("null", 0);
	r.setNum("rate", (int)stream->getRate());
	r.setNum("stereo", stream->isStereo() ? 1 : 0);
	std::vector<int16> buf(8192);
	uint64_t h = 1469598103934665603ULL;
	long total = 0;
	for (;;) {
		int n = stream->readBuffer(&buf[0], (int)buf.size());
		if (n <= 0) break;
		for (int i = 0; i < n; i++) {
			uint16 v = (uint16)buf[i];
			h ^= v & 255; h *= 1099511628211ULL;
			h ^= v >> 8; h *= 1099511628211ULL;
		}
		total += n;
	}
	r.setNum("samples", (int)total);
	r.set("hash", hex64(h));
	delete stream;
}

static struct Reg { Reg() { registerKind("narstream", kindNarStream); } } reg;

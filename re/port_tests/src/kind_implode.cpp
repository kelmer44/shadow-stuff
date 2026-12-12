// kind=implode : run the engine's DecompressImplode::decompress on one PAK entry.
// Mirrors what PakResourceLoader::load does: the engine hands decompress() the open file (so the stream does not stop
// at the end of the entry but continues into the next one), the entry's flags byte, the unpacked size and a buffer of
// exactly that size. We give it a bigger buffer filled with a marker so that writes past the end are seen.
#include "harness.h"
#include "common/stream.h"
#include "common/memstream.h"
#include "comet/unpack.h"
#include <string.h>
#include <stdexcept>

static void kindImplode(const Case &c, Result &r) {
	std::vector<uint8_t> &pak = fileBytes(c.str("pak"));
	size_t dataOff = c.num("data_off"), usize = c.num("usize");
	int flags = c.num("flags");
	if (dataOff > pak.size()) throw std::runtime_error("data_off beyond file");

	const size_t guard = 65536;
	std::vector<uint8_t> dest(usize + guard, 0xA5);
	Common::MemoryReadStream src(&pak[dataOff], pak.size() - dataOff);   // like the open Common::File: runs on past the entry

	Comet::DecompressImplode *dec = new Comet::DecompressImplode();
	dec->decompress(&src, flags, (int)usize, &dest[0]);
	delete dec;

	size_t overrun = 0;
	for (size_t i = usize; i < dest.size(); i++) if (dest[i] != 0xA5) overrun++;
	r.setNum("len", usize);
	r.set("fnv", hex64(fnv1a64(&dest[0], usize)));
	r.setNum("consumed", src.pos());
	r.setNum("overrun", overrun);

	if (c.has("exp_file")) {
		std::vector<uint8_t> &exp = fileBytes(c.str("exp_file"));
		size_t eo = c.num("exp_off"), el = c.num("exp_len");
		if (eo + el > exp.size()) throw std::runtime_error("expected range beyond blob");
		long long first = -1, ndiff = 0;
		for (size_t i = 0; i < el && i < usize; i++)
			if (dest[i] != exp[eo + i]) { ndiff++; if (first < 0) first = i; }
		r.setNum("ndiff", ndiff);
		r.setNum("firstdiff", first);
	}
}

static struct Reg { Reg() { registerKind("implode", kindImplode); } } reg;

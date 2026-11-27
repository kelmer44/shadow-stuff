// kind=pak : run the engine's PakResourceLoader::load (resourcemgr.cpp, unchanged) on one entry of a PAK file and compare the bytes it returns.
// The engine opens its files through ScummVM's SearchMan; here a tiny archive serves the files of one directory straight from disk
// (case-insensitive name), so no filesystem layer of ScummVM (g_system) is needed.
// the harness itself reads plain files with libc; ScummVM's forbidden.h would refuse that, so the standard headers come first
#include <stdio.h>
#include <stdlib.h>
#include <strings.h>
#include <dirent.h>
#include <string>
#include <stdexcept>
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "harness.h"
#include "common/archive.h"
#include "common/file.h"
#include "common/memstream.h"
#include "common/system.h"
#include "comet/resourcemgr.h"
namespace {

class DirArchive : public Common::Archive {
public:
	explicit DirArchive(const std::string &dir) : _dir(dir) {}
	bool hasFile(const Common::Path &path) const override { return !find(path).empty(); }
	int listMembers(Common::ArchiveMemberList &) const override { return 0; }
	const Common::ArchiveMemberPtr getMember(const Common::Path &) const override { return Common::ArchiveMemberPtr(); }
	Common::SeekableReadStream *createReadStreamForMember(const Common::Path &path) const override {
		std::string real = find(path);
		if (real.empty()) return nullptr;
		FILE *f = fopen(real.c_str(), "rb");
		if (!f) return nullptr;
		fseek(f, 0, SEEK_END);
		long n = ftell(f);
		fseek(f, 0, SEEK_SET);
		byte *buf = (byte *)malloc(n ? n : 1);
		if (fread(buf, 1, n, f) != (size_t)n) { fclose(f); free(buf); return nullptr; }
		fclose(f);
		return new Common::MemoryReadStream(buf, n, DisposeAfterUse::YES);
	}
private:
	std::string find(const Common::Path &path) const {
		std::string want = path.toString().c_str();
		DIR *d = opendir(_dir.c_str());
		if (!d) return "";
		std::string hit;
		while (struct dirent *e = readdir(d))
			if (strcasecmp(e->d_name, want.c_str()) == 0) { hit = _dir + "/" + e->d_name; break; }
		closedir(d);
		return hit;
	}
	std::string _dir;
};

}

static void kindPak(const Case &c, Result &r) {
	SearchMan.add("harness", new DirArchive(c.str("dir")), 0, true);
	Comet::PakResourceLoader loader;
	uint32 size = 0;
	std::string name = c.str("pak");
	byte *data = loader.load(name.c_str(), (int)c.num("index"), size);
	r.setNum("len", size);
	r.set("fnv", hex64(data ? fnv1a64(data, size) : 0));
	free(data);
}

static struct Reg { Reg() { registerKind("pak", kindPak); } } reg;

// kind=musicwav : a listening aid. Replays the chip writes dumped by kind=music into ScummVM's own OPL emulator (MAME, the one the engine uses), one music tick of the
// original (60.0011 Hz) at a time, and writes a mono 16-bit WAV file. Compiled WITHOUT the renaming of kind_music.cpp, so these are the real emulator calls.
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include <stdint.h>
#include <stdio.h>
#include <string>
#include <vector>
#include "harness.h"
#include "fixture.h"
#include "audio/softsynth/opl/mame.h"

static void kindMusicWav(const Case &c, Result &r) {
	fixtureStart(c.str("dir"));	// the emulator takes its noise source from the system
	const int rate = 44100;
	FILE *in = fopen(c.str("dump").c_str(), "r");
	OPL::MAME::FM_OPL *opl = OPL::MAME::makeAdLibOPL(rate);
	std::vector<int16> pcm;
	double due = 0;
	int tick, reg, val, now = 0;
	while (in && fscanf(in, "%d %d %d", &tick, &reg, &val) == 3) {
		for (; now < tick; now++) {
			due += rate / 60.0011;
			const int n = (int)due - (int)pcm.size();
			pcm.resize(pcm.size() + n);
			OPL::MAME::YM3812UpdateOne(opl, &pcm[pcm.size() - n], n);
		}
		OPL::MAME::OPLWriteReg(opl, reg, val);
	}
	if (in)
		fclose(in);
	OPL::MAME::OPLDestroy(opl);
	FILE *out = fopen(c.str("out").c_str(), "wb");
	const uint32_t bytes = pcm.size() * 2;
	const uint32_t head[11] = { 0x46464952, bytes + 36, 0x45564157, 0x20746d66, 16, 0x00010001, (uint32_t)rate, (uint32_t)rate * 2, 0x00100002, 0x61746164, bytes };
	fwrite(head, 4, 11, out);
	fwrite(pcm.data(), 2, pcm.size(), out);
	fclose(out);
	r.setNum("samples", (long)pcm.size());
}

static struct Reg { Reg() { registerKind("musicwav", kindMusicWav); } } reg;

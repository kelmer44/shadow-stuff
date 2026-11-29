// kind=pace : the timing arithmetic of the engine (comet/pacing.h, unchanged, header only).
//   sub=wait     (floppy, speed) -> milliseconds of one pacing wait (a cut-scene frame)
//   sub=tick     (floppy, speed) -> milliseconds of one game tick (the CD passes the wait twice, the floppy once)
//   sub=default  floppy flag -> the version's default game speed
//   sub=retrace  (now, base) -> the time of the first retrace after `now`
//   sub=music    (output rate, tick count) -> output samples used by that many song ticks
#include "harness.h"
#include "comet/pacing.h"
#include <stdexcept>

static void kindPace(const Case &c, Result &r) {
	std::string sub = c.str("sub");
	if (sub == "wait") {
		r.setNum("ms", Comet::pacingWaitMillis(c.num("floppy") != 0, (int)c.num("speed")));
	} else if (sub == "tick") {
		r.setNum("ms", Comet::pacingTickMillis(c.num("floppy") != 0, (int)c.num("speed")));
	} else if (sub == "default") {
		r.setNum("speed", Comet::pacingDefaultGameSpeed(c.num("floppy") != 0));
	} else if (sub == "retrace") {
		r.setNum("next", Comet::pacingNextRetraceMillis((uint32)c.num("now"), (uint32)c.num("base")));
	} else if (sub == "music") {
		// call the helper `ticks` times like the mixer callback does, with the carry kept between calls
		uint32 rate = (uint32)c.num("rate"), carry = 0;
		long long ticks = c.num("ticks"), samples = 0;
		for (long long i = 0; i < ticks; i++)
			samples += Comet::pacingMusicTickSamples(rate, carry);
		r.setNum("samples", samples);
		r.setNum("carry", carry);
	} else {
		throw std::runtime_error("unknown sub " + sub);
	}
}

static struct Reg { Reg() { registerKind("pace", kindPace); } } reg;

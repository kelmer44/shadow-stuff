// What the engine files need from ScummVM's "system" layer, reduced to nothing:
//  - g_system is the global OSystem pointer; it stays null (libcommon's error()/warning() check it before using it).
//  - an error handler makes the engine's error() calls throw, so the runner can report "the engine called error()"
//    as one case's result instead of exiting the whole process (error() itself is the real libcommon one).
#include <stdexcept>
#include <string>
#include "common/textconsole.h"   // after the std headers: ScummVM's forbidden.h breaks them otherwise

class OSystem;
OSystem *g_system = 0;

static bool throwOnError(const char *msg) {
	throw std::runtime_error(std::string("engine error(): ") + msg);
}

void installErrorHandler() { Common::setErrorHandler(throwOnError); }

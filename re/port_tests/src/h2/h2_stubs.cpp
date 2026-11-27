// H2 has a real OSystem (g_system comes from ScummVM), so unlike H1 nothing is faked here except the error handler: the engine's error()
// calls must end the CASE, not the process (the CometEngine constructor installs ScummVM's own handler, so kinds call this again after it).
#include <stdexcept>
#include <string>
#include "common/textconsole.h"   // after the std headers: ScummVM's forbidden.h breaks them otherwise
#include "base/version.h"
#include "engines/metaengine.h"
#include "audio/musicplugin.h"
#include "graphics/scalerplugin.h"

// Things the engine code never uses in a test but that ScummVM's libraries refer to (plugin managers, version strings).
// Their functions stay unresolved at link time (the H2 link allows that, nothing calls them); these are DATA, which must exist.
const char gScummVMVersion[] = "port_h2";
const char gScummVMBuildDate[] = "0000-00-00";
const char gScummVMCompiler[] = "clang";
const char gScummVMFullVersion[] = "ScummVM port_h2 harness";
const char gScummVMFeatures[] = "";
namespace Common {
template<> EngineManager *Singleton<EngineManager>::_singleton = nullptr;
template<> MusicManager *Singleton<MusicManager>::_singleton = nullptr;
template<> ScalerManager *Singleton<ScalerManager>::_singleton = nullptr;
}

static bool throwOnError(const char *msg) {
	throw std::runtime_error(std::string("engine error(): ") + msg);
}

void installErrorHandler() { Common::setErrorHandler(throwOnError); }

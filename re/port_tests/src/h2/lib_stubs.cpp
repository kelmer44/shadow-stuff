// Stand-ins for libraries that ScummVM's own GUI, image and network code refer to (FreeType, libpng, libjpeg, fribidi, SDL_net,
// RetroWave) and for the plugin managers. The H2 tests never use a font, an image file, a socket or a plugin; the dynamic loader
// only needs an address for every function a table mentions, so a call aborts the case loudly. Generated from the linker's list of
// missing symbols; the C++ ones are written by hand below.
#define FORBIDDEN_SYMBOL_ALLOW_ALL   // abort() is forbidden in ScummVM headers
#include <stdlib.h>
extern "C" {
void FT_Bitmap_Embolden() { abort(); }
void FT_Done_Face() { abort(); }
void FT_Done_FreeType() { abort(); }
void FT_Face_Properties() { abort(); }
void FT_Get_Char_Index() { abort(); }
void FT_Get_Kerning() { abort(); }
void FT_Get_Sfnt_Name() { abort(); }
void FT_Get_Sfnt_Name_Count() { abort(); }
void FT_Get_Sfnt_Table() { abort(); }
void FT_GlyphSlot_Own_Bitmap() { abort(); }
void FT_Init_FreeType() { abort(); }
void FT_Load_Glyph() { abort(); }
void FT_Load_Sfnt_Table() { abort(); }
void FT_Open_Face() { abort(); }
void FT_Render_Glyph() { abort(); }
void FT_Set_Char_Size() { abort(); }
void FT_Set_Transform() { abort(); }
void SDLNet_AddSocket() { abort(); }
void SDLNet_AllocSocketSet() { abort(); }
void SDLNet_CheckSockets() { abort(); }
void SDLNet_DelSocket() { abort(); }
void SDLNet_FreeSocketSet() { abort(); }
void SDLNet_GetError() { abort(); }
void SDLNet_ResolveHost() { abort(); }
void SDLNet_ResolveIP() { abort(); }
void SDLNet_TCP_Accept() { abort(); }
void SDLNet_TCP_Close() { abort(); }
void SDLNet_TCP_Open() { abort(); }
void SDLNet_TCP_Recv() { abort(); }
void SDLNet_TCP_Send() { abort(); }
void fribidi_log2vis() { abort(); }
void jpeg_CreateDecompress() { abort(); }
void jpeg_destroy_decompress() { abort(); }
void jpeg_finish_decompress() { abort(); }
void jpeg_read_header() { abort(); }
void jpeg_read_scanlines() { abort(); }
void jpeg_resync_to_restart() { abort(); }
void jpeg_start_decompress() { abort(); }
void jpeg_std_error() { abort(); }
void png_create_info_struct() { abort(); }
void png_create_read_struct() { abort(); }
void png_create_write_struct() { abort(); }
void png_destroy_read_struct() { abort(); }
void png_destroy_write_struct() { abort(); }
void png_get_IHDR() { abort(); }
void png_get_PLTE() { abort(); }
void png_get_io_ptr() { abort(); }
void png_get_tRNS() { abort(); }
void png_get_valid() { abort(); }
void png_read_end() { abort(); }
void png_read_image() { abort(); }
void png_read_info() { abort(); }
void png_read_row() { abort(); }
void png_read_update_info() { abort(); }
void png_set_IHDR() { abort(); }
void png_set_PLTE() { abort(); }
void png_set_crc_action() { abort(); }
void png_set_error_fn() { abort(); }
void png_set_expand() { abort(); }
void png_set_gray_to_rgb() { abort(); }
void png_set_interlace_handling() { abort(); }
void png_set_packing() { abort(); }
void png_set_read_fn() { abort(); }
void png_set_rows() { abort(); }
void png_set_sig_bytes() { abort(); }
void png_set_strip_16() { abort(); }
void png_set_write_fn() { abort(); }
void png_write_png() { abort(); }
void retrowave_deinit() { abort(); }
void retrowave_deinit_posix_serialport() { abort(); }
void retrowave_flush() { abort(); }
void retrowave_init_posix_serialport() { abort(); }
void retrowave_io_init() { abort(); }
void retrowave_opl3_emit_port0() { abort(); }
void retrowave_opl3_emit_port1() { abort(); }
void retrowave_opl3_queue_port0() { abort(); }
void retrowave_opl3_queue_port1() { abort(); }
void retrowave_opl3_reset() { abort(); }
void scummvm_main() { abort(); }
}

#include "base/plugins.h"
#include "engines/metaengine.h"
#include "audio/musicplugin.h"
#include "graphics/scalerplugin.h"

PluginType Plugin::getType() const { abort(); }
const char *Plugin::getName() const { abort(); }
PluginManager &PluginManager::instance() { abort(); }
const Plugin *PluginManager::findEnginePlugin(const Common::String &) { abort(); }
DetectionResults EngineManager::detectGames(const Common::FSList &, uint32, bool) { abort(); }
const Plugin *EngineManager::findDetectionPlugin(const Common::String &) const { abort(); }
const PluginList &EngineManager::getPlugins(const PluginType) const { abort(); }
QualifiedGameDescriptor EngineManager::findTarget(const Common::String &) const { abort(); }
Common::String EngineManager::createTargetForGame(const DetectedGame &) { abort(); }
void EngineManager::upgradeTargetIfNecessary(const Common::String &) const { abort(); }
const PluginList &MusicManager::getPlugins() const { abort(); }
const PluginList &ScalerManager::getPlugins() const { abort(); }


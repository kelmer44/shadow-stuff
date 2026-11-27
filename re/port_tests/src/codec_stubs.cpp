// Stand-ins for the audio codec libraries (vorbis, FLAC, mad, faad) that ScummVM's libaudio.a refers to.
// The harness never plays or decodes audio, but resource.cpp makes a VOC stream, which links the whole audio library, and the
// codecs in /usr/local/lib cannot be loaded here (system policy). Nothing here is ever called: a call aborts the case.
#include <stdlib.h>
extern "C" {
void FLAC__stream_decoder_delete() { abort(); }
void FLAC__stream_decoder_finish() { abort(); }
void FLAC__stream_decoder_get_state() { abort(); }
void FLAC__stream_decoder_init_stream() { abort(); }
void FLAC__stream_decoder_new() { abort(); }
void FLAC__stream_decoder_process_single() { abort(); }
void FLAC__stream_decoder_process_until_end_of_metadata() { abort(); }
void FLAC__stream_decoder_seek_absolute() { abort(); }
void NeAACDecClose() { abort(); }
void NeAACDecDecode() { abort(); }
void NeAACDecGetCurrentConfiguration() { abort(); }
void NeAACDecGetErrorMessage() { abort(); }
void NeAACDecInit2() { abort(); }
void NeAACDecOpen() { abort(); }
void NeAACDecSetConfiguration() { abort(); }
void mad_frame_decode() { abort(); }
void mad_frame_finish() { abort(); }
void mad_frame_init() { abort(); }
void mad_header_decode() { abort(); }
void mad_stream_buffer() { abort(); }
void mad_stream_errorstr() { abort(); }
void mad_stream_finish() { abort(); }
void mad_stream_init() { abort(); }
void mad_synth_frame() { abort(); }
void mad_synth_init() { abort(); }
void mad_timer_add() { abort(); }
void mad_timer_compare() { abort(); }
void mad_timer_count() { abort(); }
void mad_timer_set() { abort(); }
char mad_timer_zero[32];        // data symbol (a struct), only its address is taken
void ov_clear() { abort(); }
void ov_info() { abort(); }
void ov_open_callbacks() { abort(); }
void ov_pcm_seek() { abort(); }
void ov_read() { abort(); }
void ov_time_total() { abort(); }
}

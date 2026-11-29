// Logs the time (ms, monotonic) whenever the picture sent to an SDL texture changes. Interposed with DYLD_INSERT_LIBRARIES.
#include <SDL2/SDL.h>
#include <stdio.h>
#include <stdint.h>
#include <time.h>
static FILE *out; static uint64_t last; static int w0;
static int my_UpdateTexture(SDL_Texture *t, const SDL_Rect *r, const void *pixels, int pitch) {
	int w, h; Uint32 f; int a;
	if (!r && SDL_QueryTexture(t, &f, &a, &w, &h) == 0 && w >= 320 && h >= 200) {
		const uint8_t *p = pixels; uint64_t x = 1469598103934665603ULL; size_t n = (size_t)pitch * h;
		for (size_t i = 0; i < n; i += 4) { x ^= *(const uint32_t *)(p + i); x *= 1099511628211ULL; }
		if (x != last) {
			struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
			if (!out) out = fopen(getenv("FRAMETAP_OUT"), "w");
			fprintf(out, "%.3f %dx%d\n", ts.tv_sec * 1000.0 + ts.tv_nsec / 1e6, w, h); fflush(out); last = x;
		}
	}
	return SDL_UpdateTexture(t, r, pixels, pitch);
}
__attribute__((used)) static struct { const void *n, *o; } interposers[] __attribute__((section("__DATA,__interpose"))) = {
	{ (const void *)my_UpdateTexture, (const void *)SDL_UpdateTexture } };

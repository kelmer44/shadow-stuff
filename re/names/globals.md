# Data-segment (DS=27c4) names, all `inferred` from usage unless marked (file/offset = DS:offset)

| DS offset | what | evidence |
|---|---|---|
| 422A/422C | far pointer to the file-name string "RES.PAK" (string at 42AE) | initial value read from the file |
| 4232/4234 | far pointer to "D00.PAK" template (string at 42BE; digits are patched at run time) | initial value |
| 423E/4240 | far pointer to "MUS.PAK" (42D4) | initial value |
| 42A0.. | string table: `RES.PAK, A00.PAK, D00.PAK, R00.CC4, T.CC4, MUS.PAK, D00.NAR...` (`T` = language letter E/D/I/S/T) | bytes |
| 4620, 5A32 | `.PAK` default extension (two copies, one per loader) | bytes |
| 59F8/59FA | far pointer to the "insert disc" handler (set to 1dbc:0490 by 1062:05ef) | write sites |
| 59FE | last DOS error from file open | 2315:0031 |
| 4D3E | first CD-ROM drive letter (MSCDEX) | 2216:006f |
| 5E6C CTU.PFN, 5E96 BULLE.VA2, 609E MARCHE0.VA2, 5DAA OBJECTS.VA2, 5E76 CTU.PAL, 5D9A FLASHBAK.PAL, 5D9E CDINTRO.PAL, 5D92 PALI0.PAL, 00B0 CURSOR.VA2, 5DB4 ICONE.VA2 (temp) | far pointers to the resident resources | 1062:05ef |
| 5D96 | far pointer to a 768-byte palette copy | 1062:05ef |
| 5E14 / 5E16 / 5E18 / 5E7E | EMS present flag / handle / free pages / page-frame segment | 1062:05ef |
| 2DF2 / 2DF8 | current chapter ("module") / scene (guess) | main loop |
| 5A06 / 5A0C | last key scancode / mouse button bits (guess) | main loop |
| 3D60 | first-loop done flag | main |
| 5DEA / 5DEC | puzzle: selected column / row (0..5) | 14ce:0524 |
| 5DEE / 5DF0 | puzzle: clamped mouse x / y | 14ce:0524 |
| 5DF2/5DF4 | far pointer to the puzzle sprite (A07.PAK #24) | 14ce:0524 |
| 0A34 / 09EC | puzzle board (live) / initial board, 6x6 words, element (x,y) at +x*12+y*2 | 14ce:044a, 0295, 0072 |
| 0A7C | puzzle hotspot table, 21 x (x1,y1,x2,y2,id) | 14ce:0524 |
| 5A14 / 5A16 | mouse x / y | 14ce:0524 (guess) |
| 5A0C | mouse buttons: bit 0 right, bit 1 left (acts like Esc / Enter in the puzzle) | 14ce:0524 |
| 5A04 | direction key bits: 1 up, 2 down, 4 left, 8 right | 14ce:0524 |
| 2E10 | sound enabled flag (guess: slide sound plays when non-zero) | 14ce:0524 |
| 420C | current sample id (set to 0x4B in the puzzle) | 14ce:0524 |
| 59F0/59F2 | far pointer to the work screen (64,000 bytes) | 2546:0109, 00F9 |
| 59F4/59F6 | far pointer to video memory | 2546:0109 |
| 5A22/5A24, 5A26/5A28 | pre-flip and post-flip hook far pointers (default: a retf; the software cursor installs its own) | 2546:0006, 2282:04ED |
| 5A1E | frame counter (incremented at each flip) | 2546:0109 |
| 0000.. (200 words) | row offset table, word[y] = y*320 | 2546:0006 |
| 0192 / 0194 / 0196 / 0198 | clip window: y1 / y2 / x1 / x2 (initial 0 / 199 / 0 / 319) | 2546:0006, 247b:01B0/01C3 |
| 4B34 | sine table used by the rotated draw (cos = index + 0x40) | 207c:059f |
| 5A2E/5A30, 5A12, 5A20 | far pointer read from interrupt vector 0x97 (sound driver? guess), derived flags | 2546:0006 |
| 466E / 47FE | polygon vertex buffers (ping-pong); 498E and the free buffer = the two per-scanline edge tables | 1fc3:000a |
| 4666 / 4668 | pointers to the current / spare vertex buffer; 466A / 466C = current / other edge table | 1fc3:000a |
| 4B1E..4B26 | polygon counters: 4B20 loop count, 4B22 vertex count after a clip, 4B24 clipped flag, 4B26 max x | 1fc3:000a |
| CS:000C (segment 250a) | current draw colour for plot_pixel | 250a:00c2 |

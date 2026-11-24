# Video, frame flip and screen copy (read 24 Nov 2026; real-mode, VGA mode 13h, 320x200, 64,000 bytes)

| addr | name | status | what |
|---|---|---|---|
| 2546:0006 | `inferred_video_init` | understood (sound-driver part partly read) | saves the video mode (INT 10h AH=0Fh into CS:[4]); default pre/post hooks DS:5A22/5A26 = a `retf`; installs INT 24h (critical error) handler 2546:00B7; reads the far pointer at interrupt vector 0x97 (`ES:[0x25C]`) into DS:5A2E and derives flags DS:5A12 from its fields +0xA and +0x16 (0xFFFF = absent) and DS:5A20 from +9: looks like detection of the sound driver TSR (**guess**, not read further); **sets mode 13h**; sets the clip window SS:[0x192..0x198] = y 0..199, x 0..319; builds a 200-word table of row offsets `y*320` at DS:0000 |
| 2546:00cf | `inferred_video_restore_mode` | understood | INT 10h AH=0 with the saved mode (leaves graphics) |
| 2546:00e0 | `inferred_wait_vretrace` | understood | waits for the **start of vertical retrace**: port 0x3DA bit 3; if already in retrace, waits until it ends, then waits until it begins again |
| 2546:0109 | `inferred_present_frame` | understood | **the frame flip**: far-call pre-hook `[DS:5A22]`; wait for retrace; copy the entire work screen (`DS:59F0` far pointer, 0x7D00 words) to video memory (`DS:59F4`) with one `REP MOVSW`; post-hook `[DS:5A26]`; `INC DS:5A1E` (frame counter). No dirty rectangles. |
| 2546:00f9 | `inferred_clear_work_screen` | understood | zeroes the 64,000-byte work screen at DS:59F0 |
| 24cb:000e | `inferred_copy_screen` | understood | `(src far, dst far)`: copies 64,000 bytes |
| 2699:000f | `inferred_memmove_far` | understood | `(src far, dst far, count)`: overlap-safe copy (compares the pointers with 1000:03F0 and copies backwards if needed) |
| 2282:04ed | `inferred_cursor_install_hooks` | understood | software mouse cursor: sets the pre-flip hook DS:5A22 = 2282:0530 and the post-flip hook DS:5A26 = 2282:0543, clears cursor state, calls 236a:0158 with 2282:06E7 (**unread**) |
| 2282:0485 | `inferred_cursor_show_hide` | understood | `(a, b)`: if `b == 0` activate the cursor at the current mouse position (DS:5A14/5A16); if `b != 0` hide it (erase via 2282:0650 if drawn). Wrapped by 1062:01A1 (only when DS:5DA8 == 1 and DS:5DA6 bit 0) |

**Pacing:** every flip waits for the next vertical retrace, so a game loop that flips once per iteration runs at the display refresh (about 70 Hz in mode 13h). The puzzle slide (12 flips) therefore takes about 0.17 s.
**Evidence:** assembly reading only (port 0x3DA and INT 10h cannot be exercised in my harness). **Not done:** the hook bodies 2282:0530, 2282:0543, 2282:0650, 236a:0158, the INT 24h handler, the sound-driver structure at vector 0x97, `1062:01A1` details; not observed in DOSBox-X.

# Frame pacing, the timer interrupt and the key-repeat delay (Step 32, 26 Nov 2026)

REAL code in Unicorn vs models (`tools/emu_pace.py`, results `re/emu_pace_result.txt`; whole data segment, code-segment state, call and port log, number of loop polls).
- **`168f:0000`**: `q = 35 / (DS:2E12 + 8)` (unsigned integer division); wait while `q > *DS:4320` (DS:4320 holds the pointer 0190h, the counter DS:0190); then `*DS:4320 := 0`. No catch-up: a slow frame just resets the counter. A divisor of 0 (speed 0xFFF8) would raise INT 0 on a PC (the UI only produces 0..15).
- **`236a:00DE`** (the INT 08h handler; ledger row added): counts DS:0190, runs hook list A (6 far pointers at cs:0016..002A) unless DS:5A1C != 0, always calls the far pointer DS:59AC (list B: the music tick, `234f:0108`), then chains to the old BIOS INT 8 every fourth interrupt (cs:002E counts 3,2,1,0,-1) and otherwise sends EOI itself. Guarded against re-entry (cs:00DD).
- **`236a:0031`** programs the PIT: `OUT 43h,36h`, divisor DS:59AA (0x4DAE in the program image) low then high byte.
## Rate (evidence)
1,193,182 Hz / 0x4DAE = **60.0011 Hz** timer interrupts. This is no longer only inferred: the same interrupt ticks the AdLib sequencer (hook list B), and the DOSBox-X OPL capture of Step 25 measured the music tempo at 60.0011 ticks per second (20 of 20 key-ons within 1 ms), so the real game's interrupt did run at that rate under DOSBox-X. Game ticks per second = 60.0011 / q: speed 0 -> 15, 1..3 -> 20, 4..9 -> 30 (the default speed 8 = 30), 10..15 -> 60. The options screen sets the speed 0..15 (pacing.md <- menus.md row 3).
## Key repeat
No timer: the inventory arrow keys count to 0x61A80 (400,000 iterations, Step 31) per processed key and the page-turn / message-box delays are empty loops (50 and 5,000 iterations). All are CPU-speed dependent; the engine should use fixed times (no measured value exists). Held keys in the options sliders repeat once per game frame (flag reset in `17d6`), i.e. at the game tick rate.
## Not certain
Not seen in the running original except the music-tempo capture. `236a:004b` (installer, measures the retrace) was compared earlier (Step 24), not re-run. Behaviour of the busy-loop delays on real hardware speed is unmeasured.

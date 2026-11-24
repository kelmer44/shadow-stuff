# How we reverse engineer Shadow of the Comet (a learning guide)

This document is for **learning the process of reverse engineering**, in broad strokes. It tells the
story of each step: what we were trying to find out, why that step comes when it does, what we did, and
what we learned. It is deliberately not a detailed log. Hashes, byte offsets, command lines and tables live in
the technical notes ([re/TRIAGE.md](re/TRIAGE.md), [re/README.md](re/README.md), `re/triage/`), and each
step links to them.

*Maintenance rule:* every new step of the work is added here, in the same change as the work, written
for a learner (plain words, terms explained the first time they appear, dead ends included). The rule is also in
[AGENTS.md](AGENTS.md).

---

## The big picture

**Goal.** Make Shadow of the Comet (a 1993 DOS game) run in ScummVM, behaving like the original.

**The core problem.** We have the game as a compiled program: machine code that no human wrote in that
form. ScummVM needs source code. Reverse engineering is recovering *what the program does* from the
compiled form, then writing new code that does the same.

**The usual shape of the work**, which this project follows:

1. **Survey**: what do we have, what is known already, what is the plan?
2. **Triage the files**: sort the game's files into *code* and *data*, and work out how each kind is stored.
3. **Get the code into an analysis tool** (here, Ghidra, a disassembler/decompiler).
4. **Find footholds**: places in the code whose meaning is obvious (for example "it reads a file").
5. **Work outward function by function**, writing down what each one does.
6. **Check against the real thing**: run the original and compare. Understanding that is not checked is a guess.
7. **Write the new code** and keep checking it against the original.

A few words you will see: a **function** is a unit of code that does one job. A **decompiler** turns machine code back into
C-like text (readable, but with invented names). A **ledger** is our list of every function and how far along it is.
A **contract** is a short note stating exactly what one function takes in, gives back and changes.

---

## Step 1: Decide how to work (23 Nov)

**Question.** The earlier project in this folder family (El Tesoro de Isla Alcachofa) was a Windows game. This one is
an MS-DOS game. What carries over, and what doesn't?

**What we did.** Read how the Tesoro project was organised and looked at the game's files.

**What we learned.**
- *The discipline carries over:* one note per function, a progress ladder, write down what a function does *before* writing code,
  and always verify against the original.
- *The technology doesn't.* Windows programs list the system functions they use by name, which makes them easy to
  navigate. DOS programs don't: they talk to the system through numbered "interrupts" (for example number 21h means "do a DOS thing:
  open a file, read, allocate memory"; 10h is the video card). Those numbers become our footholds instead.
- DOS programs of this era use **segments**: an address is two numbers (`segment:offset`), a leftover of 16-bit processors
  that could only see 64 KB at a time. It makes addresses look unfamiliar, and it hints at how the program was built (see Step 5).
- The floppy version's launcher looked small and odd: the real program seemed to be hidden behind a
  loader. Programs are often **packed** (compressed) and unpack themselves at start, so you cannot analyse them until unpacked.

**Not yet known.** Whether anything of this had been done before.

## Step 2: Look for prior work (24 Nov)

**Question.** Has someone already built part of this?

**What we did.** Looked at two branches of a ScummVM fork by "sev-" that contain an old engine for this game (the "comet" engine).

**What we learned.**
- It is a substantial engine from 2009-10, nearly a full game: it already knows how the data files are stored, how to decompress
  them, and how the game's scripts work.
- A key idea we adopted: **prior work is a reference, not evidence.** If we copied its conclusions we could not tell where it
  was wrong. So the rule is: work out each thing from the original *first*, then compare with the old engine. Where they
  agree we gain confidence; where they differ we have found something to investigate. This is how you "build on it but
  validate against the original".
- Two versions of it exist; we chose the one closer to the original program's structure, because we want to compare it function by function.

**A dead end worth knowing about.** The first attempts to read the repository failed with "not found": the tool was
pointed at the wrong server. Small environment problems like this are normal; the fix took one setting.

## Step 3: Find the version that is easiest to analyse (24 Nov)

**Question.** There are two copies of the game on disk: a floppy-style install and a CD release. Which one do we analyse?

**What we did.** Inspected the CD release's main program the way you identify any unknown file: read its header (the first bytes
describe the format), check that its stated size matches its real size, and search it for the fingerprints of known packers and
programming tools.

**What we learned.**
- The CD's main program is a plain, **unpacked** DOS executable, built with Borland's Turbo C compiler. We can analyse it directly.
  The floppy version's program is hidden behind its loader, so we keep that for later.
- The CD folder also contains a second game built on the same engine (the Lovecraft Museum) and a demo of a different game.
  The museum game's program has the same structure, which is further evidence that this is "the engine".

**Not certain.** "Not packed" is concluded from the file's structure, not yet from reading its code.

## Step 4: Set up the workspace (24 Nov)

**Question.** Where do the notes, tools and reference material live so the work stays organised and repeatable?

**What we did.** Created the project folder with: rules for how we work (what counts as evidence, never modify the originals),
a place for per-function notes, a Python environment with two tools for later (one that disassembles machine code, one that runs
it in a simulated CPU), and a copy of the old engine's key files as reference.

**What we learned.** Setting rules down early matters more than it looks. The most important one here: *the original files are
evidence and are never changed*, and *every claim must say how we know it*.

## Step 5: Triage the files (24 Nov)

**Question.** What are all these files, and how are they laid out?

**What we did.** Wrote a small tool that opens each kind of file and checks it against the layout we expect, reporting anything that does
not fit instead of quietly accepting it. Then ran it on both versions.

**What we learned.**
- **Data files.** The game keeps its pictures, animations, sounds and text in a few container formats (`.PAK`,
  `.CC4`, `.NAR`): think of each as a zip-like archive with an index at the front. Every file we checked fits
  the layout the old engine assumed, and only two kinds of storage appear (plain, or compressed with a known method). That is good
  news: no new compression scheme to invent.
- **The CD is a later revision** of the floppy: it has extra rooms, more languages and more sound, but the same structure.
  Neither version's files match the fingerprints in the old engine's detection list, so the new engine will
  need its own entries.
- **The program.** By scanning it for the numbered system calls from Step 1 we got a first map of what it does: it
  switches the screen to the VGA graphics mode, uses the mouse, uses extra memory (EMS), reads and writes files, and
  starts small external programs for sound (the game does not play sound itself: it asks sound-card drivers).
  This is the DOS equivalent of the footholds Windows programs give for free.
- **A useful hint about structure.** This compiler gives each source file its own code segment, so the number of distinct
  segments (about 111) suggests how many source files the game had. If true, each segment is a natural unit to study as a group.
  We treat this as a hypothesis until we see the code.

**Not certain.** The scans can give false positives (data that happens to look like an instruction). That the files
fit a layout shows they are *consistent*, not that we decoded their contents correctly: that needs a real decompression test.

**What is next.** Load the program into Ghidra so we can read its code. You do this part (it needs the Ghidra window);
after that we build the ledger, run a first decompression test of the data files, and start from the footholds above.

---

## Step 6: Tidy what goes into the repo (24 Nov)
**Question.**        which files in this folder are our work, and which are local tool leftovers?
**What we did.**     extended the ignore list to cover the Ghidra project (its database and lock files), the export
                     log, Python caches and editor/OS clutter, next to the entries for the export, captures and venv.
**What we learned.** only our notes, the reference material and the `re/` scripts and docs are left to track.
**Not certain.**     the Ghidra project is now ignored entirely; if we want to share analysis later, export it
                     (e.g. as an XML or gzf file) instead of tracking the live project.

## Step 7: Read the code in Ghidra and build the ledger (24 Nov)

**Question.** Now that the program is open in Ghidra, how many functions does it have, how are they connected, and
where do we start?

**What we did.**
- Confirmed Ghidra found the structure we predicted: 111 code segments plus one data segment (the data segment holds the
  compiler's banner and the game's error messages in five languages).
- Pulled every function out of Ghidra (556 of them: its readable C-like version, its raw instructions, and who calls it) into
  local files, so we can search and compare them without Ghidra open.
- Built the **ledger**: one row per function with its segment, size, who calls it, what it calls, and which system
  interrupts it uses. "Depth" says how far a function is from the bottom of the call tree: depth 0 calls nothing, so it can be understood on its own.
  We work from depth 0 upward, because a function is only readable once the ones it calls are known.

**What we learned.**
- **A real-mode trap.** My first ledger showed almost no calls between functions. The cause: in 16-bit mode one physical memory
  location has many names (`2000:3957` and `238f:0067` are the same byte), and Ghidra writes call targets under a
  different name than it lists the function under. Comparing names fails; comparing the physical address they both resolve
  to works. After that fix, all 1,514 calls land exactly on a function start Ghidra found, which is a good sign
  that its analysis is sound.
- **What the program looks like.** 210 functions call nothing (the bottom layer) and the deepest call chain is 16 levels, so the
  program is shallow and wide. Only 9 calls are indirect (through a pointer), which tells us the game does not lean on function
  tables for dispatch; its behaviour is mostly driven by data (the scripts), as the old engine suggested.
- **Footholds are visible.** A few small modules wrap the system interrupts in tiny functions with many callers: memory (EMS), mouse, video,
  files, and two modules using interrupts `F0h`/`F1h` that are not standard DOS calls. Those two are very likely the
  sound drivers' own interface (a service the external driver programs install).
- **Where Ghidra is wrong.** A few "functions" are really several glued together (the largest swallows code from 17 later segments
  and the data segment). Those are marked in the ledger and will need fixing by hand before we trust their decompilation.

**Not certain.** The "sound driver" reading of `F0h`/`F1h` is a guess from their position, not yet confirmed. The
segment-equals-source-file idea looks right (the segments are clean, small and cohesive) but we have not read enough code to be sure.
The ledger's sizes are approximate for the glued functions.

**What is next.** Decompress every data entry as a first real test of our format knowledge, then start reading the bottom layer
cluster by cluster, beginning with the system wrappers (files, memory, video, mouse), which anchor the rest.

---

## Template for the next steps

```
## Step N: <title> (<date>)
**Question.**        what we were trying to find out, and why now
**What we did.**     in plain words; point to tool names, not command lines
**What we learned.** the result, with what it implies
**Not certain.**     what is assumed or unverified
```

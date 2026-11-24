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

*Corrections (24 Nov, see Step 8):* only **two** functions were really broken, not six; the program *does* use jump
tables (twenty `switch` statements and a few call tables), so "few indirect calls" only meant few *call* pointers; and the
**call count is 1,208, not 1,514** (the broken functions inflated it). The "all calls resolve" check still holds.

---

## Step 8: Repair what Ghidra got wrong (24 Nov)

**Question.** Six functions looked "glued" to code from many other places. Which are really broken, why, and how do we fix them?

**What we did.** Read the code of each one instead of trusting the summary number. Then checked the cause against the
executable's raw bytes, and wrote a repair script for Ghidra (the bridge we talk to can read the program but not edit it).

**What we learned.**
- **Four were false alarms.** A function's last few bytes can sit in the first bytes of the next block, because our "segments"
  come from addresses the code refers to, and those are not exactly where each source file ends. Lesson: a tidy-looking
  boundary is a clue, not a fact. (This also means "one segment = one source file" is only roughly right.)
- **Two were real, with one cause:** the compiler turns a C `switch` into a jump through a table of addresses. In 16-bit
  code that table is read relative to the *code segment*, and Ghidra read it relative to the wrong one. It treated ordinary
  program bytes as addresses and followed them across the whole program, so the function absorbed junk. One of them is the
  C library's `printf` engine (it reads a format string and branches on each character), the other a 25-case switch in
  the game's own code. Their real tables are short and sensible.
- **A general fix is possible.** There are twenty such switches, always built the same way: the table sits right after the
  jump and its length is the number in the comparison just before it, plus one. Checked against the file, all twenty tables
  are sane. The script reports all twenty first, repairs only those that disagree, and asks before changing anything.

- **The repair worked, and checking it corrected an earlier number.** After running the script and re-exporting, the two
  functions have sensible sizes (336 and 1,224 bytes), Ghidra found three more real functions through the proper tables
  (556 -> 559), and the four false alarms were correctly left alone. The number of calls between functions dropped from 1,514
  to **1,208**: the two broken functions had been "credited" with the calls of dozens of other places, inflating my count by about
  300. So Step 7's headline figure was wrong, and we only know because we compared before and after. Lesson: keep the "before"
  copy when you change something, so a repair can be measured instead of assumed.
- **Small practical lessons.** One export landed in the wrong folder because the tool's output path is relative to where you run it
  (fixed by moving the files, and noted in the README). A safety check also blocked a `rm -rf` I did not need: moving the old
  export aside was enough, and that is the habit to keep with original material.

**Not certain.** Other "call through a table" spots (a different pattern, in two segments) are not covered yet. The three
newly found functions have not been read.

**What is next.** Run a first test of the data formats (decompress every `.PAK` entry and compare sizes with the headers), then
begin reading the bottom layer: the system wrappers for memory, files, video and mouse.

---

## Step 9: Test that we really understand the data files (24 Nov)

**Question.** In Step 5 we only checked that the archives *look* the way the old engine assumed. Can we actually unpack every
compressed entry, and get exactly what the file claims to contain?

**What we did.** Wrote our own decompressor from the public description of the compression method (it is the same scheme ZIP
files call "imploding"), rather than copying the old engine's. Then ran it over every entry of both installs. Only after
we had a result did we read the old engine's decompressor and compare the two.

**What we learned.**
- **It works, on all 1,455 compressed entries.** Each unpacks to exactly the size its header promises, and the compressed data
  is used up to its very last byte, in every single case. That second check is the convincing one: a decoder that is even slightly wrong
  almost never stops on the last byte of 1,455 different streams.
- **We first got it wrong, and the failures taught us something.** At first only the big screen images (the 64,000-byte
  pictures) unpacked; the animations failed immediately. The failures all said "copy from before the start of the output".
  The answer: the decoder's working memory starts out **filled with zeros**, and many entries copy from that empty space. Once we did the same,
  everything passed. The decoded animation then began with a sensible table of numbers, which is further evidence the zeros are right.
- **A header byte, decoded by evidence.** One byte per entry says which variant is used. It is 0 for most entries and 6 for a few. We did
  not guess what it means: the first stored table has 64 symbols when it is 0 and 256 when it is 6, which tells us one bit means
  "also compress the raw bytes with a table" and another "use the larger window". That matches ZIP's convention.
- **The old engine agrees**, on every convention we could compare. We also looked for a place where it might misbehave (it can copy a few
  bytes past the end of its buffer) and checked: none of the real data triggers it.
- **What is inside.** Mostly animations (about 1,200), images (about 300) and sound samples (about 120).

**Not certain.** This proves the data agrees with *its own headers*, not that our decoder matches the one inside the game, and it says nothing yet
about what the unpacked animations, images and sounds mean. The 8 unexplained bytes in each entry header are still unexplained.
We did not run the old engine's table-building code, only compared its conventions.

**What is next.** Find the game's own unpacking routine in the program (it should be near the file-reading wrappers) and compare it
with ours by running the game's own code in an emulator on the same data. That is the first "checked against the original" result.

---

## Step 10: Find the game's own unpacker and make it prove us right (24 Nov)

**Question.** Step 9 showed our decompressor agrees with the data's headers. Does it agree with the decompressor
*inside the game*? That is the first real "checked against the original" result.

**What we did.**
- **Searched by fingerprint, not by name.** The program has no function names, so we scored every function on the habits a
  decompressor of this kind must have: splitting bytes into 4-bit halves, comparing against 63, shifting bits one at a time.
  Exactly one function stood out; its neighbours turned out to be the tree builder and the symbol decoder.
- **Read it and compared with what we had worked out on our own.** The structure matched point for point: same header flags, same
  three tables in the same order, same way of building the codes, same escape for long copies, and the same zero-filled start.
- **Ran the game's own machine code in an emulator** (a program that imitates the old processor), on real data, and compared the
  output byte by byte with ours. The emulator loads the game at the same address Ghidra uses, so every address in our notes is runnable as it is.
- Wrote a short note ("contract") for each of the three functions, named them in Ghidra, and marked them in the ledger.

**What we learned.**
- **The game's decoder and ours produce identical output on all 1,455 compressed entries** (778 on the CD, 677 on the floppy), with
  no differences. A tiny setup mistake (wrong register or address) would have broken it immediately, so the match also tells us the
  emulator setup is sound and can be reused for other functions.
- **The answer was hiding in plain sight.** This function was one of the four "false alarms" from Step 8, the ones whose last bytes
  spill into the next block. We did not need to fix it, only to understand that its tail was real.
- **A weakness in the original.** The decoder stops when its output count *equals* the declared size. If a damaged file made its last
  copy overshoot, it would keep running. Real files never do this, so it does not matter for us, but it is the kind of thing worth recording
  because a port should decide how to handle it on purpose.
- **Naming rule.** We named the functions `confirmed_...` because we have two independent proofs (our own decoder and the emulated original). A
  function we only suspect would get `inferred_...`.

**Not certain.** "Compared in an emulator" is not the same as "seen working in the real game": the next level up is watching the original
run in DOSBox-X. Behaviour on damaged input is untested. The two loader functions that call the decoder have not been read yet.
The Ghidra names exist only until the project is saved.

**What is next.** Read the two loaders that call it (`1ecd:000a`, `2436:000c`) and the file-reading wrapper they use, to learn how
the game finds an entry in a PAK, which gives us the *index* side of the format and ties the data files to the code.

## Step 11: Read the loaders: how the game finds and loads a resource (24 Nov)

**Question.** The decompressor is only the last step. How does the game get from "a file name and a number" to usable data in memory?

**What we did.**
- Followed the decompressor's two callers upward. Before reading them, we read the tiny functions *they* call (open a file, move
  within it, read, close, allocate memory, free it), because a long function is only readable once its small parts are known.
  These all turned out to be thin wrappers around the DOS system calls we had spotted in Step 5.
- Read the main loader's assembly instruction by instruction. The decompiler's version was muddled by 16-bit pointer arithmetic, so we trusted
  the instructions and used the decompiler only as a cross-check. The second loader turned out to be a variant of the first.
- Tested our reading by **running the loader itself** on every real data entry. Because it makes DOS calls, we wrote a tiny stand-in for
  DOS inside the emulator (files come from our folders, memory comes from a simple pool). Then we checked not just the result, but the *way* it
  works: where it puts the compressed data, where the decoder's workspace goes, how big the memory block ends up.

**What we learned.**
- **The recipe.** Find the entry's position in the index at the front of the file (four bytes per entry), jump there, read a small header, make
  room in memory, read or decompress the data, and hand back a pointer to it.
- **A clever memory trick.** The game takes the *largest free block of memory*, reads the compressed data into the **end** of it, and decompresses toward
  the front, so the output grows without ever overwriting data it has not read yet (a safety gap of 300 bytes). Then it gives back what it did not need. A port
  does not need this trick, but it explains the odd number `+0x10CC` that kept showing up.
- **The mystery number is solved.** The first four bytes of each entry's header were always zero except once. They are the length of an optional extra block, and when it
  is present the loader turns a table of *positions inside the data* into *real memory pointers*. That happens only for one 93 KB bundle on the floppy;
  the CD splits it into ten entries instead. It is a nice example of an unusual case being rare enough that you can only find it by checking every file.
- **The loader works on all 1,658 entries** (884 on the CD, 774 on the floppy): same data as our own decoder, and the memory behaves exactly as we had read it.
  The one unusual bundle was checked on its own.
- **A suspicious spot.** If the file cannot be opened, the code seems to carry on with uninitialised variables and could hand back garbage. There is a separate
  routine for "insert the disc" that probably makes this unreachable in practice, but we have not read it yet, so it stays a question, not a conclusion.

**Not certain.** We tested in an emulator with our own imitation of DOS, so anything about the *real* DOS behaving differently is untested; the next level up is watching the
real game under DOSBox-X. We read the second loader but did not run it. The "insert disc" routine is unread.

**What is next.** The game now has a way to load resources, but we do not know *what* it loads. The callers say which file and which entry number; the next step is to follow them
up to the code that decides (for example the startup code that loads entries 0, 1, 2... of one file), which leads from the loader toward the game's real structure.

---

## Template for the next steps

```
## Step N: <title> (<date>)
**Question.**        what we were trying to find out, and why now
**What we did.**     in plain words; point to tool names, not command lines
**What we learned.** the result, with what it implies
**Not certain.**     what is assumed or unverified
```

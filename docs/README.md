# Comet engine documentation

How the ScummVM `comet` engine works: Shadow of the Comet and Lovecraft Museum.

## Reading order

| # | Document | Read it to learn |
|---|---|---|
| 1 | [Overview](01-overview.md) | The big picture: chapters, rooms, the tick, who does what |
| 2 | [Scripts and the engine](02-scripts.md) | **The core.** How room scripts talk to the engine, with real examples |
| 3 | [Opcode reference](03-opcode-reference.md) | Every script command, its operands and its effect |
| 4 | [Subsystems](04-subsystems.md) | Actors, walking, drawing, files, input, speech, saves |
| 5 | [Timing](05-timing.md) | Ticks and waits. [Visual page](timing-visual.html) for the two DOS clocks |
| 6 | [Maintainer's guide](06-maintainers-guide.md) | File map, bug triage table, testing, branches, weak spots |
| 7 | [Exploring and debugging](07-exploring.md) | Disassemble a room, draw its map, trace it while it runs, add an opcode |
| | [Glossary](glossary.md) | Plain meanings of the technical words. Keep it open |

One afternoon: read 1, then 2 with a terminal open and try the commands as they appear.

## What these describe

The source in `scummvm-shadow` as checked out on 22 December 2026 (branch
`point-and-click-review-gpl3-rebased`, commit `b8fec72d16d`). That includes the optional point and click
interface; on `shadow-adapt` the `pointandclick/` folder and its hooks do not exist. They were written by
reading the source and the room scripts on the CD. The engine was not built or run for them.

## Elsewhere

- Evidence about the **original** program: [`re/contracts/`](../re/contracts/), [`re/README.md`](../re/README.md).
- How the reverse engineering was done: [the process guide](../re/REVERSEENGINEERING_PROCESS.md).
- [`archive/`](archive/): the two November overviews. Superseded and partly out of date.

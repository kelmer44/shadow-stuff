# Timing

[Index](README.md) · [Glossary](glossary.md) · previous: [Subsystems](04-subsystems.md) · next: [Maintainer's guide](06-maintainers-guide.md)

For the two DOS clocks, the picture rhythm and how all this was measured, see the
[visual timing page](timing-visual.html). This page is about timing as the engine code sees it.

## The unit is the tick

Almost everything counts ticks, not milliseconds: `sleep`, walking steps, animation frames, speech
duration, health recovery (every 512 ticks).

| | CD | Floppy |
|---|---|---|
| Default `game_speed` | 8 | 13 |
| Tick | about 67 ms (15 per second) | about 71 ms (14 per second) |
| Cut scene frame | about 33 ms | about 71 ms |

```cpp
// pacing.h
inline uint32 pacingTickMillis(bool floppy, int speed) {
	return pacingWaitMillis(floppy, speed, floppy ? 1 : 2);   // the CD waits twice per tick
}
```

`updateGame()` asks `isTickDue()`. If the tick is not due it shows the screen, sleeps up to 10 ms and
returns, so input is still polled. Ctrl+F halves the delay, Ctrl+G removes it.

## What a script experiences

| Command | Time it takes |
|---|---|
| Ordinary commands | none: many run in one tick |
| `sleep 0` or `sleep 1` | until the next tick |
| `sleep 30` | 30 ticks, about 2 s on CD |
| Walk | distance divided by the animation's step |
| `playActorAnim` | until the last frame |
| `actorTalk` | the text duration, or in voice modes until the voice ends |

Because scripts run before actors move, a finished walk or animation is noticed on the following tick.

## Things that do not use the tick

Palette fades (a step every 10 ms), menus, pause, "wait for a key" and cut scenes run their own loops.
While they do, no script advances.

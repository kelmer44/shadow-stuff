/* ScummVM - Graphic Adventure Engine
 *
 * ScummVM is the legal property of its developers, whose names
 * are too numerous to list here. Please refer to the COPYRIGHT
 * file distributed with this source distribution.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.

 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.

 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software
 * Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 *
 */

#ifndef COMET_PACING_H
#define COMET_PACING_H

#include "common/scummsys.h"

namespace Comet {

// The two clocks of the original game (DOS, VGA mode 13h).
//
// Game tick: the game programs the PC timer to 1,193,182 Hz / 19,886 = 60.0011 interrupts per second and counts
// them. The wait of its main loop lets the next game tick start after 35 / (gameSpeed + 8) interrupts (integer
// division), counted from the start of the previous tick: a tick that takes too long is not made up for.
// Speed 0 gives 15 ticks per second, 1 to 3 give 20, 4 to 9 give 30 (the default speed is 8), 10 to 15 give 60.
//
// Frame presenting: every presented frame waits for the vertical retrace, which is about 70 Hz in mode 13h.

const uint32 kPacingTimerClockHz = 1193182;
const uint32 kPacingTimerDivisor = 19886;
const uint32 kPacingRetraceHz = 60;

// Default game speed of the port. The original starts at speed 8 (30 game ticks a second, its maximum), but a PC
// cannot finish a frame of this game that fast: a DOSBox-X capture with no CPU limit shows the picture changing
// about 14 times a second, which is what speed 0 gives (15 a second). A port on a modern machine would always keep
// up with 30, so it would run about twice as fast as the game was ever seen. Speeds 0 to 3 are 15 / 20 ticks a second.
const int kPacingDefaultGameSpeed = 0;

// Timer interrupts per game tick
inline int pacingTimerTicksPerGameTick(int gameSpeed) {
	if (gameSpeed < 0)
		gameSpeed = 0;
	return 35 / (gameSpeed + 8);
}

// Length of a game tick in milliseconds, rounded to the nearest
inline uint32 pacingGameTickMillis(int gameSpeed) {
	const uint64 ticks = pacingTimerTicksPerGameTick(gameSpeed);
	return (uint32)((ticks * kPacingTimerDivisor * 1000 + kPacingTimerClockHz / 2) / kPacingTimerClockHz);
}

// The time of the first retrace after 'now' (milliseconds), for retraces that start at 'base' and come
// kPacingRetraceHz times per second.
inline uint32 pacingNextRetraceMillis(uint32 now, uint32 base) {
	const uint64 k = (uint64)(now - base) * kPacingRetraceHz / 1000 + 1;
	return base + (uint32)((k * 1000 + kPacingRetraceHz - 1) / kPacingRetraceHz);
}

// Number of output samples until the next song tick. The original ticks its music with the same timer
// interrupt (60.0011 Hz), so a tick lasts 19,886 / 1,193,182 seconds. 'carry' holds the part of a sample that is
// left over (in units of 1 / 1,193,182) and must be kept between calls, so that no time is lost to rounding.
inline uint32 pacingMusicTickSamples(uint32 outputRate, uint32 &carry) {
	const uint64 total = (uint64)outputRate * kPacingTimerDivisor + carry;
	carry = (uint32)(total % kPacingTimerClockHz);
	return (uint32)(total / kPacingTimerClockHz);
}

} // End of namespace Comet

#endif

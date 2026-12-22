#!/usr/bin/env python3
"""Read-only disassembler for the room scripts (R??.CC4), mirroring engines/comet/script.cpp.

Usage:
  python3 -I scriptdis.py <R00.CC4> <scene> [script]   print a room (or one script of it)
  python3 -I scriptdis.py <R00.CC4> --list             one line per room
  python3 -I scriptdis.py <game dir> --find <name>     rooms whose scripts use an opcode
"""
import glob, os, struct, sys

# opcode: (name, operands).  b=byte  x=byte*2 (an X coordinate)  w=signed word
# V=variable read  v=value (typed)  j=jump offset  =store variable  s=signed byte
OPS = {
 0x00: ('nop', ''), 0x01: ('actorSetDirection', 'b'), 0x02: ('break', ''), 0x03: ('jump', 'j'),
 0x04: ('actorWalkToX', 'x'), 0x05: ('actorWalkToY', 'b'), 0x06: ('loop', 'L'),
 0x07: ('actorSetPosition', 'xb'), 0x08: ('synchronize', 'b'), 0x09: ('sleep', 'b'),
 0x0A: ('if', 'IF'), 0x0E: ('ifHeroInZone', 'xbxbj'), 0x0F: ('actorWalkToMainActorX', 'b'),
 0x10: ('actorWalkToMainActorY', 'b'), 0x11: ('actorWalkToMainActorXY', 'ss'),
 0x12: ('blockInput', 'b'), 0x13: ('unblockInput', ''), 0x14: ('actorSetDirectionToHero', ''),
 0x15: ('selectActor', 'b'), 0x16: ('initSceneBounds', 'BOUNDS'), 0x17: ('initSceneExits', 'EXITS'),
 0x19: ('addSceneObject', 'bxb'), 0x1A: ('endIntroLoop', ''), 0x1B: ('startScript', 'b'),
 0x1C: ('stopScript', 'b'), 0x1D: ('startMultipleScripts', 'MULTI'), 0x1E: ('playCutscene', 'CUT'),
 0x1F: ('setVar', '=v'), 0x20: ('incVar', '=v'), 0x21: ('subVar', '=v'),
 0x22: ('actorDisableCollisions', ''), 0x23: ('actorEnableCollisions', ''), 0x24: ('actorWalkTo', 'xb'),
 0x26: ('setPaletteBrightness', 'b'), 0x27: ('waitUntilHeroExitZone', ''),
 0x28: ('waitUntilHeroEnterZone', 'xbxb'), 0x29: ('actorDelete', ''), 0x2A: ('actorSetClipX', 'xx'),
 0x2B: ('actorSetClipY', 'bb'), 0x2C: ('setSceneNumber', 'b'), 0x2D: ('setupActorAnim', 'bb'),
 0x2F: ('setAnimationType', 'b'), 0x30: ('heroIncPositionY', ''), 0x33: ('setZoom', 'xbb'),
 0x34: ('setZoomByActor', 'bb'), 0x35: ('startDialog', 'DIALOG'), 0x37: ('clearScreen', ''),
 0x38: ('orVar', '=v'), 0x39: ('andVar', '=v'), 0x3A: ('loadScene', 'x'),
 0x3C: ('addBlockingRect', 'xbxb'), 0x3D: ('ifSpeak', 'j'), 0x3E: ('ifSpeakTo', 'bj'),
 0x3F: ('ifSpeakZone', 'xbxbj'), 0x40: ('ifLook', 'j'), 0x41: ('ifLookAt', 'bj'),
 0x42: ('ifLookZone', 'xbxbj'), 0x43: ('addBeam', 'xbxb'), 0x44: ('removeBlockingRect', 'xb'),
 0x45: ('actorSetTextColor', 'b'), 0x46: ('actorSetTextPosition', 'xb'), 0x48: ('breakLoop', 'j'),
 0x4D: ('playMusic', 'b'), 0x4F: ('setRandomValue', 'b'), 0x50: ('gotoModule', 'b'),
 0x52: ('actorTalk', 'bwb'), 0x53: ('loadSavegame', ''), 0x54: ('addSceneItem2', 'bwb'),
 0x56: ('waitForKeyPress', ''), 0x57: ('playActorAnim', 'b'), 0x58: ('actorSetAnimNumber', 'b'),
 0x59: ('actorTalkPortrait', 'bwbb'), 0x5A: ('initActor', 'b'), 0x5B: ('loadActorSprite', 'b'),
 0x5C: ('setActorVisible', 'b'), 0x5D: ('paletteFadeIn', 'b'), 0x5E: ('paletteFadeOut', 'b'),
 0x60: ('setNarFileIndex', 'b'), 0x61: ('ifNearActor', 'bbbj'), 0x62: ('removeSceneItem', 'b'),
 0x63: ('playSample', 'b'), 0x64: ('playSampleLooping', 'bb'), 0x65: ('setRedPalette', 'b'),
 0x66: ('setWhitePalette', 'b'),
}
BOOL_OPS = ['==', '!=', '>', '>=', '<', '<=', '&', '|']


def var_name(n):
    if n == 0:
        return 'prevScene'
    if 1 <= n <= 30:
        a, f = divmod(n - 1, 3)
        return f'actor{a}.{("life", "x", "y")[f]}'
    special = {31: 'arrowKeys', 32: 'keyPressed', 33: 'random', 34: 'prevModule'}
    if n in special:
        return special[n]
    if 1000 <= n < 1256:
        return f'story[{n - 1000}]'
    if 2000 <= n < 2256:
        return f'item[{n - 2000}]'
    return f'var?{n}'


def rooms(path):
    data = open(path, 'rb').read()
    count = struct.unpack_from('<I', data)[0] // 4
    offs = list(struct.unpack_from(f'<{count}I', data)) + [len(data)]
    return [data[offs[i]:offs[i + 1]] for i in range(count)]


def scripts(record):
    if len(record) < 2:
        return []
    n = struct.unpack_from('<H', record)[0] // 2
    return list(struct.unpack_from(f'<{n}H', record))


class Reader:
    def __init__(self, data, pos):
        self.d, self.p = data, pos

    def b(self):
        v = self.d[self.p]
        self.p += 1
        return v

    def w(self):
        v = struct.unpack_from('<h', self.d, self.p)[0]
        self.p += 2
        return v

    def value(self):
        t = self.b()
        if t == 11:
            return var_name(self.w())
        if t == 12:
            return str(self.b())
        return str(self.w())


def decode(data, pos):
    """One instruction: (end, name, argument text, jump targets, falls through)."""
    r = Reader(data, pos)
    op = r.b()
    if op > 0x66:
        raise ValueError(f'invalid opcode {op:#x}')
    name, fmt = OPS.get(op, ('nop', ''))
    args, targets = [], []

    def jump():
        at = r.p
        targets.append(at + r.w())
        return f'L{targets[-1]:04X}'

    if fmt == 'IF':
        left, cmp, right = var_name(r.w()), r.b(), r.value()
        args = [f'{left} {BOOL_OPS[cmp]} {right}', 'else ' + jump()]
    elif fmt == 'L':
        target, times = jump(), r.b()
        args = [target, f'times={times}']
    elif fmt == '=v':
        args = [var_name(r.w()), r.value()]
    elif fmt == 'BOUNDS':
        args = [f'({r.b() * 2},{r.b()})' for _ in range(r.b())]
    elif fmt == 'EXITS':
        for _ in range(r.b()):
            d, m, s, x1, x2 = (r.b() for _ in range(5))
            args.append(f'[dir {d} -> ch {m} room {s}, x {x1 * 2}..{x2 * 2}]')
    elif fmt == 'MULTI':
        while (s := r.b()) != 255:
            args.append(str(s))
    elif fmt == 'CUT':
        f, fl, bg, loops, n = r.b(), r.b(), r.w(), r.b(), r.b()
        args = [f'file={f}', f'anim={fl}', f'bg={bg}', f'loops={loops}', f'sounds={n}']
        r.p += n * 3
    elif fmt == 'DIALOG':
        intro, x, y, n = r.w(), r.b() * 2, r.b(), r.b()
        args = [f'intro=#{intro}', f'at=({x},{y})']
        for _ in range(n):
            text = r.w()
            args.append(f'\n                              #{text} -> {jump()}')
    else:
        for c in fmt:
            if c == 'b':
                args.append(str(r.b()))
            elif c == 'x':
                args.append(str(r.b() * 2))
            elif c == 's':
                args.append(str((r.b() + 128) % 256 - 128))
            elif c == 'w':
                args.append(f'#{r.w()}')
            elif c == 'j':
                args.append('else ' + jump() if op != 0x03 and op != 0x48 else jump())
    # break (halt), jump, breakLoop and a dialogue never continue with the next byte
    falls = op not in (0x02, 0x03, 0x48, 0x35)
    return r.p, name, ' '.join(args), targets, falls


def disassemble(record, number):
    starts = scripts(record)
    todo, seen, targets = [starts[number]], {}, set()
    while todo:
        p = todo.pop()
        while p not in seen and 0 <= p < len(record):
            try:
                end, name, args, jumps, falls = decode(record, p)
            except (IndexError, struct.error, ValueError) as e:
                seen[p] = (p + 1, f'?? {e}', '')
                break
            seen[p] = (end, name, args)
            targets.update(jumps)
            todo.extend(jumps)
            if not falls:
                break
            p = end
    out, last = [], None
    for p in sorted(seen):
        end, name, args = seen[p]
        if last is not None and p != last:
            out.append('        ...')
        label = f'L{p:04X}:' if p in targets or p == starts[number] else ''
        raw = record[p:min(end, p + 6)].hex(' ') + (' ..' if end - p > 6 else '')
        out.append(f'{label:7} {raw:21} {name} {args}'.rstrip())
        last = end
    return '\n'.join(out)


def main(argv):
    if len(argv) >= 3 and argv[1] == '--find':
        for path in sorted(glob.glob(os.path.join(argv[0], '[Rr]0?.[Cc][Cc]4'))):
            for scene, rec in enumerate(rooms(path)):
                hits = [i for i in range(len(scripts(rec))) if f' {argv[2]}' in disassemble(rec, i)]
                if hits:
                    print(f'{os.path.basename(path)} room {scene}: scripts {hits}')
        return
    if len(argv) < 2:
        sys.exit(__doc__)
    all_rooms = rooms(argv[0])
    if argv[1] == '--list':
        for i, rec in enumerate(all_rooms):
            print(f'room {i:3}: {len(scripts(rec)):2} scripts, {len(rec)} bytes')
        return
    record = all_rooms[int(argv[1])]
    wanted = [int(argv[2])] if len(argv) > 2 else range(len(scripts(record)))
    for i in wanted:
        print(f'; ---- script {i} (starts at L{scripts(record)[i]:04X})')
        print(disassemble(record, i))


if __name__ == '__main__':
    main(sys.argv[1:])

#!/usr/bin/env python3
"""Disassembler for the game's scene scripts (R0n.CC4 records), built from the interpreter 18dd:2489 and its 0x68 handlers.
Operand codes (what the handler reads through the 18dd read helpers):
  b = u8 (18dd:022a)   x = u8 that the game doubles (18dd:0242)   w = u16 (18dd:025e)   I = u16 variable index (18dd:0384)
  V = value operand (18dd:0418): 0B w = variable | 0C b = byte immediate | any other tag t, then w = word immediate
  R = s16 relative jump, relative to the address of the offset word itself (18dd:0288)
Variable-length: 'n:' count byte followed by repeated groups, 'z:' bytes until 0xFF.
Usage: python3 -I re/tools/script_parse.py [--dump file entry script]   (no args: check every R0n.CC4)"""
import struct, sys, os, glob

# op: (name, operand spec, one-line meaning)  -- spec letters as above; 'N(...)' count byte then groups; 'Z' list ended by 0xFF; '3N' special
OPS = {
 0x00: ('hang', '', 'handler is a bare RETF: IP not advanced, interpreter loops forever (never used)'),
 0x01: ('actor_turn_anim', 'b', 'owner state=0; start animation/direction b (168f:108c)'),
 0x02: ('end', '', 'script flags |= 0x20 (halted), yield'),
 0x03: ('jump', 'R', 'unconditional relative jump'),
 0x04: ('walk_x', 'x', 'owner walks to x=2*b (same y) via 1cc6:0250; if started: flags|=1 (wait for arrival), yield'),
 0x05: ('walk_y', 'b', 'owner walks to y=b (same x)'),
 0x06: ('loop', 'Rb', 'counter[+0xC]++; if < b jump else counter=0 and fall through (djnz style)'),
 0x07: ('set_pos', 'xb', 'place owner at (2*x, y) (168f:1ef4)'),
 0x08: ('sync', 'b', 'owner.[+0xA]=b; flags|=8; yield: rendezvous with script b (see 18dd:20c8)'),
 0x09: ('sleep', 'b', 'owner.[+0xA]=b; flags|=2; yield; one tick consumed per run until 0'),
 0x0a: ('if', 'IbVR', 'if (var OP value) continue else jump; OP: 0== 1!= 2> 3>= 4< 5<= 6 test(&) 7 or!=0 (signed 16-bit)'),
 0x0b: ('hang', '', 'unused (bare RETF)'),
 0x0c: ('hang', '', 'unused (bare RETF)'),
 0x0d: ('hang', '', 'unused (bare RETF)'),
 0x0e: ('if_player_in_rect', 'xbxbR', 'player (actor 0) box overlaps rect (2x1,y1,2x2,y2)? continue : jump'),
 0x0f: ('walk_rel_x', 'b', 'owner walks to player.x + b (same y)'),
 0x10: ('walk_rel_y', 'b', 'owner walks to player.y + b (same x)'),
 0x11: ('walk_rel', 'bb', 'owner walks to player.pos + (s8,s8), clipped by 1cc6:0170'),
 0x12: ('player_control', 'b', 'b==0: clear [6098], [2E28]=0xF, 168f:11f2(player); else [2E28] |= DS:4570[b]'),
 0x13: ('player_free', '', '[2E28]=0; if player state[+0x6]==2 -> 0'),
 0x14: ('face_player', '', 'owner state=0; direction from 168f:10dc toward player; 168f:108c'),
 0x15: ('set_owner', 'b', 'this script now controls actor b (script rec +8)'),
 0x16: ('set_walk_area', 'bN2', 'n=b, then n pairs (x,b) -> DS:41A8; 168f:0f3a'),
 0x17: ('set_exits', 'bN5', 'n=b, then n rows (b,b,b,x,x) -> exit table DS:3090 (8-byte rows); DS:2DFC=n'),
 0x18: ('hang', '', 'unused'),
 0x19: ('add_hotspot_b', 'bxb', 'free slot of DS:32FE table: id=b, active, type 0, x(*2), b'),
 0x1a: ('set_3d60', '', '[3D60]=1'),
 0x1b: ('start_script', 'b', 'if b < script count: reset script b to its start (18dd:00be) and clear its halt flag'),
 0x1c: ('stop_script', 'b', 'script b flags |= 0x20'),
 0x1d: ('start_scripts', 'Z', 'list of script numbers ended by 0xFF: start each'),
 0x1e: ('effect_seq', 'bbwbbS3', 'b1,b2,w,b4,b5 then b5 triples; [3D5A]=b5; calls 1b34:10d1(b1,b2,w,b4); yield'),
 0x1f: ('set', 'IV', 'var = value'),
 0x20: ('add', 'IV', 'var += value'),
 0x21: ('sub', 'IV', 'var -= value'),
 0x22: ('talk_on', '', 'owner actor [+0x17]=8'),
 0x23: ('talk_off', '', 'owner actor [+0x17]=0'),
 0x24: ('walk_to', 'xb', 'owner walks to (2*x, y) via 1cc6:0250; if started flags|=1, yield'),
 0x25: ('black_screen', '', '[2E22]=1, brightness [2E06]=0'),
 0x26: ('brightness', 'b', '[2E06]=b, scale palette, set palette'),
 0x27: ('wait_player_out_of_rect', '', 'uses rect saved by op 0x28; while player overlaps it: yield'),
 0x28: ('wait_player_in_rect', 'xbxb', 'saves rect in script rec +0xE..+0x14; if player not overlapping: IP back to this op, yield'),
 0x29: ('actor_release', '', 'owner!=0: [+0x1A]=0; if [+0xB]!=0xFF 168f:0173(actor)'),
 0x2a: ('set_actor_2c', 'xx', 'actor[+0x2C]=2*b, [+0x2E]=2*b'),
 0x2b: ('set_actor_30', 'bb', 'actor[+0x30]=b, [+0x31]=b'),
 0x2c: ('next_scene', 'b', 'DS:2DFA = b (0xFF -> 0xFFFF)'),
 0x2d: ('actor_anim', 'bb', 'owner [+0xC]=b1 [+0x12]=0 [+6]=2 [+0x14]=[+0xE]=b2'),
 0x2e: ('jingle', 'b', 'music jingle b (1d54:0103)'),
 0x2f: ('set_3d5e', 'b', '[3D5E]=b'),
 0x30: ('place_at_player', '', 'owner placed at player (x, y+1)'),
 0x31: ('hang', '', 'unused'),
 0x32: ('native_call', 'bxb', 'x -> [5E62], b -> [5E64]; far call through DS:4554[4*b]'),
 0x33: ('zoom', 'xbb', 'zoom centre [2E1E]=2*x, [2E20]=b, mode [3D46]=b3 (tick calls 2004:0322/02A9/0236 for modes 1/2/3); old!=0 && new==0 -> [3D38]=1'),
 0x34: ('zoom_actor', 'bb', 'zoom centre = position of actor b; mode [3D46]=b2'),
 0x35: ('choice_menu', 'wxbbMENU', 'w -> [60B6], x,b -> [5E58],[5E5A], n=b -> [5E66]; then n x (w text, R target); yield flag 0x10'),
 0x36: ('say', 'wb', 'text w spoken by owner (1d49), [60E8]=b'),
 0x37: ('set_3d3e', '', '[3D3E]=1'),
 0x38: ('or', 'IV', 'var |= value'),
 0x39: ('and', 'IV', 'var &= value'),
 0x3a: ('background', 'x', 'DS:2E14=2*b; load background pair (1b34:159a)'),
 0x3b: ('set_2e2a', 'b', '[2E2A]=b'),
 0x3c: ('add_table_3544', 'bbbb', 'entry (b,b,b,b) appended to DS:3544 (count DS:3542)'),
 0x3d: ('if_flag_60e4', 'R', '[60E4]==0 ? jump : clear flag and continue'),
 0x3e: ('if_flag_60e4_near', 'bR', '[60E4]==0 ? jump : (player near actor b (tol 40,40) ? clear, continue : jump)'),
 0x3f: ('if_flag_60e4_rect', 'xbxbR', '[60E4]==0 ? jump : (player in rect ? clear, continue : jump)'),
 0x40: ('if_flag_60e2', 'R', 'as 0x3d with DS:60E2'),
 0x41: ('if_flag_60e2_near', 'bR', 'as 0x3e with DS:60E2'),
 0x42: ('if_flag_60e2_rect', 'xbxbR', 'as 0x3f with DS:60E2'),
 0x43: ('lightning_bolt', 'xbxb', 'row (x1,y1,x2,y2) appended to DS:5EF2 (count DS:3D42); 1d54:04a4 draws it as a lightning bolt for one frame'),
 0x44: ('patch_table_3544', 'bb', 'for entries (b1,b2): entry[2]=entry[0]'),
 0x45: ('set_actor_1c', 'b', 'owner actor [+0x1C]=b'),
 0x46: ('set_actor_1e', 'xb', 'owner [+0x1E]=2*x, [+0x20]=b'),
 0x47: ('nop', '', 'opcode byte only'),
 0x48: ('anim0_jump', 'R', 'owner [+0xC]=0 then relative jump'),
 0x49: ('set_rect_5e4c', 'xbxb', '[60D8]=1; rect -> DS:5E4C..5E52'),
 0x4a: ('set_actor_0a', 'b', 'owner actor byte [+0xA]=b'),
 0x4b: ('hang', '', 'unused'),
 0x4c: ('op4c', 'b', 'call 18dd:1568(b) (empty), [3D3E]=1, yield'),
 0x4d: ('music', 'b', 'b==0xFF stop (1d54:002c) else play song b (1d54:006e)'),
 0x4e: ('music_volume', 'b', '1d54:000f(b)'),
 0x4f: ('random', 'b', 'DS:5E74 (script variable 33) = random(b): 0 if b<2 else rand%b (168f:0762, checked in the code)'),
 0x50: ('next_chapter', 'b', 'DS:2DF4=b, yield'),
 0x51: ('skip_xbxb', 'xbxb', 'operands read and discarded'),
 0x52: ('say_actor', 'bwb', 'actor b says text w, talk anim b (1e18)'),
 0x53: ('set_3d4a', '', '[3D4A]=1, yield'),
 0x54: ('add_hotspot_w', 'wxb', 'as 0x19 but id is a word, type 1'),
 0x55: ('nop', '', 'opcode byte only'),
 0x56: ('wait_click', '', 'busy-wait for mouse button release/press (DS:5A04/5A06/5A0C)'),
 0x57: ('anim_wait', 'b', 'play animation b, flags|=4 until its last frame, yield'),
 0x58: ('anim', 'b', 'owner 168f:0f68(b), state=2'),
 0x59: ('dialogue_line', 'bwbb', 'speech with actor 0xA (see contract)'),
 0x5a: ('set_owner_release', 'b', 'as 0x15, then 168f:0fd9(owner,0xFFFF) if owner!=0'),
 0x5b: ('actor_cmd_5b', 'b', 'actor [+0xB] = 168f:0484([3D5E], b); [3D5E]=0'),
 0x5c: ('set_actor_32', 'b', 'owner actor [+0x32]=b'),
 0x5d: ('fade_in', 'b', 'DS:6096=b step, DS:6084=1'),
 0x5e: ('fade_out', 'b', 'DS:6096=b step, DS:6084=2'),
 0x5f: ('fade_group', 'bb', 'fade palette group b1 to level b2 (18dd:0a12)'),
 0x60: ('set_text_table', 'b', 'DS:2E16=b (language-file entry = b+3 in 168f:0a97), then 1f04:00d9 (loads the NAR narration file: comet calls it setNarFileIndex)'),
 0x61: ('if_near', 'bbbR', 'owner near actor b1 (tolerances b2,b3) ? continue : jump'),
 0x62: ('remove_hotspot', 'b', 'DS:32FE rows with id==b and active: clear'),
 0x63: ('sample', 'b', 'play sample b once'),
 0x64: ('sample_repeat', 'bb', 'play sample b1 repeating, b2 loops'),
 0x65: ('red_palette', 'b', '1d54:0211(b)'),
 0x66: ('white_palette', 'b', '1d54:01b4(b)'),
 0x67: ('hang', '', '[3D58]=0 and RETF without advancing IP (never used)'),
}


class Bad(Exception):
    pass


def parse_value(d, p):
    t = d[p]
    if t == 0x0b:
        return ('var', struct.unpack_from('<H', d, p + 1)[0]), p + 3
    if t == 0x0c:
        return ('b', d[p + 1]), p + 2
    return ('w', struct.unpack_from('<H', d, p + 1)[0]), p + 3


def parse_op(d, p, end):
    """Return (op, args, next_p). Raises Bad."""
    if p >= end:
        raise Bad('ran past end')
    op = d[p]
    if op > 0x67:
        raise Bad(f'opcode {op:02x} > 0x67 at {p}')
    name, spec, _ = OPS[op]
    q = p + 1
    args = []
    def need(n):
        if q + n > end:
            raise Bad(f'operand of {name} crosses end')
    i = 0
    while i < len(spec):
        c = spec[i]
        if c in 'bx':
            need(1); args.append(d[q]); q += 1
        elif c == 'w':
            need(2); args.append(struct.unpack_from('<H', d, q)[0]); q += 2
        elif c == 'I':
            need(2); args.append(('V', struct.unpack_from('<H', d, q)[0])); q += 2
        elif c == 'V':
            need(1)
            v, q = parse_value(d, q) if q + 3 <= end or d[q] == 0x0c else (None, q)
            if v is None:
                raise Bad('value operand crosses end')
            if q > end:
                raise Bad('value operand crosses end')
            args.append(v)
        elif c == 'R':
            need(2); args.append(('rel', q, q + struct.unpack_from('<h', d, q)[0])); q += 2
        elif c == 'Z':
            lst = []
            while True:
                need(1); v = d[q]; q += 1
                if v == 0xff:
                    break
                lst.append(v)
            args.append(lst)
        elif c == 'N':
            # N2 / N5: count already read as last arg, groups of 2 / 5 bytes; "N" sits after the b in spec
            i += 1; g = int(spec[i]); n = args[-1]
            need(n * g); args.append(list(d[q:q + n * g])); q += n * g
        elif c == 'S':
            i += 1; need(3 * args[-1] if False else 0)
            n = args[4]; need(3 * n); args.append(list(d[q:q + 3 * n])); q += 3 * n
        elif spec[i:] == 'MENU':
            n = args[-1]
            opts = []
            for _ in range(n):
                need(4)
                t = struct.unpack_from('<H', d, q)[0]
                off = struct.unpack_from('<h', d, q + 2)[0]
                opts.append((t, q + 2 + off)); q += 4
            args.append(opts)
            break
        else:
            raise Bad('spec ' + spec)
        i += 1
    return op, args, q


def disasm(d, start, end):
    p = start; out = []
    while p < end:
        op, args, q = parse_op(d, p, end)
        out.append((p, op, args, q)); p = q
    return out


def records(path):
    d = open(path, 'rb').read()
    n = struct.unpack_from('<I', d, 0)[0] // 4
    offs = list(struct.unpack_from('<%dI' % n, d, 0)) + [len(d)]
    return d, offs


def scripts_of(rec):
    cnt = struct.unpack_from('<H', rec, 0)[0] // 2
    offs = list(struct.unpack_from('<%dH' % cnt, rec, 0)) + [len(rec)]
    return offs


if __name__ == '__main__':
    base = '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'
    if len(sys.argv) > 1 and sys.argv[1] == '--dump':
        f, e, s = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        d, offs = records(os.path.join(base, f))
        rec = d[offs[e]:offs[e + 1]]
        so = scripts_of(rec)
        for p, op, args, q in disasm(rec, so[s], so[s + 1]):
            print(f'{p:04x}  {OPS[op][0]:24s} {args}')
        sys.exit()
    tot = ok = 0; bad = []; opcount = {}
    nrec = 0
    for f in sorted(glob.glob(base + '/R0?.CC4')):
        d, offs = records(f)
        for e in range(len(offs) - 1):
            rec = d[offs[e]:offs[e + 1]]
            if len(rec) < 2:
                bad.append((os.path.basename(f), e, -1, 'empty record')); continue
            nrec += 1
            so = scripts_of(rec)
            for s in range(len(so) - 1):
                tot += 1
                try:
                    lst = disasm(rec, so[s], so[s + 1])
                    for _, op, _, _ in lst:
                        opcount[op] = opcount.get(op, 0) + 1
                    ok += 1
                except Bad as ex:
                    bad.append((os.path.basename(f), e, s, str(ex)))
                except (IndexError, struct.error) as ex:
                    bad.append((os.path.basename(f), e, s, 'read error ' + str(ex)))
    print(f'records {nrec}, scripts {tot}, parsed exactly to slot {ok}, failed {len(bad)}')
    for b in bad[:40]:
        print(' ', b)
    used = sorted(opcount)
    print('opcodes used:', len(used), 'of 104; unused:', [hex(i) for i in range(0x68) if i not in opcount])
    print({hex(k): opcount[k] for k in used})

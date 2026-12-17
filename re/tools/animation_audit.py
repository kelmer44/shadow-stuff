#!/usr/bin/env python3
"""Static audit of actor animations: which animation numbers do the scene scripts ask of each sprite, and does the sprite have them?
Per scene, flow-insensitive: the owner of a script starts as actor 0 and follows ops 0x15 / 0x5A; op 0x5B (kind 0 = A0n.PAK) gives that actor a sprite.
An actor can therefore have several candidate sprites in a scene (different scripts or story branches load different ones).
Animation numbers come from ops 0x01 (turn/start anim, also a direction), 0x2D, 0x57, 0x58 (owner), 0x52 (talk anim of actor b), 0x1E (clip: entry, anim).
Animations the CODE chooses (standing 0-3, walking 4-7 for walkers, talk animations 1-3 of the portrait, the talk list of a speaking actor) are not in scripts,
so "never asked for by a script" is only a candidate list.
Usage: python3 -I re/tools/animation_audit.py [install dir]"""
import os, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import script_parse as sp, pakdec, va2anim

BASE = sys.argv[1] if len(sys.argv) > 1 else '/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW'


def counts(ch):
    d = Path(f'{BASE}/A0{ch}.PAK').read_bytes(); out = {}
    for e in pakdec.entries(d):
        data = d[e[7]:e[7] + e[2]] if e[4] == 0 else pakdec.implode(d[e[7]:e[7] + e[2]], e[3], *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](e[5]))[0]
        name = e[6][2:].split(b'\0')[0].decode('latin1')
        anims = va2anim.parse_animations(data)[0] if name.endswith('VA2') else []
        out[e[0]] = (name, [len(a[1]) for a in anims])
    return out


def main():
    print(f'## {BASE}')
    for ch in range(10):
        f = f'{BASE}/R0{ch}.CC4'
        if not os.path.exists(f): continue
        info = counts(ch); d, offs = sp.records(f)
        asked = defaultdict(set)          # sprite id -> animations asked by actor ops (any scene)
        clipasked = defaultdict(set)      # entry -> anims asked by clips
        asked_by_scene = defaultdict(list)
        bad = []
        portrait = defaultdict(set)
        for sc in range(len(offs) - 1):
            rec = d[offs[sc]:offs[sc + 1]]
            if len(rec) < 2: continue
            so = sp.scripts_of(rec); sprites = defaultdict(set); refs = []
            for s in range(len(so) - 1):
                kind = 0; owner = 0; cur = {}
                for p, op, a, q in sp.disasm(rec, so[s], so[s + 1]):
                    if op in (0x03, 0x02, 0x50): cur = {}              # end of a straight run: the next instruction is a branch target, not a continuation
                    if op == 0x2f: kind = a[0]
                    elif op == 0x5b:
                        if kind == 0: sprites[owner].add(a[0]); cur[owner] = a[0]
                        else: cur.pop(owner, None)          # a sprite of another kind (not A0n.PAK): unknown to this audit
                        kind = 0
                    elif op in (0x15, 0x5a): owner = a[0]
                    elif op == 0x59: portrait[sc].add(a[3])
                    elif op in (0x01, 0x2d, 0x57, 0x58): refs.append((owner, op, a[0], s, p, cur.get(owner)))
                    elif op == 0x48: refs.append((owner, op, 0, s, p, cur.get(owner)))
                    elif op == 0x52 and a[2] != 0xff: refs.append((a[0], op, a[2], s, p, cur.get(a[0])))   # 0xFF = no talk animation
                    elif op == 0x1e:
                        clipasked[a[0]].add(a[1])
                        if a[0] in info and a[1] >= len(info[a[0]][1]): bad.append((sc, s, f'clip entry {a[0]} {info[a[0]][0]} anim {a[1]} >= {len(info[a[0]][1])}'))
            for owner, op, n, s, p, now in refs:
                cands = sprites.get(owner, set())
                if now is not None:                    # the same script loaded this actor's sprite before the call: exact
                    asked[now].add(n)
                    if now in info and n >= len(info[now][1]): bad.append((sc, s, f'op {op:#x} actor {owner} anim {n}: sprite #{now} {info[now][0]} has only {len(info[now][1])} animations'))
                else:                                   # sprite set by another script: counts for every candidate, never reported as an error
                    for c in cands: asked[c].add(n)
            for c in set().union(*sprites.values()) if sprites else ():
                asked_by_scene[c].append(sc)
        print(f'\n# chapter {ch}')
        for b in bad[:40]: print('  out of range: scene %d script %d: %s' % b)
        if len(bad) > 40: print(f'  ... {len(bad) - 40} more')
        for c in sorted(asked_by_scene):
            if c not in info or not info[c][1]: continue
            name, cnt = info[c]
            miss = [i for i in range(len(cnt)) if i not in asked[c]]
            print(f'  actor sprite A0{ch} #{c} {name}: {len(cnt)} animations, scripts ask for {sorted(asked[c])}; never asked: {miss}')
        clips = [(e, info[e][0], len(info[e][1]), sorted(clipasked[e]), [i for i in range(len(info[e][1])) if i not in clipasked[e]]) for e in sorted(clipasked) if e in info]
        for e, n, k, a, m in clips: print(f'  clip entry A0{ch} #{e} {n}: {k} animations, clips play {a}; never played: {m}')


main()

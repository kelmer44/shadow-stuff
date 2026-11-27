#!/usr/bin/env python3
"""Case generator for kind=scriptop (harness H2, worklist rows P027 and P028): one script command, run by the ORIGINAL interpreter (18dd:2489 and the
real handler, in Unicorn through the Step 33 harness tools/emu_script_cmds.py) on a random game state, against the engine's own handler on the same state.
  op 0x11  actor walks to hero + (dx, dy), operands are two BYTES. Observed: the destination the original hands to its walk routine (the call
           walk_to(owner, x, y) in the call log, after the clamp 1cc6:0170 that runs inside the handler); engine: Actor::_walkDestX / _walkDestY
           after o1_actorWalkToMainActorXY (collisions of the actor disabled, so Actor::startWalking adds no second filter).
  op 0x61  if actor b1 is near the script's owner, with tolerances b2, b3. Observed: fell through / jumped (the original writes a different script variable
           in each branch; the engine: where the instruction pointer ends).
State exported to the engine: the 11 actor records (x, y, half width byte +0x15, half height byte +0x16), the script owner (record byte +8), the
320-byte floor table (DS:339E). Every random state the generator uses is also run through the Step 33 model (it must agree with the real code, as
Step 33 showed on 3 seeds), so the expectation is the original's, double-checked.
Run with the project venv (needs unicorn):  re/.venv/bin/python gen/gen_scriptop.py [cases per op]
"""
import random, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
from portlib import CaseWriter
import emu_script_cmds as E
from step33_common import Env, real_call, U16, W16
from step33_cmd_model import Cmd, ACT, REC, SC, START


def one(rig, rnd, op):
    d = E.prep_ds(rnd, rig, op, 0)
    d[0x3B2A:0x3B2E] = bytes(4)                                   # the two marker variables the programs set: 0 so that 'fell' / 'jumped' is unambiguous
    prog = E.assemble(E.ops_table(rnd, d)[op](), op)
    ea = E.env_for(rnd); env_r = Env(**ea); env_m = Env(**ea)
    E.install(rig, env_r); rig.reset(d)
    rig.uc.mem_write(SC * 16, bytes(0x400)); rig.uc.mem_write(SC * 16 + START, prog); rig.uc.mem_write(E.FAR * 16, bytes(0x1000))
    res = real_call(rig, 0x18DD, 0x2489, (1,), max_ins=400000)
    if res[0] != 'ok': return None
    far = {E.FAR: bytearray(0x1000)}; mm = E.Mem(d); model = Cmd(mm, prog, 1, b'', env_m, far, None)
    model.run()
    if rig.ds() != bytearray(mm.b[:0xF000]) or rig.log != model.log: return 'MODEL'   # the real code and the Step 33 model must agree
    return d, prog, rig


def main(n):
    rig = E.new_runner(); rnd = random.Random(2026)
    w = CaseWriter('scriptop'); made = {0x11: 0, 0x61: 0}; skipped = {0x11: 0, 0x61: 0}; model_bad = 0
    stats = {0x11: {'neg': 0}, 0x61: {'fell': 0, 'jumped': 0, 'owner_not_hero': 0}}
    while min(made.values()) < n:
        for op in (0x11, 0x61):
            if made[op] >= n: continue
            r = one(rig, rnd, op)
            if r is None: skipped[op] += 1; continue
            if r == 'MODEL': model_bad += 1; continue
            d, prog, rg = r
            owner = d[REC + 0x16 + 8]
            A = ACT + 0x34 * owner
            common = dict(op=op, owner=owner, prog=prog.hex(), dir='/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW',
                          acts=b''.join(struct.pack('<HHBB', U16(d, ACT + 0x34 * i), U16(d, ACT + 0x34 * i + 2), d[ACT + 0x34 * i + 0x15], d[ACT + 0x34 * i + 0x16]) for i in range(11)).hex(),
                          bounds=bytes(d[0x339E:0x339E + 320]).hex())
            if op == 0x11:
                walk = [e for e in rg.log if e[0] == 'walk_to']
                if len(walk) != 1: skipped[op] += 1; continue
                _, who, x, y = walk[0][:4]
                if who != owner or (x, y) == (U16(d, A), U16(d, A + 2)): skipped[op] += 1; continue      # the engine returns early when already there
                stats[op]['neg'] += (prog[1] >= 0x80) + (prog[2] >= 0x80)
                w.add(f'op11:{made[op]}', 'scriptop', None, group='op11', exp_x=x, exp_y=y, **common)
            else:
                ds = rg.ds()
                v1 = struct.unpack_from('<H', ds, 0x3B2A)[0]; v2 = struct.unpack_from('<H', ds, 0x3B2C)[0]
                out = 'fell' if v1 == 1 else 'jumped' if v2 == 1 else None
                if out is None: skipped[op] += 1; continue
                stats[op][out] += 1; stats[op]['owner_not_hero'] += owner != 0
                w.add(f'op61:{made[op]}', 'scriptop', None, group='op61', exp_out=out, **common)
            made[op] += 1
    p = w.close()
    print(f'{w.n} scriptop cases written to {p}; skipped {skipped}; real != Step 33 model in {model_bad} states; coverage {stats}')
    if model_bad: sys.exit('the real code and the model disagree: the generator set-up is wrong')

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1500)

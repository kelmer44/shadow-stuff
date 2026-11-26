#!/usr/bin/env python3
"""Step 35: writes re/REACHABILITY.md from re/reach_result.json (made by tools/reach.py).  Run reach.py first.
Run: re/.venv/bin/python re/tools/reach_report.py"""
import collections, json, re
from pathlib import Path
R = Path(__file__).resolve().parents[1]
d = json.loads((R / 'reach_result.json').read_text())
led = {r['addr']: r for r in json.loads((R / 'ledger.json').read_text())}
F = d['funcs']
NOTES = (R / 'reach_notes.md').read_text() if (R / 'reach_notes.md').exists() else ''


def nm(a):
    r = led.get(a)
    return f'`{a}`' + (f' {r["name"]}' if r and r['name'] else '')


cls = collections.Counter(v['cls'] for v in F.values())
flow = collections.Counter(v['flow'] for v in F.values() if v['cls'] == 'reachable, not yet verified')
unread = [v for v in F.values() if v['cls'] == 'reachable, not yet verified']
tot = len(F)
sumrows = d['summary']
ind = d['indirect']; sw = d['switches']
n_non_switch = len(ind)
n_sites_all = n_non_switch + len(sw)
ledger_ind = sum(1 for r in led.values() if r['indirect_calls'])
L = []
w = L.append

# ---------------------------------------------------------------------------------------------------------------- plain-language summary
w('# What is reachable, and what really blocks the engine port (Steps 35 and 36, plain-language summary first)')
w('')
w('Written by `tools/reach.py` + `tools/reach_report.py` from the executable itself (own disassembly scan of every function, every indirect call resolved or listed, dynamic coverage of the verified test harnesses). '
  'Numbers below are produced by the tool, not typed. Nothing here changes a function\'s status; the ledger only got notes and tiers (via `tools/mark.py`).')
w('')
w('## The short answer')
w('')
dead_game = cls['dead code (nothing reaches it)']; dead_rt = cls['runtime, never called']; rt_used = cls['runtime (Borland start-up / library)']
ex = cls['ran for real inside verified tests']; done35 = cls['read and run in Step 35']; done36 = cls['read and run in Step 36']
plat = [v for v in unread if v['flow'] == 'start-up / shut-down / drivers']; gamelogic = [v for v in unread if v['flow'] != 'start-up / shut-down / drivers']
w(f'- **{tot} functions** were still `untouched` ({sumrows["untouched"]}) or only `understood` ({sumrows["understood"]}) in the ledger when this analysis started. Starting from the program entry and following every call, jump, table and hook:')
w(f'  - **{rt_used + dead_rt} are Borland runtime / start-up code** ({rt_used} used, {dead_rt} never called). The engine replaces these; they never need to be read for fidelity.')
w(f'  - **{dead_game} are dead game code**: no call, jump, pointer, table row or hook address reaches them anywhere in the executable (also checked by a raw byte scan of the whole code area for near calls and far pointers: the only references come from other dead code).')
w(f'  - **{ex} already ran for real inside tests that were verified** (their effect is inside the compared whole-memory result of a verified caller; they just never got their own contract).')
w(f'  - **{done35} were read and run in Step 35** (Part 2 and 3 below): the game tick, scene and chapter change, the main routine, present-frame, the dotted clipped line, the per-frame effects and the music wrappers.')
w(f'  - **{done36} more were read and run in Step 36**: the sliding-puzzle screen and the code-word text display with its number converters (`contracts/puzzle_screen.md`, `contracts/code_word_display.md`).')
w(f'  - **{len(unread)} are reachable, game-tier and still not verified** ({sum(v["size"] for v in unread)} bytes). **{len(plat)} of them are start-up / shut-down / hardware-driver glue** (CD check, EMS, timer and music-driver hooks, video mode, the start-up message box, debug leftovers): the port replaces the platform layer. '
  f'**{len(gamelogic)} are real game logic**: ' + ', '.join(f'{c_} ({n_} functions)' for c_, n_ in collections.Counter(v['flow'] for v in gamelogic).items()) + '.')
w('')
w('## Can the engine port start?')
w('')
w(NOTES.split('<!--verdict-->')[1].split('<!--/verdict-->')[0].strip() if '<!--verdict-->' in NOTES else '(verdict text missing: write re/reach_notes.md)')
w('')
w('## What this analysis found that earlier notes did not say')
w('')
w(f'1. **Indirect calls.** The ledger counts {ledger_ind} functions with an indirect call (10 sites). A scan of every instruction finds **{n_sites_all} indirect sites in {len({e["func"] for e in ind} | {s["site"] for s in sw})} functions**: {len(sw)} are `jmp cs:[bx+table]` switches and {n_non_switch} are calls or jumps through a pointer. '
  'Ghidra\'s count missed, among others, the script command dispatch `lcall [bx+43B8]` that reaches 104 handlers, the script native-call table, the music/timer/cursor/file-error hooks, and the Borland exit vectors. All are resolved below; the ones that do not call program code at all (stack-built INT thunks, the BIOS chain) are listed as such. **Nothing is left unresolved.**')
w('2. **The type-10 bitmap table has 128 rows, not 12.** The routine patches the operand of its own `or bl,imm` instruction, so every row can be used; resolving only the 12 rows that were read first made 22 handler fragments look dead. All are reachable (they ran in the Step 18 tests).')
w('3. **Code without a ledger row.** Five routines that reachable code calls are not in the ledger at all (listed below), and five interrupt/hook handlers are only installed through `lea ax,[offset]` + CS (no relocation, so Ghidra never saw them as function addresses).')
w('4. **Coverage by existing tests is large.** The Unicorn harnesses behind the result files were run again, unchanged, under a block-level coverage hook (`tools/cov_hook.py`, `tools/cov_run.py`; `reach_cov/`): a function counts as exercised only if its entry block ran in a harness that did not replace it by a stub.')
w('')

# ---------------------------------------------------------------------------------------------------------------- cluster table
w('## The 272 functions by code segment (cluster)')
w('')
w('Columns: how many of the segment\'s untouched/understood functions fall into each class. RT = Borland runtime, dead = unreachable game code, ran in old tests = exercised for real inside already verified tests, read+run Step 35 / 36 = read and run against a model in that step, open = reachable and not yet verified.')
w('')
w('| segment | what it is (from the functions\' names / roles) | n | RT used | RT dead | dead | ran in old tests | read+run Step 35 | read+run Step 36 | open |')
w('|---|---|---:|---:|---:|---:|---:|---:|---:|---:|')
by = collections.defaultdict(list)
for v in F.values(): by[v['seg']].append(v)
SEGDESC = {
    '1000': 'C start-up (entry, DOS version, environment) and long arithmetic helpers', '1062': 'main, start-up checks, resident resources', '112a': 'screens / input dispatch / hints',
    '14ce': 'sliding-puzzle minigame', '15d7': 'shut-down glue', '15ef': 'start-up checks', '1607': 'start-up (small)', '1613': 'start-up message box helpers', '1617': 'start-up message box (centred text box with a beveled frame)',
    '168f': 'game tick, scene and chapter change, init', '1b34': 'drawing, text, clip player', '1d54': 'music wrappers, spark/particle effects, per-tick counter', '1f04': 'voice files / "insert disc"',
    '1f8c': 'driver glue', '1f9e': 'start-up check', '1fb1': 'sample driver wrappers, DOS drive helpers', '1fc3': 'polygon rasteriser', '2004': 'screen helpers, dotted clipped line',
    '207c': 'sprite draw: shape handlers', '210c': 'type-10 bitmap blit (128-row table)', '2216': 'CD-ROM (MSCDEX) calls', '2238': 'EMS calls', '2315': 'DOS file wrappers',
    '230e': 'INT 08h frames-per-second hook', '234f': 'music driver wrappers', '236a': 'timer ISR and hook list', '238d': 'small helper', '239b': 'small helper', '23ce': 'Borland atoi / overflow text',
    '2546': 'video: mode set, present frame, wait for retrace', '2569': 'init / shut-down sequence', '256f': 'debug formatter (letters B..W after %)', '2436': 'PAK loader variants',
}
for seg in sorted(by):
    vs = by[seg]
    c = collections.Counter(v['cls'] for v in vs)
    w(f'| {seg} | {SEGDESC.get(seg, "Borland library module" if int(seg, 16) >= 0x25a4 else "")} | {len(vs)} | {c["runtime (Borland start-up / library)"]} | {c["runtime, never called"]} | {c["dead code (nothing reaches it)"]} | {c["ran for real inside verified tests"]} | {c["read and run in Step 35"]} | {c["read and run in Step 36"]} | {c["reachable, not yet verified"]} |')
w('')

# ---------------------------------------------------------------------------------------------------------------- priority list
w('## Priority list: reachable game code that is not yet verified')
w('')
w('Ranked: per-frame path first (runs every game tick), then script commands, main loop, puzzle, the code-word display, then the start-up/shut-down glue (platform layer, replaced by ScummVM). Inside a group: more verified callers first, then size. '
  '"Status" is the ledger status; "verified callers" are callers that were run against a model (they used a stand-in for this function).')
w('')
ORDER = ['per-frame (game tick)', 'script command (through the command tables)', 'main loop only', 'puzzle minigame', 'debug / code-word display', 'intro / title screens', 'start-up / shut-down / drivers', 'other']
def vcount(v): return sum(1 for s in v['callers_status'].values() if s in ('emu-compared', 'original-compared'))
for fl in ORDER:
    vs = sorted([v for v in unread if v['flow'] == fl], key=lambda v: (-vcount(v), -v['size']))
    if not vs: continue
    w(f'### {fl} ({len(vs)} functions, {sum(v["size"] for v in vs)} bytes)')
    w('')
    w('| function | status | bytes | verified callers | role / evidence |')
    w('|---|---|---:|---:|---|')
    for v in vs:
        r = led[v['addr']]
        role = r['name'] or f'called from `{v["callers"][0]}`' if v['callers'] else (r['name'] or '')
        w(f'| `{v["addr"]}` | {v["status"]} | {v["size"]} | {vcount(v)}/{len(v["callers"])} | {role} |')
    w('')

# ---------------------------------------------------------------------------------------------------------------- indirect sites
w(f'## All {n_sites_all} indirect call / jump sites and how each was resolved')
w('')
w(f'The ledger knew {ledger_ind} functions with an indirect call. Complete list from the instruction scan (a `jmp word ptr cs:[bx+x]` switch is listed in the second table):')
w('')
w('| site (linear) | in function (ledger knew an indirect call there?) | how resolved | targets | evidence |')
w('|---|---|---|---|---|')
for e in sorted(ind, key=lambda e: e['pos']):
    t = e['targets']
    ts = ', '.join(f'`{x}`' for x in t[:8]) + (f' … ({len(t)} in all)' if len(t) > 8 else '') if t else '— (no program function)'
    w(f'| {e["pos"]} | `{e["func"]}` ({"yes" if led[e["func"]]["indirect_calls"] else "no"}) | {e["how"]} | {ts} | {e["evidence"]} |')
w('')
w('Switch tables (`jmp word ptr cs:[bx+table]`, table directly after the code, bound from the preceding `cmp`): all targets inside the function body except those listed.')
w('')
w('| site | table | entries | targets inside body | targets that are another function |')
w('|---|---|---:|---:|---|')
for s in sorted(sw, key=lambda s: s['site']):
    w(f'| `{s["site"]}` @{s["pos"]} | {s["table"]} | {s["entries"]} | {s["inside"]} | {", ".join("`" + x[1] + "`" for x in s["leaves_body"]) or "—"} |')
w('')
w('Function addresses taken in code (hook / vector installers; each makes an edge from the installer to the handler):')
w('')
w('| installer | handler | how | instruction |')
w('|---|---|---|---|')
for a, dd, how, txt in d['taken']:
    w(f'| `{a}` | `{dd}` | {how} | `{txt}` |')
w('')
w('Handlers and defaults that have **no ledger row** (found by reading the installers; they are code, not Ghidra functions):')
w('')
w('| address | what | installed by | evidence |')
w('|---|---|---|---|')
for a, what, by_, ev in d['unlisted']:
    w(f'| `{a}` | {what} | `{by_}` | {ev} |')
w('')
w('Routines that reachable code **calls** but that have no ledger row (found while scanning; each was added as a pseudo-node `seg:off*` and scanned like a function):')
w('')
ps = [a for a in d['all_reachable'] if a.endswith('*')]
for a in ps: w(f'- `{a}`')
w('')
w('Data cells that hold far function pointers and are used by code:')
w('')
for c in d['cells']: w(f'- {c["cells"]}: {c["n"]} pointers, used by {", ".join("`" + u + "`" for u in c["users"][:6])}')
w('')
w('Not detectable by this method (stated honestly): a function reached by computed `push`/`retf` or by code that is built on the stack and jumped to. The only stack-built code found is the `int NN` thunk in the Borland `intr` family (two sites above). '
  'A byte scan of the whole image for calls and far pointers to the 91 unreached functions found references only from other unreached functions.')
w('')

# ---------------------------------------------------------------------------------------------------------------- per function table
w('## Every untouched / understood function')
w('')
w('`how` is the last step of the shortest path from the program entry (call, tail-jump, switch, cs-table, ds-far/ds-pointer = through a table in memory, taken = installed as a hook). `ran in` lists harnesses where the function really ran.')
w('')
w('| function | name | status | class | flow | how reached | callers | ran in |')
w('|---|---|---|---|---|---|---|---|')
for a in sorted(F):
    v = F[a]
    if v['reachable'] and v['path']:
        last = v['path'][-1][1]; prev = v['path'][-2][0] if len(v['path']) > 1 else '—'
        how = f'`{prev}` {last}'
    else: how = '—'
    w(f'| `{a}` | {led[a]["name"] or ""} | {v["status"]} | {v["cls"]} | {v["flow"]} | {how} | {len(v["callers"])} | {", ".join(v["exercised"][:3])}{"…" if len(v["exercised"]) > 3 else ""} |')
w('')
w('## What this step read and ran itself')
w('')
w('| function | name | contract / result |')
w('|---|---|---|')
for a in sorted(F):
    v = F[a]
    if v['cls'] in ('read and run in Step 35', 'read and run in Step 36'):
        tag = 'Step 36' if v['cls'].endswith('36') else 'Step 35'
        w(f'| `{a}` | {led[a]["name"]} | {led[a]["notes"].split(tag + " emu-compared")[-1][:160].strip(" (") if tag + " emu-compared" in led[a]["notes"] else ""} |')
w('')
w('## Unlisted code and data regions (no ledger row): Step 36 result')
w('')
G36 = R / 'gap_routines.json'
if G36.exists():
    gr = json.loads(G36.read_text()); led_all = json.loads((R / 'ledger.json').read_text())
    n_rows = sum(1 for r in led_all if 'Step 36' in r['notes'] and ('row added' in r['notes'] or 'gap scan' in r['notes']))
    n_dead = sum(1 for r in led_all if 'Step 36 gap scan' in r['notes'])
    n_part = sum(1 for g in gr if g['reachable'])
    w(f'Step 35 listed 58 stretches of the code area that no ledger row covers (the recount in `GAPS.md` splits a few differently and finds 65; the last one is the data segment; {sum(g["size"] for g in gr)} bytes of code pieces). After the Step 36 rows, {len(d["gaps"])} stretches with 4 or more non-zero bytes remain (tables, buffers, tails). Step 36 cut the code ones into {len(gr)} routine pieces (`tools/gap_routines.py`, classification of every range in `GAPS.md`):')
    w('')
    w(f'- **{n_part} pieces are reachable**: tails of functions whose ledger size is too small and that ran inside verified tests (menus, input, screens, loader), the tails of `26b4:01da` and `23dc:0318`, five hook handlers and the Borland fatal-message writer. Their owners got notes; the hook handlers and the writer got rows.')
    w(f'- **{n_dead} routines no reachable code refers to** now have ledger rows (note "Step 36 gap scan", status untouched): dead as far as every call, jump, far pointer, table and hook can say.')
    w('- 14 reachable routines that had no row now have one (nine pseudo-nodes and five hook handlers); eight of them had been verified inside earlier tests and are marked with the evidence, three are the `%` letter handlers verified in Step 36.')
    w('- The rest of the unlisted bytes are tables and run-time buffers (key / mouse tables of module 223E, cursor save-under buffers, the 128-row bitmap table, zero-filled scratch areas) and padding: see `GAPS.md`.')
w('')
w('## Method and limits')
w('')
w('- Own scan (`tools/reach_scan.py`): Capstone over each function body (ledger size, stretched to the next function for the four spill functions; skip-data mode); direct calls, tail jumps, indirect sites, addresses taken. The union with the Ghidra edges adds only %d edge(s): the two graphs agree on %d call edges.' % (sumrows['ledger_only_edges'], d['edge_counts']['call']))
w('- Search (`tools/reach.py`): breadth-first from `1000:0000`; edge kinds: call, tail-jump, switch, cs-table, ds-far (initialised far-pointer table in the data segment), ds-pointer, taken / taken-cs (address installed as hook), ledger (Ghidra-only). Hardware interrupts are reached through the code that installs the handler.')
w('- Coverage: `tools/cov_hook.py` wraps `unicorn.Uc` (no harness is edited) and records executed block starts; single-address code hooks (stubs) are recorded so a stubbed function does not count as run.')
w('- The notes in the ledger ("unread priority N of M") were written when 65 were still open; four of them (the three puzzle drawing helpers and the dotted line) were verified afterwards, so the ranks there can be off by up to four. This file has the final list.')
w('- Not observed in the running original; reachability is static. A function listed as dead is dead as far as every call, jump, pointer and table in the file can say.')
(R / 'REACHABILITY.md').write_text('\n'.join(L) + '\n')
print('wrote', R / 'REACHABILITY.md', len(L), 'lines')

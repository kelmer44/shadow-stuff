#!/usr/bin/env python3
"""Generate re/CHECKLIST.md from re/ledger.json (run automatically by mark.py).
Adapted from the Tesoro project: addresses are real-mode seg:off, clusters are code segments."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["untouched", "decompiled", "understood", "ported", "emu-compared", "original-compared", "replaced"]
DONE = {"ported", "emu-compared", "original-compared", "replaced"}      # box checked
RANK = {s: i for i, s in enumerate(ORDER)}

rows = json.loads((ROOT / "ledger.json").read_text())
game = [r for r in rows if r.get("tier", "game") == "game"]
other = [r for r in rows if r.get("tier", "game") != "game"]
cnt = lambda rs, s: sum(r["status"] == s for r in rs)

def box(r): return "x" if r["status"] in DONE else " "
def label(r): return f"`{r['addr']}` {r['name'] or r['ghidra_name']}"

out = ["# Function checklist", "",
       "Generated from `ledger.json` by `tools/make_checklist.py`. Update with `tools/mark.py` (see its docstring); never edit by hand.",
       "`[x]` means a reference implementation exists (so far the Python tools in `re/tools/`; later the engine C++) **and** it was compared "
       "with the original code. The status says how far a function got: untouched < decompiled < understood < ported < emu-compared "
       "< original-compared (`replaced` = a ScummVM service covers it). Names: `confirmed_` = two independent proofs, `inferred_` = read from code.", ""]
tot = len(game)
out += [f"## Overall (game code: {tot} functions)", "", "| Stage | Count | Share |", "|---|---|---|"]
for s in ORDER[:-1]:
    k = sum(RANK[r["status"]] >= RANK[s] and r["status"] != "replaced" for r in game) + cnt(game, "replaced")
    out.append(f"| {s} or later | {k} | {100 * k // tot if tot else 0}% |")
out += [f"| replaced by a ScummVM service | {cnt(game, 'replaced')} | |", ""]
by_status = ", ".join(f"{s} {cnt(game, s)}" for s in ORDER if cnt(game, s))
out += [f"Current counts: {by_status}.", "", "## Game code by cluster (one cluster = one code segment)", ""]
cl = defaultdict(list)
for r in game: cl[r["cluster"]].append(r)
for c in sorted(cl):
    rs = sorted(cl[c], key=lambda r: (r["depth"], r["addr"]))
    d = sum(r["status"] in DONE for r in rs); u = sum(RANK[r["status"]] >= RANK["understood"] for r in rs)
    out.append(f"### Cluster {c[4:]}: {len(rs)} functions, {u} understood or later, {d} compared")
    out.append("")
    for r in rs:
        extra = f" — {r['notes']}" if r["notes"] else ""
        eng = f" → `{r['engine']}`" if r["engine"] else ""
        ints = f" · int {','.join(r['ints'])}" if r["ints"] else ""
        out.append(f"- [{box(r)}] {label(r)} · depth {r['depth']} · {r['size_bytes']} B · {r['lines']} lines{ints} · **{r['status']}**{eng}{extra}")
    out.append("")
out += ["## Runtime (tier `runtime`)", "",
        f"{len(other)} functions set aside as C runtime or library code. They are not ported one by one: mark `replaced` when a ScummVM "
        "service covers them or `understood` when the game depends on their exact behaviour.", ""]
for r in other:
    out.append(f"- [{box(r)}] {label(r)} · {r['size_bytes']} B · **{r['status']}**" + (f" — {r['notes']}" if r["notes"] else ""))
(ROOT / "CHECKLIST.md").write_text("\n".join(out) + "\n")
print("checklist:", tot, "game functions;", sum(r["status"] in DONE for r in game), "compared;",
      sum(RANK[r["status"]] >= RANK["understood"] for r in game), "understood or later")

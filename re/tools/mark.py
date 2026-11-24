#!/usr/bin/env python3
"""Update hand-maintained ledger fields and regenerate re/CHECKLIST.md.

  re/.venv/bin/python re/tools/mark.py 14ce:0524 understood --name inferred_puzzle_screen --note "sliding puzzle"
  re/.venv/bin/python re/tools/mark.py 1000:010d replaced --tier runtime --note "C exit()"
Several addresses may be given before the status: mark.py 14ce:0005 14ce:0055 decompiled
Statuses: untouched decompiled understood ported emu-compared original-compared replaced
Also renames nothing in Ghidra: set the name there separately (bridge rename_function_by_address).
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

STATUSES = ["untouched", "decompiled", "understood", "ported", "emu-compared", "original-compared", "replaced"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items", nargs="+", help="addresses (seg:off) followed by a status")
    ap.add_argument("--name"); ap.add_argument("--note"); ap.add_argument("--engine"); ap.add_argument("--tier")
    ap.add_argument("--replace-note", action="store_true", help="replace the note instead of appending")
    a = ap.parse_args()
    status, addrs = a.items[-1], [x.lower() for x in a.items[:-1]]
    if status not in STATUSES: sys.exit(f"status must be one of {STATUSES}")
    for ad in addrs:
        if not re.fullmatch(r"[0-9a-f]{4}:[0-9a-f]{4}", ad): sys.exit(f"address must look like 14ce:0524, got {ad}")
    p = Path(__file__).resolve().parent.parent / "ledger.json"
    rows = json.loads(p.read_text()); by = {r["addr"]: r for r in rows}
    for ad in addrs:
        if ad not in by: sys.exit(f"unknown function {ad}")
        r = by[ad]; r["status"] = status
        if a.name and len(addrs) == 1: r["name"] = a.name
        if a.note: r["notes"] = a.note if (a.replace_note or not r["notes"]) else r["notes"] + " | " + a.note
        if a.engine and len(addrs) == 1: r["engine"] = a.engine
        if a.tier: r["tier"] = a.tier
    p.write_text(json.dumps(rows, indent=1))
    subprocess.run([sys.executable, str(Path(__file__).with_name("make_checklist.py"))], check=True)

main()

#!/usr/bin/env python3
"""Export every function from the running Ghidra MCP bridge (read-only HTTP GETs), real-mode addresses.

Writes re/export/<seg>_<off>.c (decompiled), .asm (disassembly), .xrefs (callers) and
re/export/functions.json (index, plus the segment table).
Usage: python3 -I re/tools/export_ghidra.py [--base http://127.0.0.1:8089] [--out re/export]
Adapted from the Tesoro exporter: addresses are `segment:offset` (e.g. 1000:010d), file names use `_`.
"""
import argparse, json, re, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def get(base, path, **q):
    url = f"{base}/{path}?{urllib.parse.urlencode(q, safe=':')}"
    with urllib.request.urlopen(url, timeout=300) as r:
        return r.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:8089")
    ap.add_argument("--out", default="re/export")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    funcs = []
    for line in get(a.base, "functions").splitlines():
        m = re.match(r"(.+) at ([0-9a-fA-F]{4}:[0-9a-fA-F]{4})$", line.strip())
        if m: funcs.append({"name": m.group(1), "addr": m.group(2).lower()})
    segs = []
    off = 0
    while True:
        t = get(a.base, "segments", offset=off, limit=200)
        ls = [l for l in t.splitlines() if l.strip()]
        segs += ls
        if len(ls) < 200: break
        off += 200

    def work(f):
        ad = f["addr"]; stem = ad.replace(":", "_")
        for kind, path in (("c", "decompile_function_by_address"), ("asm", "disassemble_function")):
            p = out / f"{stem}.{kind}"
            if p.exists() and not p.read_text().startswith("// ERROR"): continue
            try: t = get(a.base, path, address=ad)
            except Exception as e: t = f"// ERROR {e}"
            p.write_text(t)
        x = []; off = 0
        while True:
            try: t = get(a.base, "xrefs_to", address=ad, offset=off, limit=200)
            except Exception: t = ""
            lines = [l for l in t.splitlines() if l.strip()]
            x += lines
            if len(lines) < 200: break
            off += 200
        (out / f"{stem}.xrefs").write_text("\n".join(x))
        return ad

    with ThreadPoolExecutor(a.workers) as ex: list(ex.map(work, funcs))
    (out / "functions.json").write_text(json.dumps({"functions": funcs, "segments": segs}, indent=1))
    print(len(funcs), "functions exported to", out)


main()

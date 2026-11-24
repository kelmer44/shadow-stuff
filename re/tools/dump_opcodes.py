#!/usr/bin/env python3
"""Dump the script-opcode handler table (0x68 far pointers at DS:43B8, used by the interpreter 18dd:2489) with ledger names.
Usage: re/.venv/bin/python re/tools/dump_opcodes.py <SHADOW.EXE>"""
import sys, struct, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from emu_implode import load_image
img = load_image(sys.argv[1]); fn = {r['addr']: r['name'] for r in json.loads((Path(__file__).resolve().parents[1] / 'ledger.json').read_text())}
b = 0x27c4 * 16 - 0x10000
for i in range(0x68):
    off, seg = struct.unpack_from('<HH', img, b + 0x43b8 + 4 * i); a = f'{seg:04x}:{off:04x}'
    print(f'{i:02x} {a} {fn.get(a, "(no Ghidra function)")}')

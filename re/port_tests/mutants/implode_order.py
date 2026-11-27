#!/usr/bin/env python3
"""Mutant 'implode_order': unpack.cpp with the OTHER evaluation order of the distance expression
(distance high part first, low bits second). This is both the mutation check of the implode harness and the measurement of
row P002's claim ('with the other order 0 of 363 sampled entries decode'). Writes a patched COPY; the engine file is not touched."""
import sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
t = (src / 'unpack.cpp').read_text()
old = "int distanceLow = readBits(distBits);\n\t\t\tint distance = (distanceLow | (decodeSFValue(_distanceTree) << distBits)) + 1;"
new = "int hi = decodeSFValue(_distanceTree) << distBits; int lo = readBits(distBits); int distance = (lo | hi) + 1;"
assert t.count(old) == 1, 'engine line not found: the engine changed, update this mutant'
out.mkdir(parents=True, exist_ok=True)
(out / 'unpack.cpp').write_text(t.replace(old, new))

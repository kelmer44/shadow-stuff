#!/usr/bin/env python3
"""H2 mutant poly_trace: appends every call of the engine's polygon fill (colour, points) to the file named by the environment variable POLY_TRACE, to compare with the original's calls in the
co-run (re/corun/corun_polycalls.py). Not a wrong engine: a trace."""
import sys; from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
t = (src / "graphics.cpp").read_text()
a = '#include "comet/graphics.h"\n'
b = 'void CometSurface::drawFilledPolygonBody(Common::Array<Common::Point> &poly, byte color) {\n'
assert t.count(a) == 1 and t.count(b) == 1, "engine changed: update this mutant"
t = t.replace(a, '#define FORBIDDEN_SYMBOL_ALLOW_ALL\n#include <stdio.h>\n#include <stdlib.h>\n' + a)
t = t.replace(b, b + '''	if (const char *traceName = getenv("POLY_TRACE")) {
		FILE *f = fopen(traceName, "a");
		fprintf(f, "POLY %d %u", (int)color, (unsigned)poly.size());
		for (uint i = 0; i < poly.size(); ++i)
			fprintf(f, " %d,%d", (int)poly[i].x, (int)poly[i].y);
		fprintf(f, "\\n");
		fclose(f);
	}
''')
out.mkdir(parents=True, exist_ok=True)
(out / "graphics.cpp").write_text(t)

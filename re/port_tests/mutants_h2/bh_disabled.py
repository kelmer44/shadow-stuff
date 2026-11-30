#!/usr/bin/env python3
"""H2 mutant bh_disabled: an inverted box is stored as a disabled row (never hit). Mutation check of kind=blockhit."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''			_blockingRects.push_back(rect);
		}
	}
}

// Fills''', '''			if (rect.left > rect.right || rect.top > rect.bottom) {
				rect.right = rect.left;
				rect.bottom = rect.top;
			}
			_blockingRects.push_back(rect);
		}
	}
}

// Fills''', 'bh_disabled', "scene.cpp")

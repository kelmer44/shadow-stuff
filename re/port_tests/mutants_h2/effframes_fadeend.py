#!/usr/bin/env python3
"""H2 mutant effframes_fadeend: the text fade draws every frame one palette entry off (right number of frames, wrong last colour). Mutation check of kind=effectframes."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mutants"))
from _mk import patch
patch('''		drawBookPage(pageTextIndex, pageTextMaxIndex, fontColor);
		_vm->syncUpdate();
	}
}''', '''		drawBookPage(pageTextIndex, pageTextMaxIndex, fontColor + 1);
		_vm->syncUpdate();
	}
}''', 'effframes_fadeend', "comet_gui.cpp")

#!/usr/bin/env python3
"""H2 mutant ls_clock: the voice position is taken from the system clock, which keeps running while the mixer is paused. Mutation check of kind=lipsync."""
import sys; from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
t = (src / 'talktext.cpp').read_text()
for old, new in (('_vm->_mixer->getSoundElapsedTime(_vm->_sampleHandle)', '_vm->_system->getMillis() - mutVoiceStart'),
                 ('_talkieSpeechPlaying = true;\n', '_talkieSpeechPlaying = true;\n\t\tmutVoiceStart = _vm->_system->getMillis();\n'),
                 ('namespace Comet {\n', 'namespace Comet {\nstatic uint32 mutVoiceStart;\n')):
    assert t.count(old) == 1, 'engine line not found (ls_clock): the engine changed, update this mutant'
    t = t.replace(old, new)
out.mkdir(parents=True, exist_ok=True)
(out / 'talktext.cpp').write_text(t)

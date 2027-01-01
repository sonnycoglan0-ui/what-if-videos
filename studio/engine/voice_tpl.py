import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

import json as _j, re as _re
SAYMAP = {'Howay': 'How-A', 'howay': 'how-A', 'geet': 'gheet', 'Enceladus': 'En-sell-a-dus'}
def say(s):
    for a, b in SAYMAP.items(): s = _re.sub(r'\b' + a + r'\b', b, s)
    return s
SCENES = _j.load(open('script.json'))
SR = 24000
import os as _os
_M = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "models")
k = Kokoro(_os.path.join(_M, "kokoro.onnx"), _os.path.join(_M, "voices.bin"))
meta = []
for i, sc in enumerate(SCENES):
    parts, t, times = [np.zeros(int(.35 * SR))], .35, []
    for s in sc:
        a, _ = k.create(say(s), voice="bm_daniel", speed=1.0, lang="en-gb")
        times.append([t, t + len(a) / SR, s]); t += len(a) / SR + .3
        parts += [a, np.zeros(int(.3 * SR))]
    parts.append(np.zeros(int(.3 * SR)))
    audio = np.concatenate(parts).astype(np.float32)
    sf.write(f"a{i}.wav", audio, SR)
    meta.append({"dur": len(audio) / SR, "lines": times})
json.dump(meta, open("meta.json", "w"), indent=1)
print([round(m["dur"], 2) for m in meta])

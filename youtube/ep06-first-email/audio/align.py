# Finds the short pauses inside each narrated line (at commas and full stops),
# so captions and animation can follow the voice phrase by phrase, and trims the spoken
# words in timings.json (narrate.py) to the part where something is actually audible.
#   python3 -I align.py narration.wav ../timings.json ../timings.js
import json, sys, wave
import numpy as np

wav_path, json_path, js_path = sys.argv[1:4]
with wave.open(wav_path) as w:
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768

hop = sr // 100                                   # 10 ms frames
n = len(x) // hop
rms = np.sqrt((x[: n * hop].reshape(n, hop) ** 2).mean(axis=1) + 1e-12)
silent = 20 * np.log10(rms) < -42                 # quieter than -42 dBFS

timings = json.load(open(json_path))
for s in timings["segments"]:
    a, b = int(s["start"] * 100), int(s["end"] * 100)
    pauses, i = [], a
    while i < b:
        if not silent[i]:
            i += 1
            continue
        j = i
        while j < b and silent[j]:
            j += 1
        if j - i >= 8 and i > a + 5 and j < b - 5:  # at least 80 ms, not at the edges
            pauses.append([round(i / 100, 2), round(j / 100, 2)])
        i = j
    s["pauses"] = pauses
    for w in s.get("words", []):             # the model counts a pause after a word as part of the word: cut it off
        lo, hi = int(round(w[0] * 100)), int(round(w[1] * 100))
        while lo < hi and silent[lo]:
            lo += 1
        while hi > lo and silent[hi - 1]:
            hi -= 1
        if hi > lo:
            w[0], w[1] = lo / 100, hi / 100
    print(f'{s["id"]:8} {s["start"]:6.2f}-{s["end"]:6.2f}  pauses {pauses}')

with open(js_path, "w") as f:
    f.write("// Written by audio/align.py from timings.json: when each line is spoken.\n")
    f.write("window.TIMINGS = " + json.dumps(timings, indent=1, ensure_ascii=False) + ";\n")

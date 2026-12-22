# Speaks each line with Kokoro (Apache-2.0) and writes narration.wav + timings.json.
#   python narrate.py <kokoro model dir> <out dir> <voice>
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

models, out_dir, voice = sys.argv[1], sys.argv[2], sys.argv[3]
LINES = [
    # (scene id, text spoken, caption shown, pause after in seconds)
    ("hook",    "The very first computer mouse was made of wood. And its inventor never earned a cent from it.",
                "The very first computer mouse was made of wood. And its inventor never earned a cent from it.", 0.45),
    ("build",   "In nineteen sixty-four, Douglas Engelbart and Bill English built it: a wooden block, with one button and two wheels.",
                "In 1964, Douglas Engelbart and Bill English built it: a wooden block, with one button and two wheels.", 0.7),
    ("name",    "The cord looked like a tail, so they called it a mouse.",
                "The cord looked like a tail, so they called it a mouse.", 0.6),
    ("demo",    "In nineteen sixty-eight, Engelbart showed it to the world in a live demo, now called the mother of all demos.",
                "In 1968, Engelbart showed it to the world in a live demo, now called the mother of all demos.", 0.45),
    ("payoff",  "But by the time mice were on every desk, the patent had expired. Engelbart never earned a cent.",
                "But by the time mice were on every desk, the patent had expired. Engelbart never earned a cent.", 0.55),
    ("outro",   "This is Tech Kissa. Stories behind the technology we use every day.",
                "This is TechQissa. Stories behind the technology we use every day.", 1.0),
]
# The voice's text-to-phoneme step reads "Engelbart" as "EN-jil-bart"; this is how the name is really said.
FIX = {"ˈɛndʒɪlbˌɑːɹt": "ˈɛŋɡəlbˌɑːɹt"}
SPEED = 1.0
LEAD = 0.3
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
sr, chunks, segs, t = 24000, [], [], LEAD
chunks.append(np.zeros(int(LEAD * sr), dtype=np.float32))
for sid, spoken, caption, pause in LINES:
    ph = k.tokenizer.phonemize(spoken, "en-us")
    for a, b in FIX.items(): ph = ph.replace(a, b)
    audio, rate = k.create(ph, voice=voice, speed=SPEED, lang="en-us", is_phonemes=True)
    assert rate == sr
    audio = np.asarray(audio, dtype=np.float32)
    # trim near-silent edges so timings hug the speech
    idx = np.where(np.abs(audio) > 0.01)[0]
    audio = audio[max(idx[0] - 240, 0): idx[-1] + 480]
    d = len(audio) / sr
    segs.append({"id": sid, "caption": caption, "start": round(t, 3), "end": round(t + d, 3)})
    chunks += [audio, np.zeros(int(pause * sr), dtype=np.float32)]
    t += d + pause
wav = np.concatenate(chunks)
sf.write(f"{out_dir}/narration.wav", wav, sr, subtype="PCM_16")
json.dump({"duration": round(len(wav) / sr, 3), "segments": segs}, open(f"{out_dir}/timings.json", "w"), indent=1)
print(json.dumps({"duration": round(len(wav) / sr, 2), "segments": [(s["id"], s["start"], s["end"]) for s in segs]}))

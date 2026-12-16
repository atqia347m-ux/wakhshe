# Speaks each line with Kokoro (Apache-2.0) and writes narration.wav + timings.json.
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

models, out_dir, voice = sys.argv[1], sys.argv[2], sys.argv[3]
LINES = [
    # (scene id, text spoken, caption shown, pause after in seconds)
    ("date",    "September ninth, nineteen forty-seven. Harvard University.", "September 9, 1947. Harvard University.", 0.55),
    ("relays",  "The Mark Two is a giant computer, packed with thousands of clicking switches called relays.", "The Mark II is a giant computer, packed with thousands of clicking switches called relays.", 0.45),
    ("wrong",   "But today... something is wrong.", "But today... something is wrong.", 0.5),
    ("search",  "The team checks panel after panel, until, inside relay number seventy, they find the problem.", "The team checks panel after panel, until, inside relay #70, they find the problem.", 0.7),
    ("moth",    "A moth.", "A moth.", 0.8),
    ("logbook", "They tape it into the logbook, and write: First actual case of bug being found.", "They tape it into the logbook, and write: \u201cFirst actual case of bug being found.\u201d", 0.6),
    ("decades", "Engineers had called glitches bugs for decades. This time, the bug was real.", "Engineers had called glitches \u201cbugs\u201d for decades. This time, the bug was real.", 0.55),
    ("hopper",  "Grace Hopper, a programmer on the team, loved telling this story.", "Grace Hopper, a programmer on the team, loved telling this story.", 0.4),
    ("today",   "And today, every coder on Earth still hunts bugs.", "And today, every coder on Earth still hunts bugs.", 0.7),
    ("outro",   "This is Tech Kissa. Stories behind the technology we use every day.", "This is TechQissa. Stories behind the technology we use every day.", 2.2),
]
LEAD = 0.6
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
sr, chunks, segs, t = 24000, [], [], LEAD
chunks.append(np.zeros(int(LEAD * sr), dtype=np.float32))
for sid, spoken, caption, pause in LINES:
    audio, rate = k.create(spoken, voice=voice, speed=0.95, lang="en-us")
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
sf.write(f"{out_dir}/narration.wav", wav, sr)
json.dump({"duration": round(len(wav) / sr, 3), "segments": segs}, open(f"{out_dir}/timings.json", "w"), indent=1)
print(json.dumps({"duration": round(len(wav) / sr, 2), "segments": [(s["id"], s["start"], s["end"]) for s in segs]}))

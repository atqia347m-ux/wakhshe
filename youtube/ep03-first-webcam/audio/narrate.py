# Speaks each line with Kokoro (Apache-2.0) and writes narration.wav + timings.json.
#   python narrate.py <kokoro model dir> <out dir> <voice>
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

models, out_dir, voice = sys.argv[1], sys.argv[2], sys.argv[3]
LINES = [
    # (scene id, text spoken, caption shown, pause after in seconds)
    ("hook",    "The world's first webcam had one job: watching a coffee pot.",
                "The world's first webcam had one job: watching a coffee pot.", 0.5),
    ("date",    "University of Cambridge, nineteen ninety-one.",
                "University of Cambridge, 1991.", 0.5),
    ("problem", "Computer scientists kept walking to the coffee pot, only to find it empty.",
                "Computer scientists kept walking to the coffee pot, only to find it empty.", 0.5),
    ("camera",  "So they pointed a camera at it, and put a live picture of the pot on their screens.",
                "So they pointed a camera at it, and put a live picture of the pot on their screens.", 0.5),
    ("web",     "In nineteen ninety-three, it went on the web, and people around the world tuned in, just to watch a coffee pot.",
                "In 1993, it went on the web, and people around the world tuned in, just to watch a coffee pot.", 0.6),
    ("sold",    "In two thousand one, the pot sold on eBay for nearly five thousand dollars, and the camera was switched off for good.",
                "In 2001, the pot sold on eBay for nearly $5,000, and the camera was switched off for good.", 0.7),
    ("outro",   "This is Tech Kissa. Stories behind the technology we use every day.",
                "This is TechQissa. Stories behind the technology we use every day.", 2.2),
]
LEAD = 0.5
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
sf.write(f"{out_dir}/narration.wav", wav, sr, subtype="PCM_16")
json.dump({"duration": round(len(wav) / sr, 3), "segments": segs}, open(f"{out_dir}/timings.json", "w"), indent=1)
print(json.dumps({"duration": round(len(wav) / sr, 2), "segments": [(s["id"], s["start"], s["end"]) for s in segs]}))

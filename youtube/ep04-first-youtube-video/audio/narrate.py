# Speaks each line with Kokoro (Apache-2.0) and writes narration.wav + timings.json.
#   python narrate.py <kokoro model dir> <out dir> <voice>
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

models, out_dir, voice = sys.argv[1], sys.argv[2], sys.argv[3]
LINES = [
    # (scene id, text spoken, caption shown, pause after in seconds)
    # "Jahwed Kareem" is spelled the way it should sound; the caption keeps the real spelling.
    ("hook",    "The very first video on YouTube is just nineteen seconds long. And it's all about elephants.",
                "The very first video on YouTube is just 19 seconds long. And it's all about elephants.", 0.5),
    ("date",    "April twenty-third, two thousand five.",
                "April 23, 2005.", 0.5),
    ("zoo",     "Jahwed Kareem, one of YouTube's three founders, is standing at the San Diego Zoo.",
                "Jawed Karim, one of YouTube's three founders, is standing at the San Diego Zoo.", 0.5),
    ("trunks",  "His big news? The elephants have really, really, really long trunks.",
                "His big news? The elephants have really, really, really long trunks.", 0.5),
    ("upload",  'He calls it "Me at the zoo," and uploads it to a brand-new website almost nobody has heard of.',
                "He calls it \u201cMe at the zoo,\u201d and uploads it to a brand-new website almost nobody has heard of.", 0.5),
    ("sold",    "A year and a half later, Google buys YouTube for one point six five billion dollars.",
                "A year and a half later, Google buys YouTube for $1.65 billion.", 0.6),
    ("views",   "And those nineteen seconds? They've been watched more than three hundred fifty million times.",
                "And those 19 seconds? They've been watched more than 350 million times.", 0.7),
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

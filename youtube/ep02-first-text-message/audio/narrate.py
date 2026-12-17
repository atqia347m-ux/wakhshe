# Speaks each line with Kokoro (Apache-2.0) and writes narration.wav + timings.json.
#   python narrate.py <kokoro model dir> <out dir> <voice>
import json, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

models, out_dir, voice = sys.argv[1], sys.argv[2], sys.argv[3]
LINES = [
    # (scene id, text spoken, caption shown, pause after in seconds)
    ("hook",     "The first text message ever sent was just two words.",
                 "The first text message ever sent was just two words.", 0.5),
    ("date",     "December third, nineteen ninety-two. Newbury, England.",
                 "December 3, 1992. Newbury, England.", 0.5),
    ("engineer", "Twenty-two-year-old engineer Neil Papworth is testing a new messaging system for Vodafone.",
                 "22-year-old engineer Neil Papworth is testing a new messaging system for Vodafone.", 0.45),
    ("computer", "There's no way to type a text on a phone yet, so he uses a computer.",
                 "There's no way to type a text on a phone yet, so he uses a computer.", 0.5),
    ("message",  "Merry Christmas.", "Merry Christmas.", 0.9),
    ("send",     "It flies to Vodafone director Richard Jarvis, at the office Christmas party.",
                 "It flies to Vodafone director Richard Jarvis, at the office Christmas party.", 0.5),
    ("noreply",  "But Jarvis couldn't even text back. That only became possible the next year.",
                 "But Jarvis couldn't even text back. That only became possible the next year.", 0.5),
    ("today",    "Today, we send billions of messages every single day.",
                 "Today, we send billions of messages every single day.", 0.7),
    ("outro",    "This is Tech Kissa. Stories behind the technology we use every day.",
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

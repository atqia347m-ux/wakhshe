# Speaks each line with Kokoro (Apache-2.0) and writes narration.wav + timings.json.
# The Kokoro model is exported with one extra output, the length of every sound it speaks, so
# timings.json holds when each WORD is spoken (no guessing from letter counts).
#   python narrate.py <kokoro model dir> <out dir> <voice> [speed]
# needs: pip install kokoro-onnx soundfile onnx
import json, os, re, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

models, out_dir, voice = sys.argv[1], sys.argv[2], sys.argv[3]
LINES = [
    # (scene id, text spoken, caption shown, pause after in seconds, {caption word number: how many spoken words it stands for;
    #  0 means the voice runs it into the word before, as in "at a" -> "atta"})
    ("hook",    "Often called the first computer virus, it stole nothing. It only taunted: catch me if you can.",
                "Often called the first computer virus, it stole nothing. It only taunted: catch me if you can.", 0.7, {}),
    ("build",   "In nineteen seventy-one, Bob Thomas built a harmless experiment called Creeper. It hopped between computers on ARPANET.",
                "In 1971, Bob Thomas built a harmless experiment called Creeper. It hopped between computers on ARPANET.", 0.7, {1: 2}),
    ("reaper",  "Then Ray Tomlinson wrote Reaper, a program that chased Creeper and deleted it.",
                "Then Ray Tomlinson wrote Reaper, a program that chased Creeper and deleted it.", 0.7, {}),
    ("twist",   "Yes, the same Ray Tomlinson who sent the first email.",
                "Yes, the same Ray Tomlinson who sent the first email.", 0.7, {}),
    ("payoff",  "Reaper is often called the first antivirus. Today, researchers register over four hundred fifty thousand new malicious or unwanted programs every day. The game of tag never ended.",
                "Reaper is often called the first antivirus. Today, researchers register over 450,000 new malicious or unwanted programs every day. The game of tag never ended.", 0.8, {11: 4}),
    ("outro",   "This is Tech Kissa. Stories behind the technology we use every day.",
                "This is TechQissa. Stories behind the technology we use every day.", 1.0, {2: 2}),
]
SPEED = float(sys.argv[4]) if len(sys.argv) > 4 else 0.8       # a little slower than normal, so every word is easy to follow
LEAD = 0.3
MARKS = set(",.;:!?\u2026\u2014\"\u201c\u201d()")                # punctuation is not part of a word's sound


def timed_model(folder):
    """kokoro-v1.0.onnx plus an output named "duration" (frames per sound), saved next to it once."""
    path = f"{folder}/kokoro-v1.0-timed.onnx"
    if not os.path.exists(path):
        import onnx
        from onnx import helper, TensorProto
        m = onnx.load(f"{folder}/kokoro-v1.0.onnx")
        clip = next(n for n in m.graph.node if n.op_type == "Clip")     # the rounded, clamped durations
        m.graph.node.insert(list(m.graph.node).index(clip) + 1,
                            helper.make_node("Cast", [clip.output[0]], ["duration"], name="expose_duration", to=TensorProto.INT64))
        m.graph.output.append(helper.make_tensor_value_info("duration", TensorProto.INT64, None))
        onnx.save(m, path)
    return path


def word_spans(timings, head):
    """[start, end] seconds of each spoken word, from the per-sound timings (head = trimmed seconds)."""
    words, cur = [], []
    for t in timings:
        if t.phoneme == " ":
            if cur: words.append(cur); cur = []
        elif t.phoneme not in MARKS:
            cur.append(t)
    if cur: words.append(cur)
    return [(w[0].start - head, w[-1].end - head) for w in words]


k = Kokoro(timed_model(models), f"{models}/voices-v1.0.bin")
assert k.has_timings
sr, chunks, segs, t = 24000, [], [], LEAD
chunks.append(np.zeros(int(LEAD * sr), dtype=np.float32))
for sid, spoken, caption, pause, multi in LINES:
    ph = k.tokenizer.phonemize(spoken, "en-us")
    # sentence_pause=clause_pause=0: keep the model's own pauses, so the voice sounds as it always did
    audio, rate, tm = k.create_timed(ph, voice=voice, speed=SPEED, lang="en-us", is_phonemes=True, sentence_pause=0, clause_pause=0)
    assert rate == sr
    audio = np.asarray(audio, dtype=np.float32)
    # trim near-silent edges so timings hug the speech
    idx = np.where(np.abs(audio) > 0.01)[0]
    head = max(idx[0] - 240, 0)
    audio = audio[head: idx[-1] + 480]
    spans = word_spans(tm, head / sr)
    cwords = caption.split()
    words, j, i = [], 0, 0
    while i < len(cwords):
        n, group = multi.get(i, 1), [i]
        i += 1
        while i < len(cwords) and multi.get(i, 1) == 0:      # words the voice runs together share one span
            group.append(i); i += 1
        assert j + n <= len(spans), f"{sid}: caption word {group[0]} has no spoken word"
        a, b = spans[j][0], spans[j + n - 1][1]
        j += n
        size = [max(len(re.sub(r"\W", "", cwords[g])), 1) for g in group]
        edge = [a + (b - a) * sum(size[:m]) / sum(size) for m in range(len(group) + 1)]
        for m in range(len(group)):
            words.append([round(t + max(edge[m], 0), 3), round(t + min(edge[m + 1], len(audio) / sr), 3)])
    assert j == len(spans), f"{sid}: the voice has {len(spans)} spoken words, the captions use {j}"
    d = len(audio) / sr
    segs.append({"id": sid, "caption": caption, "start": round(t, 3), "end": round(t + d, 3), "words": words})
    chunks += [audio, np.zeros(int(pause * sr), dtype=np.float32)]
    t += d + pause
wav = np.concatenate(chunks)
sf.write(f"{out_dir}/narration.wav", wav, sr, subtype="PCM_16")
json.dump({"duration": round(len(wav) / sr, 3), "segments": segs}, open(f"{out_dir}/timings.json", "w"), indent=1)
print(json.dumps({"duration": round(len(wav) / sr, 2), "segments": [(s["id"], s["start"], s["end"]) for s in segs]}))

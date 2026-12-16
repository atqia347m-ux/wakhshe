# Builds the soundtrack: the narration, synthesised sound effects and a quiet chord pad,
# then normalises loudness for YouTube (-14 LUFS) with ffmpeg's two-pass loudnorm.
#   python3 -I mix.py narration.wav cues.json mix.wav
# cues.json comes from `node render.cjs --cues`, so every sound lands on its picture.
import json, os, subprocess, sys, wave
import numpy as np

SR = 48000


def read_wav(path):
    with wave.open(path) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
    return (x.reshape(-1, ch).mean(axis=1) if ch > 1 else x), sr


def write_wav(path, x):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def resample(x, sr):
    """Band-limited resampling through the spectrum."""
    n, m = len(x), int(round(len(x) * SR / sr))
    X, Y = np.fft.rfft(x), np.zeros(m // 2 + 1, dtype=complex)
    k = min(len(X), len(Y)); Y[:k] = X[:k]
    return np.fft.irfft(Y, m) * (m / n)


# ---- building blocks ----
def secs(d): return np.arange(int(d * SR)) / SR
def env(d, tau, attack=0.002):
    e = np.exp(-secs(d) / tau)
    a = max(1, int(attack * SR)); e[:a] *= np.linspace(0, 1, a)
    return e
def noise(d, seed): return np.random.default_rng(seed).standard_normal(int(d * SR))
def band(x, lo=None, hi=None):
    """Smooth band-pass in the frequency domain."""
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR) + 1e-6
    m = np.ones_like(f)
    if lo: m /= np.sqrt(1 + (lo / f) ** 4)
    if hi: m /= np.sqrt(1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))
def tone(f, d, phase=0.0): return np.sin(2 * np.pi * f * secs(d) + phase)
def glide(f0, f1, d):
    t = secs(d)
    return np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR)
def add(*parts):
    out = np.zeros(max(len(p) for p in parts))
    for p in parts: out[: len(p)] += p
    return out
def after(x, delay): return np.concatenate([np.zeros(int(delay * SR)), x])
def peak(x, p): return x * (p / (np.max(np.abs(x)) + 1e-12))


# ---- sound effects (v varies a sound, d sets a length) ----
def key(v=0, d=None):          # typewriter key
    r = np.random.default_rng(v); p = 1 + 0.15 * (r.random() - 0.5)
    click = peak(band(noise(0.04, v), 1500, 7000) * env(0.04, 0.003, 0.0005), 1)
    body = peak(tone(150 * p, 0.08) * env(0.08, 0.018, 0.001), 0.7)
    thunk = peak(band(noise(0.08, v + 7), None, 700) * env(0.08, 0.012, 0.001), 0.6)
    return peak(add(click, body, thunk), 0.42)

def bell(v=0, d=None):         # typewriter carriage bell
    f = 2300
    return peak(add(tone(f, 1.4) * env(1.4, 0.5), 0.5 * tone(f * 2.76, 1.4) * env(1.4, 0.2),
                    0.25 * tone(f * 5.4, 1.4) * env(1.4, 0.08)), 0.16)

def click(v=0, d=None):        # one relay switching, far away
    r = np.random.default_rng(v); f = 1800 + r.random() * 1600
    x = add(band(noise(0.02, v), 2500) * env(0.02, 0.0012, 0.0002), 0.6 * tone(f, 0.03) * env(0.03, 0.005, 0.0003))
    return peak(x, 0.04 + 0.07 * r.random())

def clack(v=0, d=None):        # the big relay in the magnifier
    x = add(peak(band(noise(0.05, v), 900, 8000) * env(0.05, 0.004, 0.0003), 1),
            peak(tone(1100, 0.06) * env(0.06, 0.012, 0.0005), 0.8),
            peak(tone(240, 0.08) * env(0.08, 0.02, 0.0008), 0.6))
    return peak(x, 0.2 if v % 2 else 0.14)

def whoosh(v=0, d=0.6):
    t = secs(d); a = np.sin(np.pi * t / d) ** 2
    n = noise(d, 100 + v)
    return peak(band(n, 200, 1200) * a + 0.6 * band(n, 1500, 5000) * a * np.linspace(0.2, 1, len(t)), 0.1)

def swell(v=0, d=0.7):         # rising air before a reveal
    u = secs(d) / d
    a = np.where(u < 0.85, (u / 0.85) ** 3, np.maximum(0, (1 - u) / 0.15))
    return peak(band(noise(d, 200 + v), 800, 6000) * a, 0.07)

def pop(v=0, d=None): return peak(glide(380, 900, 0.09) * env(0.09, 0.03, 0.001), 0.16)

def thud(v=0, d=None):
    return peak(add(peak(glide(95, 40, 0.5) * env(0.5, 0.14, 0.002), 1),
                    peak(band(noise(0.15, 300), None, 250) * env(0.15, 0.03), 0.5)), 0.5)

def buzz(v=0, d=None):         # two short alarm buzzes
    parts = []
    for _ in range(2):
        t = secs(0.2)
        saw = ((t * 98) % 1) * 2 - 1 + ((t * 103.5) % 1) * 2 - 1
        parts += [band(saw, 80, 1400) * np.minimum(1, t / 0.01) * np.minimum(1, (0.2 - t) / 0.03), np.zeros(int(0.07 * SR))]
    return peak(np.concatenate(parts), 0.17)

def switch(v=0, d=None):       # flashlight button
    x = add(band(noise(0.03, 400), 1500, 9000) * env(0.03, 0.002, 0.0002), 0.4 * tone(2600, 0.02) * env(0.02, 0.003))
    return peak(add(x, after(0.7 * x, 0.045)), 0.16)

def beat(v=0, d=None):         # low heartbeat under the search
    one = tone(52, 0.35) * env(0.35, 0.09, 0.004)
    return peak(add(one, after(0.6 * one, 0.17)), 0.28)

def tick(v=0, d=None):
    return peak(tone(1760, 0.12) * env(0.12, 0.03, 0.001) + 0.4 * tone(3520, 0.12) * env(0.12, 0.015), 0.09)

def shimmer(v=0, d=None):
    r = np.random.default_rng(600 + v); out = np.zeros(int(1.2 * SR))
    for _ in range(14):
        st = int(r.random() * 0.35 * SR)
        p = tone(2200 + r.random() * 4500, 0.5) * env(0.5, 0.12 + r.random() * 0.2) * (0.4 + 0.6 * r.random())
        out[st: st + len(p)] += p[: len(out) - st]
    return peak(out, 0.06)

def sting(v=0, d=None):        # "they find the problem"
    low = peak(glide(70, 45, 1.0) * env(1.0, 0.35, 0.004), 1)
    high = peak(add(*(tone(f, 1.2) * env(1.2, 0.5, 0.01) for f in (880, 1318.5, 1760))), 0.25)
    return peak(add(low, high), 0.32)

def hit(v=0, d=None):          # the moth appears
    return peak(add(peak(thud(), 1), peak(shimmer(5), 0.35),
                    peak(band(noise(0.3, 500), 300, 3000) * env(0.3, 0.05), 0.4)), 0.4)

def tape(v=0, d=None):
    t = secs(0.32)
    crackle = band(noise(0.32, 700) * (np.random.default_rng(701).random(len(t)) < 0.04), 1000)
    rip = band(noise(0.32, 702), 1200, 6000) * np.minimum(1, t / 0.02) * np.exp(-t / 0.18)
    slap = add(tone(130, 0.1) * env(0.1, 0.02, 0.001), band(noise(0.06, 703), 200, 2000) * env(0.06, 0.01))
    return peak(add(0.6 * crackle, rip, after(1.5 * slap, 0.26)), 0.2)

def scribble(v=0, d=1.0):      # pen on paper
    n = int(d * SR); r = np.random.default_rng(800 + v)
    strokes, pos = np.zeros(n), 0
    while pos < n:
        L = int((0.05 + r.random() * 0.07) * SR)
        w = np.hanning(L) * (0.4 + 0.6 * r.random())
        strokes[pos: pos + L] += w[: n - pos]; pos += int(L * (0.8 + r.random() * 0.4))
    t = secs(d)
    return peak(band(noise(d, 801 + v), 1800, 6000) * strokes * np.minimum(1, np.minimum(t / 0.03, (d - t) / 0.05)), 0.05)

def paper(v=0, d=None):
    return peak(add(band(noise(0.12, 900 + v), 1500, 7000) * env(0.12, 0.03, 0.002), 0.4 * tone(320, 0.06) * env(0.06, 0.015)), 0.11)

def stamp(v=0, d=None):
    return peak(add(peak(thud(), 1), peak(band(noise(0.08, 950), 400, 4000) * env(0.08, 0.012, 0.0005), 0.7)), 0.55)

def ding(v=0, d=None):
    f = 1568
    return peak(add(tone(f, 1.0) * env(1.0, 0.35), 0.4 * tone(f * 2.01, 1.0) * env(1.0, 0.15),
                    0.2 * tone(f * 3.02, 1.0) * env(1.0, 0.08)), 0.12)

def chime(v=0, d=None):        # the TechQissa logo
    out = np.zeros(int(2.8 * SR))
    for i, f in enumerate((523.25, 659.25, 783.99, 1046.5)):
        p = add(tone(f, 2.4) * env(2.4, 0.9, 0.003), 0.3 * tone(2 * f, 2.4) * env(2.4, 0.4), 0.1 * tone(3 * f, 2.4) * env(2.4, 0.2))
        st = int(i * 0.09 * SR); out[st: st + len(p)] += p
    return peak(out, 0.17)


# ---- a soft chord pad that follows the story ----
CHORDS = {
    "Am": [110.0, 164.81, 220.0, 261.63], "E": [82.41, 123.47, 164.81, 207.65],
    "F": [87.31, 130.81, 174.61, 220.0], "G": [98.0, 146.83, 196.0, 246.94],
    "C": [130.81, 196.0, 261.63, 329.63],
}
def pad(cues, total):
    t = np.arange(int(total * SR)) / SR
    out = np.zeros(len(t))
    for i, c in enumerate(cues):
        a, b = c["t"], cues[i + 1]["t"] if i + 1 < len(cues) else total + 1
        rise = np.clip(t / 1.5, 0, 1) if i == 0 else np.clip((t - (a - 0.6)) / 1.2, 0, 1)
        gain = rise * np.clip(((b + 0.6) - t) / 1.2, 0, 1)
        on = gain > 0
        tt, s = t[on], np.zeros(on.sum())
        for j, f in enumerate(CHORDS[c["chord"]]):
            lfo = 0.75 + 0.25 * np.sin(2 * np.pi * (0.11 + 0.03 * j) * tt + j)
            s += lfo * (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(4 * np.pi * f * tt + 0.5)
                        + 0.5 * np.sin(2 * np.pi * f * 1.003 * tt + 1.3))
        out[on] += s * gain[on]
    return peak(out * np.clip((total - t) / 1.5, 0, 1), 0.055)


SOUNDS = {f.__name__: f for f in (key, bell, click, clack, whoosh, swell, pop, thud, buzz, switch, beat, tick,
                                    shimmer, sting, hit, tape, scribble, paper, stamp, ding, chime)}

def main():
    nar_path, cues_path, out_path = sys.argv[1:4]
    cues = json.load(open(cues_path))
    total = cues["duration"]
    nar, sr = read_wav(nar_path)
    if sr != SR: nar = resample(nar, sr)
    n = int(round(total * SR))
    mix = np.zeros(n + SR)
    mix[: len(nar)] += peak(nar, 0.89)
    cache = {}
    for e in cues["events"]:
        key_ = (e["k"], e.get("v", 0), e.get("d"))
        if key_ not in cache:
            kw = {"v": e.get("v", 0)}
            if "d" in e: kw["d"] = e["d"]
            cache[key_] = SOUNDS[e["k"]](**kw)
        x, i = cache[key_], int(e["t"] * SR)
        if 0 <= i < len(mix): mix[i: i + len(x)] += x[: len(mix) - i]
    mix[:n] += pad(cues["music"], total)
    mix = peak(mix[:n], 0.89)
    raw = out_path + ".raw.wav"
    write_wav(raw, mix)
    # two-pass loudness normalisation to YouTube's reference level
    spec = "loudnorm=I=-14:TP=-1.5:LRA=11"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", raw, "-af", spec + ":print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True, check=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"): r.stderr.rindex("}") + 1])
    second = (f"{spec}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
              f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", raw, "-af", second,
                    "-ar", str(SR), "-c:a", "pcm_s16le", out_path], check=True)
    os.remove(raw)
    print(f"wrote {out_path}: {len(cues['events'])} sound cues, input loudness {m['input_i']} LUFS")

main()

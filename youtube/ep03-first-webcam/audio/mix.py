# Builds the soundtrack: the narration, synthesised sound effects, a quiet chord pad and a
# soft plucked arpeggio, then normalises loudness for YouTube (-14 LUFS) with ffmpeg's two-pass loudnorm.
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
def sq(f, d):
    """Band-limited square wave (odd harmonics up to 9 kHz): the sound of a 90s phone speaker."""
    t, out = secs(d), np.zeros(int(d * SR))
    for k in range(1, 60, 2):
        if f * k > 9000: break
        out += np.sin(2 * np.pi * f * k * t) / k
    return out
def gate(d, a=0.004, r=0.012):
    t = secs(d); return np.clip(np.minimum(t / a, (d - t) / r), 0, 1)


# ---- sound effects (v varies a sound, d sets a length) ----
def static(v=0, d=3.0):        # an old TV with no picture
    t = secs(d); n = noise(d, 2000 + v)
    crackle = 1 + 0.6 * (np.random.default_rng(2001).random(len(t)) < 0.002)
    fade = np.clip(np.minimum(t / 0.06, (d - t) / 0.05), 0, 1)
    return peak(band(n, 1000, 8000) * crackle * fade * (0.85 + 0.15 * np.sin(2 * np.pi * 7 * t)), 0.06)

def tune(v=0, d=None):         # the picture snapping in
    L = 0.16
    return peak(add(glide(2400, 600, L) * env(L, 0.06, 0.002), 0.6 * band(noise(0.03, 2100), 2000, 9000) * env(0.03, 0.004, 0.0003)), 0.08)

def bell(v=0, d=None):         # a college bell somewhere in Cambridge
    f, L = 233.08, 2.6
    parts = ((0.5, 1.0, 1.2), (1.0, 0.8, 0.9), (1.19, 0.5, 0.7), (1.5, 0.35, 0.6), (2.0, 0.6, 0.5), (2.51, 0.25, 0.35), (3.0, 0.2, 0.3))
    return peak(add(*(a * tone(f * m, L) * env(L, tau, 0.004) for m, a, tau in parts)), 0.08)

def step(v=0, d=None):         # a little footstep
    k = 1 + 0.12 * (v % 2)
    return peak(add(peak(band(noise(0.05, 2200 + v), 300, 1600) * env(0.05, 0.008, 0.0008), 1),
                    peak(tone(170 * k, 0.06) * env(0.06, 0.012, 0.001), 0.6)), 0.08)

def nope(v=0, d=None):         # an empty pot, again
    L = 0.24
    return peak(add(glide(440, 300, L) * env(L, 0.09, 0.004), 0.3 * glide(880, 600, L) * env(L, 0.05, 0.004)), 0.06)

def thud(v=0, d=None):
    return peak(add(peak(glide(95, 40, 0.5) * env(0.5, 0.14, 0.002), 1),
                    peak(band(noise(0.15, 300), None, 250) * env(0.15, 0.03), 0.5)), 0.3)

def stamp(v=0, d=None):
    return peak(add(peak(thud(), 1), peak(band(noise(0.08, 950), 400, 4000) * env(0.08, 0.012, 0.0005), 0.7)), 0.32)

def womp(v=0, d=None):         # a sad little trombone
    def note(f, L, vib):
        t = secs(L); ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * 5.5 * t))) / SR
        saw = sum(np.sin(k * ph) / k for k in range(1, 9))
        return band(saw, 150, 2500) * np.clip(np.minimum(t / 0.03, (L - t) / 0.08), 0, 1)
    return peak(np.concatenate([note(311.13, 0.26, 0.0), np.zeros(int(0.05 * SR)), note(293.66, 0.55, 0.012)]), 0.06)

def servo(v=0, d=0.8):         # the camera turning on its arm
    t = secs(d); f = 900 + 250 * np.sin(np.pi * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = add(np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph), 0.3 * band(noise(d, 2300), 1000, 5000))
    return peak(x * np.clip(np.minimum(t / 0.05, (d - t) / 0.08), 0, 1), 0.035)

def click(v=0, d=None):        # the camera starts recording
    c = add(band(noise(0.02, 2400), 2000, 9000) * env(0.02, 0.0015, 0.0002), 0.4 * tone(3200, 0.02) * env(0.02, 0.003))
    return peak(add(c, after(0.7 * c, 0.05)), 0.12)

def crton(v=0, d=None):        # an old monitor switching on
    k = 1 + 0.06 * v
    thunk = peak(add(tone(60 * k, 0.25) * env(0.25, 0.06, 0.002), band(noise(0.08, 2500 + v), 200, 2000) * env(0.08, 0.01)), 1)
    whine = peak(tone(7000 * k, 0.5) * env(0.5, 0.2, 0.05), 0.12)
    crackle = peak(band(noise(0.3, 2510 + v), 2000, 9000) * env(0.3, 0.06, 0.002), 0.35)
    return peak(add(thunk, after(whine, 0.04), after(crackle, 0.02)), 0.07)

def blip(v=0, d=None):         # data moving
    f = 900 * 2 ** ((v % 7) / 7)
    return peak(add(tone(f, 0.07) * env(0.07, 0.018, 0.001), 0.3 * tone(2 * f, 0.07) * env(0.07, 0.008, 0.001)), 0.03)

def modem(v=0, d=1.0):         # a dial-up modem shaking hands, short and quiet
    parts = [tone(2100, 0.22) * gate(0.22, 0.005, 0.01), np.zeros(int(0.04 * SR))]
    r = np.random.default_rng(2600)
    for i in range(6):
        f = (1200, 2400, 1800)[i % 3]
        parts.append(tone(f, 0.05) * gate(0.05, 0.003, 0.005) * (0.6 + 0.4 * r.random()))
    L = max(0.2, d - 0.22 - 0.04 - 0.3)
    t = secs(L)
    hiss = band(noise(L, 2601), 900, 3200) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 37 * t))) * np.clip((L - t) / 0.1, 0, 1)
    parts.append(hiss)
    return peak(band(np.concatenate(parts), 300, 4000), 0.045)

def ping(v=0, d=None):         # someone, somewhere, tunes in
    f = 880 * 2 ** ((0, 2, 4, 7, 9, 12, 14, 16, 19)[v % 9] / 12)
    return peak(add(tone(f, 0.6) * env(0.6, 0.14, 0.002), 0.25 * tone(2 * f, 0.6) * env(0.6, 0.05, 0.002)), 0.045)

def bid(v=0, d=None):          # a new bid
    f = 700 * 2 ** (v / 24)
    return peak(add(tone(f, 0.08) * env(0.08, 0.02, 0.001), 0.5 * band(noise(0.03, 2700 + v), 1500, 6000) * env(0.03, 0.003, 0.0003)), 0.05)

def gavel(v=0, d=None):        # sold
    knock = lambda s: add(peak(band(noise(0.12, s), 300, 2200) * env(0.12, 0.015, 0.0005), 1),
                          peak(tone(160, 0.15) * env(0.15, 0.03, 0.001), 0.7), peak(tone(820, 0.06) * env(0.06, 0.01, 0.0005), 0.3))
    return peak(add(knock(2800), after(0.6 * knock(2801), 0.13)), 0.3)

def crtoff(v=0, d=None):       # the camera's monitor going dark for good
    L = 0.45
    zap = glide(1400, 70, L) * env(L, 0.16, 0.002)
    tick = band(noise(0.02, 2900), 2000, 9000) * env(0.02, 0.002, 0.0002)
    return peak(add(peak(zap, 1), 0.6 * peak(tick, 1)), 0.1)

def whoosh(v=0, d=0.6):
    t = secs(d); a = np.sin(np.pi * t / d) ** 2
    n = noise(d, 100 + v)
    return peak(band(n, 200, 1200) * a + 0.6 * band(n, 1500, 5000) * a * np.linspace(0.2, 1, len(t)), 0.1)

def swell(v=0, d=0.7):         # rising air before a reveal
    u = secs(d) / d
    a = np.where(u < 0.85, (u / 0.85) ** 3, np.maximum(0, (1 - u) / 0.15))
    return peak(band(noise(d, 200 + v), 800, 6000) * a, 0.07)

def pop(v=0, d=None):
    k = 1 + 0.06 * (v % 4)
    return peak(glide(380 * k, 900 * k, 0.09) * env(0.09, 0.03, 0.001), 0.16)

def flap(v=0, d=None):         # one split-flap digit turning over
    out = np.zeros(int(0.25 * SR))
    for i in range(3):
        c = add(band(noise(0.03, 1500 + 10 * v + i), 1200, 7000) * env(0.03, 0.003, 0.0003), 0.5 * tone(900 + 120 * i + 40 * v, 0.03) * env(0.03, 0.006))
        st = int(i * 0.045 * SR); out[st: st + len(c)] += c * (1.0 if i == 2 else 0.6)
    return peak(out, 0.11)

def ding(v=0, d=None):
    f = 1568 * (1, 1.335)[v % 2]
    return peak(add(tone(f, 1.0) * env(1.0, 0.35), 0.4 * tone(f * 2.01, 1.0) * env(1.0, 0.15),
                    0.2 * tone(f * 3.02, 1.0) * env(1.0, 0.08)), 0.11)

def shimmer(v=0, d=None):
    r = np.random.default_rng(600 + v); out = np.zeros(int(1.2 * SR))
    for _ in range(14):
        st = int(r.random() * 0.35 * SR)
        p = tone(2200 + r.random() * 4500, 0.5) * env(0.5, 0.12 + r.random() * 0.2) * (0.4 + 0.6 * r.random())
        out[st: st + len(p)] += p[: len(out) - st]
    return peak(out, 0.06)

def chime(v=0, d=None):        # the TechQissa logo
    out = np.zeros(int(2.8 * SR))
    for i, f in enumerate((523.25, 659.25, 783.99, 1046.5)):
        p = add(tone(f, 2.4) * env(2.4, 0.9, 0.003), 0.3 * tone(2 * f, 2.4) * env(2.4, 0.4), 0.1 * tone(3 * f, 2.4) * env(2.4, 0.2))
        st = int(i * 0.09 * SR); out[st: st + len(p)] += p
    return peak(out, 0.17)


# ---- a soft chord pad that follows the story ----
CHORDS = {        # a coffee-house progression with sevenths
    "Cmaj7": [130.81, 164.81, 196.0, 246.94], "Am7": [110.0, 130.81, 164.81, 196.0],
    "Dm7": [146.83, 174.61, 220.0, 261.63], "G7": [98.0, 123.47, 146.83, 174.61],
    "Fmaj7": [87.31, 130.81, 164.81, 220.0],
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


# ---- a soft plucked arpeggio over the same chords ----
def plucks(cues, total):
    out, pat, step = np.zeros(int((total + 2) * SR)), (0, 2, 1, 3, 2, 1, 3, 2), 0.32
    end = cues[-1]["t"]                       # stops where the logo chime starts
    L, cache = 1.3, {}
    t, i = 0.4, 0
    while t < end - 0.2:
        chord = [c for c in cues if c["t"] <= t + 1e-6][-1]["chord"]
        f = CHORDS[chord][pat[i % len(pat)]] * 2
        if f not in cache:
            cache[f] = add(tone(f, L) * env(L, 0.5, 0.003), 0.5 * tone(2 * f, L) * env(L, 0.2, 0.003),
                           0.25 * tone(3 * f, L) * env(L, 0.1, 0.003), 0.12 * tone(4 * f, L) * env(L, 0.06, 0.003))
        st = int(t * SR); out[st: st + int(L * SR)] += cache[f] * (1.0 if i % 2 == 0 else 0.75)
        t += step; i += 1
    tt = np.arange(len(out)) / SR
    fade = np.clip(tt / 1.0, 0, 1) * np.clip((end + 0.3 - tt) / 0.9, 0, 1)
    return peak(out * fade, 0.026)[: int(total * SR)]


SOUNDS = {f.__name__: f for f in (static, tune, bell, step, nope, stamp, womp, servo, click, crton, blip, modem, ping,
                                    bid, gavel, crtoff, whoosh, swell, pop, flap, ding, shimmer, chime)}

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
    mb = plucks(cues["music"], total); mix[: len(mb)] += mb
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

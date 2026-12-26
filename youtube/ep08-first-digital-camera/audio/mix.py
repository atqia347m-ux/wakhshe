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
def tok(v=0, d=None):          # a knock on wood
    f = 240 * (1 + 0.14 * (v % 4)); L = 0.16
    body = add(tone(f, L) * env(L, 0.035, 0.0008), 0.5 * tone(f * 2.3, L) * env(L, 0.02, 0.0008), 0.25 * tone(f * 3.9, L) * env(L, 0.012, 0.0008))
    click = band(noise(0.02, 4000 + v), 1200, 5000) * env(0.02, 0.003, 0.0003)
    return peak(add(peak(body, 1), 0.6 * peak(click, 1)), 0.16)

def mclick(v=0, d=None):       # a mouse button: press, then release
    def one(seed, f):
        return add(peak(band(noise(0.025, seed), 1800, 8000) * env(0.025, 0.002, 0.0002), 1), 0.5 * tone(f, 0.03) * env(0.03, 0.006, 0.0005))
    return peak(add(one(5100, 1900), after(0.55 * one(5101, 1500), 0.085)), 0.16)

def roll(v=0, d=None):         # a wheel rolling: a burst of little ticks
    n, L = 14, 0.36; out = np.zeros(int(L * SR))
    for i in range(n):
        c = peak(band(noise(0.012, 5200 + 40 * v + i), 1500 + 150 * (i % 3), 6000) * env(0.012, 0.0025, 0.0002), 0.6 + 0.4 * (i % 2))
        st = int(((i / n) ** 0.85 * (L - 0.03)) * SR); out[st: st + len(c)] += c
    return peak(out, 0.09)

def squeak(v=0, d=None):       # the other kind of mouse
    def chirp(f0, f1, L):
        t = secs(L); ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / L) * (1 + 0.02 * np.sin(2 * np.pi * 38 * t))) / SR
        return (np.sin(ph) + 0.35 * np.sin(2 * ph)) * np.sin(np.pi * t / L) ** 1.5
    return peak(np.concatenate([chirp(2300, 3600, 0.075), np.zeros(int(0.03 * SR)), chirp(2900, 4500, 0.1)]), 0.07)

def coin(v=0, d=None):         # a coin on a table
    L = 0.7
    x = add(tone(1318.5, L) * env(L, 0.18, 0.001), 0.7 * tone(1318.5 * 2.76, L) * env(L, 0.09, 0.001), 0.4 * tone(1318.5 * 5.4, L) * env(L, 0.04, 0.001))
    return peak(add(x, after(0.6 * tone(1760, 0.5) * env(0.5, 0.15, 0.001), 0.07)), 0.1)

def nope(v=0, d=None):         # not a cent
    L = 0.24
    return peak(add(glide(440, 300, L) * env(L, 0.09, 0.004), 0.3 * glide(880, 600, L) * env(L, 0.05, 0.004)), 0.06)

def thud(v=0, d=None):
    return peak(add(peak(glide(95, 40, 0.5) * env(0.5, 0.14, 0.002), 1),
                    peak(band(noise(0.15, 300), None, 250) * env(0.15, 0.03), 0.5)), 0.2)

def stamp(v=0, d=None):        # the patent is stamped EXPIRED
    return peak(add(peak(thud(), 1), peak(band(noise(0.08, 950), 400, 4000) * env(0.08, 0.012, 0.0005), 0.7)), 0.2)

def womp(v=0, d=None):         # a sad little trombone
    def note(f, L, vib):
        t = secs(L); ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * 5.5 * t))) / SR
        saw = sum(np.sin(k * ph) / k for k in range(1, 9))
        return band(saw, 150, 2500) * np.clip(np.minimum(t / 0.03, (L - t) / 0.08), 0, 1)
    return peak(np.concatenate([note(311.13, 0.26, 0.0), np.zeros(int(0.05 * SR)), note(293.66, 0.55, 0.012)]), 0.06)

def applause(v=0, d=2.0):      # a hall full of people clapping
    r = np.random.default_rng(7000 + v); n = int(d * SR); out = np.zeros(n); t = secs(d)
    for _ in range(int(d * 110)):
        pos = r.random() * d
        if r.random() > np.sin(np.pi * pos / d) ** 0.7: continue          # fewer claps at the start and the end
        L = 0.02 + 0.015 * r.random()
        c = band(noise(L, int(r.integers(1, 10 ** 6))), 800 + 800 * r.random(), 5000 + 2000 * r.random()) * env(L, 0.004 + 0.003 * r.random(), 0.0002)
        st = int(pos * SR); out[st: st + len(c)] += c[: n - st] * (0.4 + 0.6 * r.random())
    wash = band(noise(d, 7100 + v), 400, 4000) * 0.12 * np.sin(np.pi * t / d) ** 2
    return peak(out + wash * np.max(np.abs(out)), 0.11)


def blip(v=0, d=None):         # data moving
    f = 900 * 2 ** ((v % 7) / 7)
    return peak(add(tone(f, 0.07) * env(0.07, 0.018, 0.001), 0.3 * tone(2 * f, 0.07) * env(0.07, 0.008, 0.001)), 0.03)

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



def key(v=0, d=None):          # a keyboard key: a clack, then a softer release
    def clack(seed, f, amp):
        c = band(noise(0.03, seed), 1500, 7000) * env(0.03, 0.005, 0.0002)
        b = add(tone(f, 0.05) * env(0.05, 0.012, 0.0004), 0.4 * tone(f * 2.1, 0.04) * env(0.04, 0.007, 0.0004))
        return amp * add(peak(c, 1), 0.7 * peak(b, 1))
    f = 520 + 40 * (v % 5)
    return peak(add(clack(8000 + v, f, 1.0), after(clack(8100 + v, f * 0.85, 0.35), 0.075)), 0.12)

def mail(v=0, d=None):         # a message arrives: two soft notes
    def note(f, L):
        return add(tone(f, L) * env(L, 0.22, 0.002), 0.35 * tone(f * 2.0, L) * env(L, 0.1, 0.002), 0.15 * tone(f * 3.0, L) * env(L, 0.05, 0.002))
    return peak(add(note(880, 0.8), after(note(1318.5, 1.0), 0.13)), 0.11)


def tick(v=0, d=None):         # one letter typed on a teletype
    f = 300 + 25 * (v % 4)
    c = band(noise(0.02, 9000 + v), 1800, 6500) * env(0.02, 0.003, 0.0002)
    b = tone(f, 0.04) * env(0.04, 0.008, 0.0004)
    return peak(add(peak(c, 1), 0.5 * peak(b, 1)), 0.05)

def alarm(v=0, d=None):        # two short warning beeps
    a, b = sq(880, 0.11) * gate(0.11), sq(660, 0.14) * gate(0.14)
    return peak(np.concatenate([a, np.zeros(int(0.04 * SR)), b]), 0.07)

def boing(v=0, d=None):        # a spring: the pitch springs up and back down with a wobble
    L = 0.34; t = secs(L)
    f = 280 * (1 + 0.12 * (v % 4)) * (1 + 1.4 * np.sin(np.pi * np.clip(t / L, 0, 1)) ** 1.2) * (1 + 0.025 * np.sin(2 * np.pi * 24 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return peak((np.sin(ph) + 0.4 * np.sin(2 * ph)) * env(L, 0.13, 0.003), 0.09)

def poof(v=0, d=None):         # a puff of smoke
    L = 0.45
    n = band(noise(L, 9500 + v), 250, 2600) * env(L, 0.11, 0.004)
    th = glide(160, 60, 0.25) * env(0.25, 0.07, 0.002)
    return peak(add(peak(n, 1), 0.6 * peak(th, 1)), 0.13)


def shutter(v=0, d=None):      # a camera shutter: a sharp click, then a softer clack
    def clk(seed, f, amp, L):
        c = band(noise(L, seed), 1800, 9000) * env(L, 0.0035, 0.0002)
        b = add(tone(f, 0.05) * env(0.05, 0.008, 0.0003), 0.5 * tone(f * 1.9, 0.04) * env(0.04, 0.005, 0.0003))
        return amp * add(peak(c, 1), 0.6 * peak(b, 1))
    return peak(add(clk(11000 + v, 2100, 1.0, 0.03), after(clk(11100 + v, 1300, 0.6, 0.04), 0.07)), 0.16)

def charge(v=0, d=0.5):        # a flash charging: a thin whine that climbs and stops
    L = d or 0.5; t = secs(L)
    a = np.clip(t / 0.08, 0, 1) * (0.25 + 0.75 * (t / L) ** 2) * np.clip((L - t) / 0.02, 0, 1)
    return peak((glide(1300, 5200, L) + 0.3 * glide(2600, 10400, L)) * a, 0.05)

def whirr(v=0, d=0.8):         # a small tape motor running
    L = d or 0.8; t = secs(L)
    mot = np.sin(2 * np.pi * 52 * t) + 0.5 * np.sin(2 * np.pi * 104 * t) + 0.25 * np.sin(2 * np.pi * 208 * t)
    hiss = band(noise(L, 12000 + v), 500, 3500) * (0.55 + 0.45 * np.sin(2 * np.pi * 41 * t))
    return peak(add(0.5 * peak(mot, 1), peak(hiss, 1)) * gate(L, 0.05, 0.12), 0.05)

def shh(v=0, d=None):          # "shhh"
    L = 0.6; t = secs(L)
    a = np.clip(t / 0.07, 0, 1) * np.exp(-np.maximum(t - 0.14, 0) / 0.22)
    return peak(band(noise(L, 13000 + v), 2400, 9500) * a, 0.06)


# ---- a soft chord pad that follows the story ----
CHORDS = {        # a light progression with sevenths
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


_ALL = (tok, mclick, roll, squeak, coin, nope, thud, stamp, womp, applause,
        blip, whoosh, swell, pop, flap, ding, shimmer, chime, key, mail, tick, alarm, boing, poof,
        shutter, charge, whirr, shh)
# the effects were measured against the voice (loudest 50 ms windows vs. the speech median); these gains keep
# the loudest ones roughly 5-7 dB under it so they never compete with the narration
GAIN = {"pop": 0.56, "thud": 0.35, "chime": 0.6, "ding": 0.65, "mail": 0.72, "whoosh": 0.74, "stamp": 0.55, "alarm": 0.78, "boing": 0.9,
        "shutter": 1.8, "shh": 1.8, "tick": 1.7, "whirr": 1.5, "blip": 1.4, "flap": 1.3}
SOUNDS = {f.__name__: (lambda fn, g: (lambda **kw: g * fn(**kw)))(f, GAIN.get(f.__name__, 1.0)) for f in _ALL}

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

# Builds the soundtrack: the narration, synthesised sound effects, a quiet chord pad and a
# music-box arpeggio, then normalises loudness for YouTube (-14 LUFS) with ffmpeg's two-pass loudnorm.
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
def beep(v=0, d=None):         # message tone of an early phone: two short beeps, twice when it rings
    one = sq(1975.5, 0.075) * gate(0.075)
    pair = np.concatenate([one, np.zeros(int(0.055 * SR)), one])
    x = pair if v == 0 else np.concatenate([pair, np.zeros(int(0.2 * SR)), pair])
    return peak(band(x, 300, 5000), 0.05)

def wind(v=0, d=4.0):          # cold night air
    t = secs(d)
    m = 0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t + 1.1) * np.sin(2 * np.pi * 0.41 * t)
    return peak(band(noise(d, 1000 + v), 250, 1400) * m * np.clip(np.minimum(t / 0.8, (d - t) / 0.8), 0, 1), 0.035)

def jingle(v=0, d=1.8):        # sleigh bells
    r = np.random.default_rng(1100 + v); n = int(d * SR); out = np.zeros(n); t0 = 0.0
    while t0 < d - 0.15:
        shake = 0.55 + 0.45 * r.random()
        for _ in range(5):
            st = int((t0 + r.random() * 0.025) * SR); f = 2400 + r.random() * 3800
            p = add(tone(f, 0.2) * env(0.2, 0.035 + 0.04 * r.random(), 0.0008),
                    0.5 * tone(f * 1.48, 0.2) * env(0.2, 0.025, 0.0008), 0.3 * tone(f * 2.03, 0.2) * env(0.2, 0.018, 0.0008))
            p = p * shake * (0.5 + 0.5 * r.random())
            out[st: st + len(p)] += p[: max(0, n - st)]
        t0 += 0.11 + 0.05 * r.random()
    t = secs(d)
    return peak(band(out, 1500) * np.clip(np.minimum(t / 0.15, (d - t) / 0.4), 0, 1), 0.06)

def kbd(v=0, d=None):          # PC keyboard; v=99 is the Enter key
    def one(seed, f):
        return add(peak(band(noise(0.03, seed), 2000, 9000) * env(0.03, 0.002, 0.0003), 1),
                   peak(band(noise(0.06, seed + 1), 300, 1800) * env(0.06, 0.008, 0.0005), 0.8),
                   peak(tone(f, 0.06) * env(0.06, 0.012, 0.0008), 0.5))
    if v == 99: return peak(add(one(1300, 180), after(0.8 * one(1310, 170), 0.075)), 0.3)
    r = np.random.default_rng(1200 + v)
    return peak(one(1200 + 2 * v, 220 * (1 + 0.2 * (r.random() - 0.5))), 0.18 + 0.04 * r.random())

def blip(v=0, d=None):         # data moving
    f = 900 * 2 ** ((v % 7) / 7)
    return peak(add(tone(f, 0.07) * env(0.07, 0.018, 0.001), 0.3 * tone(2 * f, 0.07) * env(0.07, 0.008, 0.001)), 0.04)

def deny(v=0, d=None):         # "can't do that" from a phone speaker
    a, b = sq(523.25, 0.11) * gate(0.11, 0.004, 0.015), sq(392.0, 0.22) * gate(0.22, 0.004, 0.02) * np.exp(-secs(0.22) / 0.14)
    return peak(band(np.concatenate([a, np.zeros(int(0.03 * SR)), b]), 200, 4500), 0.07)

def sent(v=0, d=None):         # a message leaving
    L = 0.32; w = np.sin(np.pi * secs(L) / L)
    return peak(add(peak(glide(600, 1800, L) * w ** 1.5, 1), 0.5 * peak(band(noise(L, 1400 + v), 2000, 8000) * w ** 2, 1)), 0.08)

def pulse(v=0, d=None):        # a radio pulse from the mast
    f = (1046.5, 1318.5, 1568.0)[v % 3]
    one = add(tone(f, 0.5) * env(0.5, 0.09, 0.002), 0.3 * tone(f * 2, 0.5) * env(0.5, 0.04, 0.002))
    return peak(add(one, after(0.35 * one, 0.13), after(0.12 * one, 0.26)), 0.05)

def flap(v=0, d=None):         # split-flap digits turning over
    out = np.zeros(int(0.4 * SR))
    for i in range(4):
        c = add(band(noise(0.03, 1500 + i), 1200, 7000) * env(0.03, 0.003, 0.0003), 0.5 * tone(900 + 120 * i, 0.03) * env(0.03, 0.006))
        st = int(i * 0.055 * SR); out[st: st + len(c)] += c * (1.0 if i == 3 else 0.6)
    return peak(out, 0.14)

def popper(v=0, d=None):       # two party poppers
    bang = peak(add(band(noise(0.12, 1600), 300, 6000) * env(0.12, 0.018, 0.0005), tone(180, 0.1) * env(0.1, 0.02, 0.001)), 1)
    fizz = peak(band(noise(0.8, 1601), 3000, 10000) * env(0.8, 0.22, 0.01), 1)
    return peak(add(bang, after(0.45 * fizz, 0.02), after(0.7 * bang, 0.08)), 0.22)

def tock(v=0, d=None):         # a letter tile bouncing off
    f = 620 * (1 + 0.08 * v)
    return peak(add(tone(f, 0.08) * env(0.08, 0.015, 0.0008), 0.5 * band(noise(0.03, 1700 + v), 800, 5000) * env(0.03, 0.003, 0.0003)), 0.08)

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

def thud(v=0, d=None):
    return peak(add(peak(glide(95, 40, 0.5) * env(0.5, 0.14, 0.002), 1),
                    peak(band(noise(0.15, 300), None, 250) * env(0.15, 0.03), 0.5)), 0.3)

def tick(v=0, d=None):
    f = 1760 * (1, 1.122, 1.26)[v % 3]
    return peak(tone(f, 0.12) * env(0.12, 0.03, 0.001) + 0.4 * tone(2 * f, 0.12) * env(0.12, 0.015), 0.09)

def shimmer(v=0, d=None):
    r = np.random.default_rng(600 + v); out = np.zeros(int(1.2 * SR))
    for _ in range(14):
        st = int(r.random() * 0.35 * SR)
        p = tone(2200 + r.random() * 4500, 0.5) * env(0.5, 0.12 + r.random() * 0.2) * (0.4 + 0.6 * r.random())
        out[st: st + len(p)] += p[: len(out) - st]
    return peak(out, 0.06)

def paper(v=0, d=None):
    return peak(add(band(noise(0.12, 900 + v), 1500, 7000) * env(0.12, 0.03, 0.002), 0.4 * tone(320, 0.06) * env(0.06, 0.015)), 0.11)

def ding(v=0, d=None):
    f = 1568 * (1, 1.335)[v % 2]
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


# ---- a music box playing the same chords, for the Christmas feeling ----
def musicbox(cues, total):
    out, pat, step = np.zeros(int((total + 2) * SR)), (0, 2, 1, 3, 2, 1), 0.3
    end = cues[-1]["t"]                       # stops where the logo chime starts
    L = 1.4
    t, i = 0.5, 0
    while t < end - 0.2:
        chord = [c for c in cues if c["t"] <= t + 1e-6][-1]["chord"]
        f = CHORDS[chord][pat[i % len(pat)]] * 4
        p = add(tone(f, L) * env(L, 0.42, 0.002), 0.22 * tone(4 * f, L) * env(L, 0.05, 0.001), 0.1 * tone(2 * f, L) * env(L, 0.2, 0.002))
        p *= 0.8 if i % 2 else 1.0
        st = int(t * SR); out[st: st + len(p)] += p
        t += step; i += 1
    tt = np.arange(len(out)) / SR
    fade = np.clip(tt / 1.0, 0, 1) * np.clip((end + 0.3 - tt) / 0.9, 0, 1)
    return peak(out * fade, 0.022)[: int(total * SR)]


SOUNDS = {f.__name__: f for f in (beep, wind, jingle, kbd, blip, deny, sent, pulse, flap, popper, tock, whoosh, swell,
                                    pop, thud, tick, shimmer, paper, ding, chime)}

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
    mb = musicbox(cues["music"], total); mix[: len(mb)] += mb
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

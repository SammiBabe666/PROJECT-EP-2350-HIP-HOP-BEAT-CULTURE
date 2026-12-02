#!/usr/bin/env python3
"""
Synthesize the eight original samples for HIP-HOP & BEAT CULTURE.

Everything is generated from oscillators and noise: no recordings, no
teenage engineering factory sounds, no third-party material. Deterministic
(fixed seed), 22.05 kHz, 16-bit mono, peaks at -3 dBFS, TPDF dither. Loops
are exactly two bars (Boom Bap Laboratory at 90 BPM, Trap Signal at 140 BPM) and wrap their tails so they repeat without
a click.

    python3 tools/generate_samples.py          # writes into build/samples/
"""
import os
import wave

import numpy as np
from scipy.signal import lfilter

SR = 22050
BB = 60 / 90     # boom bap beat (s)
TR = 60 / 140    # trap beat (s)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "build", "samples")
rng = np.random.default_rng(2350_90_140)


# ------------------------------------------------------------------ helpers
def t(sec):
    return np.arange(int(sec * SR)) / SR


def env(n, attack=0.002, decay=0.2):
    x = np.arange(n) / SR
    return np.clip(x / max(attack, 1e-6), 0, 1) * np.exp(-x / decay)


def lp(x, cutoff):
    """One-pole low-pass, cutoff in Hz (scalar or per-sample array)."""
    cutoff = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    k = 1 - np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    prev = 0.0
    for i in range(len(x)):
        prev += k[i] * (x[i] - prev)
        y[i] = prev
    return y


def hp(x, cutoff):
    return x - lp(x, cutoff)


def bandpass(x, f, q):
    """RBJ constant-peak band-pass biquad."""
    w = 2 * np.pi * f / SR
    a = np.sin(w) / (2 * q)
    b = [a, 0, -a]
    den = [1 + a, -2 * np.cos(w), 1 - a]
    return lfilter(b, den, x)


def place(buf, sound, at_sec, gain=1.0, wrap=False):
    s = int(round(at_sec * SR))
    e = min(len(buf), s + len(sound))
    buf[s:e] += sound[: e - s] * gain
    rest = sound[e - s:]
    if wrap and len(rest):
        buf[: len(rest)] += rest * gain


def normalize(x, peak=0.708):  # -3 dBFS
    m = np.max(np.abs(x))
    return x if m == 0 else x / m * peak


def fade(x, ms=4, fin=True):
    n = int(ms / 1000 * SR)
    x = x.copy()
    if fin:
        x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def write(name, x):
    os.makedirs(OUT, exist_ok=True)
    tpdf = (rng.random(len(x)) - rng.random(len(x))) / 32768
    data = np.round(np.clip(x + tpdf, -1, 1) * 32767).astype("<i2")
    path = os.path.join(OUT, name + ".wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    return path


# ------------------------------------------------------------------ voices
def kick(length=0.45, f0=150, f1=48, punch=0.03, decay=0.18):
    x = t(length)
    freq = f1 + (f0 - f1) * np.exp(-x / punch)
    return np.sin(2 * np.pi * np.cumsum(freq) / SR) * env(len(x), 0.001, decay)


def clap(length=0.28, tone=1700):
    n = int(length * SR)
    body = hp(lp(rng.standard_normal(n), tone * 2), tone * 0.5)
    e = np.zeros(n)
    for off in (0.0, 0.011, 0.022):
        s = int(off * SR)
        e[s:] += env(n - s, 0.0005, 0.012)
    e += env(n, 0.03, 0.08) * 0.6
    return body * e


def hat(length=0.1, decay=0.035, cut=6500):
    n = int(length * SR)
    return hp(rng.standard_normal(n), cut) * env(n, 0.0005, decay)


def rim(length=0.12, f=820):
    x = t(length)
    tone = np.sin(2 * np.pi * f * x) + 0.6 * np.sin(2 * np.pi * f * 1.97 * x)
    click = hp(rng.standard_normal(len(x)), 2500) * env(len(x), 0.0002, 0.004)
    return (tone * env(len(x), 0.0005, 0.025) + click) * 0.6


def saw(f, x, detune=1.0, top=6000.0):
    """Band-limited sawtooth (additive), so low notes don't click or alias."""
    f = f * detune
    out = np.zeros_like(x)
    for k in range(1, int(min(top, SR * 0.45) // f) + 1):
        out += np.sin(2 * np.pi * k * f * x) / k
    return out * (2 / np.pi)


def vowel(x, f0, formants, breath=0.15):
    """Glottal-ish pulse train through formant band-passes (synthetic voice)."""
    vib = 1 + 0.012 * np.sin(2 * np.pi * 5.2 * x)
    f = np.broadcast_to(np.asarray(f0, float), x.shape) * vib
    phase = 2 * np.pi * np.cumsum(f) / SR
    src = sum(np.sin(k * phase) / k ** 0.9 for k in range(1, 30))  # band-limited buzz
    src = src / 4 + breath * rng.standard_normal(len(x))
    out = np.zeros_like(x)
    for fr, q, g in formants:
        out += g * bandpass(src, fr, q)
    return out


def snare(length=0.35, tone=190, noise_cut=1800, decay=0.11):
    x = t(length)
    body = np.sin(2 * np.pi * tone * x) * env(len(x), 0.001, 0.05)
    n = hp(lp(rng.standard_normal(len(x)), 7000), noise_cut) * env(len(x), 0.001, decay)
    return body * 0.8 + n


def crackle(seconds, density=22, level=0.08):
    """Vinyl dust: sparse clicks and pops over a faint band-limited hiss."""
    n = int(seconds * SR)
    out = hp(lp(rng.standard_normal(n), 5000), 900) * 0.012
    for _ in range(int(density * seconds)):
        at = rng.integers(0, n - 200)
        ln = int(rng.integers(15, 120))
        out[at:at + ln] += rng.standard_normal(ln) * np.exp(-np.arange(ln) / (ln / 4)) \
            * rng.uniform(0.3, 1.0)
    return hp(out, 1200) * level / 0.1


def epiano(f, x, bright=1.0):
    """Tine/FM electric piano: sine carrier with a decaying modulator."""
    mod = np.sin(2 * np.pi * f * 14 * x) * 1.4 * bright * np.exp(-x / 0.12)
    tone = np.sin(2 * np.pi * f * x + mod) + 0.25 * np.sin(2 * np.pi * f * 2 * x)
    return tone * env(len(x), 0.004, 1.2)


# ------------------------------------------------------------------ BOOM BAP LABORATORY
def dusty_break():
    L = BB * 8
    buf = np.zeros(int(L * SR))
    sw = BB * 0.08                                      # MPC-style 16th swing
    kicks = [0, 1.75, 2.5, 4, 5.75, 6.25, 6.75]
    for b in kicks:
        place(buf, kick(0.5, 120, 46, 0.035, 0.22), b * BB, 0.95, True)
    for b in (1, 3, 5, 7):
        place(buf, snare(), b * BB, 0.75, True)
    for i in range(16):                                 # swung 8th hats
        at = i * BB / 2 + (sw if i % 2 else 0)
        place(buf, hat(0.08, 0.03 if i % 2 else 0.05, 6000), at, 0.22 if i % 2 else 0.3, True)
    place(buf, snare(0.2, 210, 2500, 0.04), 3.75 * BB + sw, 0.25, True)   # ghost note
    buf = lp(np.tanh(buf * 1.6), 7000)                  # dusty, rounded
    return normalize(buf + crackle(L, 20, 0.06))


def tape_keys():
    L = BB * 8
    buf = np.zeros(int(L * SR))
    chords = [  # Dm9, Gm9 (2 beats each, twice) — warm minor soul
        [146.83, 174.61, 220.0, 261.63, 329.63],
        [146.83, 174.61, 220.0, 261.63, 329.63],
        [196.0, 233.08, 293.66, 349.23, 440.0],
        [174.61, 220.0, 261.63, 329.63, 392.0],
    ]
    for i, ch in enumerate(chords):
        x = t(BB * 2)
        s = sum(epiano(f * (1 + 0.002 * (k - 2)), x, 0.8) for k, f in enumerate(ch))
        place(buf, s * np.clip((x[-1] - x) / 0.05, 0, 1), i * 2 * BB, 0.2, True)
    for at, f in ((1.5, 523.25), (3.5, 440.0), (5.5, 587.33), (7.25, 523.25)):
        x = t(BB * 0.6)
        place(buf, epiano(f, x, 1.2), at * BB, 0.12, True)
    tt = np.arange(len(buf)) / SR                      # gentle tape wobble (whole loops)
    wob = 1 + 0.004 * np.sin(2 * np.pi * tt / (L / 3))
    pos = np.cumsum(wob)
    pos = pos / pos[-1] * (len(buf) - 1)
    buf = np.interp(pos, np.arange(len(buf)), buf)
    buf = lp(np.tanh(buf * 1.8), 4200)
    hiss = hp(lp(rng.standard_normal(len(buf)), 8000), 3000) * 0.006
    return normalize(buf + hiss)


def phone_voice():
    x = t(1.0)
    f0 = np.interp(x, [0, 0.35, 0.45, 1.0], [150, 135, 118, 104])
    ye = vowel(x, f0, [(320, 7, 1.0), (2200, 10, 0.5), (2900, 12, 0.2)], 0.04)
    ah = vowel(x, f0, [(720, 7, 1.0), (1150, 9, 0.6), (2500, 12, 0.2)], 0.04)
    uh = vowel(x, f0, [(560, 7, 1.0), (1100, 9, 0.5), (2400, 12, 0.2)], 0.04)
    m1 = np.clip((x - 0.04) / 0.08, 0, 1)             # "y" -> "eah"
    m2 = np.clip((x - 0.5) / 0.06, 0, 1)              # "-uh"
    v = (ye * (1 - m1) + ah * m1) * (1 - m2) + uh * m2
    gap = 1 - 0.85 * np.exp(-((x - 0.47) / 0.03) ** 2)
    amp = np.clip(x / 0.03, 0, 1) * np.clip((0.95 - x) / 0.25, 0, 1) * gap
    band = bandpass(bandpass(v * amp, 1100, 0.75), 1100, 0.75)
    click = np.zeros(len(x))
    place(click, hp(rng.standard_normal(150), 2000) * np.exp(-np.arange(150) / 30), 0.0, 0.4)
    return fade(normalize(np.tanh(band * 3) + click), 6, fin=False)


def horn_stab():
    x = t(0.75)
    notes = [233.08, 293.66, 349.23, 466.16]           # Bb major, brass voicing
    a = np.clip(x / 0.025, 0, 1) * np.exp(-np.maximum(x - 0.08, 0) / 0.22)
    bright = 900 + 3500 * np.exp(-x / 0.12)            # brassy "blat" then darken
    s = sum(saw(f, x, d) for f in notes for d in (0.997, 1.004))
    s = lp(lp(s, bright), bright) * a
    s = lp(np.tanh(s * 1.5), 5000)
    return fade(normalize(s + crackle(0.75, 30, 0.05)), 8, fin=False)


# ------------------------------------------------------------------ TRAP SIGNAL
def bell(f, x):
    partials = [(1, 1.0, 1.2), (2.76, 0.5, 0.5), (5.4, 0.25, 0.25), (8.93, 0.12, 0.12)]
    return sum(a * np.sin(2 * np.pi * f * r * x) * np.exp(-x / d) for r, a, d in partials)


def night_bells():
    L = TR * 8
    buf = np.zeros(int(L * SR))
    for ch, at in (([110.0, 130.81, 164.81], 0), ([87.31, 130.81, 164.81], 4)):  # Am, Fmaj7-ish
        x = t(TR * 4)
        pad = sum(saw(f, x, d) for f in ch for d in (0.996, 1.005))
        pad = lp(pad, 900) * np.clip(x / 0.3, 0, 1) * np.clip((x[-1] - x) / 0.3, 0, 1)
        place(buf, pad, at * TR, 0.05, True)
    mel = [(0, 659.25), (0.75, 523.25), (1.5, 440.0), (2.5, 493.88), (3, 523.25),
           (4, 659.25), (4.75, 587.33), (5.5, 523.25), (6.5, 440.0), (7.25, 392.0)]
    for at, f in mel:
        place(buf, bell(f, t(1.2)), at * TR, 0.2, True)
    return normalize(lp(buf, 6000))


def slide_808():
    x = t(2.0)
    f = np.interp(x, [0, 0.35, 0.6, 2.0], [55.0, 55.0, 36.71, 36.71])   # A1 -> D1
    f = f + 90 * np.exp(-x / 0.012)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    amp = np.clip(x / 0.003, 0, 1) * np.exp(-x / 0.9) * np.clip((2.0 - x) / 0.2, 0, 1)
    s = np.tanh(s * amp * 4.0) * 0.8 + 0.2 * s * amp
    click = hp(rng.standard_normal(len(x)), 3000) * env(len(x), 0.0003, 0.003) * 0.3
    return fade(normalize(lp(s, 3000) + click), 10, fin=False)


def hat_roll():
    L = TR * 8
    buf = np.zeros(int(L * SR))
    six = TR / 4
    for i in range(32):
        bar_pos = i % 16
        if bar_pos in (12, 13) and i >= 16:
            continue                                   # roll replaces these
        place(buf, hat(0.05, 0.018, 7500), i * six, 0.35 if i % 2 == 0 else 0.22, True)
    for k in range(6):                                 # triplet roll, beat 3 of bar 1
        place(buf, hat(0.04, 0.012, 8000), 2.5 * TR + k * TR / 6, 0.25, True)
    for k in range(8):                                 # 32nd roll rising, end of bar 2
        place(buf, hat(0.03, 0.01, 8000), 7 * TR + k * TR / 8, 0.15 + 0.03 * k, True)
    for b in (2, 6):
        place(buf, clap(0.3, 1500), b * TR, 0.55, True)
    place(buf, kick(0.4, 160, 50), 0, 0.5, True)
    return normalize(np.tanh(buf * 1.4))


def ayy_adlib():
    x = t(0.6)
    f0 = 300 + 60 * np.exp(-x / 0.06) + 40 * np.clip((x - 0.25) / 0.2, 0, 1)
    ah = vowel(x, f0, [(800, 6, 1.0), (1250, 8, 0.6), (2600, 12, 0.25)], 0.05)
    ee = vowel(x, f0, [(350, 6, 1.0), (2300, 9, 0.7), (3000, 12, 0.3)], 0.05)
    m = np.clip((x - 0.15) / 0.25, 0, 1)
    v = lp(ah * (1 - m) + ee * m, 5000)
    amp = np.clip(x / 0.02, 0, 1) * np.clip((x[-1] - x) / 0.2, 0, 1)
    return fade(normalize(np.tanh(v * amp * 2.2)), 6, fin=False)


GENERATORS = {
    "dusty-break": dusty_break,
    "tape-keys": tape_keys,
    "phone-voice": phone_voice,
    "horn-stab": horn_stab,
    "night-bells": night_bells,
    "808-slide": slide_808,
    "hat-roll": hat_roll,
    "ayy-adlib": ayy_adlib,
}


def main():
    for name, fn in GENERATORS.items():
        p = write(name, fn())
        print(f"{os.path.getsize(p):>8} bytes  {os.path.relpath(p, ROOT)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Render the two preview demos in previews/ from the pack samples.

The EP-2350 can't be driven from a computer, so these are offline renders: the
pack's own samples played through simple software models of each preset's
move (record-aging filter, tape flutter and saturation, telephone band, 8th-note
chop, dark reverb, 808 saturation, glitch gate and ring mod, long delay). They show what each
effect is for; the hardware's exact sound will differ.

    python3 tools/render_previews.py     # needs numpy, scipy and ffmpeg (for mp3)
"""
import os
import shutil
import subprocess
import wave

import numpy as np
from scipy.signal import lfilter

SR = 22050
BB_BAR = 4 * 60 / 90
TR_BAR = 4 * 60 / 140
BB_DIR = "Boom-Bap-Laboratory/fx-mic-disk"
TR_DIR = "Trap-Signal/fx-mic-disk"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "previews")


def load(folder, n):
    with wave.open(os.path.join(ROOT, folder, f"{n}.wav")) as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768


def tile(x, seconds):
    reps = int(np.ceil(seconds * SR / len(x)))
    return np.tile(x, reps)[: int(seconds * SR)]


def lp_sweep(x, cut, passes=2):
    cut = np.broadcast_to(np.asarray(cut, float), x.shape)
    k = 1 - np.exp(-2 * np.pi * cut / SR)
    for _ in range(passes):
        y = np.empty_like(x)
        prev = 0.0
        for i in range(len(x)):
            prev += k[i] * (x[i] - prev)
            y[i] = prev
        x = y
    return x


def hp_sweep(x, cut):
    return x - lp_sweep(x, cut, 1)


def delay(x, time, fb, wet, cross=0.0, damp=3000.0, tail=3.0):
    """Two cross-coupled delay lines summed to mono, filtered repeats."""
    x = np.concatenate([x, np.zeros(int(tail * SR))])
    d = int(time * SR)
    wet = np.broadcast_to(np.asarray(wet, float), x.shape)
    fb = np.broadcast_to(np.asarray(fb, float), x.shape)
    a, b = np.zeros(len(x)), np.zeros(len(x))
    k = 1 - np.exp(-2 * np.pi * damp / SR)
    la = lb = 0.0
    for i in range(d, len(x)):
        ina = x[i - d] + fb[i] * ((1 - cross) * a[i - d] + cross * b[i - d])
        inb = fb[i] * ((1 - cross) * b[i - d] + cross * a[i - d]) + 0.5 * x[i - d] * cross
        la += k * (ina - la)
        lb += k * (inb - lb)
        a[i], b[i] = la, lb
    return x + wet * (a + b) * 0.7


def varispeed(x, speed):
    """Read through x at a time-varying rate (sample playback speed)."""
    speed = np.broadcast_to(np.asarray(speed, float), x.shape)
    pos = np.cumsum(speed)
    pos = pos[pos < len(x) - 1]
    return np.interp(pos, np.arange(len(x)), x)


def spring(x, wet, tail=3.5):
    """Schroeder-style reverb with a dispersive 'spring' allpass chain."""
    x = np.concatenate([x, np.zeros(int(tail * SR))])
    wet = np.broadcast_to(np.asarray(wet, float), x.shape)
    out = np.zeros_like(x)
    for dms, g in [(29.7, .93), (37.1, .925), (41.1, .92), (43.7, .915)]:
        n = int(dms / 1000 * SR)
        a = np.zeros(n + 1)
        a[0], a[n] = 1, -g
        out += lfilter([1], a, x)
    for _ in range(6):                                   # dispersion → spring 'drip'
        out = lfilter([-0.6, 1], [1, -0.6], out)
    for dms, g in [(5.0, .7), (1.7, .7)]:
        n = int(dms / 1000 * SR)
        b = np.zeros(n + 1)
        b[0], b[n] = -g, 1
        a = np.zeros(n + 1)
        a[0], a[n] = 1, -g
        out = lfilter(b, a, out)
    out = out - lp_sweep(out, 250, 1)
    return x + wet * out * 0.25


def ramp(seconds, points, log=False):
    """Piecewise automation: points = [(time_s, value), ...]. log=True for cutoffs."""
    tt = np.arange(int(seconds * SR)) / SR
    ts, vs = zip(*points)
    if log:
        return np.exp(np.interp(tt, ts, np.log(vs)))
    return np.interp(tt, ts, vs)


def at(buf, x, sec, gain=1.0):
    s = int(sec * SR)
    e = min(len(buf), s + len(x))
    buf[s:e] += x[: e - s] * gain


def limit(x, peak=0.89):
    x = np.tanh(x * 1.1) / np.tanh(1.1)
    return x / max(1e-9, np.max(np.abs(x))) * peak


def ring(x, freq, mix):
    tt = np.arange(len(x)) / SR
    return x * (1 - mix) + x * np.sin(2 * np.pi * freq * tt) * mix


def band(x, lo_hz, hi_hz):
    return hp_sweep(lp_sweep(x, hi_hz), lo_hz)


def boom_bap():
    L = 8 * BB_BAR
    brk = load(BB_DIR, 1)
    keys = load(BB_DIR, 2)
    track = tile(brk * 0.85 + keys * 0.6, L)
    out = np.zeros(int((L + 3) * SR))
    # bars 1-2 VINYL SOUL: warm, top end closes over bar 2 (aging the record)
    a = track[: int(2 * BB_BAR * SR)]
    cut = ramp(2 * BB_BAR, [(0, 7500), (BB_BAR, 7500), (2 * BB_BAR, 1400)], log=True)
    at(out, np.tanh(lp_sweep(a, cut) * 1.4), 0)
    # bars 3-4 TAPE DECK: flutter (varispeed wobble) + saturation, keys up front
    b = tile(keys, 2 * BB_BAR + 0.5) * 1.1 + tile(brk, 2 * BB_BAR + 0.5) * 0.5
    tt = np.arange(len(b)) / SR
    b = varispeed(b, 1 + 0.006 * np.sin(2 * np.pi * 4 * tt))
    b = lp_sweep(np.tanh(hp_sweep(b, 180) * 2.2), 3800)[: int(2 * BB_BAR * SR)]
    at(out, b, 2 * BB_BAR)
    # bars 5-6 TELEPHONE SOUL: the phone voice in a narrow band over a filtered break
    c = lp_sweep(track[int(4 * BB_BAR * SR): int(6 * BB_BAR * SR)], 2500) * 0.6
    at(out, c, 4 * BB_BAR)
    for k in (0, 1, 2):
        v = band(load(BB_DIR, 3), 450, 2800)
        at(out, np.tanh(v * 2.5) * 0.7, 4 * BB_BAR + k * BB_BAR * 0.66)
    # bars 7-8 CRATE DIGGER: 8th-note mid chop, horn stab pitched down on the shake
    d = track[int(6 * BB_BAR * SR):]
    tt = np.arange(len(d)) / SR
    chop = (np.sign(np.sin(2 * np.pi * 3.0 * tt)) + 1) / 2
    mids = band(d, 400, 2000)
    d = d + mids * (chop * 0.9 - 0.45)
    at(out, delay(d, 0.333, 0.25, 0.35, 0.1, 2200, 0.0), 6 * BB_BAR)
    horn = load(BB_DIR, 4)
    at(out, horn * 0.7, 6 * BB_BAR)
    at(out, varispeed(horn, 0.667) * 0.7, 6 * BB_BAR + 1.5 * (60 / 90))
    at(out, horn * 0.7, 7 * BB_BAR)
    at(out, varispeed(horn, 0.667) * 0.7, 7 * BB_BAR + 2.5 * (60 / 90))
    return limit(out[: int((L + 1.0) * SR)])


def trap():
    L = 8 * TR_BAR
    bells = load(TR_DIR, 1)
    hats = load(TR_DIR, 3)
    s808 = load(TR_DIR, 2)
    out = np.zeros(int((L + 4) * SR))
    beat = tile(bells * 0.6 + hats * 0.5, L)
    for b in range(8):
        at(beat, s808 * 0.55, b * TR_BAR)
    # bars 1-2 NIGHT RIDER: darker top, reverb opening up
    a = lp_sweep(beat[: int(2 * TR_BAR * SR)], 3500)
    wet = np.interp(np.arange(len(a) + 3 * SR) / SR, [0, 2 * TR_BAR], [0.2, 0.8])
    at(out, spring(a, wet, 3.0)[: int(2 * TR_BAR * SR)], 0)
    # bars 3-4 808 PRESSURE: saturation driven up on the bass and the ad-lib
    b = beat[int(2 * TR_BAR * SR): int(4 * TR_BAR * SR)]
    drive = ramp(2 * TR_BAR, [(0, 1.5), (2 * TR_BAR, 5.0)])
    b = 0.5 * b + 0.5 * np.tanh(b * drive) / np.tanh(drive)
    at(out, b, 2 * TR_BAR)
    at(out, np.tanh(load(TR_DIR, 4) * 4) * 0.6, 3 * TR_BAR + 2 * 60 / 140)
    # bars 5-6 GLITCH TALK: 16th-note filter gate, ring mod and stutter on ad-libs
    c = beat[int(4 * TR_BAR * SR): int(6 * TR_BAR * SR)].copy()
    v = np.zeros(len(c))
    for k in range(4):
        at(v, load(TR_DIR, 4), k * TR_BAR / 2)
    tt = np.arange(len(c)) / SR
    gate = (np.sign(np.sin(2 * np.pi * 9.33 * tt)) + 1) / 2
    v = gate * v + (1 - gate) * hp_sweep(v, 1500)
    v = ring(v, 1200, ramp(len(v) / SR, [(0, 0.1), (len(v) / SR, 0.6)]))
    fb = np.interp(np.arange(len(v) + SR) / SR, [0, 1.5, 1.6, 2.2], [.45, .45, .8, .45])
    v = delay(v, 0.107, fb, 0.45, 0.2, 4000, 1.0)
    at(out, c * 0.7, 4 * TR_BAR)
    at(out, v * 0.8, 4 * TR_BAR)
    # bars 7-8 AFTER HOURS: the ad-lib into long dark echoes, beat drops out
    d = lp_sweep(beat[int(6 * TR_BAR * SR):], 2500)
    d = d * np.linspace(1, 0, len(d))
    at(out, d * 0.6, 6 * TR_BAR)
    e = np.zeros(int(2 * TR_BAR * SR))
    at(e, load(TR_DIR, 4), 0)
    at(e, load(TR_DIR, 4), TR_BAR)
    tail = delay(e, 0.429, 0.6, 0.7, 0.5, 1600, 4.0)
    at(out, spring(tail, 0.25, 1.0), 6 * TR_BAR)
    return limit(out[: int((L + 3.5) * SR)])


def write(name, x):
    os.makedirs(OUT, exist_ok=True)
    wav = os.path.join(ROOT, "build", name + ".wav")
    os.makedirs(os.path.dirname(wav), exist_ok=True)
    data = np.round(np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    mp3 = os.path.join(OUT, name + ".mp3")
    if shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1",
                        "-b:a", "96k", "-map_metadata", "-1", "-fflags", "+bitexact",
                        "-flags:a", "+bitexact", mp3], check=True)
        print(f"{os.path.getsize(mp3):>8} bytes  previews/{name}.mp3  ({len(x) / SR:.1f} s)")
    else:
        shutil.copy(wav, os.path.join(OUT, name + ".wav"))


def main():
    write("boom-bap-laboratory-preview", boom_bap())
    write("trap-signal-preview", trap())


if __name__ == "__main__":
    main()

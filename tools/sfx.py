#!/usr/bin/env python3
"""Synthesize the train one-shots → audio/sfx/<name>.m4a (free, no API, Python stdlib only).

    python3 tools/sfx.py            # writes audio/sfx/depart.m4a and arrive.m4a
    python3 tools/sfx.py --wav      # also keep the .wav next to them (for listening/editing)
then: python3 tools/build.py

depart: a short steam whistle, then three chuffs as the engine pulls away (~2.3 s)
arrive: brakes squealing over the last rail clacks, then a release of steam (~2.2 s)

Deterministic (fixed random seed), so the files only change when this script does.
Any recorded file with the same name (e.g. audio/sfx/depart.mp3 from a sound library) can replace these.
"""
import argparse, array, math, pathlib, random, shutil, subprocess, wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "audio/sfx"
SR = 44100


class Track:
    def __init__(self, seconds):
        self.x = [0.0] * int(seconds * SR)

    def add(self, start, sig, gain=1.0):
        i0 = int(start * SR)
        for i, v in enumerate(sig):
            if 0 <= i0 + i < len(self.x):
                self.x[i0 + i] += v * gain


def noise(n, rng):
    return [rng.uniform(-1, 1) for _ in range(n)]


def bandpass(x, f, q):
    """RBJ biquad band-pass (constant 0 dB peak). f may be a number or a per-sample list."""
    y, x1, x2, y1, y2 = [], 0.0, 0.0, 0.0, 0.0
    for i, v in enumerate(x):
        fc = f[i] if isinstance(f, list) else f
        w = 2 * math.pi * fc / SR
        al = math.sin(w) / (2 * q)
        b0, b2, a0, a1, a2 = al, -al, 1 + al, -2 * math.cos(w), 1 - al
        out = (b0 * v + b2 * x2 - a1 * y1 - a2 * y2) / a0
        x2, x1, y2, y1 = x1, v, y1, out
        y.append(out)
    return y


def lowpass(x, fc):
    a = 1 - math.exp(-2 * math.pi * fc / SR); y, s = [], 0.0
    for v in x:
        s += a * (v - s); y.append(s)
    return y


def highpass(x, fc):
    lp = lowpass(x, fc)
    return [v - l for v, l in zip(x, lp)]


def env(n, attack, release, curve=1.0):
    a, r = max(1, int(attack * SR)), max(1, int(release * SR))
    return [min(1.0, i / a) * (min(1.0, (n - i) / r) ** curve) for i in range(n)]


def rumble(rng, dur, fc=140.0):
    """Body of the train: low, rolling noise."""
    return lowpass(lowpass(noise(int(dur * SR), rng), fc), fc)


def whistle(rng, dur, chord=(698.5, 880.0, 1046.5)):
    """One blast of a chime steam whistle: a clear chord with harmonics, steam breath on top, a slight sag at the end."""
    n = int(dur * SR); out = [0.0] * n
    sag = [1 - 0.025 * max(0.0, (i - (n - 0.1 * SR)) / (0.1 * SR)) for i in range(n)]
    nz = noise(n, rng)
    for k, f in enumerate(chord):
        ph = rng.uniform(0, 6.28); band = bandpass(nz, f, 14.0)
        for i in range(n):
            ph += 2 * math.pi * f * sag[i] * (1 + 0.0025 * math.sin(2 * math.pi * 5.3 * i / SR + k)) / SR
            out[i] += 0.5 * math.sin(ph) + 0.12 * math.sin(2 * ph) + 0.05 * math.sin(3 * ph) + 1.6 * band[i]
    breath = lowpass(highpass(noise(n, rng), 4000), 8000)
    e = env(n, 0.02, 0.07, 1.0)
    return [(o + 0.5 * b) * g for o, b, g in zip(out, breath, e)]


def chuff(rng, dur=0.2):
    """One exhaust beat: an explosive burst of steam (200 Hz-4 kHz, 10 ms attack, fast decay) over a low thud."""
    n = int(dur * SR)
    burst = lowpass(highpass(noise(n, rng), 200), 4000)
    e = [min(1, i / (0.01 * SR)) * math.exp(-i / (0.045 * SR)) for i in range(n)]
    thud = [math.sin(2 * math.pi * 75 * i / SR) * math.exp(-i / (0.025 * SR)) for i in range(n)]
    return [1.5 * b * g + 0.6 * t for b, g, t in zip(burst, e, thud)]


def clack(rng):
    """Steel wheel over a rail joint: hard attack (<5 ms) with a ring at 2.5-4 kHz and a low knock."""
    n = int(0.12 * SR); nz = noise(n, rng)
    ring1, ring2, knock = bandpass(nz, 2800, 18.0), bandpass(nz, 3700, 20.0), bandpass(nz, 350, 3.0)
    out = []
    for i in range(n):
        a = min(1, i / (0.003 * SR))
        out.append(a * (6.0 * ring1[i] * math.exp(-i / (0.035 * SR)) + 4.0 * ring2[i] * math.exp(-i / (0.025 * SR))
                        + 2.5 * knock[i] * math.exp(-i / (0.015 * SR))))
    return out


def squeal(rng, dur):
    """Brake shoes on steel wheels: a resonant friction screech (2-3.5 kHz) that wavers and slides down."""
    n = int(dur * SR); ph, ph2, out = 0.0, 0.0, []
    wob = lowpass(noise(n, rng), 9)
    for i in range(n):
        f = 2900 * (1 - 0.06 * i / n) * (1 + 0.008 * math.sin(2 * math.pi * 6.5 * i / SR))
        ph += 2 * math.pi * f / SR; ph2 += 2 * math.pi * f * 1.19 / SR
        out.append((math.sin(ph) + 0.35 * math.sin(ph2)) * max(0.0, 0.5 + 8 * wob[i]))
    e = env(n, 0.12, 0.15, 1.0)
    return [v * g for v, g in zip(out, e)]


def hiss(rng, dur=1.1):
    """Steam released at the stop: violent valve opening (15 ms), bright turbulent hiss (5-10 kHz), exponential decay."""
    n = int(dur * SR)
    h = lowpass(highpass(highpass(noise(n, rng), 3500), 3500), 11000)
    flutter = lowpass(noise(n, rng), 30)
    e = [min(1, i / (0.015 * SR)) * math.exp(-i / (0.38 * SR)) for i in range(n)]
    return [v * g * (1 + 3 * f) for v, g, f in zip(h, e, flutter)]


def depart(rng):
    t = Track(2.4)
    t.add(0.0, whistle(rng, 0.26), 1.0)         # short blast…
    t.add(0.36, whistle(rng, 0.6), 1.0)         # …long blast
    at, gap, k = 1.05, 0.25, 0
    while at < 2.3:                              # pulling away: chuffs from 250 ms apart down to ~120 ms
        t.add(at, chuff(rng), 0.32 + 0.06 * (k % 2)); at += gap; gap = max(0.12, gap * 0.87); k += 1
    idle = lowpass(highpass(noise(int(1.4 * SR), rng), 2000), 7000)   # idling steam under the beats
    t.add(1.0, [v * min(1, i / (0.2 * SR)) for i, v in enumerate(idle)], 0.05)
    r = rumble(rng, 1.4, 120)
    t.add(1.0, [v * min(1, i / (0.3 * SR)) * 7 for i, v in enumerate(r)], 1.0)
    return t.x


def arrive(rng):
    t = Track(2.3)
    for k, at in enumerate((0.0, 0.5, 1.1)):     # ba-dum… ba-dum… ba-dum: pairs further and further apart
        g = 0.55 - 0.08 * k
        t.add(at, clack(rng), g); t.add(at + 0.14 + 0.03 * k, clack(rng), g * 0.85)
    t.add(0.6, squeal(rng, 0.75), 0.16)         # brakes, from 0.6 to 1.35 s
    r = rumble(rng, 1.5, 120)
    t.add(0.0, [v * (1 - i / len(r)) ** 1.5 * 8 for i, v in enumerate(r)], 1.0)
    t.add(1.3, hiss(rng), 1.1)                   # steam out once it stops
    return t.x


def write_wav(x, path, peak_dbfs=-3.0, pad_ms=40):
    peak = max(1e-9, max(abs(v) for v in x)); g = 10 ** (peak_dbfs / 20) / peak
    fade = int(0.01 * SR)  # 10 ms fade at both ends: no clicks
    pcm = array.array("h", [0] * int(SR * pad_ms / 1000))
    for i, v in enumerate(x):
        f = min(1.0, i / fade, (len(x) - 1 - i) / fade)
        pcm.append(int(max(-1, min(1, v * g * f)) * 32767))
    pcm.extend([0] * int(SR * pad_ms / 1000))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def encode(wav, stem):
    if shutil.which("afconvert"):
        dst = OUT / f"{stem}.m4a"
        subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "96000", str(wav), str(dst)], check=True)
    elif shutil.which("ffmpeg"):
        dst = OUT / f"{stem}.mp3"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-b:a", "128k", str(dst)], check=True)
    else:
        dst = OUT / f"{stem}.wav"; shutil.copy(wav, dst)
    return dst


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wav", action="store_true", help="keep the .wav files in audio/sfx/")
    a = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, make in (("depart", depart), ("arrive", arrive)):
        wav = OUT / f"{name}.wav"
        write_wav(make(random.Random(name)), wav)
        dst = encode(wav, name)
        if not a.wav and dst != wav:
            wav.unlink()
        print(f"  {dst.relative_to(ROOT)}")
    print("done. Next: python3 tools/build.py")


if __name__ == "__main__":
    main()

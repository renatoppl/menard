#!/usr/bin/env python3
"""Synthesize seamless ambience loops → audio/amb/<name>.m4a (free, no API, Python stdlib only).

    python3 tools/amb.py            # writes audio/amb/mer.m4a (waves on a beach) and pluie.m4a (steady rain)
then: python3 tools/build.py

mer:   low surf, slow swells breaking and drawing back every ~6–9 s, a soft constant wash (40 s loop)
pluie: steady light rain, pattering drops over a soft hiss (30 s loop)

Seamless: each loop is made 2 s longer and its tail is cross-faded into its head. Deterministic (fixed seed).
A recording with the same name (e.g. audio/amb/mer.mp3 from a CC0 library) can replace these at any time.
"""
import array, math, pathlib, random, shutil, subprocess, sys, wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import sfx  # noqa: E402  (filters, wav writer, encoder)

OUT = ROOT / "audio/amb"
SR = sfx.SR
XF = 2.0  # seconds cross-faded to close the loop


def one_pole_lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y, p = [], 0.0
    for v in x:
        p = (1 - a) * v + a * p
        y.append(p)
    return y


def loop(x, seconds):
    n, k = int(seconds * SR), int(XF * SR)
    out = x[:n]
    for i in range(k):  # tail fades into the head
        t = i / k
        out[i] = out[i] * t + x[n + i] * (1 - t)
    return out


def mer(rng, seconds=40.0):
    n = int((seconds + XF) * SR)
    base = one_pole_lp(sfx.noise(n, rng), 900.0)
    wash = one_pole_lp(sfx.noise(n, rng), 2500.0)
    swell = [0.0] * n
    t = 0.5
    while t < seconds + XF:  # each wave: a rise, a break, a long draw-back
        dur = rng.uniform(6.0, 9.0)
        i0, rise, fall = int(t * SR), rng.uniform(1.2, 2.0), rng.uniform(3.5, 5.5)
        peak = rng.uniform(0.7, 1.0)
        for i in range(int((rise + fall) * SR)):
            j = i0 + i
            if j >= n: break
            s = i / SR
            v = (s / rise) ** 2 if s < rise else math.exp(-(s - rise) / (fall / 3))
            swell[j] = max(swell[j], v * peak)
        t += dur
    x = [0.25 * b + 0.75 * b * sw + 0.18 * w * (0.25 + sw) for b, w, sw in zip(base, wash, swell)]
    return loop(x, seconds)


def pluie(rng, seconds=30.0):
    n = int((seconds + XF) * SR)
    hiss = sfx.highpass(one_pole_lp(sfx.noise(n, rng), 6000.0), 400.0)
    x = [0.22 * h for h in hiss]
    for _ in range(int(seconds * 55)):  # ~55 small drops per second
        i0 = rng.randrange(0, n - 2000)
        g = rng.uniform(0.05, 0.25)
        f = rng.uniform(2500, 6000)
        for i in range(600):
            x[i0 + i] += g * math.exp(-i / 90) * math.sin(2 * math.pi * f * i / SR)
    return loop(x, seconds)


def write_wav(x, path, peak_dbfs=-6.0):
    """No fades and no padding (unlike sfx.write_wav): the loop seam must stay continuous."""
    peak = max(1e-9, max(abs(v) for v in x)); g = 10 ** (peak_dbfs / 20) / peak
    pcm = array.array("h", (int(max(-1, min(1, v * g)) * 32767) for v in x))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in (("mer", mer), ("pluie", pluie)):
        wav = OUT / f"{name}.wav"
        write_wav(fn(random.Random(7)), wav)
        if shutil.which("afconvert"):
            dst = OUT / f"{name}.m4a"
            subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "96000", str(wav), str(dst)], check=True)
            wav.unlink()
        else:
            dst = wav
        print(f"wrote {dst.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

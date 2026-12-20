#!/usr/bin/env python3
"""Synthesize the case 6 sounds (free, no API, Python stdlib only; macOS afconvert to read/write audio).

    python3 tools/sfx6.py                         # every sound below → audio/sfx/<name>.m4a
    python3 tools/sfx6.py carillon-1 tram         # just the named sounds
    python3 tools/sfx6.py disque-violon --violin output_music/lune6_take1.mp3   # the decoy disc from a violin recording
then: python3 tools/build.py 6

carillon-1/-2/-3     the Customs House clock across the water: one, two or three phrases of the Westminster quarters
carillon-h<N>        the hour: four phrases, then N strokes of the hour bell (h3, h6, h7, h8, h10)
tram                 a tram's foot gong: ding-ding, and a little rail clatter
sirene               a steamer's horn far down the river, two blasts
disque-violon        the disc found in the box: a violin playing the melody, through a 1935 gramophone (narrow band, crackle),
                     and ONE phrase of the chimes coming in through the open studio window (= quarter past)

Timing is part of the puzzle's display: phrase i starts at 0.15 + 3.0·i s, stroke j at 0.15 + 3.0·phrases + 0.8 + 2.2·j s.
game/src/art6.js lights the chimes panel on the same clock (PHRASE_S, BONG0, BONG_S): keep them in step.
Deterministic (fixed seeds). Any recording with the same name can replace these at any time.
"""
import array, math, pathlib, random, shutil, subprocess, sys, tempfile, wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "audio/sfx"
SR = 32000
PHRASE_S, BONG0, BONG_S, T0 = 3.0, 0.8, 2.2, 0.15

# Westminster quarters in E: bells 1–4 = G#4, F#4, E4, B3; the five changes, and which changes each quarter rings
BELL = {1: 415.30, 2: 369.99, 3: 329.63, 4: 246.94}
CHANGES = {1: (1, 2, 3, 4), 2: (3, 1, 2, 4), 3: (3, 2, 1, 3), 4: (1, 3, 2, 4), 5: (4, 2, 1, 3)}
QUARTERS = {1: (1,), 2: (2, 3), 3: (4, 5, 1), 4: (2, 3, 4, 5)}
HOUR_BELL = 164.81  # E3 (with its hum an octave down)


def bell(freq, dur, rng, amp=1.0, bright=1.0):
    """An inharmonic church-bell tone: hum, prime, minor-third tierce, quint, nominal and upper partials, each decaying."""
    parts = [(0.5, 0.45, 4.0), (1.0, 0.9, 2.8), (1.19, 0.55, 2.0), (1.5, 0.3, 1.6), (2.0, 0.75 * bright, 1.3), (2.51, 0.22 * bright, 0.8), (2.99, 0.16 * bright, 0.6), (4.07, 0.08 * bright, 0.35)]
    n = int(dur * SR)
    x = [0.0] * n
    for ratio, a, tau in parts:
        f = freq * ratio
        if f > SR / 2.2:
            continue
        w = 2 * math.pi * f / SR
        ph = rng.uniform(0, 2 * math.pi)
        k = math.exp(-1.0 / (tau * SR))
        e = a
        for i in range(n):
            x[i] += e * math.sin(w * i + ph)
            e *= k
    for i in range(min(n, int(0.012 * SR))):  # the clapper's strike
        x[i] += rng.uniform(-1, 1) * 0.35 * (1 - i / (0.012 * SR))
    for i in range(min(n, int(0.004 * SR))):  # soft attack (no click)
        x[i] *= i / (0.004 * SR)
    return [v * amp for v in x]


def lowpass(x, fc):
    a = 1 - math.exp(-2 * math.pi * fc / SR); y, s = [], 0.0
    for v in x:
        s += a * (v - s); y.append(s)
    return y


def highpass(x, fc):
    lp = lowpass(x, fc)
    return [v - l for v, l in zip(x, lp)]


def echo(x, taps=((0.09, 0.35), (0.21, 0.22), (0.37, 0.14), (0.6, 0.08)), tail=1.2):
    n = len(x) + int((max(d for d, _ in taps) + tail) * SR)
    y = x + [0.0] * (n - len(x))
    for d, gn in taps:
        k = int(d * SR)
        for i, v in enumerate(x):
            y[i + k] += v * gn
    return y


class Track:
    def __init__(self, seconds):
        self.x = [0.0] * int(seconds * SR)

    def add(self, start, sig, gain=1.0):
        i0 = int(start * SR)
        for i, v in enumerate(sig):
            j = i0 + i
            if 0 <= j < len(self.x):
                self.x[j] += v * gain


def chimes(phrases, strokes, distance=1.0):
    """The quarter phrases (QUARTERS[phrases]) then `strokes` hour strokes, as heard across the quay."""
    rng = random.Random(f"carillon-{phrases}-{strokes}")
    changes = QUARTERS[phrases]
    end = T0 + len(changes) * PHRASE_S + (BONG0 + strokes * BONG_S + 4.5 if strokes else 2.8)
    t = Track(end)
    for i, ch in enumerate(changes):
        for j, b in enumerate(CHANGES[ch]):
            last = j == 3
            t.add(T0 + i * PHRASE_S + j * 0.6, bell(BELL[b], 2.6 if last else 1.6, rng, amp=0.55 if last else 0.5))
    for j in range(strokes):
        t.add(T0 + len(changes) * PHRASE_S + BONG0 + j * BONG_S, bell(HOUR_BELL, 4.4, rng, amp=0.95, bright=0.7))
    x = lowpass(t.x, 3400 / distance)  # across the water: a little dull
    return echo(x)


def tram():
    rng = random.Random("tram")
    t = Track(2.2)
    for k in range(2):  # the foot gong, twice
        t.add(0.05 + k * 0.32, bell(1320, 1.3, rng, amp=0.5, bright=1.4))
    for k in range(6):  # rail joints
        click = [rng.uniform(-1, 1) * math.exp(-i / (0.006 * SR)) for i in range(int(0.05 * SR))]
        t.add(0.9 + k * 0.19, lowpass(click, 1800), 0.25)
    return t.x


def sirene():
    t = Track(7.5)
    for k, (st, dur) in enumerate(((0.1, 2.2), (3.0, 3.0))):
        n = int(dur * SR); sig = []
        for i in range(n):
            tt = i / SR
            env = min(1, tt / 0.25) * min(1, (dur - tt) / 0.6)
            v = sum(math.sin(2 * math.pi * f * tt) * a for f, a in ((98, 1.0), (196, 0.55), (147, 0.5), (294, 0.25), (392, 0.12)))
            sig.append(v * env * 0.25)
        t.add(st, sig)
    return echo(lowpass(t.x, 900), taps=((0.4, 0.3), (0.9, 0.18), (1.5, 0.1)), tail=2.0)


def crackle(n, rng, density=9.0, hiss=0.012):
    """Surface noise of a 1935 disc: a soft hiss and random clicks."""
    x = [rng.uniform(-1, 1) * hiss for _ in range(n)]
    for _ in range(int(density * n / SR)):
        i = rng.randrange(n)
        amp = rng.uniform(0.05, 0.25)
        for k in range(int(0.002 * SR)):
            if i + k < n:
                x[i + k] += amp * (1 - k / (0.002 * SR)) * (1 if rng.random() < .5 else -1)
    return x


def read_audio(path):
    """Any audio file → mono float list at SR (afconvert decodes mp3/m4a/wav)."""
    with tempfile.TemporaryDirectory() as td:
        wav = pathlib.Path(td) / "in.wav"
        subprocess.run(["afconvert", "-f", "WAVE", "-d", f"LEI16@{SR}", "-c", "1", str(path), str(wav)], check=True)
        with wave.open(str(wav)) as w:
            a = array.array("h", w.readframes(w.getnframes()))
    return [v / 32768 for v in a]


def synth_violin(seconds):
    """Fallback if no violin recording is given: a slow tune on a bowed, vibrato saw (good enough through a gramophone)."""
    tune = [(69, 1.2), (72, 0.6), (74, 0.6), (76, 1.8), (74, 0.6), (72, 0.6), (69, 1.2), (67, 1.2), (69, 2.4),
            (76, 1.2), (79, 0.6), (76, 0.6), (74, 1.8), (72, 0.6), (74, 0.6), (76, 1.2), (69, 2.4)]
    x, t = [], 0.0
    for m, d in tune:
        f, n = 440 * 2 ** ((m - 69) / 12), int(d * SR)
        ph = 0.0
        for i in range(n):
            tt = i / SR
            vib = 1 + 0.006 * math.sin(2 * math.pi * 5.5 * tt) * min(1, tt / 0.3)
            ph += f * vib / SR
            saw = sum(math.sin(2 * math.pi * k * ph) / k for k in range(1, 9))
            env = min(1, tt / 0.08) * min(1, (d - tt) / 0.12)
            x.append(saw * env * 0.3)
        t += d
        if t > seconds:
            break
    return lowpass(x, 2600)


def disque_violon(violin=None, seconds=19.0, chime_at=7.0):
    rng = random.Random("disque-violon")
    v = read_audio(violin) if violin else synth_violin(seconds)
    v = v[int(1.5 * SR): int((1.5 + seconds) * SR)] if violin and len(v) > (seconds + 2) * SR else v[: int(seconds * SR)]
    peak = max(1e-6, max(abs(s) for s in v))
    v = [s / peak * 0.7 for s in v]
    v = lowpass(highpass(v, 320), 3600)  # the narrow band of an acoustic recording
    t = Track(seconds + 0.6)
    t.add(0.3, v)
    ch = chimes(1, 0, distance=1.6)  # through the window, a little further away
    t.add(chime_at, ch, 0.42)
    t.add(0.0, crackle(len(t.x), rng), 1.0)
    n = len(t.x)
    for i in range(n):  # the needle drops in and lifts out
        t.x[i] *= min(1, i / (0.25 * SR)) * min(1, (n - i) / (0.8 * SR))
    return t.x


def write_wav(x, path, peak_dbfs=-3.0, pad_ms=40):
    pad = [0.0] * int(pad_ms / 1000 * SR)
    x = pad + x + pad
    peak = max(1e-9, max(abs(v) for v in x))
    g = 10 ** (peak_dbfs / 20) / peak
    a = array.array("h", (max(-32767, min(32767, int(v * g * 32767))) for v in x))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())


def encode(wav, stem):
    for old in OUT.glob(f"{stem}.*"):
        if old != wav:
            old.unlink()
    if shutil.which("afconvert"):
        dst = OUT / f"{stem}.m4a"
        subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "96000", str(wav), str(dst)], check=True)
    else:
        dst = OUT / f"{stem}.wav"; shutil.copy(wav, dst)
    return dst


SOUNDS = {
    "carillon-1": lambda a: chimes(1, 0), "carillon-2": lambda a: chimes(2, 0), "carillon-3": lambda a: chimes(3, 0),
    "carillon-h3": lambda a: chimes(4, 3), "carillon-h6": lambda a: chimes(4, 6), "carillon-h7": lambda a: chimes(4, 7),
    "carillon-h8": lambda a: chimes(4, 8), "carillon-h10": lambda a: chimes(4, 10),
    "tram": lambda a: tram(), "sirene": lambda a: sirene(),
    "disque-violon": lambda a: disque_violon(a.violin),
}


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="sounds to make (default: all)")
    ap.add_argument("--violin", help="a recording of the violin melody for disque-violon (mp3/m4a/wav)")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for name in a.names or SOUNDS:
        if name not in SOUNDS:
            sys.exit(f"unknown sound {name!r}; known: {', '.join(SOUNDS)}")
        wav = OUT / f"{name}.wav"
        write_wav(SOUNDS[name](a), wav, peak_dbfs=-4.0 if name.startswith("carillon") else -3.0)
        dst = encode(wav, name)
        if dst != wav:
            wav.unlink()
        print(f"  {dst.relative_to(ROOT)}")
    print("done. Next: python3 tools/build.py 6")


if __name__ == "__main__":
    main()

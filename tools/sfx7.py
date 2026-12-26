#!/usr/bin/env python3
"""Synthesize the case 7 sounds (free, no API, Python stdlib only; macOS afconvert to write audio).

    python3 tools/sfx7.py                 # every sound below → audio/sfx/<name>.m4a, and the storm loop → audio/amb/tempete7.m4a
    python3 tools/sfx7.py pas-toit luge   # just the named sounds
    python3 tools/sfx7.py atchoum --voice output_voices/case7/SFX-atchoum.wav   # the sneeze: a voice take, heard through a floor
then: python3 tools/build.py 7

cable      the cabin glides: motor hum, wheels on the cable, a pylon going by
arret      the current fails: the hum winds down, a clunk, the cabin creaks as it swings
fenetre    a window bangs open and icy wind rushes in
clic       a small metal bolt, above
pas-toit   heavy steps on the metal roof
courant    the current comes back: a relay, the hum rises
tempete    a gust of the storm
craque     a leather-and-iron binding snaps, then a big soft thump in the snow
luge       a sled runs down a slope and stops in a spray of snow
Deterministic (fixed seeds). A recording with the same name can replace any of these at any time.
"""
import math, pathlib, random, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import sfx6 as S  # noqa: E402  (filters, Track, echo, wav writer, encoder)

SR = S.SR
AMB = ROOT / "audio/amb"


def noise(n, rng):
    return [rng.uniform(-1, 1) for _ in range(n)]


def hum(dur, f0=62.0, f1=None, a0=1.0, a1=None):
    """An electric motor: harmonics whose pitch and level glide from (f0, a0) to (f1, a1)."""
    f1 = f0 if f1 is None else f1; a1 = a0 if a1 is None else a1
    n = int(dur * SR); x = []; ph = 0.0
    for i in range(n):
        k = i / n; ph += 2 * math.pi * (f0 + (f1 - f0) * k) / SR
        v = math.sin(ph) * .6 + math.sin(2 * ph + .4) * .4 + math.sin(3 * ph) * .22 + math.sin(5 * ph) * .1
        x.append(v * (a0 + (a1 - a0) * k) * (1 + .12 * math.sin(2 * math.pi * 3.1 * i / SR)))
    return x


def thud(freq, dur, rng, click=.4):
    n = int(dur * SR)
    return [math.sin(2 * math.pi * freq * (1 + .8 * math.exp(-i / (.02 * SR))) * i / SR) * math.exp(-i / (dur * .28 * SR))
            + rng.uniform(-1, 1) * click * math.exp(-i / (.008 * SR)) for i in range(n)]


def clank(rng, freqs=(523, 811, 1290, 2110), dur=.35, tau=.07):
    n = int(dur * SR)
    return [sum(math.sin(2 * math.pi * f * i / SR) * math.exp(-i / (tau * SR * (1 - j * .15))) for j, f in enumerate(freqs)) / len(freqs)
            + (rng.uniform(-1, 1) * .5 * (1 - i / (.004 * SR)) if i < .004 * SR else 0) for i in range(n)]


def creak(dur, rng, f=310):
    """Stick-slip: a train of tiny ticks whose rate bends, ringing a wooden body."""
    n = int(dur * SR); x = [0.0] * n; t = 0.0
    while t < dur:
        i = int(t * SR); k = t / dur; rate = 38 + 46 * math.sin(math.pi * k)
        for j in range(min(int(.02 * SR), n - i)):
            x[i + j] += math.sin(2 * math.pi * f * (1 + .3 * k) * j / SR) * math.exp(-j / (.004 * SR)) * math.sin(math.pi * k) * rng.uniform(.6, 1)
        t += 1 / rate * rng.uniform(.85, 1.15)
    return x


def wind(dur, rng, base=420, swing=380, depth=.6, period=3.7):
    """Filtered noise whose colour and strength wander, with a thin whistle on top."""
    n = int(dur * SR); x = []; s1 = s2 = 0.0; ph = 0.0
    p1, p2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    for i in range(n):
        t = i / SR; g = .5 + .32 * math.sin(2 * math.pi * t / period + p1) + .18 * math.sin(2 * math.pi * t / (period * .41) + p2)
        fc = base + swing * g; a = 1 - math.exp(-2 * math.pi * fc / SR)
        s1 += a * (rng.uniform(-1, 1) - s1); s2 += a * (s1 - s2)
        ph += 2 * math.pi * (520 + 260 * g) / SR
        x.append((s2 * 3.0 + math.sin(ph) * .035 * g) * (1 - depth + depth * g))
    return S.highpass(x, 110)


def fade(x, a=.05, b=.3):
    n = len(x); A, B = a * SR, b * SR
    return [v * min(1, i / A) * min(1, (n - i) / B) for i, v in enumerate(x)]


def cable():
    rng = random.Random("cable"); t = S.Track(7.0)
    t.add(0, fade(hum(7.0, 58, 60, .5), .8, 1.6)); t.add(0, fade(S.lowpass(noise(int(7 * SR), rng), 260), .8, 1.6), 1.1)
    for k in range(5):  # the wheels cross a pylon
        t.add(3.0 + k * .13, S.lowpass(thud(120, .2, rng), 900), .55)
    return t.x


def arret():
    rng = random.Random("arret"); t = S.Track(4.6)
    t.add(0, fade(hum(1.5, 60, 14, .6, .1), .1, .3)); t.add(1.25, thud(58, .7, rng, .7), 1.1); t.add(1.27, clank(rng), .5)
    t.add(1.9, creak(1.0, rng), .45); t.add(3.1, creak(1.2, rng, 260), .32)
    return S.echo(t.x, taps=((.05, .2), (.11, .12)), tail=.3)


def fenetre():
    rng = random.Random("fenetre"); t = S.Track(3.6)
    t.add(.05, clank(rng, (390, 640, 1020), .3), .5); t.add(.2, thud(105, .35, rng, .9), 1.0); t.add(.52, thud(120, .25, rng, .7), .5)
    t.add(.2, fade(wind(3.3, rng, 700, 700, .4, 1.9), .12, 1.4), 1.0)
    return t.x


def clic():
    rng = random.Random("clic"); t = S.Track(.9)
    t.add(.12, clank(rng, (1480, 2350, 3620), .1, .014), .8); t.add(.31, clank(rng, (940, 1530, 2480, 3900), .25, .035), 1.0)
    return S.echo(t.x, taps=((.03, .25), (.07, .12)), tail=.1)


def pas_toit():
    rng = random.Random("pas-toit"); t = S.Track(3.6)
    for k, st in enumerate((.15, .95, 1.8, 2.5)):
        step = [a + b for a, b in zip(thud(72, .5, rng, .25), clank(rng, (148, 233, 371, 602), .5, .11))]
        t.add(st + rng.uniform(-.03, .03), S.lowpass(step, 1100), 1.0 - .08 * k)
    t.add(1.2, creak(.7, rng, 220), .2); t.add(0, fade(wind(3.6, rng, 500, 400), .3, .8), .28)
    return S.echo(t.x, taps=((.04, .3), (.09, .18)), tail=.2)


def courant():
    rng = random.Random("courant"); t = S.Track(3.4)
    t.add(.05, clank(rng, (310, 700, 1490), .3, .05), .9); t.add(.15, fade(hum(3.2, 18, 60, .1, .6), .1, 1.3), .9); t.add(.9, thud(66, .4, rng, .3), .6)
    return t.x


def tempete():
    return fade(wind(7.0, random.Random("tempete"), 480, 620, .7, 3.1), .7, 2.2)


def craque():
    rng = random.Random("craque"); t = S.Track(2.3)
    for k in range(4):  # the strap tears, then the iron goes
        t.add(.05 + k * .045, clank(rng, (900 + 200 * k, 1700, 2900), .06, .01), .5)
    t.add(.26, clank(rng, (420, 1130, 2210), .4, .06), 1.0); t.add(.26, thud(180, .12, rng, 1.0), .7)
    t.add(.95, S.lowpass([v * math.exp(-i / (.22 * SR)) for i, v in enumerate(noise(int(1.2 * SR), rng))], 700), 1.6); t.add(.95, thud(50, .5, rng, .1), .9)
    return t.x


def luge():
    rng = random.Random("luge"); n = int(3.6 * SR); x = []; s = 0.0
    for i in range(n):  # runners on snow: brighter and louder as it gathers speed
        k = i / n; a = 1 - math.exp(-2 * math.pi * (500 + 2600 * k * k) / SR); s += a * (rng.uniform(-1, 1) - s)
        x.append(s * (.25 + 1.1 * k) * (1 + .25 * math.sin(2 * math.pi * (5 + 9 * k) * i / SR)))
    t = S.Track(4.6); t.add(0, fade(x, .3, .1))
    for st in (.9, 1.7, 2.3, 2.75):
        t.add(st, thud(140, .15, rng, .4), .4)
    t.add(3.55, S.lowpass([v * math.exp(-i / (.25 * SR)) for i, v in enumerate(noise(int(1.0 * SR), rng))], 1800), 1.4)
    return t.x


def atchoum(voice):
    if not voice:
        sys.exit("atchoum needs --voice <a recorded sneeze>")
    v = S.read_audio(voice); peak = max(1e-6, max(abs(s) for s in v))
    first = next(i for i, s in enumerate(v) if abs(s) > .03 * peak); last = len(v) - next(i for i, s in enumerate(reversed(v)) if abs(s) > .03 * peak)
    return S.echo(S.lowpass([s / peak for s in v[max(0, first - 400): last + 800]], 2400), taps=((.05, .3), (.12, .18), (.21, .1)), tail=.4)


def storm_loop(seconds=34.0, xf=2.0):
    x = wind(seconds + xf, random.Random("tempete7"), 380, 520, .65, 6.3); n, k = int(seconds * SR), int(xf * SR); out = x[:n]
    for i in range(k):
        out[i] = out[i] * (i / k) + x[n + i] * (1 - i / k)
    return out


SOUNDS = {"cable": cable, "arret": arret, "fenetre": fenetre, "clic": clic, "pas-toit": pas_toit, "courant": courant,
          "tempete": tempete, "craque": craque, "luge": luge}


def save(x, folder, name, peak=-3.0, pad=40):
    keep, S.OUT = S.OUT, folder
    folder.mkdir(parents=True, exist_ok=True); wav = folder / f"{name}.wav"
    S.write_wav(x, wav, peak_dbfs=peak, pad_ms=pad); dst = S.encode(wav, name); S.OUT = keep
    if dst != wav:
        wav.unlink()
    print(f"  {dst.relative_to(ROOT)}  {len(x) / SR:.1f}s")


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*"); ap.add_argument("--voice", help="the recorded sneeze for atchoum")
    a = ap.parse_args()
    for name in a.names or [*SOUNDS, "tempete7"]:
        if name == "tempete7": save(storm_loop(), AMB, name, -9.0, 0)
        elif name == "atchoum": save(atchoum(a.voice), ROOT / "audio/sfx", name)
        elif name in SOUNDS: save(SOUNDS[name](), ROOT / "audio/sfx", name, -9.0 if name == "clic" else -3.0)
        else: sys.exit(f"unknown sound {name!r}")


if __name__ == "__main__":
    main()

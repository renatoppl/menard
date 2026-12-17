#!/usr/bin/env python3
"""Synthesize the case 3 sounds (free, no API, Python stdlib only).

    python3 tools/sfx3.py           # writes audio/sfx/{presse,charrette,coups,vent,allumette,bouchon}.m4a and audio/amb/cave.m4a
    python3 tools/sfx3.py bouchon   # just the named sounds
then: python3 tools/build.py 3

presse     the printer's press: a heavy rhythmic thump-clack (~3 s), one of the "red herring" noises
charrette  a handcart with a dry squeaking wheel: cri… cri… cri (~2.4 s)
coups      the knocks: three on a metal pipe, a pause, two (~3.2 s), with a long hollow stone echo
vent       a cold draught rising through a gallery, a lamp flame sputtering out (~1.8 s)
allumette  a match scraped and flaring up (~1.3 s)
bouchon    a cork twisted and pulled with a pop, then the wine glugging into a glass (~2.2 s), for the dinner
cave       ambience loop (30 s): low stone hum, slow drips with an echo, a distant creak

Deterministic (fixed seed). Any recording with the same name can replace these at any time.
"""
import array, math, pathlib, random, shutil, subprocess, sys, wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import sfx  # noqa: E402  (filters, Track, wav writer, encoder)
import amb  # noqa: E402  (loop crossfade, one-pole filter)

SR = sfx.SR
nz, bp, lp, hp, Track = sfx.noise, sfx.bandpass, sfx.lowpass, sfx.highpass, sfx.Track


def pad_echo(x, delays=((0.11, 0.5), (0.23, 0.32), (0.41, 0.2), (0.67, 0.12)), tail=0.9):
    """A cheap stone-room echo: a few decaying repeats, each slightly darker."""
    n = len(x) + int((max(d for d, _ in delays) + tail) * SR)
    out = [0.0] * n
    for i, v in enumerate(x):
        out[i] += v
    for d, g in delays:
        k = int(d * SR)
        sig = lp(x, 3000 - 1500 * d)
        for i, v in enumerate(sig):
            out[i + k] += v * g
    return out


def thump(rng, dur=0.22, f=95.0):
    n = int(dur * SR)
    body = [math.sin(2 * math.pi * (f + 40 * math.exp(-i / (0.02 * SR))) * i / SR) * math.exp(-i / (0.05 * SR)) for i in range(n)]
    click = [v * math.exp(-i / (0.004 * SR)) for i, v in enumerate(bp(nz(n, rng), 1800, 6.0))]
    return [b + 0.9 * c for b, c in zip(body, click)]


def presse(rng):
    t = Track(3.4)
    at = 0.1
    for k in range(7):                       # toc toc toc toc… a steady heavy beat with a clack on every beat
        t.add(at, thump(rng), 1.0)
        t.add(at + 0.17, sfx.clack(rng), 0.28)
        at += 0.46
    return t.x


def squeak(rng, dur, f0=1900.0):
    """A dry wheel: a thin, wavering whine that glides up, then falls."""
    n = int(dur * SR); ph = 0.0; out = []
    wob = lp(nz(n, rng), 12)
    for i in range(n):
        p = i / n
        f = f0 * (0.82 + 0.4 * math.sin(math.pi * p) ** 0.7) * (1 + 0.02 * wob[i] * 6)
        ph += 2 * math.pi * f / SR
        a = math.sin(math.pi * p) ** 0.6
        out.append((math.sin(ph) + 0.4 * math.sin(2.02 * ph) + 0.15 * math.sin(3.1 * ph)) * a)
    grit = bp(nz(n, rng), 2600, 3.0)
    return [o * 0.7 + g * 0.25 * math.sin(math.pi * i / n) for i, (o, g) in enumerate(zip(out, grit))]


def charrette(rng):
    t = Track(2.6)
    rumble = lp(lp(nz(int(2.6 * SR), rng), 220), 220)
    t.add(0.0, [v * 6 for v in rumble], 0.18)
    for k, at in enumerate((0.15, 0.85, 1.55)):
        t.add(at, squeak(rng, 0.42), 0.55)
        t.add(at - 0.02, sfx.clack(rng), 0.1)
    return t.x


def knock(rng):
    """One knock on a pipe/wall: a hard tap plus a hollow ring."""
    n = int(0.5 * SR)
    ring = bp(nz(n, rng), 700, 9.0)
    tap = bp(nz(n, rng), 2200, 4.0)
    return [(5.0 * ring[i] * math.exp(-i / (0.09 * SR)) + 3.0 * tap[i] * math.exp(-i / (0.01 * SR))) * min(1, i / (0.002 * SR)) for i in range(n)]


def coups(rng):
    t = Track(3.6)
    for at in (0.1, 0.5, 0.9, 1.95, 2.35):  # trois… puis deux
        t.add(at, knock(rng), 1.0)
    return pad_echo(t.x, tail=0.5)


def vent(rng):
    n = int(1.9 * SR)
    wind = bp(nz(n, rng), 450, 1.2)
    sw = [math.sin(math.pi * i / n) ** 1.5 for i in range(n)]
    low = lp(nz(n, rng), 300)
    flick = lp(nz(n, rng), 30)
    out = [(w * 5 * s + l * 5 * s) * (1 + 1.5 * f) for w, l, s, f in zip(wind, low, sw, flick)]
    t = Track(2.2); t.add(0, out, 1.0)
    puff = hp(nz(int(0.18 * SR), rng), 1500)
    t.add(1.55, [v * math.exp(-i / (0.04 * SR)) for i, v in enumerate(puff)], 0.5)  # the flame going out
    return t.x


def allumette(rng):
    t = Track(1.5)
    sc = hp(nz(int(0.38 * SR), rng), 2500)
    t.add(0.0, [v * (0.4 + 0.6 * math.sin(math.pi * i / len(sc))) * 0.5 for i, v in enumerate(sc)], 1.0)  # the scrape
    fl = lp(hp(nz(int(1.0 * SR), rng), 800), 5000)
    t.add(0.36, [v * math.exp(-i / (0.25 * SR)) * min(1, i / (0.01 * SR)) for i, v in enumerate(fl)], 1.4)  # the flare
    return t.x


def bouchon(rng):
    t = Track(2.3)
    for at in (0.0, 0.2):                    # the cork twisting in the neck: two short rubbing squeaks
        t.add(at, squeak(rng, 0.15, 820.0), 0.18)
    n = int(0.16 * SR); ph = 0.0; pop = []
    for i in range(n):                       # the pop: a hollow tone falling fast, plus a click
        f = 300 + 500 * math.exp(-i / (0.012 * SR))
        ph += 2 * math.pi * f / SR
        pop.append(math.sin(ph) * math.exp(-i / (0.03 * SR)))
    click = bp(nz(n, rng), 1600, 3.0)
    t.add(0.5, [p + 1.2 * c * math.exp(-i / (0.004 * SR)) for i, (p, c) in enumerate(zip(pop, click))], 1.0)
    for k, at in enumerate((0.95, 1.17, 1.37, 1.56, 1.74)):  # the wine glugging into the glass
        m = int(0.11 * SR); ph = 0.0; glug = []
        for i in range(m):
            f = (170 + 25 * k) * (1 + 0.8 * i / m)  # a bubble: pitch rising as it opens
            ph += 2 * math.pi * f / SR
            glug.append(math.sin(ph) * math.sin(math.pi * i / m) ** 1.5)
        t.add(at, glug, 0.45)
    splash = lp(hp(nz(int(1.0 * SR), rng), 900), 4000)
    t.add(0.92, [v * 0.6 * math.sin(math.pi * i / len(splash)) for i, v in enumerate(splash)], 0.35)
    return t.x


def cave(rng, seconds=30.0):
    n = int((seconds + amb.XF) * SR)
    hum = lp(lp(nz(n, rng), 140), 140)
    x = [v * 5.0 for v in hum]
    air = lp(hp(nz(n, rng), 500), 1500)
    slow = amb.one_pole_lp(nz(n, rng), 0.25)
    x = [a + 0.9 * b * (0.4 + 1.6 * abs(s) * 8) for a, b, s in zip(x, air, slow)]
    for _ in range(int(seconds / 2.8)):  # slow drips with an echo
        i0 = rng.randrange(SR, n - 3 * SR)
        f = rng.uniform(700, 1400)
        g = rng.uniform(0.18, 0.4)
        for rep, gain in enumerate((1.0, 0.45, 0.2)):
            for i in range(2400):
                x[i0 + rep * int(0.31 * SR) + i] += g * gain * math.exp(-i / 380) * math.sin(2 * math.pi * f * (1 + 0.7 * math.exp(-i / 500)) * i / SR)
    for _ in range(2):  # a far-off creak
        i0 = rng.randrange(2 * SR, n - 4 * SR)
        L = int(1.2 * SR)
        for i in range(L):
            e = math.sin(math.pi * i / L)
            x[i0 + i] += 0.04 * e * math.sin(2 * math.pi * (180 + 60 * i / L) * i / SR)
    return amb.loop(x, seconds)


def write(x, stem, folder, loop=False):
    d = ROOT / "audio" / folder
    d.mkdir(parents=True, exist_ok=True)
    wav = d / f"{stem}.wav"
    if loop:
        amb.write_wav(x, wav)
    else:
        sfx.write_wav(x, wav, peak_dbfs=-3.0)
    if shutil.which("afconvert"):
        dst = d / f"{stem}.m4a"
        subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "96000", str(wav), str(dst)], check=True)
        wav.unlink()
    elif shutil.which("ffmpeg"):
        dst = d / f"{stem}.mp3"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-b:a", "128k", str(dst)], check=True)
        wav.unlink()
    else:
        dst = wav
    print(f"  {dst.relative_to(ROOT)}")


def main(argv):
    only = set(argv)
    for name, fn in (("presse", presse), ("charrette", charrette), ("coups", coups), ("vent", vent), ("allumette", allumette), ("bouchon", bouchon)):
        if not only or name in only:
            write(fn(random.Random(name)), name, "sfx")
    if not only or "cave" in only:
        write(cave(random.Random("cave")), "cave", "amb", loop=True)
    print("done. Next: python3 tools/build.py 3")


if __name__ == "__main__":
    main(sys.argv[1:])

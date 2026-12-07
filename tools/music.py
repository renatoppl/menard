#!/usr/bin/env python3
"""Generate background music with Lyria → audio/music/<cue>.mp3

Prompts live in audio/music-cues.json (one per cue; the engine picks the cue per scene).
Skips cues that already have a file.

    export GEMINI_API_KEY=...
    .venv/bin/python tools/music.py                 # every missing cue, 30-s clips (cheap, good for loops)
    .venv/bin/python tools/music.py enquete --long  # one cue as a longer piece (lyria-3.5)
    .venv/bin/python tools/music.py --takes 3 titre # 3 variants → audio/_raw/music/, pick one by hand
    .venv/bin/python tools/music.py --amb           # also try the ambience prompts (rain/train); SFX tools often do better
    .venv/bin/python tools/music.py --dry-run
then: python3 tools/build.py
"""
import argparse, base64, json, os, pathlib, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
CUES = json.loads((ROOT / "audio/music-cues.json").read_text(encoding="utf-8"))


def generate(client, model, prompt):
    for attempt in range(4):
        try:
            it = client.interactions.create(model=model, input=prompt)
            audio = getattr(it, "output_audio", None)
            data = getattr(audio, "data", None) if audio else None
            if not data:
                raise RuntimeError(f"no audio in response: {str(it)[:300]}")
            return base64.b64decode(data) if isinstance(data, str) else data
        except Exception as e:
            wait = 6 * 2 ** attempt
            print(f"    ! {e} — retry in {wait}s"); time.sleep(wait)
    raise RuntimeError("giving up")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cues", nargs="*", help="cue names (default: all)")
    ap.add_argument("--long", action="store_true", help="use the full-length model (modelLong) instead of 30-s clips")
    ap.add_argument("--takes", type=int, default=1, help="variants per cue (>1 → audio/_raw/music/, choose by hand)")
    ap.add_argument("--amb", action="store_true", help="include ambience prompts")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    model = CUES["modelLong"] if a.long else CUES["model"]
    jobs = [("music", k, v) for k, v in CUES["music"].items()]
    if a.amb:
        jobs += [("amb", k, v) for k, v in CUES["amb"].items()]
    if a.cues:
        jobs = [j for j in jobs if j[1] in a.cues]
    out = lambda kind, cue, n=None: (ROOT / "audio/_raw" / kind / f"{cue}_take{n}.mp3") if n else (ROOT / "audio" / kind / f"{cue}.mp3")
    exists = lambda kind, cue: any((ROOT / "audio" / kind / f"{cue}{e}").exists() for e in (".mp3", ".m4a", ".ogg", ".wav"))
    if not a.force and a.takes == 1:
        jobs = [j for j in jobs if not exists(j[0], j[1])]
    print(f"{len(jobs)} cue(s) × {a.takes} take(s) with {model}")
    for kind, cue, v in jobs:
        prompt = v["prompt"] + ("" if kind == "amb" else " " + CUES["suffix"])
        if a.dry_run:
            print(f"\n[{kind}/{cue}] ({v.get('where', '')})\n{prompt}"); continue
    if a.dry_run or not jobs:
        return
    if not (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")):
        sys.exit("Set GEMINI_API_KEY first (Google AI Studio → Get API key). Never commit it.")
    from google import genai
    client = genai.Client()
    for kind, cue, v in jobs:
        prompt = v["prompt"] + ("" if kind == "amb" else " " + CUES["suffix"])
        for n in range(1, a.takes + 1):
            dst = out(kind, cue, n if a.takes > 1 else None)
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(generate(client, model, prompt))
            print(f"  ✓ {dst.relative_to(ROOT)}")
    print("done. Next: python3 tools/build.py  (with --takes, copy your favourite to audio/music/<cue>.mp3 first)")


if __name__ == "__main__":
    main()

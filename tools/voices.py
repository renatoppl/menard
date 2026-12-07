#!/usr/bin/env python3
"""Generate character voices with Gemini TTS → audio/voice/<line-id>.m4a (+ .slow.m4a)

Reads script/lines.csv (built by tools/build.py) and audio/cast.json (voices + acting notes).
Skips lines that already have a file, so you can run it again after editing a few lines.

Setup (once):
    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    export GEMINI_API_KEY=...            # from Google AI Studio (never commit it)

Typical runs:
    .venv/bin/python tools/voices.py --sample            # voice test: 10 lines each of Isidore, Germaine, Toto
    .venv/bin/python tools/voices.py --audition ISI      # same 3 lines in every candidate voice → audio/_raw/audition/
    .venv/bin/python tools/voices.py --only ISI,GER      # all lines of these speakers
    .venv/bin/python tools/voices.py --ids S09-GER-01 --force   # redo one line
    .venv/bin/python tools/voices.py                     # everything still missing
    .venv/bin/python tools/voices.py --dry-run --sample  # show what would be sent, call nothing
then: python3 tools/build.py   (the game picks up every file that exists; the rest stays browser TTS)

Files: raw API output in audio/_raw/ (git-ignored); game files in audio/voice/ (AAC .m4a via macOS afconvert,
or .mp3 via ffmpeg if available, else .wav). Each take is padded with 150 ms silence and loudness-matched.
"""
import argparse, array, base64, csv, json, math, os, pathlib, re, shutil, subprocess, sys, time, wave

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAST = json.loads((ROOT / "audio/cast.json").read_text(encoding="utf-8"))
RAW, OUT = ROOT / "audio/_raw", ROOT / "audio/voice"

KIND_STYLE = [  # engine utterances (no character acting needed)
    (r"^W-", "naming an object clearly and warmly, like a teacher pointing at a picture"),
    (r"^TIME-", "telling the time clearly, warmly"),
    (r"^(CLUE|DED)-", "reading a note from his notebook, clear and thoughtful"),
    (r"-O\d+$", "repeating the learner's answer back, clearly, neutral"),
    (r"^TAP-", None),
]


def load_lines():
    # MENARD_LINES=script/lines2.csv picks another case's line sheet (tools/game_audio_csv.py --case 2 sets it)
    rows = list(csv.DictReader(open(ROOT / os.environ.get("MENARD_LINES", "script/lines.csv"), encoding="utf-8")))
    if not rows:
        sys.exit("script/lines.csv is empty: run python3 tools/build.py first")
    return rows


def plan(row, slow=False, voice_override=None):
    lid, who = row["line_id"], row["speaker_id"]
    ch = CAST["characters"].get(who, CAST["characters"]["ISI"])
    base_id = re.sub(r"\.(m|f|simple)$", "", lid)
    over = CAST["lines"].get(lid) or CAST["lines"].get(base_id) or {}
    if over.get("skip"):
        return None
    text = over.get("text") if (over.get("text") and not lid.endswith(".simple")) else row["french"]
    text = re.sub(r"[«»“”]", "", text).strip()
    style = over.get("style")
    if not style:
        for pat, st in KIND_STYLE:
            if re.search(pat, lid):
                style = st; break
    style = style or ch["style"]
    if lid.endswith(".simple"):
        style = "simpler and slower, patiently rephrasing for a beginner; " + ch["style"]
    if slow:
        style = f'{style}; {CAST["slowStyle"]}'
    return {"id": lid + (".slow" if slow else ""), "voice": voice_override or ch["voice"], "text": text, "style": style}


def tts(client, job, model):
    """One Gemini TTS call → WAV bytes (24 kHz mono 16-bit). Interactions API (google-genai >= 2.25)."""
    ann = [{"type": "speech_metadata", "style": job["style"]}] if job["style"] else []
    for attempt in range(5):
        try:
            it = client.interactions.create(
                model=model,
                input=[{"type": "user_input", "content": [{"type": "text", "text": job["text"], "annotations": ann}]}],
                response_format={"type": "audio"},
                generation_config={"speech_config": [{"voice": job["voice"], "language": "fr-FR"}]},  # pin French (auto-detect can drift into English)
            )
            audio = getattr(it, "output_audio", None)
            data = getattr(audio, "data", None) if audio else None
            if not data:
                raise RuntimeError(f"no audio in response: {str(it)[:300]}")
            return base64.b64decode(data) if isinstance(data, str) else data
        except Exception as e:  # rate limits, transient errors
            wait = 4 * 2 ** attempt
            print(f"    ! {job['id']}: {e} — retry in {wait}s")
            time.sleep(wait)
    raise RuntimeError(f"giving up on {job['id']}")


def master(wav_in, wav_out, pad_ms=150, target_dbfs=-19.0, peak_dbfs=-1.0):
    """Pad with silence, match loudness (RMS), cap the peak. Mono 16-bit PCM."""
    with wave.open(str(wav_in)) as w:
        rate, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        pcm = array.array("h", w.readframes(w.getnframes()))
    if sw != 2 or ch != 1:
        shutil.copy(wav_in, wav_out); return
    rms = math.sqrt(sum(s * s for s in pcm) / max(1, len(pcm))) or 1
    peak = max(1, max(abs(s) for s in pcm))
    gain = min(10 ** (target_dbfs / 20) * 32767 / rms, 10 ** (peak_dbfs / 20) * 32767 / peak)
    out = array.array("h", (max(-32767, min(32767, int(s * gain))) for s in pcm))
    pad = array.array("h", [0] * int(rate * pad_ms / 1000))
    with wave.open(str(wav_out), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes((pad + out + pad).tobytes())


def encode(wav, stem):
    """WAV → compressed game file. Returns the written path."""
    OUT.mkdir(parents=True, exist_ok=True)
    if shutil.which("afconvert"):  # macOS built-in
        dst = OUT / f"{stem}.m4a"
        subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "64000", str(wav), str(dst)], check=True)
        return dst
    if shutil.which("ffmpeg"):
        dst = OUT / f"{stem}.mp3"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav), "-ac", "1", "-b:a", "96k", str(dst)], check=True)
        return dst
    dst = OUT / f"{stem}.wav"; shutil.copy(wav, dst); return dst


def exists(stem):
    return any((OUT / f"{stem}{ext}").exists() for ext in (".m4a", ".mp3", ".ogg", ".wav"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="speaker IDs, comma-separated (ISI,GER,…)")
    ap.add_argument("--ids", help="line IDs, comma-separated")
    ap.add_argument("--sample", action="store_true", help="voice test: first 10 story lines of ISI, GER, TOT")
    ap.add_argument("--audition", metavar="WHO", help="3 lines of WHO in the main + alt voices → audio/_raw/audition/")
    ap.add_argument("--no-slow", action="store_true", help="skip the slow takes")
    ap.add_argument("--story-only", action="store_true", help="skip engine utterances (W-, TAP-, CLUE-, DED-, TIME-, options)")
    ap.add_argument("--force", action="store_true", help="regenerate even if the file exists")
    ap.add_argument("--dry-run", action="store_true", help="print the requests, call nothing")
    ap.add_argument("--model", default=CAST.get("model", "gemini-3.8-flash-tts"))
    a = ap.parse_args()

    rows = load_lines()
    story = lambda r: not re.match(r"(W|TAP|CLUE|DED|TIME)-", r["line_id"]) and not re.search(r"-O\d+$", r["line_id"])
    if a.audition:
        who = a.audition.upper(); ch = CAST["characters"][who]
        pick = [r for r in rows if r["speaker_id"] == who and story(r) and not r["line_id"].endswith(".simple")][:3]
        jobs = []
        for v in [ch["voice"]] + ch.get("alt", []):
            for r in pick:
                j = plan(r, voice_override=v)
                if j: j["id"] = f"audition/{who}-{v}-{r['line_id']}"; jobs.append(j)
    else:
        if a.sample:
            rows = [r for w in ("ISI", "GER", "TOT") for r in [x for x in rows if x["speaker_id"] == w and story(x) and not x["line_id"].endswith(".simple")][:10]]
        if a.only:
            keep = {s.strip().upper() for s in a.only.split(",")}; rows = [r for r in rows if r["speaker_id"] in keep]
        if a.ids:
            keep = {s.strip() for s in a.ids.split(",")}; rows = [r for r in rows if r["line_id"] in keep]
        if a.story_only:
            rows = [r for r in rows if story(r)]
        jobs = []
        for r in rows:
            for slow in ([False] if a.no_slow or not story(r) else [False, True]):
                j = plan(r, slow)
                if j and (a.force or not exists(j["id"])):
                    jobs.append(j)

    print(f"{len(jobs)} take(s) to generate with {a.model}")
    if a.dry_run:
        for j in jobs[:400]:
            print(f"  {j['id']:28} [{j['voice']}] {j['text']!r}\n  {'':28} style: {j['style']}")
        return
    if not jobs:
        return
    if not (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")):
        sys.exit("Set GEMINI_API_KEY first (Google AI Studio → Get API key). Never commit it.")
    from google import genai
    client = genai.Client(http_options={"api_version": "v1beta"})
    RAW.mkdir(parents=True, exist_ok=True)
    for i, j in enumerate(jobs, 1):
        raw = RAW / f"{j['id']}.wav"; raw.parent.mkdir(parents=True, exist_ok=True)
        raw.write_bytes(tts(client, j, a.model))
        if a.audition:
            print(f"  [{i}/{len(jobs)}] {raw.relative_to(ROOT)}"); continue
        mastered = RAW / f"{j['id']}.master.wav"
        master(raw, mastered)
        dst = encode(mastered, j["id"])
        print(f"  [{i}/{len(jobs)}] {dst.relative_to(ROOT)}  ← [{j['voice']}] {j['text'][:50]}")
    print("done. Next: python3 tools/build.py")


if __name__ == "__main__":
    main()

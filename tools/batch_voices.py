#!/usr/bin/env python3
"""Generate voice lines in bulk with Gemini 3.8 TTS through the Gemini Batch API (half the price of live calls).

Steps (a job survives closing the terminal):

    .venv/bin/python tools/batch_voices.py list-voices                              # prebuilt + your designed voices
    .venv/bin/python tools/batch_voices.py prepare --input voices.csv --limit 5      # no API call: JSONL + cost estimate
    .venv/bin/python tools/batch_voices.py submit --yes                              # upload + create the batch job
    .venv/bin/python tools/batch_voices.py status --wait                             # poll until it finishes
    .venv/bin/python tools/batch_voices.py download                                  # save output_voices/<id>.wav, log cost
    .venv/bin/python tools/batch_voices.py install                                   # game files: audio/voice/<id>.m4a

Input CSV columns: id,voice,style,text
    id     file name of the clip (letters, digits, _ . -); a game line ID such as S01-ISI-01 or S01-ISI-01.slow
    voice  prebuilt voice name (default Kore) or a designed voice ID (voice_…)
    style  optional delivery direction, sent as speechMetadata.style (never mixed into the text)
    text   the verbatim transcript; inline tags such as <sigh> or <short pause> are kept as they are
tools/game_audio_csv.py writes audio/voices.csv for every line of the game from script/lines.csv + audio/cast.json.

Cost guardrails: --limit (default 5 clips), an estimate before anything is sent, --yes or an interactive confirmation,
--max-cost per batch (default $1), refusal to resubmit the same JSONL, and a spend ledger (state/voice_spend.csv)
computed from the audio tokens the API reports.

The API key comes from GEMINI_API_KEY (loaded from .env with python-dotenv); it is never printed.
"""
import argparse, base64, csv, datetime as dt, hashlib, json, os, pathlib, re, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "output_voices"
DEFAULT_STATE = ROOT / "state"
DEFAULT_MODEL = "gemini-3.8-flash-tts"
DEFAULT_VOICE = "Kore"
DEFAULT_LANGUAGE = "fr-FR"  # every line of this game is French; override per row with a `language` column
GAME_VOICE_DIR = ROOT / "audio/voice"

TERMINAL = {"JOB_STATE_SUCCEEDED", "JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_EXPIRED"}
KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$")
AUDIO_EXT = (".wav", ".mp3", ".m4a", ".ogg")

# Batch prices in USD per minute of generated audio (50% of the live price), valid through 2026-12-31.
# From 2027-01-01 the rates double. Check https://ai.google.dev/gemini-api/docs/pricing.
PRICE_PER_MIN = {"gemini-3.8-flash-tts": 0.00675, "gemini-3.8-flash-lite-tts": 0.0045}
TEXT_IN_PER_M = 0.25  # batch price of the input text tokens (USD per 1M, Flash TTS; tiny next to the audio)
PRICE_CHANGE = dt.date(2027, 1, 1)
WORDS_PER_MIN = 150
AUDIO_TOKENS_PER_SEC = 25
PCM_RATE = 24000  # Hz, mono, 16-bit, when the API returns raw PCM


# ---------------------------------------------------------------- helpers
def die(msg):
    sys.exit(f"error: {msg}")


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def rel(p):
    p = pathlib.Path(p).resolve()
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def rate_per_min(model, today=None):
    base = PRICE_PER_MIN.get(model.removeprefix("models/"))
    if base is None:
        return None
    return base * (2 if (today or dt.date.today()) >= PRICE_CHANGE else 1)


def words(text):
    return len(re.sub(r"<[^>]*>", " ", text).split())  # inline tags are not spoken words


def estimate(model, texts, today=None):
    """Dollars for these transcripts at ~150 words/min (None for a model without a price)."""
    r = rate_per_min(model, today)
    return None if r is None else sum(words(t) for t in texts) / WORDS_PER_MIN * r


def money(x):
    return "unknown (no price for this model)" if x is None else f"${x:.4f}"


def price_note(today=None):
    if (today or dt.date.today()) >= PRICE_CHANGE:
        return "Batch TTS rates doubled on 2027-01-01; this estimate uses the new rates."
    return "Rates shown are valid through 2026-12-31; they double on 2027-01-01."


def get_client():
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    if not os.environ.get("GEMINI_API_KEY"):
        die("GEMINI_API_KEY is not set (put it in .env)")
    from google import genai
    return genai.Client(http_options={"api_version": "v1beta"})


def existing(out_dir, key):
    return any((out_dir / f"{key}{ext}").exists() for ext in AUDIO_EXT)


def write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


class State:
    def __init__(self, d):
        self.dir = pathlib.Path(d)
        self.jobs_file = self.dir / "voice_jobs.json"
        self.errors = self.dir / "voice_errors.log"
        self.ledger = self.dir / "voice_spend.csv"

    def jobs(self):
        return json.loads(self.jobs_file.read_text()) if self.jobs_file.exists() else []

    def save_jobs(self, jobs):
        self.dir.mkdir(parents=True, exist_ok=True)
        self.jobs_file.write_text(json.dumps(jobs, indent=2))

    def find(self, name=None):
        jobs = self.jobs()
        if not name:
            if not jobs:
                die(f"no submitted jobs in {rel(self.jobs_file)}")
            return jobs[-1]
        for j in jobs:
            if j["name"] == name or j["name"].endswith("/" + name):
                return j
        return {"name": name if "/" in name else f"batches/{name}"}  # a job submitted elsewhere

    def update(self, name, **kv):
        jobs = self.jobs()
        for j in jobs:
            if j["name"] == name:
                j.update(kv)
        self.save_jobs(jobs)

    def pending_keys(self):
        return {k for j in self.jobs() if not j.get("downloaded") and j.get("state") not in TERMINAL - {"JOB_STATE_SUCCEEDED"}
                for k in j.get("keys", [])}

    def log_error(self, msg):
        self.dir.mkdir(parents=True, exist_ok=True)
        with open(self.errors, "a", encoding="utf-8") as f:
            f.write(f"{now()} {msg}\n")


# ---------------------------------------------------------------- input / request
def read_rows(path):
    path = pathlib.Path(path)
    if not path.exists():
        die(f"input file not found: {path}")
    rows = list(csv.DictReader(open(path, encoding="utf-8", newline="")))
    if rows and not {"id", "text"} <= set(rows[0]):
        die(f"{path.name} needs the columns id,voice,style,text")
    out = []
    for i, r in enumerate(rows, 2):
        rid, text = (r.get("id") or "").strip(), (r.get("text") or "").strip()
        if not rid or not text:
            die(f"{path.name} line {i}: 'id' and 'text' are required")
        if not KEY_RE.match(rid):
            die(f"{path.name} line {i}: id {rid!r} is not usable as a file name (letters, digits, _ . - only)")
        out.append({"id": rid, "voice": (r.get("voice") or "").strip() or DEFAULT_VOICE,
                    "style": (r.get("style") or "").strip(), "text": text, "language": (r.get("language") or "").strip()})
    ids = [r["id"] for r in out]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        die(f"duplicate ids in {path.name}: {', '.join(dup)}")
    return out


def voice_config(voice):
    """Prebuilt names go in prebuiltVoiceConfig; designed voices (voice_…) are passed by ID."""
    if voice.startswith("voice_"):
        return {"voice": voice}
    return {"prebuiltVoiceConfig": {"voiceName": voice}}


def build_request(text, voice, style, language=DEFAULT_LANGUAGE):
    """One Batch API request (REST camelCase). The text is the verbatim transcript; style rides in speechMetadata.

    languageCode pins the spoken language. Without it the model auto-detects, and with English style notes it
    sometimes translates part of a French line into English."""
    part = {"text": text}
    if style:
        part["speechMetadata"] = {"style": style}
    speech = {"voiceConfig": voice_config(voice)}
    if language:
        speech["languageCode"] = language
    return {
        "contents": [{"role": "user", "parts": [part]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech},
    }


def request_text(req):
    return " ".join(p.get("text", "") for p in req["contents"][0]["parts"])


# ---------------------------------------------------------------- commands
def cmd_list_voices(a, client=None):
    client = client or get_client()
    voices, token = [], None
    while True:
        kw = {"page_size": 100}
        if token:
            kw["page_token"] = token
        resp = client.voices.list(**kw)
        voices += list(getattr(resp, "voices", None) or [])
        token = getattr(resp, "next_page_token", None)
        if not token:
            break
    g = lambda v, k: str(getattr(v, k, None) or "")
    rows = [(g(v, "id") or g(v, "display_name"), g(v, "type").split(".")[-1].lower(), g(v, "gender"), g(v, "accent"),
             g(v, "description")) for v in voices]
    w = [max([len(h)] + [len(r[i]) for r in rows]) for i, h in enumerate(("voice", "type", "gender", "accent"))]
    print(f"{'voice':{w[0]}}  {'type':{w[1]}}  {'gender':{w[2]}}  {'accent':{w[3]}}  description")
    print(f"{'-' * w[0]}  {'-' * w[1]}  {'-' * w[2]}  {'-' * w[3]}  -----------")
    for r in rows:
        desc = r[4] if len(r[4]) <= 70 else r[4][:69] + "…"
        print(f"{r[0]:{w[0]}}  {r[1]:{w[1]}}  {r[2]:{w[2]}}  {r[3]:{w[3]}}  {desc}")
    print(f"\n{len(rows)} voice(s).")
    return 0


def cmd_prepare(a):
    out_dir, state = pathlib.Path(a.out_dir), State(a.state_dir)
    rows = read_rows(a.input)
    if a.ids:
        want = [x.strip() for x in a.ids.split(",") if x.strip()]
        missing = [x for x in want if x not in {r["id"] for r in rows}]
        if missing:
            die(f"ids not in {rel(a.input)}: {', '.join(missing)}")
        rows = [r for r in rows if r["id"] in want]
    pending = state.pending_keys()
    plan, skipped = [], []
    for r in rows:
        if existing(out_dir, r["id"]) or (a.skip_game and existing(GAME_VOICE_DIR, r["id"])):
            skipped.append((r["id"], "audio already exists"))
        elif r["id"] in pending:
            skipped.append((r["id"], "already in a submitted job that hasn't been downloaded"))
        else:
            plan.append(r)
    over, plan = plan[a.limit:], plan[:a.limit]
    if len(skipped) <= 20:
        for key, why in skipped:
            print(f"  skip {key}: {why}")
    else:
        print(f"  skip {len(skipped)} id(s) that already have audio or are in a pending job")
    if over:
        print(f"  --limit {a.limit}: left out {len(over)} more")
    if not plan:
        print("Nothing to generate.")
        return 1
    jsonl = pathlib.Path(a.jsonl)
    jsonl.parent.mkdir(parents=True, exist_ok=True)
    with open(jsonl, "w", encoding="utf-8") as f:
        for r in plan:
            f.write(json.dumps({"key": r["id"], "request": build_request(r["text"], r["voice"], r["style"], r["language"] or a.language)}, ensure_ascii=False) + "\n")
    for r in plan:
        print(f"  {r['id']:26s} [{r['voice']}] {r['text'][:60]}")
    n_words = sum(words(r["text"]) for r in plan)
    cost = estimate(a.model, [r["text"] for r in plan])
    print(f"\n{len(plan)} clip(s), {n_words} words ≈ {n_words / WORDS_PER_MIN:.2f} min of audio → {rel(jsonl)}")
    print(f"Estimated batch cost on {a.model}: {money(cost)} (at {WORDS_PER_MIN} words/min, "
          f"${rate_per_min(a.model) or 0:.5f}/min). {price_note()}")
    print("No API call was made. Next: submit --yes")
    return 0


def read_jsonl(path):
    keys, texts = [], []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            keys.append(d["key"])
            texts.append(request_text(d["request"]))
    return keys, texts


def cmd_submit(a, client=None):
    state, jsonl = State(a.state_dir), pathlib.Path(a.jsonl)
    if not jsonl.exists():
        die(f"{rel(jsonl)} not found: run prepare first")
    keys, texts = read_jsonl(jsonl)
    if not keys:
        die(f"{rel(jsonl)} is empty")
    digest = hashlib.sha256(jsonl.read_bytes()).hexdigest()
    prev = [j for j in state.jobs() if j.get("sha256") == digest and j.get("state") != "JOB_STATE_FAILED"]
    if prev and not a.allow_duplicate:
        die(f"this exact JSONL was already submitted as {prev[-1]['name']} (pass --allow-duplicate to pay for it again)")
    cost = estimate(a.model, texts)
    if cost is not None and cost > a.max_cost:
        die(f"estimated {money(cost)} is over --max-cost ${a.max_cost:.2f}")
    print(f"About to submit {len(keys)} clip(s) to {a.model}. Estimated cost: {money(cost)}. {price_note()}")
    if not a.yes:
        if not sys.stdin.isatty():
            die("not confirmed: pass --yes")
        if input("Submit? [y/N] ").strip().lower() not in ("y", "yes"):
            print("Cancelled; nothing was sent.")
            return 1
    client = client or get_client()
    from google.genai import types
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    up = client.files.upload(file=str(jsonl), config=types.UploadFileConfig(display_name=f"menard-voices-{stamp}", mime_type="jsonl"))
    job = client.batches.create(model=a.model, src=up.name, config={"display_name": f"menard-voices-{stamp}"})
    st = job.state.name if job.state else "JOB_STATE_PENDING"
    jobs = state.jobs()
    jobs.append({"name": job.name, "display_name": f"menard-voices-{stamp}", "model": a.model, "created": now(), "state": st,
                 "src_file": up.name, "jsonl": rel(jsonl), "sha256": digest, "count": len(keys), "keys": keys,
                 "estimated_cost": cost, "out_dir": rel(a.out_dir), "downloaded": False})
    state.save_jobs(jobs)
    print(f"Submitted {job.name} ({st}). Saved to {rel(state.jobs_file)}. Next: status --wait, then download")
    return 0


def cmd_status(a, client=None):
    state = State(a.state_dir)
    if a.all:
        for j in state.jobs():
            print(f"{j['name']}  {j.get('state', '?'):22s} {j.get('count', '?'):>4} clips  est {money(j.get('estimated_cost'))}"
                  f"  {'downloaded' if j.get('downloaded') else ''}")
        return 0
    rec = state.find(a.job)
    client = client or get_client()
    t0 = time.time()
    while True:
        job = client.batches.get(name=rec["name"])
        st = job.state.name
        state.update(rec["name"], state=st)
        stats = getattr(job, "completion_stats", None) or getattr(job, "batch_stats", None)
        print(f"{dt.datetime.now():%H:%M:%S} {job.name}: {st} ({int(time.time() - t0)}s){f'  {stats}' if stats else ''}", flush=True)
        if not a.wait or st in TERMINAL:
            break
        if a.timeout and time.time() - t0 > a.timeout:
            print("timed out waiting; the job keeps running. Run status again later.")
            return 2
        time.sleep(a.interval)
    if st == "JOB_STATE_FAILED" and getattr(job, "error", None):
        print(f"error: {job.error}")
    return 0 if st in ("JOB_STATE_SUCCEEDED", "JOB_STATE_PENDING", "JOB_STATE_RUNNING") else 1


def pcm_rate(mime):
    m = re.search(r"rate=(\d+)", mime or "")
    return int(m.group(1)) if m else PCM_RATE


def wav_header(n_bytes, rate, channels=1, bits=16):
    block = channels * bits // 8
    return (b"RIFF" + struct.pack("<I", 36 + n_bytes) + b"WAVE" + b"fmt " + struct.pack("<IHHIIHH", 16, 1, channels, rate, rate * block, block, bits)
            + b"data" + struct.pack("<I", n_bytes))


def to_wav(data, mime):
    """The TTS model returns a complete WAV file; only wrap raw PCM when the response says so."""
    m = (mime or "").lower()
    if m.startswith(("audio/l16", "audio/pcm")):
        return wav_header(len(data), pcm_rate(m)) + data
    return data


def audio_tokens(usage):
    toks = sum(d.get("tokenCount", 0) for d in usage.get("candidatesTokensDetails") or [] if d.get("modality") == "AUDIO")
    return toks or usage.get("candidatesTokenCount", 0)


def usage_cost(model, usage):
    r = rate_per_min(model)
    if r is None or not usage:
        return None
    text_in = usage.get("promptTokenCount", 0) * TEXT_IN_PER_M / 1e6 * (r / PRICE_PER_MIN[model.removeprefix("models/")])
    return audio_tokens(usage) / AUDIO_TOKENS_PER_SEC / 60 * r + text_in


def cmd_download(a, client=None):
    state = State(a.state_dir)
    rec = state.find(a.job)
    client = client or get_client()
    job = client.batches.get(name=rec["name"])
    st = job.state.name
    state.update(rec["name"], state=st)
    if st != "JOB_STATE_SUCCEEDED":
        print(f"{job.name} is {st}; nothing to download yet.")
        return 1
    dest = getattr(job, "dest", None)
    if not dest or not getattr(dest, "file_name", None):
        die("job has no result file")
    raw = client.files.download(file=dest.file_name)
    raw = raw if isinstance(raw, bytes) else raw.encode()
    state.dir.mkdir(parents=True, exist_ok=True)
    (state.dir / f"voice_results-{job.name.split('/')[-1]}.jsonl").write_bytes(raw)

    out_dir = pathlib.Path(a.out_dir or (ROOT / rec["out_dir"] if rec.get("out_dir") else DEFAULT_OUT))
    model = rec.get("model", DEFAULT_MODEL)
    saved, failed, total, rows, seconds = [], [], 0.0, [], 0.0
    for line in raw.decode("utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        key = d.get("key") or "?"
        resp = d.get("response") or {}
        usage = resp.get("usageMetadata") or {}
        c = usage_cost(model, usage)
        total += c or 0
        secs = audio_tokens(usage) / AUDIO_TOKENS_PER_SEC
        seconds += secs
        if d.get("error") or d.get("status"):
            failed.append(key)
            state.log_error(f"{job.name} {key}: request failed: {json.dumps(d.get('error') or d.get('status'))}")
        else:
            cands = resp.get("candidates") or []
            parts = ((cands[0].get("content") or {}).get("parts") or []) if cands else []
            audio = [p["inlineData"] for p in parts if (p.get("inlineData") or {}).get("data")]
            if not audio:
                failed.append(key)
                why = (cands[0].get("finishReason") if cands else None) or (resp.get("promptFeedback") or {}).get("blockReason")
                state.log_error(f"{job.name} {key}: no audio returned (reason: {why})")
            elif not KEY_RE.match(key):
                failed.append(key)
                state.log_error(f"{job.name} {key}: unusable key")
            else:
                inl = audio[-1]
                mime = inl.get("mimeType", "")
                data = to_wav(base64.b64decode(inl["data"]), mime)
                if data[:4] != b"RIFF":
                    state.log_error(f"{job.name} {key}: unexpected audio type {mime!r}; saved as is")
                path = out_dir / f"{key}.wav"
                if path.exists() and not a.force:
                    state.log_error(f"{job.name} {key}: {rel(path)} exists; not overwritten (use --force)")
                else:
                    write_atomic(path, data)
                    saved.append(path)
        rows.append([now(), job.name, key, model, audio_tokens(usage), f"{secs:.2f}", "" if c is None else f"{c:.8f}",
                     "failed" if key in failed else "ok"])

    new = not state.ledger.exists()
    with open(state.ledger, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "job", "key", "model", "audio_tokens", "seconds", "cost_usd", "result"])
        w.writerows(rows)
    lifetime = sum(float(r["cost_usd"] or 0) for r in csv.DictReader(open(state.ledger, encoding="utf-8")))
    state.update(rec["name"], downloaded=True, actual_cost=round(total, 6), saved=[rel(p) for p in saved], failed=failed)
    for p in saved:
        print(f"  saved {rel(p)}")
    for k in failed:
        print(f"  FAILED {k} (see {rel(state.errors)})")
    print(f"{len(saved)} saved, {len(failed)} failed, {seconds:.1f} s of audio. Cost from reported audio tokens: ${total:.4f} "
          f"(estimate was {money(rec['estimated_cost']) if rec.get('estimated_cost') is not None else 'n/a'}). All voice batches so far: ${lifetime:.4f}")
    return 0 if not failed else 1


def cmd_install(a):
    """output_voices/<id>.wav → audio/voice/<id>.m4a: padded, loudness-matched, compressed (same as tools/voices.py)."""
    src_dir = pathlib.Path(a.out_dir)
    sys.path.insert(0, str(ROOT / "tools"))
    import voices  # noqa: E402  (master + encode helpers of the live TTS tool)
    want = {x.strip() for x in a.ids.split(",")} if a.ids else None
    done = 0
    for wav in sorted(src_dir.glob("*.wav")):
        key = wav.stem
        if want and key not in want:
            continue
        if existing(GAME_VOICE_DIR, key) and not a.force:
            print(f"  skip {key}: already in {rel(GAME_VOICE_DIR)}")
            continue
        mastered = wav.with_name(f"{key}.master.tmp.wav")
        voices.master(wav, mastered)
        dst = voices.encode(mastered, key)
        mastered.unlink()
        print(f"  {rel(dst)}")
        done += 1
    print(f"{done} file(s) installed. Next: python3 tools/build.py")
    return 0


def cmd_cancel(a, client=None):
    rec = State(a.state_dir).find(a.job)
    client = client or get_client()
    client.batches.cancel(name=rec["name"])
    print(f"cancel requested for {rec['name']}")
    return 0


# ---------------------------------------------------------------- CLI
def parser():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state-dir", default=str(DEFAULT_STATE), help="voice_jobs.json, voice_requests.jsonl, voice_spend.csv, voice_errors.log")
    sub = ap.add_subparsers(dest="cmd", required=True)
    models = sorted(PRICE_PER_MIN)

    sub.add_parser("list-voices", help="list prebuilt voices and your designed voices")

    p = sub.add_parser("prepare", help="write the batch JSONL and print the estimated cost (no API call)")
    p.add_argument("--input", default=str(ROOT / "tools/voices.example.csv"), help="CSV with id,voice,style,text")
    p.add_argument("--ids", help="comma-separated ids to take from the input (default: all)")
    p.add_argument("--limit", type=int, default=5, help="max clips in this batch (default 5)")
    p.add_argument("--model", default=DEFAULT_MODEL, choices=models)
    p.add_argument("--language", default=DEFAULT_LANGUAGE,
                   help=f"speechConfig.languageCode for rows without a language column (default {DEFAULT_LANGUAGE}; '' = auto-detect)")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), help="where clips are saved (existing ones are skipped)")
    p.add_argument("--skip-game", action=argparse.BooleanOptionalAction, default=True,
                   help="also skip ids that already have a file in audio/voice/ (default on)")
    p.add_argument("--jsonl", default=None, help="output JSONL (default <state-dir>/voice_requests.jsonl)")

    p = sub.add_parser("submit", help="upload the JSONL and create the batch job")
    p.add_argument("--jsonl", default=None)
    p.add_argument("--model", default=DEFAULT_MODEL, choices=models)
    p.add_argument("--yes", action="store_true", help="skip the confirmation prompt")
    p.add_argument("--max-cost", type=float, default=1.0, help="refuse batches estimated above this many dollars (default 1)")
    p.add_argument("--allow-duplicate", action="store_true", help="allow resubmitting a JSONL that was already submitted")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), help="recorded with the job; download saves there")

    p = sub.add_parser("status", help="state of the latest (or --job) batch job")
    p.add_argument("--job")
    p.add_argument("--all", action="store_true", help="list every job in voice_jobs.json (no API call)")
    p.add_argument("--wait", action="store_true", help="poll until the job finishes")
    p.add_argument("--interval", type=int, default=30)
    p.add_argument("--timeout", type=int, default=0, help="stop waiting after N seconds (0 = no limit)")

    p = sub.add_parser("download", help="save the clips of a finished job and log its cost")
    p.add_argument("--job")
    p.add_argument("--out-dir", default=None, help="default: the job's recorded out dir")
    p.add_argument("--force", action="store_true", help="overwrite existing clips")

    p = sub.add_parser("install", help="master + compress output_voices/*.wav into audio/voice/ for the game (no API call)")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), help="where the downloaded .wav clips are")
    p.add_argument("--ids", help="comma-separated ids (default: all)")
    p.add_argument("--force", action="store_true", help="replace files already in audio/voice/")

    p = sub.add_parser("cancel", help="cancel the latest (or --job) batch job")
    p.add_argument("--job")
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    if getattr(a, "jsonl", "unset") is None:
        a.jsonl = str(pathlib.Path(a.state_dir) / "voice_requests.jsonl")
    return {"list-voices": cmd_list_voices, "prepare": cmd_prepare, "submit": cmd_submit, "status": cmd_status,
            "download": cmd_download, "install": cmd_install, "cancel": cmd_cancel}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())

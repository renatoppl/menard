#!/usr/bin/env python3
"""Generate music tracks in bulk with Lyria through the Gemini Interactions API (resumable, cost-capped).

    .venv/bin/python tools/batch_music.py plan --input music.csv --limit 3 --takes 1     # no API call: list + exact cost
    .venv/bin/python tools/batch_music.py run  --input music.csv --limit 3 --takes 1 --yes

Input CSV columns: id,model,prompt   (model is optional; blank → --model)
Output: output_music/<id>_take<N>.mp3 (or .wav with --format wav on lyria-3.5), plus <id>_take<N>.txt when the model
returns text (lyrics / structure). Lyria has no Batch API, so each track is one live call at a flat fee:
    lyria-3.5             full-length piece (~2–3 min)   $0.08 per track
    lyria-3-clip-preview  30-second clip                  $0.04 per track
tools/game_audio_csv.py writes audio/music.csv with the game's 9 cues (prompts from audio/music-cues.json).
To use a take in the game, copy it to audio/music/<cue>.mp3 and run python3 tools/build.py.

Resumable: an (id, take) whose file exists is skipped; audio goes to a .tmp file and is renamed when complete.
Every finished track is appended to state/music_manifest.jsonl; permanent failures go to state/music_errors.log.
The API key comes from GEMINI_API_KEY (loaded from .env with python-dotenv); it is never printed.
"""
import argparse, base64, concurrent.futures as cf, csv, datetime as dt, json, os, pathlib, random, re, sys, threading, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "output_music"
DEFAULT_STATE = ROOT / "state"
DEFAULT_MODEL = "lyria-3.5"
PRICES = {"lyria-3.5": 0.08, "lyria-3-clip-preview": 0.04}  # USD per track, flat
WAV_MODELS = {"lyria-3.5"}
MAX_CONCURRENCY = 3
MAX_RETRIES = 4
KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,100}$")
EXTS = (".mp3", ".wav")

_print_lock = threading.Lock()


def say(*a):
    with _print_lock:
        print(*a, flush=True)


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


def get_client():
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")
    if not os.environ.get("GEMINI_API_KEY"):
        die("GEMINI_API_KEY is not set (put it in .env)")
    from google import genai
    return genai.Client(http_options={"api_version": "v1beta"})  # Lyria is only served on v1beta


# ---------------------------------------------------------------- input / plan
def read_rows(path, default_model):
    path = pathlib.Path(path)
    if not path.exists():
        die(f"input file not found: {path}")
    rows = list(csv.DictReader(open(path, encoding="utf-8", newline="")))
    if rows and not {"id", "prompt"} <= set(rows[0]):
        die(f"{path.name} needs the columns id,model,prompt")
    out = []
    for i, r in enumerate(rows, 2):
        rid, prompt = (r.get("id") or "").strip(), (r.get("prompt") or "").strip()
        model = (r.get("model") or "").strip() or default_model
        if not rid or not prompt:
            die(f"{path.name} line {i}: 'id' and 'prompt' are required")
        if not KEY_RE.match(rid):
            die(f"{path.name} line {i}: id {rid!r} is not usable as a file name (letters, digits, _ . - only)")
        if model not in PRICES:
            die(f"{path.name} line {i}: unknown model {model!r} (use {' or '.join(PRICES)})")
        out.append({"id": rid, "model": model, "prompt": prompt})
    ids = [r["id"] for r in out]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        die(f"duplicate ids in {path.name}: {', '.join(dup)}")
    return out


def out_ext(model, fmt):
    return ".wav" if fmt == "wav" and model in WAV_MODELS else ".mp3"


def take_exists(out_dir, rid, take):
    return any((out_dir / f"{rid}_take{take}{e}").exists() for e in EXTS)


def make_plan(a):
    """[(id, take, model, prompt, ext)] still to generate, capped at --limit; prints what is skipped."""
    out_dir = pathlib.Path(a.out_dir)
    rows = read_rows(a.input, a.model)
    if a.ids:
        want = [x.strip() for x in a.ids.split(",") if x.strip()]
        missing = [x for x in want if x not in {r["id"] for r in rows}]
        if missing:
            die(f"ids not in {rel(a.input)}: {', '.join(missing)}")
        rows = [r for r in rows if r["id"] in want]
    todo, skipped, warned = [], [], set()
    for r in rows:
        if a.format == "wav" and r["model"] not in WAV_MODELS and r["id"] not in warned:
            say(f"  warning: {r['id']} uses {r['model']}, which only returns MP3; keeping MP3 for it")
            warned.add(r["id"])
        for take in range(1, a.takes + 1):
            if take_exists(out_dir, r["id"], take):
                skipped.append(f"{r['id']}_take{take}")
            else:
                todo.append((r["id"], take, r["model"], r["prompt"], out_ext(r["model"], a.format)))
    if skipped:
        say(f"  skip (already on disk): {', '.join(skipped)}")
    over, todo = todo[a.limit:], todo[:a.limit]
    if over:
        say(f"  --limit {a.limit}: left out {len(over)} more ({', '.join(f'{i}_take{t}' for i, t, *_ in over)})")
    return todo


def cost_of(items):
    return sum(PRICES[m] for _, _, m, _, _ in items)


def show_plan(items):
    for rid, take, model, prompt, ext in items:
        say(f"  {rid + "_take" + str(take) + ext:30s} {model:22s} ${PRICES[model]:.2f}  {prompt[:60]}{'…' if len(prompt) > 60 else ''}")
    by = {}
    for _, _, m, _, _ in items:
        by[m] = by.get(m, 0) + 1
    detail = " + ".join(f"{n} × ${PRICES[m]:.2f} ({m})" for m, n in by.items())
    say(f"\n{len(items)} track(s): {detail} = ${cost_of(items):.2f}")


# ---------------------------------------------------------------- generation
def is_retryable(e):
    code = getattr(e, "code", None) or getattr(e, "status_code", None)
    try:
        code = int(code)
    except (TypeError, ValueError):
        code = None
    if code is not None:
        return code == 429 or 500 <= code < 600
    s = str(e)
    return bool(re.search(r"\b(429|5\d\d)\b|RESOURCE_EXHAUSTED|UNAVAILABLE|timed? ?out", s, re.I))


def call_lyria(client, model, prompt, fmt, store, sleep=time.sleep):
    kw = {"model": model, "input": prompt}
    if fmt == "wav" and model in WAV_MODELS:
        kw["response_format"] = {"type": "audio", "mime_type": "audio/wav"}
    if store is False:
        kw["store"] = False
    for attempt in range(MAX_RETRIES + 1):
        try:
            return client.interactions.create(**kw)
        except Exception as e:  # noqa: BLE001  (SDK raises APIError subclasses; anything else is not retried)
            if attempt == MAX_RETRIES or not is_retryable(e):
                raise
            wait = min(60, 2 ** (attempt + 1)) + random.uniform(0, 1.5)
            say(f"    ! {model}: {str(e)[:120]} — retry {attempt + 1}/{MAX_RETRIES} in {wait:.1f}s")
            sleep(wait)


def audio_bytes(interaction):
    audio = getattr(interaction, "output_audio", None)
    data = getattr(audio, "data", None) if audio else None
    if not data:
        raise RuntimeError(f"no audio in response (status {getattr(interaction, 'status', '?')})")
    mime = (getattr(audio, "mime_type", None) or "").lower()
    return (base64.b64decode(data) if isinstance(data, str) else bytes(data)), mime


def write_atomic(path, data):
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


class Runner:
    def __init__(self, client, a):
        self.client, self.a = client, a
        self.out_dir, self.state = pathlib.Path(a.out_dir), pathlib.Path(a.state_dir)
        self.manifest, self.errors = self.state / "music_manifest.jsonl", self.state / "music_errors.log"
        self.stop = threading.Event()
        self.lock = threading.Lock()
        self.spent = 0.0

    def log_error(self, msg):
        with self.lock, open(self.errors, "a", encoding="utf-8") as f:
            f.write(f"{now()} {msg}\n")

    def one(self, item):
        rid, take, model, prompt, ext = item
        if self.stop.is_set():
            return None
        it = call_lyria(self.client, model, prompt, self.a.format, False if self.a.no_store else None)
        data, mime = audio_bytes(it)
        if "wav" in mime and ext != ".wav":
            ext = ".wav"
        elif ("mpeg" in mime or "mp3" in mime) and ext != ".mp3":
            ext = ".mp3"
        path = self.out_dir / f"{rid}_take{take}{ext}"
        write_atomic(path, data)
        text = getattr(it, "output_text", None)
        if text:
            write_atomic(path.with_suffix(".txt"), text.encode("utf-8"))
        rec = {"id": rid, "take": take, "model": model, "interaction_id": getattr(it, "id", None), "file": rel(path),
               "cost_usd": PRICES[model], "timestamp": now()}
        with self.lock:
            self.spent += PRICES[model]
            with open(self.manifest, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
        return rec

    def run(self, items):
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.state.mkdir(parents=True, exist_ok=True)
        done, failed, n = [], [], len(items)
        ex = cf.ThreadPoolExecutor(max_workers=self.a.concurrency)
        futs = {ex.submit(self.one, it): it for it in items}
        try:
            for f in cf.as_completed(futs):
                self._collect(f, futs[f], done, failed, n)
        except KeyboardInterrupt:
            self.stop.set()
            for f in futs:
                f.cancel()
            running = [f for f in futs if f.running()]
            say(f"\nInterrupted. Waiting for {len(running)} track(s) already being generated (already paid); Ctrl+C again to quit now.")
            try:
                for f in cf.as_completed(running):
                    self._collect(f, futs[f], done, failed, n)
            except KeyboardInterrupt:
                say("Quitting; unfinished tracks leave only .tmp files, which the next run ignores.")
                os._exit(130)
        finally:
            ex.shutdown(wait=False, cancel_futures=True)
        return done, failed

    def _collect(self, f, item, done, failed, n):
        rid, take, model, *_ = item
        if f.cancelled():
            return
        try:
            rec = f.result()
        except Exception as e:  # noqa: BLE001
            failed.append(item)
            self.log_error(f"{rid}_take{take} [{model}]: {type(e).__name__}: {str(e)[:500]}")
            say(f"  [{len(done) + len(failed)}/{n}] FAILED {rid}_take{take}: {str(e)[:120]}")
            return
        if rec:
            done.append(rec)
            say(f"  [{len(done) + len(failed)}/{n}] ✓ {rec['file']}  ${rec['cost_usd']:.2f}")


# ---------------------------------------------------------------- commands
def cmd_plan(a):
    items = make_plan(a)
    if not items:
        say("Nothing to generate.")
        return 1
    show_plan(items)
    say("No API call was made. Next: run … --yes")
    return 0


def cmd_run(a, client=None):
    if not 1 <= a.concurrency <= MAX_CONCURRENCY:
        die(f"--concurrency must be between 1 and {MAX_CONCURRENCY}")
    items = make_plan(a)
    if not items:
        say("Nothing to generate.")
        return 0
    show_plan(items)
    cost = cost_of(items)
    if cost > a.max_cost:
        die(f"${cost:.2f} is over --max-cost ${a.max_cost:.2f}")
    if not a.yes:
        if not sys.stdin.isatty():
            die("not confirmed: pass --yes")
        if input(f"Generate {len(items)} track(s) for ${cost:.2f}? [y/N] ").strip().lower() not in ("y", "yes"):
            say("Cancelled; nothing was sent.")
            return 1
    r = Runner(client or get_client(), a)
    done, failed = r.run(items)
    say(f"\n{len(done)} done, {len(failed)} failed. Spent ${r.spent:.2f} (manifest: {rel(r.manifest)})"
        + (f"; errors in {rel(r.errors)}" if failed else ""))
    return 0 if not failed else 1


def parser():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state-dir", default=str(DEFAULT_STATE), help="music_manifest.jsonl, music_errors.log")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, hlp in (("plan", "list what would be generated and the exact cost (no API call)"),
                      ("run", "generate the tracks (asks for confirmation)")):
        p = sub.add_parser(name, help=hlp)
        p.add_argument("--input", default=str(ROOT / "tools/music.example.csv"), help="CSV with id,model,prompt")
        p.add_argument("--ids", help="comma-separated ids to take from the input (default: all)")
        p.add_argument("--limit", type=int, default=3, help="max tracks in this run (default 3)")
        p.add_argument("--takes", type=int, default=1, help="takes per id (default 1)")
        p.add_argument("--model", default=DEFAULT_MODEL, choices=sorted(PRICES), help="for rows without a model")
        p.add_argument("--format", default="mp3", choices=("mp3", "wav"), help="wav only on lyria-3.5")
        p.add_argument("--out-dir", default=str(DEFAULT_OUT))
        if name == "run":
            p.add_argument("--concurrency", type=int, default=1, help=f"parallel calls, 1–{MAX_CONCURRENCY} (default 1)")
            p.add_argument("--no-store", action="store_true", help="ask the API not to store the interaction (store=False)")
            p.add_argument("--max-cost", type=float, default=2.0, help="refuse runs above this many dollars (default 2)")
            p.add_argument("--yes", action="store_true", help="skip the confirmation prompt")
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    if a.takes < 1 or a.limit < 1:
        die("--takes and --limit must be at least 1")
    return {"plan": cmd_plan, "run": cmd_run}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())

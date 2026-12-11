#!/usr/bin/env python3
"""Generate images in bulk with Nano Banana Pro through the Gemini Batch API (half the price of live calls).

Four steps, so a job survives closing the terminal:

    .venv/bin/python tools/batch_images.py prepare --ids BG-compartiment --variants 2   # no API call: writes the JSONL, prints the cost
    .venv/bin/python tools/batch_images.py submit --yes                                 # uploads + creates the batch job
    .venv/bin/python tools/batch_images.py status --wait                                # polls until the job is done
    .venv/bin/python tools/batch_images.py download                                     # saves images, logs the real cost

Input (`--input`, default art/jobs.jsonl, written by tools/art_jobs.py) is JSONL or CSV with
    id, prompt               required
    refs                     optional reference images, in prompt order (JSON list, or "a.png;b.png" in CSV)
    aspect_ratio, size       optional per-row overrides of --aspect-ratio / --size
Output: <out-dir>/<id>.png (default art/generated/). With --variants N, ids become <id>_v<k>, k = next free number.

Cost guardrails: --limit (default 5 images per batch), a printed estimate before anything is sent, --yes or an
interactive confirmation to submit, --max-cost (default $5) per batch, refusal to resubmit the same JSONL, and a
spend ledger (state/spend.csv) filled from the token usage the API reports for every image.

The API key is read from GEMINI_API_KEY (a .env file in the project root is loaded); it is never printed.
"""
import argparse, base64, csv, datetime as dt, hashlib, io, json, os, pathlib, re, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_INPUT = ROOT / "art/jobs.jsonl"
DEFAULT_OUT = ROOT / "art/generated"
DEFAULT_STATE = ROOT / "art/batch"
DEFAULT_MODEL = "gemini-3-pro-image"

SIZES = ("1K", "2K", "4K")
ASPECTS = ("1:1", "2:3", "3:2", "3:4", "4:3", "4:5", "5:4", "9:16", "16:9", "21:9")
TERMINAL = {"JOB_STATE_SUCCEEDED", "JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_EXPIRED"}
KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$")

# Batch prices (USD), i.e. 50% of the live price. Check https://ai.google.dev/gemini-api/docs/pricing if they change.
# per_image is the planning estimate; the per-token rates turn the reported usage into the real cost.
PRICES = {
    "gemini-3-pro-image": {
        "per_image": {"1K": 0.067, "2K": 0.067, "4K": 0.12},
        "input_per_m": 1.00,        # prompt text + reference images
        "text_out_per_m": 6.00,     # text and thinking tokens
        "image_out_per_m": 60.00,   # 1120 tokens per 1K/2K image, 2000 per 4K
    },
    # Nano Banana 3 (launched Dec 2026; aistudio.google.com/docs/pricing, batch tab, read 2026-12-09)
    "gemini-nano-banana-3": {
        "per_image": {"1K": 0.0168, "2K": 0.0252, "4K": 0.0567},
        "input_per_m": 0.75,
        "text_out_per_m": 3.75,
        "image_out_per_m": 15.00,   # 1120 tokens per 1K image, 1680 per 2K, 3780 per 4K
    },
}
REF_TOKENS = 260  # input tokens per reference image as reported by the API (≈258); only used in the estimate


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


def check_size(s):
    if s not in SIZES:
        raise ValueError(f"size must be one of {', '.join(SIZES)} (uppercase K), got {s!r}")
    return s


def check_aspect(a):
    if a not in ASPECTS:
        raise ValueError(f"aspect ratio must be one of {', '.join(ASPECTS)}, got {a!r}")
    return a


def price(model):
    return PRICES.get(model.removeprefix("models/"))


def estimate(model, items):
    """items: [(size, n_refs)]. Returns dollars, or None for a model without a price table."""
    p = price(model)
    if not p:
        return None
    return sum(p["per_image"][size] + n_refs * REF_TOKENS * p["input_per_m"] / 1e6 for size, n_refs in items)


def money(x):
    return "unknown (no price table for this model)" if x is None else f"${x:.3f}"


def get_client():
    try:
        from dotenv import load_dotenv
        load_dotenv(ROOT / ".env")
    except ImportError:
        pass
    if not os.environ.get("GEMINI_API_KEY"):
        die("GEMINI_API_KEY is not set (put it in .env or export it)")
    from google import genai
    return genai.Client()


class State:
    def __init__(self, d):
        self.dir = pathlib.Path(d)
        self.jobs_file = self.dir / "jobs.json"

    def jobs(self):
        return json.loads(self.jobs_file.read_text()) if self.jobs_file.exists() else []

    def save_jobs(self, jobs):
        self.dir.mkdir(parents=True, exist_ok=True)
        self.jobs_file.write_text(json.dumps(jobs, indent=2))

    def find(self, name=None):
        jobs = self.jobs()
        if not jobs:
            die(f"no submitted jobs in {rel(self.jobs_file)}")
        if not name:
            return jobs[-1]
        for j in jobs:
            if j["name"] == name or j["name"].endswith("/" + name):
                return j
        return {"name": name}  # a job submitted elsewhere: still allowed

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
        with open(self.dir / "errors.log", "a", encoding="utf-8") as f:
            f.write(f"{now()} {msg}\n")


# ---------------------------------------------------------------- input
def read_rows(path):
    path = pathlib.Path(path)
    if not path.exists():
        die(f"input file not found: {path}")
    if path.suffix == ".csv":
        rows = list(csv.DictReader(open(path, encoding="utf-8", newline="")))
        for r in rows:
            r["refs"] = [x.strip() for x in (r.get("refs") or "").split(";") if x.strip()]
    else:
        rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    for i, r in enumerate(rows, 1):
        if not (r.get("id") or "").strip() or not (r.get("prompt") or "").strip():
            die(f"{path.name} row {i}: 'id' and 'prompt' are required")
        r["id"] = r["id"].strip()
    ids = [r["id"] for r in rows]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        die(f"duplicate ids in {path.name}: {', '.join(dup)}")
    return rows


def resolve_ref(ref, base):
    for cand in (pathlib.Path(ref), base / ref, ROOT / ref):
        if cand.is_file():
            return cand
        # git keeps most art/refs masters as WebP (the PNGs stay local): use the WebP twin when the PNG is absent
        if cand.suffix.lower() == ".png" and cand.with_suffix(".webp").is_file():
            return cand.with_suffix(".webp")
    return None


def inline_image(path):
    mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(path.suffix.lower())
    if not mime:
        raise ValueError(f"unsupported reference image type: {path}")
    return {"inlineData": {"mimeType": mime, "data": base64.b64encode(path.read_bytes()).decode("ascii")}}


def build_request(prompt, refs, aspect, size):
    """One Batch API request in REST (camelCase) form. Reference images come first, in order, then the prompt."""
    parts = [inline_image(p) for p in refs] + [{"text": prompt}]
    return {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect, "imageSize": size}},
    }


def taken_versions(base_id, out_dir, pending):
    pat = re.compile(rf"^{re.escape(base_id)}_v(\d+)$")
    names = {p.stem for p in out_dir.glob(f"{base_id}_v*")} | set(pending)
    return {int(m.group(1)) for n in names if (m := pat.match(n))}


# ---------------------------------------------------------------- commands
def cmd_prepare(a):
    out_dir, state = pathlib.Path(a.out_dir), State(a.state_dir)
    rows = read_rows(a.input)
    base = pathlib.Path(a.input).resolve().parent
    if a.ids:
        want = [x.strip() for x in a.ids.split(",") if x.strip()]
        missing = [x for x in want if x not in {r["id"] for r in rows}]
        if missing:
            die(f"ids not in {rel(a.input)}: {', '.join(missing)}")
        rows = [r for r in rows if r["id"] in want]
    pending = state.pending_keys()

    plan, skipped = [], []
    for r in rows:
        try:
            aspect = check_aspect(r.get("aspect_ratio") or a.aspect_ratio)
            size = check_size(r.get("size") or a.size)
        except ValueError as e:
            die(f"{r['id']}: {e}")
        refs, bad = [], []
        for ref in r.get("refs") or []:
            (refs.append if (p := resolve_ref(ref, base)) else bad.append)(p or ref)
        if bad:
            skipped.append((r["id"], f"missing reference image(s): {', '.join(map(str, bad))}"))
            continue
        if a.variants:
            taken = taken_versions(r["id"], out_dir, pending)
            start = max(taken, default=0) + 1
            keys = [f"{r['id']}_v{k}" for k in range(start, start + a.variants)]
        else:
            keys = [r["id"]]
        for key in keys:
            if not KEY_RE.match(key):
                die(f"id {key!r} is not usable as a file name (letters, digits, _ . - only)")
            if any((out_dir / f"{key}{ext}").exists() for ext in (".png", ".jpg", ".webp")):
                skipped.append((key, "image already exists"))
            elif key in pending:
                skipped.append((key, "already in a submitted job that hasn't been downloaded"))
            else:
                plan.append((key, r["prompt"], refs, aspect, size))

    over = plan[a.limit:]
    plan = plan[:a.limit]
    for key, why in skipped:
        print(f"  skip {key}: {why}")
    if over:
        print(f"  --limit {a.limit}: left out {len(over)} more ({', '.join(k for k, *_ in over)})")
    if not plan:
        print("Nothing to generate.")
        return 1

    jsonl = pathlib.Path(a.jsonl)
    jsonl.parent.mkdir(parents=True, exist_ok=True)
    with open(jsonl, "w", encoding="utf-8") as f:
        for key, prompt, refs, aspect, size in plan:
            f.write(json.dumps({"key": key, "request": build_request(prompt, refs, aspect, size)}, ensure_ascii=False) + "\n")
    for key, _, refs, aspect, size in plan:
        print(f"  {key:34s} {aspect:5s} {size}  refs: {', '.join(rel(p) for p in refs) or '—'}")
    cost = estimate(a.model, [(s, len(r)) for _, _, r, _, s in plan])
    mb = jsonl.stat().st_size / 1e6
    print(f"\n{len(plan)} image(s) → {rel(jsonl)} ({mb:.1f} MB). Estimated batch cost on {a.model}: {money(cost)}")
    print("No API call was made. Next: submit --yes")
    return 0


def read_jsonl_summary(path):
    keys, items = [], []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        keys.append(d["key"])
        cfg = d["request"]["generationConfig"]["imageConfig"]
        n_refs = sum(1 for p in d["request"]["contents"][0]["parts"] if "inlineData" in p)
        items.append((cfg["imageSize"], n_refs))
    return keys, items


def cmd_submit(a, client=None):
    state, jsonl = State(a.state_dir), pathlib.Path(a.jsonl)
    if not jsonl.exists():
        die(f"{rel(jsonl)} not found: run prepare first")
    keys, items = read_jsonl_summary(jsonl)
    if not keys:
        die(f"{rel(jsonl)} is empty")
    digest = hashlib.sha256(jsonl.read_bytes()).hexdigest()
    prev = [j for j in state.jobs() if j.get("sha256") == digest and j.get("state") != "JOB_STATE_FAILED"]
    if prev and not a.allow_duplicate:
        die(f"this exact JSONL was already submitted as {prev[-1]['name']} (pass --allow-duplicate to pay for it again)")
    cost = estimate(a.model, items)
    if cost is not None and cost > a.max_cost:
        die(f"estimated {money(cost)} is over --max-cost ${a.max_cost:.2f}")
    print(f"About to submit {len(keys)} image(s) to {a.model}: {', '.join(keys)}")
    print(f"Estimated cost: {money(cost)}")
    if not a.yes:
        if not sys.stdin.isatty():
            die("not confirmed: pass --yes")
        if input("Submit? [y/N] ").strip().lower() not in ("y", "yes"):
            print("Cancelled; nothing was sent.")
            return 1

    client = client or get_client()
    from google.genai import types
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    up = client.files.upload(file=str(jsonl), config=types.UploadFileConfig(display_name=f"menard-{stamp}", mime_type="jsonl"))
    job = client.batches.create(model=a.model, src=up.name, config={"display_name": f"menard-{stamp}"})
    st = job.state.name if job.state else "JOB_STATE_PENDING"
    jobs = state.jobs()
    jobs.append({"name": job.name, "display_name": f"menard-{stamp}", "model": a.model, "created": now(), "state": st,
                 "src_file": up.name, "jsonl": rel(jsonl), "sha256": digest, "count": len(keys), "keys": keys,
                 "estimated_cost": cost, "out_dir": rel(a.out_dir), "downloaded": False})
    state.save_jobs(jobs)
    print(f"Submitted {job.name} ({st}). Saved to {rel(state.jobs_file)}. Next: status --wait, then download")
    return 0


def cmd_status(a, client=None):
    state = State(a.state_dir)
    if a.all:
        for j in state.jobs():
            print(f"{j['name']}  {j.get('state', '?'):22s} {j.get('count', '?'):>3} img  est {money(j.get('estimated_cost'))}"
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
        extra = f"  {stats}" if stats else ""
        print(f"{dt.datetime.now():%H:%M:%S} {job.name}: {st} ({int(time.time() - t0)}s){extra}", flush=True)
        if not a.wait or st in TERMINAL:
            break
        if a.timeout and time.time() - t0 > a.timeout:
            print("timed out waiting; the job keeps running. Run status again later.")
            return 2
        time.sleep(a.interval)
    if st == "JOB_STATE_FAILED" and getattr(job, "error", None):
        print(f"error: {job.error}")
    return 0 if st in ("JOB_STATE_SUCCEEDED", "JOB_STATE_PENDING", "JOB_STATE_RUNNING") else 1


def usage_cost(model, usage):
    """Dollars from the usageMetadata the API returns with each response (None if no price table)."""
    p = price(model)
    if not p or not usage:
        return None
    img = sum(d.get("tokenCount", 0) for d in usage.get("candidatesTokensDetails") or [] if d.get("modality") == "IMAGE")
    text_out = max(usage.get("candidatesTokenCount", 0) - img, 0) + usage.get("thoughtsTokenCount", 0)
    return (usage.get("promptTokenCount", 0) * p["input_per_m"] + text_out * p["text_out_per_m"]
            + img * p["image_out_per_m"]) / 1e6


def save_png(data, mime, dest):
    if mime == "image/png":
        dest.write_bytes(data)
        return
    from PIL import Image
    Image.open(io.BytesIO(data)).save(dest, "PNG")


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
        die("job has no result file (inline results are not supported by this tool)")
    raw = client.files.download(file=dest.file_name)
    raw = raw if isinstance(raw, bytes) else raw.encode()
    state.dir.mkdir(parents=True, exist_ok=True)
    short = job.name.split("/")[-1]
    (state.dir / f"results-{short}.jsonl").write_bytes(raw)

    out_dir = pathlib.Path(a.out_dir or (ROOT / rec["out_dir"] if rec.get("out_dir") else DEFAULT_OUT))
    out_dir.mkdir(parents=True, exist_ok=True)
    model = rec.get("model", DEFAULT_MODEL)
    saved, failed, total, rows = [], [], 0.0, []
    for line in raw.decode("utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        key = d.get("key") or "?"
        resp = d.get("response") or {}
        usage = resp.get("usageMetadata") or {}
        c = usage_cost(model, usage)
        total += c or 0
        if d.get("error") or d.get("status"):
            failed.append(key)
            state.log_error(f"{job.name} {key}: request failed: {json.dumps(d.get('error') or d.get('status'))}")
        else:
            cands = resp.get("candidates") or []
            parts = (cands[0].get("content") or {}).get("parts") or [] if cands else []
            final = [p for p in parts if not p.get("thought") and (p.get("inlineData") or {}).get("data")]
            texts = [p["text"] for p in parts if not p.get("thought") and p.get("text")]
            if not final:
                failed.append(key)
                why = (cands[0].get("finishReason") if cands else None) or (resp.get("promptFeedback") or {}).get("blockReason")
                state.log_error(f"{job.name} {key}: no image returned (reason: {why}; text: {' '.join(texts)[:300]!r})")
            else:
                if len(final) > 1:
                    state.log_error(f"{job.name} {key}: {len(final)} non-thought images returned; kept the last one")
                img = final[-1]["inlineData"]
                path = out_dir / f"{key}.png"
                if path.exists() and not a.force:
                    state.log_error(f"{job.name} {key}: {rel(path)} exists; not overwritten (use --force)")
                else:
                    save_png(base64.b64decode(img["data"]), img.get("mimeType", "image/png"), path)
                    saved.append(path)
        rows.append([now(), job.name, key, model, usage.get("promptTokenCount", 0),
                     sum(x.get("tokenCount", 0) for x in usage.get("candidatesTokensDetails") or [] if x.get("modality") == "IMAGE"),
                     usage.get("thoughtsTokenCount", 0), "" if c is None else f"{c:.4f}", "failed" if key in failed else "ok"])

    ledger = state.dir / "spend.csv"
    new = not ledger.exists()
    with open(ledger, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time", "job", "key", "model", "input_tokens", "image_tokens", "thought_tokens", "cost_usd", "result"])
        w.writerows(rows)
    lifetime = sum(float(r["cost_usd"] or 0) for r in csv.DictReader(open(ledger, encoding="utf-8")))
    state.update(rec["name"], downloaded=True, actual_cost=round(total, 4), saved=[rel(p) for p in saved], failed=failed)

    for p in saved:
        print(f"  saved {rel(p)}")
    for k in failed:
        print(f"  FAILED {k} (see {rel(state.dir / 'errors.log')})")
    print(f"{len(saved)} saved, {len(failed)} failed. Cost from reported token usage: ${total:.3f} "
          f"(estimate was {money(rec.get('estimated_cost'))}). All batches so far: ${lifetime:.3f}")
    return 0 if not failed else 1


def cmd_cancel(a, client=None):
    rec = State(a.state_dir).find(a.job)
    client = client or get_client()
    client.batches.cancel(name=rec["name"])
    print(f"cancel requested for {rec['name']}")
    return 0


# ---------------------------------------------------------------- CLI
def parser():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state-dir", default=str(DEFAULT_STATE), help="jobs.json, requests.jsonl, spend.csv, errors.log")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def size_arg(s):
        try:
            return check_size(s)
        except ValueError as e:
            raise argparse.ArgumentTypeError(str(e))

    def aspect_arg(s):
        try:
            return check_aspect(s)
        except ValueError as e:
            raise argparse.ArgumentTypeError(str(e))

    p = sub.add_parser("prepare", help="write the batch JSONL and print the estimated cost (no API call)")
    p.add_argument("--input", default=str(DEFAULT_INPUT), help="JSONL or CSV with id,prompt[,refs,aspect_ratio,size]")
    p.add_argument("--ids", help="comma-separated ids to take from the input (default: all)")
    p.add_argument("--variants", type=int, default=0, help="N variants per id, saved as <id>_v<k> (next free k)")
    p.add_argument("--limit", type=int, default=5, help="max images in this batch (default 5)")
    p.add_argument("--size", type=size_arg, default="2K", help="default image size: 1K, 2K or 4K (default 2K)")
    p.add_argument("--aspect-ratio", type=aspect_arg, default="16:9", help="default aspect ratio (default 16:9)")
    p.add_argument("--model", default=DEFAULT_MODEL, help="only used for the cost estimate here")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), help="where images are saved (to skip existing ones)")
    p.add_argument("--jsonl", default=None, help="output JSONL (default <state-dir>/requests.jsonl)")

    p = sub.add_parser("submit", help="upload the JSONL and create the batch job")
    p.add_argument("--jsonl", default=None)
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--yes", action="store_true", help="skip the confirmation prompt")
    p.add_argument("--max-cost", type=float, default=5.0, help="refuse batches estimated above this many dollars (default 5)")
    p.add_argument("--allow-duplicate", action="store_true", help="allow resubmitting a JSONL that was already submitted")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT), help="recorded with the job; download saves there")

    p = sub.add_parser("status", help="state of the latest (or --job) batch job")
    p.add_argument("--job")
    p.add_argument("--all", action="store_true", help="list every job in jobs.json (no API call)")
    p.add_argument("--wait", action="store_true", help="poll until the job finishes")
    p.add_argument("--interval", type=int, default=30)
    p.add_argument("--timeout", type=int, default=0, help="stop waiting after N seconds (0 = no limit)")

    p = sub.add_parser("download", help="save the images of a finished job and log its cost")
    p.add_argument("--job")
    p.add_argument("--out-dir", default=None, help="default: the job's recorded out dir")
    p.add_argument("--force", action="store_true", help="overwrite existing images")

    p = sub.add_parser("cancel", help="cancel the latest (or --job) batch job")
    p.add_argument("--job")
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    if getattr(a, "jsonl", "unset") is None:
        a.jsonl = str(pathlib.Path(a.state_dir) / "requests.jsonl")
    return {"prepare": cmd_prepare, "submit": cmd_submit, "status": cmd_status,
            "download": cmd_download, "cancel": cmd_cancel}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())

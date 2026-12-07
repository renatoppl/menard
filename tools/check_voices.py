#!/usr/bin/env python3
"""Check recorded voice takes: is every word French, and does the take say exactly the scripted line?

Gemini 3.8 Flash listens to each take and transcribes it verbatim (no translation, no correction) and lists any
word spoken in another language. The transcript is then compared word by word with the script.

    .venv/bin/python tools/check_voices.py live --ids S01-BAS-04            # a few takes, live (quick)
    .venv/bin/python tools/check_voices.py prepare                          # every take in output_voices/ → batch JSONL
    .venv/bin/python tools/check_voices.py submit --yes
    .venv/bin/python tools/check_voices.py status --wait
    .venv/bin/python tools/check_voices.py download                         # → state/voice_qa.csv + summary
    .venv/bin/python tools/check_voices.py verify                           # second listen (live) on flagged takes, with the line
    .venv/bin/python tools/check_voices.py flagged                          # ids that failed both (comma-separated)

Verdicts: OK; ENGLISH (a non-French word that is not in the scripted line, e.g. "My assistant");
MISMATCH (transcript differs from the script: missing, added or repeated words; numbers written as digits are
normalised first). Cost is computed from the token usage the API reports (Batch prices, through 2026-12-31).
"""
import argparse, base64, csv, datetime as dt, difflib, hashlib, json, pathlib, re, sys, time, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import batch_voices as bv  # noqa: E402  (client, state helpers)

MODEL = "gemini-3.8-flash"
IN_PER_M, OUT_PER_M = 0.375, 1.875  # Batch USD per 1M tokens (input incl. audio; output incl. thinking), through 2026-12-31
LIVE_FACTOR = 2                     # live calls cost twice the batch price
MATCH_MIN = 0.85                    # word-level similarity below this → MISMATCH
STATE = bv.DEFAULT_STATE
PROMPT = ("You are checking a recording made by a French text-to-speech voice for a French-learning game. "
          "Transcribe the recording verbatim, word for word, in the language(s) actually spoken. Do not translate, "
          "do not correct, do not complete from context: if a word is spoken in English, write it in English. "
          "Write every number and time in French words exactly as spoken (e.g. 'dix heures moins dix', never '9h50' or '10h-10'). Then list every word or phrase spoken in a language other than French "
          "(an empty list if everything is French). Names of people and places count as French when pronounced the French way.")
SCHEMA = {"type": "OBJECT", "properties": {"transcript": {"type": "STRING"},
                                           "non_french": {"type": "ARRAY", "items": {"type": "STRING"}}},
          "required": ["transcript", "non_french"]}
UNITS = "zero un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize".split()
TENS = {20: "vingt", 30: "trente", 40: "quarante", 50: "cinquante"}


def fr_number(n):
    """0–59 in French words (enough for times and counts in this game)."""
    if n < 17:
        return UNITS[n]
    if n < 20:
        return "dix " + UNITS[n - 10]
    t, u = TENS[n - n % 10], n % 10
    return t if u == 0 else (f"{t} et un" if u == 1 else f"{t} {UNITS[u]}")


def spell_numbers(s):
    def time(m):
        h, mn = int(m.group(1)), int(m.group(2) or 0)
        return f" {fr_number(h)} heures" + (f" {fr_number(mn)}" if mn else "") + " "
    s = re.sub(r"\b(\d{1,2})\s*[h:]\s*(\d{2})?\b", time, s)
    return re.sub(r"\b(\d{1,2})\b", lambda m: " " + fr_number(int(m.group(1))) + " " if int(m.group(1)) < 60 else m.group(1), s)


def norm_words(s):
    s = re.sub(r"<[^>]*>", " ", s or "")
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
    s = s.replace("œ", "oe").replace("’", "'")
    return re.findall(r"[a-z0-9]+", spell_numbers(s))


def judge(expected, transcript, non_french):
    exp, got = norm_words(expected), norm_words(transcript)
    ratio = difflib.SequenceMatcher(None, exp, got).ratio() if exp or got else 1.0
    if ratio < MATCH_MIN:  # same letters, different spacing/hyphens (Gros-Jean / Grosjean, et demie / et demi)
        ratio = max(ratio, difflib.SequenceMatcher(None, "".join(exp), "".join(got)).ratio() - 0.05)
    known = set(exp)
    foreign = [p for p in non_french or [] if any(w not in known for w in norm_words(p))]
    verdict = "ENGLISH" if foreign else ("MISMATCH" if ratio < MATCH_MIN else "OK")
    return verdict, round(ratio, 3), foreign


def request(wav_bytes):
    return {"contents": [{"role": "user", "parts": [
                {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(wav_bytes).decode("ascii")}},
                {"text": PROMPT}]}],
            "generationConfig": {"responseMimeType": "application/json", "responseSchema": SCHEMA,
                                 "thinkingConfig": {"thinkingLevel": "low"}}}


VERIFY_PROMPT = ("This recording comes from a French text-to-speech voice. It should say exactly, in French: «{text}»\n"
                 "Listen carefully. Is every word spoken in French (no English, nothing translated)? Does it say exactly "
                 "that text: no word missing, added, repeated or replaced by a different word, and every word pronounced "
                 "recognisably? Ignore punctuation, the spelling of names, written numbers versus words, and short "
                 "hesitation sounds. If anything differs, say precisely what you hear instead.")
VERIFY_SCHEMA = {"type": "OBJECT", "properties": {"all_french": {"type": "BOOLEAN"}, "matches": {"type": "BOOLEAN"},
                                                  "differences": {"type": "STRING"}},
                 "required": ["all_french", "matches", "differences"]}


def cost(usage, factor=1):
    i = usage.get("promptTokenCount", 0)
    o = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
    return (i * IN_PER_M + o * OUT_PER_M) / 1e6 * factor


def expected_texts(path):
    return {r["id"]: r["text"] for r in csv.DictReader(open(path, encoding="utf-8", newline=""))}


def select(a):
    exp = expected_texts(a.input)
    ids = [x.strip() for x in a.ids.split(",") if x.strip()] if a.ids else list(exp)
    audio = pathlib.Path(a.audio_dir)
    todo, missing = [], []
    for i in ids:
        f = audio / f"{i}.wav"
        (todo.append((i, f)) if f.exists() and i in exp else missing.append(i))
    if missing:
        print(f"  no take or no script line for {len(missing)} id(s): {', '.join(missing[:10])}{' …' if len(missing) > 10 else ''}")
    return exp, todo


class Results:
    def __init__(self, state_dir):
        self.csv = pathlib.Path(state_dir) / "voice_qa.csv"

    def load(self):
        return {r["id"]: r for r in csv.DictReader(open(self.csv, encoding="utf-8"))} if self.csv.exists() else {}

    def save(self, new_rows):
        rows = self.load()
        rows.update({r["id"]: r for r in new_rows})
        self.csv.parent.mkdir(parents=True, exist_ok=True)
        with open(self.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["id", "verdict", "ratio", "non_french", "expected", "transcript", "checked",
                                              "second", "differences"], extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted(rows.values(), key=lambda r: r["id"]))


def row(key, expected, data):
    try:
        d = json.loads(data)
        transcript, nf = d.get("transcript", ""), d.get("non_french") or []
    except (json.JSONDecodeError, AttributeError):
        transcript, nf = str(data), []
    verdict, ratio, foreign = judge(expected, transcript, nf)
    return {"id": key, "verdict": verdict, "ratio": ratio, "non_french": " | ".join(foreign), "expected": expected,
            "transcript": transcript, "checked": bv.now()}


def summary(rows, spent):
    by = {}
    for r in rows:
        by.setdefault(r["verdict"], []).append(r)
    print(f"\n{len(rows)} take(s) checked: " + ", ".join(f"{k} {len(v)}" for k, v in sorted(by.items())) + f". Cost ${spent:.4f}")
    for r in by.get("ENGLISH", []) + by.get("MISMATCH", []) + by.get("ERROR", []):
        print(f"  {r['verdict']:8s} {r['id']:26s} heard: {r['transcript'][:90]}" + (f"  [non-French: {r['non_french']}]" if r["non_french"] else ""))


# ---------------------------------------------------------------- commands
def cmd_live(a):
    exp, todo = select(a)
    todo = todo[:a.limit]
    from google.genai import types
    c, rows, spent = bv.get_client(), [], 0.0
    for key, f in todo:
        r = c.models.generate_content(model=a.model, contents=[types.Part.from_bytes(data=f.read_bytes(), mime_type="audio/wav"), PROMPT],
                                      config=types.GenerateContentConfig(response_mime_type="application/json", response_schema=SCHEMA,
                                                                         thinking_config=types.ThinkingConfig(thinking_level="low")))
        u = r.usage_metadata
        spent += cost({"promptTokenCount": u.prompt_token_count or 0, "candidatesTokenCount": u.candidates_token_count or 0,
                       "thoughtsTokenCount": u.thoughts_token_count or 0}, LIVE_FACTOR)
        rows.append(row(key, exp[key], r.text))
    Results(a.state_dir).save(rows)
    summary(rows, spent)
    return 0


def cmd_prepare(a):
    exp, todo = select(a)
    todo = todo[:a.limit]
    if not todo:
        print("Nothing to check.")
        return 1
    jl = pathlib.Path(a.jsonl)
    jl.parent.mkdir(parents=True, exist_ok=True)
    secs = 0.0
    with open(jl, "w", encoding="utf-8") as out:
        for key, f in todo:
            data = f.read_bytes()
            secs += max(0, len(data) - 44) / (2 * bv.PCM_RATE)
            out.write(json.dumps({"key": key, "request": request(data)}) + "\n")
    # ~32 audio tokens/s + ~150 prompt tokens in; ~60 transcript + ~150 thinking tokens out
    est = (secs * 32 + len(todo) * 150) * IN_PER_M / 1e6 + len(todo) * 210 * OUT_PER_M / 1e6
    print(f"{len(todo)} take(s), {secs / 60:.1f} min of audio → {bv.rel(jl)} ({jl.stat().st_size / 1e6:.0f} MB). "
          f"Estimated batch cost on {a.model}: ${est:.3f}. No API call was made.")
    return 0


def cmd_submit(a):
    jl = pathlib.Path(a.jsonl)
    if not jl.exists():
        bv.die("run prepare first")
    keys = [json.loads(l)["key"] for l in open(jl, encoding="utf-8") if l.strip()]
    if not a.yes:
        bv.die("not confirmed: pass --yes")
    c = bv.get_client()
    from google.genai import types
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    up = c.files.upload(file=str(jl), config=types.UploadFileConfig(display_name=f"menard-qa-{stamp}", mime_type="jsonl"))
    job = c.batches.create(model=a.model, src=up.name, config={"display_name": f"menard-qa-{stamp}"})
    jobs_f = pathlib.Path(a.state_dir) / "voice_qa_jobs.json"
    jobs = json.loads(jobs_f.read_text()) if jobs_f.exists() else []
    jobs.append({"name": job.name, "model": a.model, "created": bv.now(), "count": len(keys), "input": a.input,
                 "sha256": hashlib.sha256(jl.read_bytes()).hexdigest()})
    jobs_f.write_text(json.dumps(jobs, indent=2))
    print(f"Submitted {job.name} with {len(keys)} take(s). Next: status --wait, then download")
    return 0


def latest_job(a):
    jobs_f = pathlib.Path(a.state_dir) / "voice_qa_jobs.json"
    if a.job:
        return {"name": a.job if "/" in a.job else f"batches/{a.job}", "input": a.input}
    if not jobs_f.exists():
        bv.die("no submitted check jobs")
    return json.loads(jobs_f.read_text())[-1]


def cmd_status(a):
    rec, c, t0 = latest_job(a), bv.get_client(), time.time()
    while True:
        st = c.batches.get(name=rec["name"]).state.name
        print(f"{dt.datetime.now():%H:%M:%S} {rec['name']}: {st} ({int(time.time() - t0)}s)", flush=True)
        if not a.wait or st in bv.TERMINAL:
            return 0 if st != "JOB_STATE_FAILED" else 1
        time.sleep(a.interval)


def cmd_download(a):
    rec, c = latest_job(a), bv.get_client()
    job = c.batches.get(name=rec["name"])
    if job.state.name != "JOB_STATE_SUCCEEDED":
        print(f"{job.name} is {job.state.name}")
        return 1
    raw = c.files.download(file=job.dest.file_name)
    raw = raw if isinstance(raw, bytes) else raw.encode()
    exp, rows, spent = expected_texts(rec.get("input") or a.input), [], 0.0
    for line in raw.decode("utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        key, resp = d.get("key"), d.get("response") or {}
        spent += cost(resp.get("usageMetadata") or {})
        parts = (((resp.get("candidates") or [{}])[0].get("content") or {}).get("parts") or [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        if d.get("error") or not text:
            rows.append({"id": key, "verdict": "ERROR", "ratio": "", "non_french": "", "expected": exp.get(key, ""),
                         "transcript": json.dumps(d.get("error") or "no text")[:300], "checked": bv.now()})
        else:
            rows.append(row(key, exp.get(key, ""), text))
    Results(a.state_dir).save(rows)
    with open(pathlib.Path(a.state_dir) / "voice_qa_spend.csv", "a", encoding="utf-8") as f:
        f.write(f"{bv.now()},{job.name},{len(rows)},{spent:.6f}\n")
    summary(rows, spent)
    return 0


def passed(r):
    return r["verdict"] == "OK" or r.get("second") == "OK"


def cmd_rejudge(a):
    """Re-apply the comparison rules to stored transcripts (no API call)."""
    res = Results(a.state_dir)
    rows = list(res.load().values())
    for r in rows:
        if r["verdict"] != "ERROR":
            r["verdict"], r["ratio"], _ = judge(r["expected"], r["transcript"], r["non_french"].split(" | ") if r["non_french"] else [])
            if r["verdict"] != "OK" and r["non_french"]:
                r["verdict"] = "ENGLISH"
    res.save(rows)
    summary([r for r in rows], 0.0)
    return 0


def cmd_verify(a):
    """Second opinion, live, on every take that failed the blind check: given the scripted line, what differs?"""
    import concurrent.futures as cf
    from google.genai import types
    res = Results(a.state_dir)
    rows = res.load()
    todo = [r for r in rows.values() if r["verdict"] != "OK" and (a.force or not r.get("second"))]
    if a.ids:
        want = {x.strip() for x in a.ids.split(",")}
        todo = [r for r in rows.values() if r["id"] in want]
    c, spent = bv.get_client(), [0.0]
    audio = pathlib.Path(a.audio_dir)

    def one(r):
        f = audio / f"{r['id']}.wav"
        resp = c.models.generate_content(model=a.model, contents=[types.Part.from_bytes(data=f.read_bytes(), mime_type="audio/wav"),
                                                                   VERIFY_PROMPT.format(text=re.sub(r"<[^>]*>", "", r["expected"]).strip())],
                                         config=types.GenerateContentConfig(response_mime_type="application/json", response_schema=VERIFY_SCHEMA,
                                                                            thinking_config=types.ThinkingConfig(thinking_level="low")))
        u = resp.usage_metadata
        spent[0] += cost({"promptTokenCount": u.prompt_token_count or 0, "candidatesTokenCount": u.candidates_token_count or 0,
                          "thoughtsTokenCount": u.thoughts_token_count or 0}, LIVE_FACTOR)
        d = json.loads(resp.text)
        r["second"] = "OK" if d.get("all_french") and d.get("matches") else ("ENGLISH" if not d.get("all_french") else "BAD")
        r["differences"] = (d.get("differences") or "")[:300]
        return r

    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for r in ex.map(one, todo):
            pass
    res.save(list(rows.values()))
    bad = [r for r in todo if r["second"] != "OK"]
    print(f"{len(todo)} flagged take(s) re-checked: {len(todo) - len(bad)} fine on a second listen, {len(bad)} confirmed. Cost ${spent[0]:.4f}")
    for r in bad:
        print(f"  {r['second']:7s} {r['id']:28s} {r['differences'][:120]}")
    with open(pathlib.Path(a.state_dir) / "voice_qa_spend.csv", "a", encoding="utf-8") as f:
        f.write(f"{bv.now()},verify-live,{len(todo)},{spent[0]:.6f}\n")
    return 0


def cmd_flagged(a):
    rows = Results(a.state_dir).load()
    bad = [k for k, r in sorted(rows.items()) if not passed(r)]
    print(",".join(bad))
    return 0


def parser():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state-dir", default=str(STATE))
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("live", "prepare", "submit", "status", "download", "rejudge", "verify", "flagged"):
        p = sub.add_parser(name)
        p.add_argument("--input", default=str(ROOT / "audio/voices.csv"), help="CSV with id,…,text (the script)")
        p.add_argument("--model", default=MODEL)
        if name in ("live", "prepare", "verify"):
            p.add_argument("--ids", help="comma-separated ids (default: every take found / every flagged take)")
            p.add_argument("--audio-dir", default=str(bv.DEFAULT_OUT), help="where the <id>.wav takes are")
        if name == "verify":
            p.add_argument("--force", action="store_true", help="re-verify takes that already have a second opinion")
        if name in ("live", "prepare"):
            p.add_argument("--limit", type=int, default=5 if name == "live" else 2000)
        if name in ("prepare", "submit"):
            p.add_argument("--jsonl", default=str(STATE / "voice_qa_requests.jsonl"))
        if name == "submit":
            p.add_argument("--yes", action="store_true")
        if name in ("status", "download"):
            p.add_argument("--job")
        if name == "status":
            p.add_argument("--wait", action="store_true")
            p.add_argument("--interval", type=int, default=30)
    return ap


def main(argv=None):
    a = parser().parse_args(argv)
    return {"live": cmd_live, "prepare": cmd_prepare, "submit": cmd_submit, "status": cmd_status, "download": cmd_download,
            "rejudge": cmd_rejudge, "verify": cmd_verify, "flagged": cmd_flagged}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())

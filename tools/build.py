#!/usr/bin/env python3
"""Build everything from the single sources of truth: script/case1.json, script/case2.json

Outputs
  game/dist/index.html                the entry screen: Ménard's drawer of case folders (game/src/drawer.html)
  game/dist/who.html                  « Qui est Ménard ? »: who he is + how to play, FR and EN (game/src/who.html)
Per case (see CASES below)
  game/dist/case1.html · case2.html   playable game (open index.html in a browser)
  game/dist/assets/                   art + audio copied from art/final/ and audio/ (only files that exist, shared by every case)
  script/valise-rouge.md · perles-de-madame.md   readable script, FR + EN, with line IDs and stage directions
  script/lines.csv · lines2.csv       voice line sheet (one row per spoken line, with audio file names)
  script/vocab.md · vocab2.md         vocabulary audit: every French word, frequency, first appearance

Usage:  python3 tools/build.py            # every case
        python3 tools/build.py 2          # one case
"""
import csv, json, re, collections, pathlib, shutil, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent

# One entry per case. Audio is shared (audio/voice/<id>), so case 2+ line IDs carry a prefix (C2-) to stay unique.
# Optional "hidden": True builds the case as its own page but leaves it out of the drawer (index.html).
CASES = {
    1: {"json": "script/case1.json", "html": "game/dist/case1.html", "md": "script/valise-rouge.md", "csv": "script/lines.csv",
        "vocab": "script/vocab.md", "gloss": ["script/gloss.json"], "art": ["game/src/art.js"]},
    2: {"json": "script/case2.json", "html": "game/dist/case2.html", "md": "script/perles-de-madame.md", "csv": "script/lines2.csv",
        "vocab": "script/vocab2.md", "gloss": ["script/gloss.json", "script/gloss2.json"], "art": ["game/src/art.js", "game/src/art2.js"]},
    3: {"json": "script/case3.json", "html": "game/dist/case3.html", "md": "script/bruit-dans-la-cave.md", "csv": "script/lines3.csv",
        "vocab": "script/vocab3.md", "gloss": ["script/gloss.json", "script/gloss2.json", "script/gloss3.json"], "art": ["game/src/art.js", "game/src/art3.js"]},
    4: {"json": "script/case4.json", "html": "game/dist/case4.html", "md": "script/treize-desserts.md", "csv": "script/lines4.csv",
        "vocab": "script/vocab4.md", "gloss": ["script/gloss.json", "script/gloss2.json", "script/gloss4.json"], "art": ["game/src/art.js", "game/src/art4.js"]},
    5: {"json": "script/case5.json", "html": "game/dist/case5.html", "md": "script/diable-rouge.md", "csv": "script/lines5.csv",
        "vocab": "script/vocab5.md", "gloss": ["script/gloss.json", "script/gloss2.json", "script/gloss4.json", "script/gloss5.json"],
        "art": ["game/src/art.js", "game/src/art5.js"]},
    6: {"json": "script/case6.json", "html": "game/dist/case6.html", "md": "script/disque-de-shanghai.md", "csv": "script/lines6.csv",
        "vocab": "script/vocab6.md", "gloss": ["script/gloss.json", "script/gloss2.json", "script/gloss4.json", "script/gloss6.json"],
        "art": ["game/src/art.js", "game/src/art6.js"]},
    7: {"hidden": True,  # the owner is still reviewing it: remove this to file it in the drawer
        "json": "script/case7.json", "html": "game/dist/case7.html", "md": "script/passager-du-brouillard.md", "csv": "script/lines7.csv",
        "vocab": "script/vocab7.md", "gloss": ["script/gloss.json", "script/gloss2.json", "script/gloss4.json", "script/gloss6.json", "script/gloss7.json"],
        "art": ["game/src/art.js", "game/src/art7.js"]},
}
CFG, CASE, CH, GLOSS = None, None, None, None

# ---------- tap-a-word glosses (EN mode): script/gloss.json (+ per-case additions, later files win) ----------
# Same word pattern as engine.js frHTML(): letters, joined by ' ’ or - (l'inspecteur, grand-mère).
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿŒœ]+(?:['’-][A-Za-zÀ-ÖØ-öø-ÿŒœ]+)*")


def norm(w):
    return w.lower().replace("’", "'")


def expr_id(fr):
    """Stable audio ID for a tapped expression: E-<ascii slug>, e.g. 'oh là là' -> E-oh-la-la."""
    a = unicodedata.normalize("NFD", fr).encode("ascii", "ignore").decode()
    return "E-" + re.sub(r"[^a-z0-9]+", "-", a.lower()).strip("-")


def load_case(n):
    global CFG, CASE, CH, GLOSS, LINES
    CFG = CASES[n]
    CASE = json.loads((ROOT / CFG["json"]).read_text(encoding="utf-8"))
    CH = CASE["characters"]
    src = {"expressions": {}, "words": {}, "lines": {}}
    for g in CFG["gloss"]:
        f = ROOT / g
        if f.exists():
            d = json.loads(f.read_text(encoding="utf-8"))
            for k in src:
                src[k].update(d.get(k, {}))
    GLOSS = {"expr": sorted(({"k": k, "en": v, "id": expr_id(k)} for k, v in src["expressions"].items()),
                            key=lambda e: -len(e["k"].split())),  # longest first
             "words": src["words"], "lines": src["lines"]}
    CASE["gloss"] = GLOSS
    LINES = lines_in_order()


def name(who):
    return CH.get(who, {}).get("name", who)


# ---------- collect every spoken line in play order ----------
def lines_in_order():
    out = []  # (section, id, who, fr, en, act, emo)

    def add(section, l, who=None):
        if not l or "fr" not in l:
            return
        if re.search(r"\{(prêt|anglais)\}", l["fr"]) and l.get("id"):
            # gendered line: one recording per player gender (<id>.m / <id>.f)
            for g, forms in (("m", {"prêt": "prêt", "anglais": "anglais"}), ("f", {"prêt": "prête", "anglais": "anglaise"})):
                fr = re.sub(r"\{(prêt|anglais)\}", lambda m: forms[m.group(1)], l["fr"])
                out.append((section, f'{l["id"]}.{g}', who or l.get("who", "ISI"), fr, l.get("en", "") + f" (player: {g})", l.get("act", ""), l.get("emo", "")))
            return
        out.append((section, l.get("id", ""), who or l.get("who", "ISI"), l["fr"], l.get("en", ""), l.get("act", ""), l.get("emo", "")))
        if l.get("simple"):
            out.append((section, l.get("id", "") + ".simple", who or l.get("who", "ISI"), l["simple"], "(simpler rephrase for 'Pardon ?')", "", ""))

    for sc in CASE["scenes"]:
        sec = f'{sc["id"]} · {sc["title"]} · {sc["time"]}'
        for st in sc["steps"]:
            if st["t"] in ("line",):
                add(sec, st)
            elif st["t"] == "look":
                add(sec, st, "ISI")
            elif st["t"] == "q":
                add(sec, st)
                for i, o in enumerate(st["opts"]):
                    if o.get("fr"):  # the player's choice, repeated aloud by Isidore
                        add(sec, {"id": f'{st["id"]}-O{i}', "fr": o["fr"], "en": "(answer option)"}, "ISI")
                for r in st.get("replies", []):
                    add(sec, r, st["who"])
                if st.get("wrong"):
                    add(sec, st["wrong"], st["who"])
    inv = CASE["investigation"]
    sec = "HUB · L'enquête"
    add(sec, inv["intro"], "ISI")
    for k, q in inv["asks"].items():
        add(sec, q, "ISI")
    for who, qs in inv["people"].items():
        for k, a in qs.items():
            add(sec, a, who)
    for o in inv["objects"]:
        add(sec, o["say"], "ISI")
        if o.get("back"):
            add(sec, o["back"], "ISI")
    for key, r in inv["show"].items():
        who = key.split(":")[1] if ":" in key else "ISI"
        add(sec, r, who)
        if key == "default":  # the same reply in each witness's own voice: <id>-<who> (engine.js openShow falls back to <id>)
            for p in inv["people"]:
                add(sec, {**r, "id": f'{r["id"]}-{p}'}, p)
    R = CASE["reunion"]
    sec = "REU · La réunion"
    for k in ("intro", "qWho", "qWhere", "wrong"):
        add(sec, R[k], "ISI")
    for i, o in enumerate(R["qWhere"]["opts"]):
        add(sec, {"id": f'{R["qWhere"]["id"]}-O{i}', "fr": o["fr"], "en": "(answer option)"}, "ISI")
    for q in R.get("qMore", []):  # extra questions after qWhere (case 4); character options are not spoken
        add(sec, q, "ISI")
        for i, o in enumerate(q["opts"]):
            if isinstance(o, dict) and o.get("fr"):
                add(sec, {"id": f'{q["id"]}-O{i}', "fr": o["fr"], "en": "(answer option)"}, "ISI")
    for sc in CASE["finale"]:
        sec = f'{sc["id"]} · {sc["title"]} · {sc["time"]}'
        for st in sc["steps"]:
            if st["t"] == "line":
                add(sec, st)
    sec = "UI · Isidore's reactions"
    for k, v in CASE["ui"].items():
        for l in (v if isinstance(v, list) else [v]):
            add(sec, l, "ISI")
    # short utterances spoken by the engine (IDs derived from data keys; see engine.js speak())
    sec = "WORDS · tap an object"
    for k, w in CASE["words"].items():
        add(sec, {"id": f"W-{k}", "fr": w["fr"], "en": w["en"]}, "ISI")
    sec = "TAPS · tap a character"
    for k, c in CH.items():
        add(sec, {"id": f"TAP-{k}", "fr": c["tap"], "en": c.get("tapEn", "")}, "ISI")
    sec = "CLUES · notebook"
    for k, c in CASE["clues"].items():
        add(sec, {"id": f"CLUE-{k}", "fr": c["fr"], "en": c["en"]}, "ISI")
    sec = "DEDUCTIONS · notebook"
    for d in CASE["deductions"]:
        for it in d["items"]:
            add(sec, {"id": f'DED-{it["id"]}', "fr": it["text"].replace("___", it["ans"]), "en": "(solved sentence)"}, "ISI")
            for i, o in enumerate(it["opts"]):
                add(sec, {"id": f'DED-{it["id"]}-O{i}', "fr": o, "en": "(tile)"}, "ISI")
    sec = "EXPRESSIONS · tap a phrase (EN mode glosses it)"
    for e in GLOSS["expr"]:
        add(sec, {"id": e["id"], "fr": e["k"], "en": e["en"]}, "ISI")
    sec = "TIME · the clock"
    for t, say in CASE.get("times", {}).items():
        add(sec, {"id": f"TIME-{CASE['meta'].get('timeIdPrefix', '')}{t}", "fr": say, "en": t}, "ISI")  # engine.js TIME_ID
    return out


LINES = []


AUDIO_EXT = (".mp3", ".m4a", ".ogg", ".wav")


def image_size(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


def copy_asset(src, rel):
    dst = ROOT / "game/dist/assets" / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime or dst.stat().st_size != src.stat().st_size:
        shutil.copy2(src, dst)
    return "assets/" + rel


def collect_art():
    layers = json.loads((ROOT / "art/layers.json").read_text(encoding="utf-8"))
    avail = {}
    for aid, a in layers["assets"].items():
        if a.get("kind") == "sheet":  # source sheets are cut into their parts; only the parts ship
            continue
        f = ROOT / "art/final" / a["file"]
        if f.exists():
            size = image_size(f)
            if not size:
                print(f"  ! cannot read {f} (install Pillow: pip install -r requirements.txt)")
                continue
            avail[aid] = {"src": copy_asset(f, "art/" + a["file"]), "w": size[0], "h": size[1]}
    layers = {k: v for k, v in layers.items() if not k.startswith("_") and k != "assets"}
    layers["available"] = avail
    return layers


def collect_audio():
    """audio/voice/<id>[.slow|.simple].<ext>, audio/music/<cue>.<ext>, audio/amb/<cue>.<ext>, audio/sfx/<name>.<ext>
    (legacy: audio/<id>.mp3 at the top level is accepted too)."""
    out = {"voice": {}, "music": {}, "amb": {}, "sfx": {}}
    for kind, folder in (("voice", ROOT / "audio"), ("voice", ROOT / "audio/voice"), ("music", ROOT / "audio/music"),
                         ("amb", ROOT / "audio/amb"), ("sfx", ROOT / "audio/sfx")):
        if not folder.exists():
            continue
        for f in sorted(folder.iterdir()):
            if f.suffix.lower() in AUDIO_EXT and f.is_file():
                key = f.name[: -len(f.suffix)]
                out[kind][key] = copy_asset(f, f"audio/{kind}/{f.name}")
    return out


ART_AVAILABLE, AUDIO_AVAILABLE = {}, {}


def build_game():
    global ART_AVAILABLE, AUDIO_AVAILABLE
    layers, audio = collect_art(), collect_audio()
    ART_AVAILABLE, AUDIO_AVAILABLE = layers["available"], audio
    src = ROOT / "game/src"
    html = (src / "template.html").read_text(encoding="utf-8").replace("__TITLE__", CASE["meta"]["title"])
    html = html.replace("/*__STYLE__*/", (src / "style.css").read_text(encoding="utf-8"))
    html = html.replace("/*__CASE__*/", json.dumps(CASE, ensure_ascii=False))
    html = html.replace("/*__LAYERS__*/", json.dumps(layers, ensure_ascii=False))
    html = html.replace("/*__AUDIO__*/", json.dumps(audio, ensure_ascii=False))
    html = html.replace("/*__ART__*/", "\n".join((ROOT / f).read_text(encoding="utf-8") for f in CFG["art"]))
    html = html.replace("/*__ENGINE__*/", (src / "engine.js").read_text(encoding="utf-8"))
    (ROOT / "game/dist").mkdir(parents=True, exist_ok=True)
    (ROOT / CFG["html"]).write_text(html, encoding="utf-8")


def build_drawer():
    """game/dist/index.html: the entry screen. One folder per case in CASES order (= play order), linking to its page."""
    cases = []
    for n, cfg in CASES.items():
        if cfg.get("hidden"):
            continue
        meta = json.loads((ROOT / cfg["json"]).read_text(encoding="utf-8"))["meta"]
        cases.append({"n": meta["case"], "title": meta["title"], "level": meta["level"], "href": pathlib.Path(cfg["html"]).name,
                      "saveKey": meta.get("saveKey", "valise-rouge-save-v1")})  # engine.js uses the same default
    art = ROOT / "art/final/key/tiroir.webp"
    html = (ROOT / "game/src/drawer.html").read_text(encoding="utf-8")
    html = html.replace("/*__CASES__*/[]", json.dumps(cases, ensure_ascii=False))
    html = html.replace("__ART__", copy_asset(art, "art/key/tiroir.webp") if art.exists() else "")
    (ROOT / "game/dist/index.html").write_text(html, encoding="utf-8")
    print(f"entry screen built: game/dist/index.html ({len(cases)} cases{'' if art.exists() else '; no drawer art yet'})")


def build_who():
    """game/dist/who.html: "Qui est Ménard ?", the FAQ + how to play (game/src/who.html), linked from the drawer."""
    art = ROOT / "art/final/key/qui.webp"
    html = (ROOT / "game/src/who.html").read_text(encoding="utf-8")
    html = html.replace("__ART__", copy_asset(art, "art/key/qui.webp") if art.exists() else "")
    (ROOT / "game/dist/who.html").write_text(html, encoding="utf-8")
    print(f"who page built: game/dist/who.html{'' if art.exists() else ' (no picture yet)'}")


def build_csv():
    with open(ROOT / CFG["csv"], "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["line_id", "section", "speaker_id", "speaker", "french", "english_gloss", "direction", "emotion", "audio_file", "audio_file_slow", "status"])
        voice = AUDIO_AVAILABLE.get("voice", {})
        for sec, lid, who, fr, en, act, emo in LINES:
            status = "done" if lid in voice else "todo"
            w.writerow([lid, sec, who, name(who), fr, en, act, emo, f"audio/voice/{lid}.mp3", f"audio/voice/{lid}.slow.mp3", status])


def build_md():
    m = [f'# {CASE["meta"]["series"]} — Affaire n° {CASE["meta"]["case"]} : {CASE["meta"]["title"]}', "",
         f'*{CASE["meta"]["setting"]}* · Niveau {CASE["meta"]["level"]} · generated from `{CFG["json"]}` — do not edit by hand.', "",
         "Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check", ""]

    def L(l, who=None, prefix=""):
        who = who or l.get("who", "ISI")
        s = f'`{l.get("id","")}` **{name(who)}** — {prefix}**{l["fr"]}**  \n  *{l.get("en","")}*'
        if l.get("act"): s += f'  [{l["act"]}]'
        if l.get("plant"): s += f'  🌱 {l["plant"]}'
        if l.get("simple"): s += f'  \n  ↳ *Pardon ?* → **{l["simple"]}**'
        return s

    for sc in CASE["scenes"] + [None] + CASE["finale"]:
        if sc is None:
            inv = CASE["investigation"]
            m += ["", "---", "", "## L'enquête (investigation hub)", "", L(inv["intro"], "ISI"), "", "### Questions (Isidore asks, the witness answers)", ""]
            m += ["| | " + " | ".join(f'{q["icon"]} {q["fr"]}' for q in inv["asks"].values()) + " |", "|---|---|---|---|"]
            for who, qs in inv["people"].items():
                cells = []
                for k in ("ou", "quoi", "qui"):
                    a = qs[k]
                    cells.append(f'**{a["fr"]}**<br>*{a["en"]}*' + (f' 📌`{a["clue"]}`' if a.get("clue") else ""))
                m.append(f"| **{name(who)}** | " + " | ".join(cells) + " |")
            m += ["", "### Objects (close-ups)", ""]
            for o in inv["objects"]:
                m.append(f'- **{o["label"]}** — {L(o["say"], "ISI")}' + (f' 📌`{o["clue"]}`' if o.get("clue") else ""))
                if o.get("back"): m.append(f'  - ↻ back: {L(o["back"], "ISI")} 📌`{o["clueBack"]}`')
            m += ["", "### Montrer (show an object to someone)", ""]
            for k, r in inv["show"].items():
                m.append(f'- `{k}` → **{r["fr"]}** — *{r["en"]}*' + (f' 📌`{r["clue"]}`' if r.get("clue") else ""))
            m += ["", "### Clues", ""]
            for k, c in CASE["clues"].items():
                m.append(f'- `{k}` {c["icon"]} **{c["fr"]}** — *{c["en"]}*')
            m += ["", "### Deductions (notebook)", ""]
            for d in CASE["deductions"]:
                m.append(f'**{d["id"]} · {d["title"]}**{" (bonus)" if d.get("bonus") else ""} — unlocks with: {", ".join(d["requires"])}')
                for it in d["items"]:
                    m.append(f'- {it["text"].replace("___", "**[" + it["ans"] + "]**")}  — options: {" / ".join(it["opts"])}')
                m.append("")
            R = CASE["reunion"]
            m += ["### La réunion", "", L(R["intro"], "ISI"), "", L(R["qWho"], "ISI") + f'  → answer: **{name(R["qWho"]["ans"])}**', "",
                  L(R["qWhere"], "ISI") + f'  → answer: **{R["qWhere"]["opts"][R["qWhere"]["ans"]]["fr"]}**', ""]
            for q in R.get("qMore", []):
                a = name(q["ans"]) if isinstance(q["ans"], str) else q["opts"][q["ans"]]["fr"]
                m += [L(q, "ISI") + f'  → answer: **{a}**', ""]
            m += [L(R["wrong"], "ISI"), "", "---", ""]
            continue
        m += ["", f'## {sc["id"]} · {sc["title"]} — {sc["time"]}', ""]
        r = sc["render"]
        m.append(f'> Setting: `{r.get("place")}` · present: {", ".join(name(w) for w in r.get("who", []))}')
        m.append("")
        for st in sc["steps"]:
            if st["t"] == "line":
                m.append("- " + L(st))
            elif st["t"] == "look":
                m.append(f'- 👁 `{st["id"]}` **Isidore — {st["fr"]}** *(freeze-frame: the player explores the panel)*' + (f'  🌱 {st["plant"]}' if st.get("plant") else ""))
            elif st["t"] == "set":
                m.append(f'- ⚙️ *scene change: {json.dumps(st["r"], ensure_ascii=False)}*')
            elif st["t"] == "q":
                opts = []
                for i, o in enumerate(st["opts"]):
                    lab = name(o["who"]) if o.get("who") else f'{o.get("icon","")} {o["fr"]}'
                    if not st.get("any") and i == st["ans"]: lab = f"✅ {lab}"
                    opts.append(lab)
                m.append(f'- ❓ {L(st)}  \n  options: {" · ".join(opts)}' + (f'  🌱 {st["plant"]}' if st.get("plant") else ""))
                for rr in st.get("replies", []):
                    m.append("  - reply: " + L(rr, st["who"]))
                if st.get("wrong"):
                    m.append("  - if wrong: " + L(st["wrong"], st["who"]))
    (ROOT / CFG["md"]).write_text("\n".join(m) + "\n", encoding="utf-8")


def build_vocab():
    tok = re.compile(r"[a-zàâäçéèêëîïôöùûüÿœæ'-]+", re.I)
    first, freq = {}, collections.Counter()
    for sec, lid, who, fr, *_ in LINES:
        # story lines only (as in v0.1): skip rephrasings, the 2nd gender take, and engine utterances
        if lid.endswith((".simple", ".f")) or re.match(r"(W|E|TAP|CLUE|DED|TIME)-", lid) or re.search(r"-O\d+$", lid):
            continue
        for w in tok.findall(fr.lower().replace("’", "'")):
            for part in re.split(r"(?<=')", w):  # l'inspecteur -> l' + inspecteur
                part = part.strip("-'") if not part.endswith("'") else part
                if not part or part == "zzzz":
                    continue
                freq[part] += 1
                first.setdefault(part, lid)
    rows = sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))
    m = [f'# Vocabulary audit — {CASE["meta"]["title"]}', "", "Generated by `tools/build.py`. Counts every word form in spoken lines (excluding 'Pardon ?' rephrasings).", "",
         f"- Distinct word forms: **{len(rows)}**", f"- Total tokens: **{sum(freq.values())}**",
         f"- Forms heard only once: **{sum(1 for _, c in rows if c == 1)}** (candidates for more recycling, or fine if supported by the picture)", "",
         "| word | count | first heard |", "|---|---|---|"]
    m += [f"| {w} | {c} | `{first[w]}` |" for w, c in rows]
    (ROOT / CFG["vocab"]).write_text("\n".join(m) + "\n", encoding="utf-8")


def check_gloss():
    """Every word the player can tap needs an English gloss."""
    missing = collections.Counter()
    for sec, lid, who, fr, *_ in LINES:
        for w in WORD_RE.findall(fr):
            if norm(w) not in GLOSS["words"]:
                missing[norm(w)] += 1
    if missing:
        print(f"⚠ gloss: {len(missing)} word(s) without English in {' / '.join(CFG['gloss'])}: " + ", ".join(sorted(missing)))


def check_collisions(seen):
    """Cases share audio/voice/<id>: the same ID must always mean the same French."""
    for sec, lid, who, fr, *_ in LINES:
        if lid in seen and seen[lid][0] != fr:
            print(f"⚠ audio ID {lid} is used by case {seen[lid][1]} for « {seen[lid][0]} » and here for « {fr} »")
        seen.setdefault(lid, (fr, CASE["meta"]["case"]))


if __name__ == "__main__":
    which = [int(a) for a in sys.argv[1:]] or list(CASES)
    seen = {}
    for n in CASES:  # collisions are checked against every case, even when building one
        load_case(n); check_collisions(seen)
    for n in which:
        load_case(n)
        build_game(); build_csv(); build_md(); build_vocab(); check_gloss()
        nv = sum(1 for l in LINES if l[1] in AUDIO_AVAILABLE["voice"])
        print(f"case {n} built: {CFG['html']} · {CFG['md']} · {CFG['csv']} ({len(LINES)} lines) · {CFG['vocab']}")
        print(f"  art: {len(ART_AVAILABLE)} layers in art/final/ · voice: {nv}/{len(LINES)} lines recorded · music: {len(AUDIO_AVAILABLE['music'])} cues · ambience: {len(AUDIO_AVAILABLE['amb'])} · sfx: {len(AUDIO_AVAILABLE['sfx'])}")
    build_drawer()
    build_who()

#!/usr/bin/env python3
"""Write the game's audio jobs as CSVs for the batch tools (no API call).

    python3 tools/game_audio_csv.py          # → audio/voices.csv (id,voice,style,text), audio/music.csv (id,model,prompt)
    python3 tools/game_audio_csv.py --case 2 # → audio/voices2.csv, audio/music2.csv (case 2 lines; cues marked "case": 2)

voices.csv has one row per take that tools/voices.py would record: every line of script/lines.csv (run
tools/build.py first) with the voice and acting from audio/cast.json, plus a <id>.slow row for each story line.
music.csv has the 9 cues of audio/music-cues.json (prompt + the shared suffix) on the 30-second clip model,
which is what the game loops. Edit the model column to use lyria-3.5 for a cue.
"""
import csv, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASE_NO = int(sys.argv[sys.argv.index("--case") + 1]) if "--case" in sys.argv else 1
SUFFIX = "" if CASE_NO == 1 else str(CASE_NO)
os.environ["MENARD_LINES"] = f"script/lines{SUFFIX}.csv"
sys.path.insert(0, str(ROOT / "tools"))
import voices  # noqa: E402  (same casting and acting rules as the live TTS tool)


def is_story(lid):
    return not re.match(r"(W|TAP|CLUE|DED|TIME)-", lid) and not re.search(r"-O\d+$", lid)


def voice_rows():
    rows = []
    for r in voices.load_lines():
        for slow in ([False, True] if is_story(r["line_id"]) else [False]):
            j = voices.plan(r, slow)
            if j:
                rows.append({"id": j["id"], "voice": j["voice"], "style": j["style"] or "", "text": j["text"]})
    return rows


def music_rows():
    cues = json.loads((ROOT / "audio/music-cues.json").read_text(encoding="utf-8"))
    return [{"id": cue, "model": cues["model"], "prompt": f'{v["prompt"]} {cues["suffix"]}'} for cue, v in cues["music"].items()
            if v.get("case", 1) == CASE_NO]


def write(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def main():
    write(ROOT / f"audio/voices{SUFFIX}.csv", ["id", "voice", "style", "text"], voice_rows())
    write(ROOT / f"audio/music{SUFFIX}.csv", ["id", "model", "prompt"], music_rows())


if __name__ == "__main__":
    main()

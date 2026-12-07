#!/usr/bin/env python3
"""Render every scene state the game can show, to check art placement by eye (and to tune it).

Walks the scenes and finale of the case script, applies each `set` step in order (like the engine), and renders every
DISTINCT render state with the built game's own art code (window.ART, so it is exactly what the player sees).

  .venv/bin/python tools/scene_states.py
      → tools/shots/states/<label>.png for every state + tools/shots/states/SHEET.jpg (labelled contact sheet)
        Labels: S04 = the scene's opening state, S04.2 = after its first `set` step, …

  .venv/bin/python tools/scene_states.py --tune S05 --crop 560,200,860,560 \\
        "" "CH.restaurant.x.ODE=735" "CH.restaurant.x.ODE=735; CH.restaurant.dy.ODE=-8"
      → tools/shots/states/TUNE-S05.jpg: the same state once per JS tweak, side by side (cropped, labelled).
        In a tweak, L = the embedded art/layers.json, P = L.props, CH = L.characters, BG = L.backgrounds.
        Copy the winning numbers into art/layers.json, then rebuild (python3 tools/build.py).

Run tools/build.py first: it reads game/dist/case1.html (case2.html with --case). See docs/new-case-checklist.md (placement pass).
"""
import argparse, copy, io, json, pathlib, sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playtest import CHROME  # same browser lookup as the play-through

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "tools/shots/states"


def states(case):
    """[(label, render state)] — every distinct state, in play order."""
    out, seen = [], set()
    for sc in case["scenes"] + case.get("finale", []):
        R = copy.deepcopy(sc["render"]); R["time"] = sc.get("time")
        k = 1
        def add():
            key = json.dumps(R, sort_keys=True)
            if key not in seen:
                seen.add(key); out.append((sc["id"] + ("" if k == 1 else f".{k}"), copy.deepcopy(R)))
        add()
        for st in sc.get("steps", []):
            if st.get("t") == "set":
                R.update(copy.deepcopy(st["r"])); k += 1; add()
    return out


HTML = ROOT / "game/dist/case1.html"


def shoot(pg, R, tweak=""):
    pg.goto(HTML.as_uri())
    if tweak:  # mutate the embedded layers in place (art.js keeps references to them)
        pg.evaluate("js => { const L = window.LAYERS, P = L.props, CH = L.characters, BG = L.backgrounds; eval(js); }", tweak)
    pg.evaluate("R => { document.body.innerHTML = '<div id=x style=\"width:1000px;height:560px\">' + ART.render(R) + '</div>';"
                " document.body.style.margin = 0; }", R)
    pg.wait_for_timeout(300)
    return Image.open(io.BytesIO(pg.locator("#x svg").screenshot())).convert("RGB")


def sheet(tiles, cols, path):
    w, h = tiles[0][1].size
    rows = (len(tiles) + cols - 1) // cols
    M = Image.new("RGB", (w * cols, (h + 22) * rows), "white")
    d = ImageDraw.Draw(M)
    for i, (label, im) in enumerate(tiles):
        x, y = (i % cols) * w, (i // cols) * (h + 22)
        M.paste(im, (x, y + 22)); d.text((x + 6, y + 5), label, fill=(180, 0, 0))
    M.save(path, quality=88)
    return M.size


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--case", default="script/case1.json", help="script/case2.json → reads game/dist/case2.html, writes tools/shots/states2/")
    ap.add_argument("--tune", metavar="LABEL", help="state label to tune (e.g. S05 or S04.2)")
    ap.add_argument("--crop", help="x0,y0,x1,y1 in scene units (1000x560)")
    ap.add_argument("tweaks", nargs="*", help="JS tweaks for --tune ('' = as is)")
    a = ap.parse_args()
    global HTML, OUT
    case = json.loads((ROOT / a.case).read_text(encoding="utf-8"))
    n = case["meta"]["case"]
    if n != 1:
        HTML, OUT = ROOT / f"game/dist/case{n}.html", ROOT / f"tools/shots/states{n}"
    ST = states(case) + [("HUB", dict(case["investigation"]["render"]))]
    OUT.mkdir(parents=True, exist_ok=True)
    crop = tuple(int(v) for v in a.crop.split(",")) if a.crop else None
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1000, "height": 560})
        if a.tune:
            R = dict(ST)[a.tune] if a.tune in dict(ST) else sys.exit(f"no state {a.tune}; have: {', '.join(l for l, _ in ST)}")
            tiles = []
            for t in (a.tweaks or [""]):
                im = shoot(pg, R, t)
                tiles.append((t or "(as is)", im.crop(crop) if crop else im))
            path = OUT / f"TUNE-{a.tune}.jpg"
            print(path.relative_to(ROOT), sheet(tiles, min(4, len(tiles)), path))
        else:
            tiles = []
            for label, R in ST:
                im = shoot(pg, R)
                im.save(OUT / f"{label}.png")
                tiles.append((label, im.resize((500, 280))))
            print(f"{len(ST)} states →", (OUT / "SHEET.jpg").relative_to(ROOT), sheet(tiles, 3, OUT / "SHEET.jpg"))
        b.close()


if __name__ == "__main__":
    main()

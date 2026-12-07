#!/usr/bin/env python3
"""Render composition guides for Nano Banana Pro → art/layout/*.png

Each guide is the EMPTY placeholder scene (no people, no luggage) at 1920x1080, drawn by the
game's own SVG code. Attach it to a BG-* prompt as the *composition* reference ("same layout,
new drawing"), so the generated room puts the window, door, rack, bench, sign and clock where
the game's tap-zones and engine-drawn text expect them (art/layers.json).

Also renders a character line-up guide (relative heights) from the placeholder figures.

Usage: python3 tools/render_layouts.py   (needs: pip install -r requirements.txt; builds first)
"""
import pathlib, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from playtest import CHROME  # same Chrome detection
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "art/layout"; OUT.mkdir(parents=True, exist_ok=True)

GUIDES = {
    "BG-compartiment":                {"place": "compartiment", "curtain": "open"},
    "BG-compartiment-closed":         {"place": "compartiment", "curtain": "closed"},
    "BG-compartiment-station":        {"place": "compartiment", "curtain": "open", "station": " "},
    "BG-compartiment-closed-station": {"place": "compartiment", "curtain": "closed", "station": " "},
    "BG-quai-ostende":                {"place": "quai_ostende", "time": "9h50"},
    "BG-quai-bruxelles":              {"place": "quai_bruxelles", "time": "11h50"},
    "BG-restaurant":                  {"place": "restaurant", "time": "10h50"},
}


def main():
    subprocess.run([sys.executable, str(ROOT / "tools/build.py")], check=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME) if CHROME else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        pg.goto((ROOT / "game/dist/case1.html").as_uri())
        for name, R in GUIDES.items():
            R = dict(R, who=[], empty=True)
            pg.evaluate("""R => {
              document.body.innerHTML = '<div id="g" style="width:1920px;height:1080px;overflow:hidden;background:#fff"></div>';
              const svg = ART.render(R).replace('<svg ', '<svg preserveAspectRatio="xMidYMid slice" style="width:1920px;height:1080px;display:block" ');
              document.getElementById('g').innerHTML = svg;
              document.querySelectorAll('.rain').forEach(e => e.style.animation = 'none');
            }""", R)
            pg.locator("#g").screenshot(path=str(OUT / f"{name}.png"))
            print(f"  ✓ art/layout/{name}.png")
        # line-up: relative heights of the cast (standing), for model sheets / poses
        pg.evaluate("""() => {
          const ids = ['ISI','CON','BAS','MOR','JUL','POR','ODE','GER','TOT'];
          let s = '<svg viewBox="0 0 1000 560" style="width:1920px;height:1080px;display:block;background:#fff" xmlns="http://www.w3.org/2000/svg">';
          s += '<line x1="0" y1="520" x2="1000" y2="520" stroke="#999" stroke-width="2"/>';
          ids.forEach((id, i) => { s += ART.figure(id, 70 + i * 107, 520, { standing: true }); s += `<text x="${70 + i * 107}" y="548" font-size="16" text-anchor="middle" font-family="Georgia">${id}</text>`; });
          document.body.innerHTML = '<div id="g">' + s + '</svg></div>';
        }""")
        pg.locator("#g").screenshot(path=str(OUT / "LINEUP.png"))
        print("  ✓ art/layout/LINEUP.png")
        b.close()


if __name__ == "__main__":
    main()

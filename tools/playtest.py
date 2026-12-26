#!/usr/bin/env python3
"""Automated play-through of a case (headless Chrome via Playwright): game/dist/case1.html or case2.html,
starting and ending at the entry screen (game/dist/index.html, the drawer of case folders).
Plays the whole case: answers every question correctly, interrogates everyone,
examines every object, solves every deduction, accuses, watches the finale.
Fails on any JS error. Screenshots go to tools/shots/.

Usage: python3 tools/playtest.py          # case 1
       python3 tools/playtest.py --case 2 # case 2 (screenshots in tools/shots/case2/)
       python3 tools/playtest.py --phone  # the same play-through on a phone held sideways (Pixel-sized touch screen,
                                          # 915×360): checks at every step that the whole game fits on the screen
                                          # (no scrolling; dialogue box, ▶ and answers fully visible). Shots in …/phone/
"""
import json, os, pathlib, shutil, sys
from playwright.sync_api import sync_playwright

CHROME_CANDIDATES = [
    os.environ.get("CHROME_PATH", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
    shutil.which("google-chrome") or "", shutil.which("chromium") or "",
]
CHROME = next((c for c in CHROME_CANDIDATES if c and os.path.exists(c)), None)

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASE_NO = int(sys.argv[sys.argv.index("--case") + 1]) if __name__ == "__main__" and "--case" in sys.argv else 1  # (imported by scene_states.py, which has its own --case)
CASE = json.loads((ROOT / f"script/case{CASE_NO}.json").read_text(encoding="utf-8"))
HTML = ROOT / f"game/dist/case{CASE_NO}.html"
DRAWER = ROOT / "game/dist/index.html"  # the entry screen
sys.path.insert(0, str(ROOT / "tools"))
import build as _build  # noqa: E402  (CASES: a "hidden" case has its own page but no folder in the drawer yet)
HIDDEN = bool(_build.CASES.get(CASE_NO, {}).get("hidden"))
PHONE = __name__ == "__main__" and "--phone" in sys.argv
VIEW = {"width": 915, "height": 360} if PHONE else {"width": 1100, "height": 900}
SHOTS = ROOT / ("tools/shots" if CASE_NO == 1 else f"tools/shots/case{CASE_NO}") / ("phone" if PHONE else ""); SHOTS.mkdir(parents=True, exist_ok=True)
errors = []
# phone mode: everything the player needs is on the screen, nothing scrolls the page
FIT_JS = """() => {
  const W = innerWidth, H = innerHeight, d = document.documentElement, bad = [];
  if (d.scrollWidth > W + 1 || d.scrollHeight > H + 1) bad.push(`page scrolls: ${d.scrollWidth}x${d.scrollHeight} > ${W}x${H}`);
  const m = document.querySelector('#modal'), modal = !!m && !m.hidden;
  for (const s of modal ? ['.modal-in'] : ['#stage', '#box', '#next', '#opts', '#bar']) {
    const e = document.querySelector(s); if (!e || e.closest('[hidden]') || !e.offsetParent) continue;
    const r = e.getBoundingClientRect(), t = s === '#stage' ? 10 : 1;  // (the picture shakes a few pixels on a wrong answer)
    if (r.left < -t || r.top < -t || r.right > W + t || r.bottom > H + t) bad.push(`${s} off screen: ${Math.round(r.left)},${Math.round(r.top)} → ${Math.round(r.right)},${Math.round(r.bottom)}`);
  }
  const hub = document.querySelector('#hub');
  if (hub && !modal && !hub.hidden && hub.getBoundingClientRect().top > H - 40) bad.push('investigation panel below the screen');
  return bad;
}"""


def main():
    with sync_playwright() as p:
        # uses your installed Chrome; set CHROME_PATH to override (or run `playwright install chromium`)
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"]) if CHROME else p.chromium.launch()
        ctx = b.new_context(viewport=VIEW, is_mobile=True, has_touch=True, device_scale_factor=2) if PHONE else b.new_context(viewport=VIEW)
        pg = ctx.new_page()
        fit_fails = {}

        def fit(where):
            if not PHONE: return
            for msg in pg.evaluate(FIT_JS): fit_fails.setdefault(msg.split(':')[0], f"{where}: {msg}")
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
        # ---- entry screen: the drawer has one folder per case; this case's folder opens its card and its page
        if HIDDEN:  # not filed in the drawer yet: open its page directly
            pg.goto(HTML.as_uri()); pg.wait_for_selector('[data-g="f"]')
        else:
            pg.goto(DRAWER.as_uri())
            n = len(pg.query_selector_all(".tab"))
            assert n >= CASE_NO, f"drawer shows {n} folders, expected at least {CASE_NO}"
            pg.click(f'.tab[data-i="{CASE_NO - 1}"]')
            assert pg.get_attribute("#card .go", "href") == HTML.name, "the folder's card should link to " + HTML.name
            fit("drawer"); pg.screenshot(path=str(SHOTS / "00-drawer.png"))
            pg.click("#card .go"); pg.wait_for_selector('[data-g="f"]')
        assert pg.url.endswith(HTML.name), pg.url
        fit("title"); pg.screenshot(path=str(SHOTS / "00-title.png"))
        pg.click('[data-g="f"]')
        shot_scenes = set()

        def G():
            return pg.evaluate("window.__G()")

        def opts():
            pg.wait_for_selector("#opts:not(.busy)", timeout=6000)
            return pg.query_selector_all("#opts .opt")

        # ---- story ----
        for _ in range(400):
            g = G()
            if g["phase"] != "story":
                break
            pg.wait_for_selector("#card", state="hidden", timeout=5000)
            g = G()
            sc = CASE["scenes"][g["si"]]
            fit(f'{sc["id"]} step {g["st"]}')
            if sc["id"] not in shot_scenes and g["st"] > 2:
                shot_scenes.add(sc["id"]); pg.screenshot(path=str(SHOTS / f"{sc['id']}.png"))
            step = sc["steps"][g["st"]] if g["st"] < len(sc["steps"]) else None
            if step and step["t"] == "q" and pg.is_visible("#opts"):
                btns = opts()
                if not step.get("any"):
                    btns[(step["ans"] + 1) % len(btns)].click()  # one wrong answer first
                    btns = opts(); fit(f'{sc["id"]} step {g["st"]} options')
                    assert pg.is_visible("#opts"), "options should stay after a wrong answer"
                    btns[step["ans"]].click()
                else:
                    btns[-1].click()
                pg.wait_for_selector("#next:not([hidden])", timeout=6000)
                pg.click("#next")
            else:
                if step and step["t"] == "look":
                    pg.click("#scene svg", position={"x": 300, "y": 200})  # tap something
                pg.click("#next")
        assert G()["phase"] == "hub", f"expected hub, got {G()['phase']}"
        pg.wait_for_timeout(300)
        fit("hub"); pg.screenshot(path=str(SHOTS / "hub.png"))
        pg.click("#fr .w >> nth=0")  # tap a word of the line
        # EN mode: tapping a word shows ONLY that word's English (no full-line translation anywhere)
        pg.click("#enBtn"); pg.click("#fr .w >> nth=0")
        assert pg.inner_text(".gloss").strip(), "EN mode: tapped word has no gloss"
        assert not pg.query_selector("#en"), "the full English line should be gone"
        pg.click("#enBtn")

        # ---- investigation ----
        for who, qs in CASE["investigation"]["people"].items():
            pg.click(f'.person[data-p="{who}"]')
            for k in CASE["investigation"]["asks"]:
                pg.click(f'.act[data-a="{k}"]'); pg.wait_for_selector("#fr br", state="attached", timeout=9000); fit(f"ask {who} {k}")
        for o in CASE["investigation"]["objects"]:
            pg.click(f'.obj[data-o="{o["id"]}"]')
            if o.get("back"):
                pg.click("#flip"); pg.wait_for_timeout(200)
                if o["id"] == "dessin": pg.screenshot(path=str(SHOTS / "telegram.png"))
            fit(f"object {o['id']}"); pg.screenshot(path=str(SHOTS / f"obj-{o['id']}.png"))
            pg.click("#closeModal")
        # show every item that has a reaction (clue-giving ones included)
        for key in CASE["investigation"]["show"]:
            if key == "default": continue
            item, who = key.split(":")
            if item not in G()["clues"]: continue
            pg.click(f'.person[data-p="{who}"]'); pg.click('.act[data-a="show"]')
            # "Montrer" lists only the clues this person reacts to (never one answered by "Je ne sais pas")
            listed = {b.get_attribute("data-c") for b in pg.query_selector_all("#modalBody [data-c]")}
            real = {c for c in G()["clues"] if CASE["clues"][c].get("showable") and f"{c}:{who}" in CASE["investigation"]["show"]}
            assert listed == real, f"Montrer to {who}: listed {listed}, reactions {real}"
            pg.click(f'#modalBody [data-c="{item}"]')
        missing = [c for c in CASE["clues"] if c not in G()["clues"]]
        assert not missing, f"clues not found: {missing}"

        # ---- deductions ----
        pg.click("#carnetBtn")
        pg.click('.tab[data-t="ded"]')
        fit("carnet"); pg.screenshot(path=str(SHOTS / "carnet-empty.png"))
        # a hint must be readable in front of the open notebook (taps go through a toast, so it is made solid while we look)
        pg.click("#modalBody .hint >> nth=0"); pg.wait_for_timeout(450)
        assert pg.evaluate("(() => { const t = document.querySelector('#toast'); if (t.hidden) return false; t.style.pointerEvents = 'auto'; const r = t.getBoundingClientRect(), e = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); t.style.pointerEvents = ''; return !!e && !!e.closest('#toast'); })()"), "the 💡 hint is hidden behind the notebook"
        pg.evaluate("document.querySelector('#toast').hidden = true")
        for d in CASE["deductions"]:
            # first: deliberately check with nothing filled -> must not solve
            pg.click(f'.check[data-d="{d["id"]}"]')
            assert d["id"] not in G()["solved"]
            for it in d["items"]:
                pg.click(f'.blank[data-d="{d["id"]}"][data-i="{it["id"]}"]')
                pg.click(f'.picker .chip >> nth={it["opts"].index(it["ans"])}')
                assert (G()["ded"].get(d["id"]) or {}).get(it["id"]) == it["ans"]
            pg.click(f'.check[data-d="{d["id"]}"]')
            assert d["id"] in G()["solved"], f'{d["id"]} not solved'
        pg.screenshot(path=str(SHOTS / "carnet-solved.png"))
        pg.click('.tab[data-t="souv"]'); pg.screenshot(path=str(SHOTS / "souvenirs.png"))
        pg.click('.tab[data-t="mots"]'); pg.screenshot(path=str(SHOTS / "mots.png"))
        pg.click("#closeModal")

        # ---- replay a memory then come back ----
        pg.click("#carnetBtn"); pg.click('.tab[data-t="souv"]'); pg.click(f'.souv-list li[data-s="{CASE["scenes"][1]["id"]}"]')
        pg.wait_for_selector("#card", state="hidden", timeout=5000)
        for _ in range(60):
            g = G()
            if g["phase"] == "hub" and not g["replay"]: break
            if pg.is_visible("#opts"):
                sc = CASE["scenes"][g["si"]]; step = sc["steps"][g["st"]]
                opts()[0 if step.get("any") else step["ans"]].click()
                pg.wait_for_selector("#next:not([hidden])", timeout=6000)
            pg.click("#next")
        assert G()["phase"] == "hub", "replay did not return to hub"

        # ---- réunion ----
        pg.wait_for_selector("#reuBtn:not([disabled])")
        pg.click("#reuBtn", force=True); pg.click("#next")
        fit("reunion"); pg.screenshot(path=str(SHOTS / "reunion.png"))
        R = CASE["reunion"]
        whos = R["qWho"]["opts"]
        opts()[0].click()  # wrong (Bastin)
        assert G()["phase"] == "reunion"
        opts()[whos.index(R["qWho"]["ans"])].click()
        pg.wait_for_timeout(200)
        opts()[R["qWhere"]["ans"]].click()
        for q in R.get("qMore", []):  # extra questions (case 4): one wrong answer first, then the right one
            snip = json.dumps("".join(q["fr"].split())[:12])  # the question is on screen (spaces may differ in the word spans)
            pg.wait_for_function(f"(document.querySelector('#fr') || {{}}).textContent && document.querySelector('#fr').textContent.replace(/\\s+/g, '').includes({snip})", timeout=8000)
            pg.wait_for_selector("#opts .opt", timeout=6000)
            right = q["opts"].index(q["ans"]) if isinstance(q["ans"], str) else q["ans"]
            opts()[(right + 1) % len(q["opts"])].click(); pg.wait_for_timeout(300)
            assert G()["phase"] == "reunion"
            opts()[right].click(); pg.wait_for_timeout(300)
        pg.wait_for_function("window.__G().phase === 'finale'", timeout=6000)
        # ---- finale ----
        for _ in range(240):
            g = G()
            if g["phase"] == "end": break
            pg.wait_for_selector("#card", state="hidden", timeout=5000)
            fit(f'finale {g["si"]} step {g["st"]}')
            if g["phase"] == "finale" and g["st"] == 9 and g["si"] == 0: pg.screenshot(path=str(SHOTS / "finale-1.png"))
            if g["phase"] == "finale" and g["st"] == 2 and g["si"] == 1: pg.screenshot(path=str(SHOTS / "finale-2.png"))
            if g["phase"] == "finale" and g["si"] == len(CASE["finale"]) - 1 and g["st"] == len(CASE["finale"][-1]["steps"]) - 1: pg.screenshot(path=str(SHOTS / "finale-last.png"))
            fstep = CASE["finale"][g["si"]]["steps"][g["st"]] if g["phase"] == "finale" and g["st"] < len(CASE["finale"][g["si"]]["steps"]) else None
            if fstep and fstep["t"] == "q" and pg.is_visible("#opts"):  # an interactive finale (case 3: directions in the dark)
                btns = opts()
                if not fstep.get("any"):
                    btns[(fstep["ans"] + 1) % len(btns)].click(); btns = opts(); btns[fstep["ans"]].click()
                else:
                    btns[-1].click()
                pg.wait_for_selector("#next:not([hidden])", timeout=6000)
            pg.click("#next")
        assert G()["phase"] == "end"
        fit("end"); pg.screenshot(path=str(SHOTS / "end.png"))
        # mobile layout (phone held upright): no sideways scrolling
        pg.set_viewport_size({"width": 390, "height": 844}); pg.wait_for_timeout(200)
        pg.screenshot(path=str(SHOTS / "mobile.png"))
        if PHONE:
            sw = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]")
            if sw[0] > sw[1] + 1: fit_fails["upright"] = f"upright phone: page {sw[0]} wide on a {sw[1]} screen"
        # ---- back to the drawer: this case is now RÉSOLUE
        pg.set_viewport_size(VIEW)
        if not HIDDEN:
            pg.click("#home"); pg.wait_for_selector(".tab")
            st = {c["n"]: c["status"] for c in pg.evaluate("window.__drawer()")["cases"]}
            assert st.get(CASE_NO) == "solved", f"drawer status after the end: {st}"
            pg.click(f'.tab[data-i="{CASE_NO - 1}"]'); assert pg.is_visible("#card .stamp"), "solved case should show RÉSOLUE"
            fit("drawer (solved)"); pg.screenshot(path=str(SHOTS / "zz-drawer-solved.png"))
        if PHONE and not HIDDEN:  # the entry screen held upright: the zoomed picture must not widen the page
            pg.set_viewport_size({"width": 412, "height": 780}); pg.wait_for_timeout(200)
            sw = pg.evaluate("[document.documentElement.scrollWidth, innerWidth]")
            if sw[0] > sw[1] + 1 or sw[1] != 412: fit_fails["drawer upright"] = f"upright drawer: page {sw[0]} wide, screen {sw[1]}"
            pg.screenshot(path=str(SHOTS / "zz-drawer-upright.png"))
        b.close()
    if fit_fails:
        errors.append("PHONE LAYOUT (first failure of each kind):\n  " + "\n  ".join(fit_fails.values()))
    if errors:
        print("JS ERRORS:\n" + "\n".join(errors)); sys.exit(1)
    print(f"PLAYTEST OK — case {CASE_NO} completed{' on a phone held sideways (fits at every step)' if PHONE else ''}. Screenshots in {SHOTS.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()

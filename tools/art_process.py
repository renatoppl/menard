#!/usr/bin/env python3
"""Turn APPROVED images into game-ready layers.

  art/refs/<ASSET-ID>.png   (approved Nano Banana output, see art/NANO-BANANA.md)
        │  this tool
        ▼
  art/final/<file from art/layers.json>   (.webp, trimmed, transparent where needed)

What it does per kind (kinds are declared in art/layers.json):
  bg        resize to 1600 px wide, keep aspect (the engine covers the 1000x560 scene)
  cutout    remove the flat magenta (#FF00FF) background → transparent, de-fringe the edges,
            trim to the figure, cap height at 1000 px
  portrait  same keying, then a centred square crop, 512 px
  closeup   resize to max 1200 px wide (no keying)
  key       resize to max 1600 px

Usage:
  python3 tools/art_process.py                 # process every approved ref that's newer than its final file
  python3 tools/art_process.py POSE-ISI-seated # just one asset (by ID)
  python3 tools/art_process.py --force         # redo everything
  python3 tools/art_process.py --check         # list which assets are approved / processed / missing
Then: python3 tools/build.py
"""
import json, pathlib, sys
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
LAYERS = json.loads((ROOT / "art/layers.json").read_text(encoding="utf-8"))
REFS, FINAL = ROOT / "art/refs", ROOT / "art/final"


def find_ref(aid):
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        f = REFS / f"{aid}{ext}"
        if f.exists():
            return f
    return None


def key_magenta(im):
    """Flat magenta → transparent. Anti-aliased edge pixels (magenta mixed with ink/colour) get partial
    alpha and their magenta tint removed, so no pink halo shows on the wooden background."""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            m = min(r, b) - g  # how "magenta" the pixel is (pure magenta ≈ 255, greys ≈ 0)
            if m > 150 and r > 170 and b > 170:
                px[x, y] = (0, 0, 0, 0)
            elif m > 40:
                k = (m - 40) / 110.0  # 0..1 share of background in this pixel
                alpha = max(0, min(255, int(a * (1 - k))))
                # remove the magenta share from the colour (despill)
                nr = int(max(0, r - 255 * k) / max(1e-3, 1 - k)) if k < 1 else 0
                nb = int(max(0, b - 255 * k) / max(1e-3, 1 - k)) if k < 1 else 0
                px[x, y] = (min(255, nr), g, min(255, nb), alpha)
    return im


def trim(im, pad=4):
    box = im.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
    if not box:
        return im
    l, t, r, b = box
    return im.crop((max(0, l - pad), max(0, t - pad), min(im.width, r + pad), min(im.height, b + pad)))


def fit(im, max_w=None, max_h=None):
    s = 1.0
    if max_w and im.width > max_w:
        s = min(s, max_w / im.width)
    if max_h and im.height > max_h:
        s = min(s, max_h / im.height)
    return im if s >= 1 else im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


def process(aid, force=False):
    spec = LAYERS["assets"].get(aid)
    if not spec:
        print(f"  ? {aid}: not in art/layers.json"); return False
    src = find_ref(aid)
    if not src:
        return False
    dst = FINAL / spec["file"]
    if dst.exists() and not force and dst.stat().st_mtime >= src.stat().st_mtime:
        return False
    im = Image.open(src)
    kind = spec["kind"]
    if kind == "bg":
        im = fit(im.convert("RGB"), max_w=1600)
    elif kind == "cutout":
        im = fit(trim(key_magenta(im)), max_h=1000)
    elif kind == "portrait":
        im = trim(key_magenta(im))
        side = max(im.width, im.height)
        sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
        sq.paste(im, ((side - im.width) // 2, side - im.height))  # bust sits on the bottom edge
        im = fit(sq, max_w=512)
    elif kind == "closeup":
        im = fit(im.convert("RGB"), max_w=1200)
    else:
        im = fit(im.convert("RGB"), max_w=1600)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "WEBP", quality=90, method=6)
    print(f"  ✓ {aid:34} → art/final/{spec['file']}  {im.width}x{im.height}")
    return True


def main(argv):
    force = "--force" in argv
    ids = [a for a in argv if not a.startswith("--")]
    if "--check" in argv:
        for aid, spec in LAYERS["assets"].items():
            ref, fin = find_ref(aid), (FINAL / spec["file"]).exists()
            print(f"  {'✓' if fin else ('●' if ref else '·')} {aid:34} {'processed' if fin else ('approved, not processed' if ref else 'missing')}")
        return
    n = sum(process(a, force) for a in (ids or LAYERS["assets"].keys()))
    print(f"processed {n} asset(s). Next: python3 tools/build.py")


if __name__ == "__main__":
    main(sys.argv[1:])

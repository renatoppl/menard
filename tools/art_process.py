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
  sheet     magenta sheet of separate objects → one cutout per object (its "parts", reading order); part assets have no ref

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
    # the model sometimes paints a dull magenta (e.g. 190,64,140): measure it in the four corners and snap anything
    # close to that colour to pure magenta first, so the keying below still sees a flat #FF00FF background
    cs = sorted(px[x, y][:3] for x, y in ((2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3)))
    bg = cs[len(cs) // 2]
    if sum(abs(bg[i] - (255, 0, 255)[i]) for i in range(3)) > 40 and bg[0] > 120 and bg[2] > 80 and min(bg[0], bg[2]) - bg[1] > 40:
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) < 70:
                    px[x, y] = (255, 0, 255, a)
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
    if kind == "sheet":
        return split_sheet(aid, spec, im)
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


def split_sheet(aid, spec, im):
    """A magenta sheet of separate objects → one trimmed layer per object (spec["parts"], in reading order:
    top row left to right, then the next row). Refuses if the number of objects found differs."""
    im = key_magenta(im)
    w, h = im.size
    small = im.getchannel("A").resize((w // 8, h // 8), Image.BOX).point(lambda v: 255 if v > 40 else 0)
    sw, sh = small.size
    sp, seen, blobs = small.load(), set(), []
    for y in range(sh):
        for x in range(sw):
            if sp[x, y] and (x, y) not in seen:
                stack, box, n = [(x, y)], [x, y, x, y], 0
                seen.add((x, y))
                while stack:
                    cx, cy = stack.pop(); n += 1
                    box = [min(box[0], cx), min(box[1], cy), max(box[2], cx), max(box[3], cy)]
                    for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1), (cx + 1, cy + 1), (cx - 1, cy - 1), (cx + 1, cy - 1), (cx - 1, cy + 1)):
                        if 0 <= nx < sw and 0 <= ny < sh and sp[nx, ny] and (nx, ny) not in seen:
                            seen.add((nx, ny)); stack.append((nx, ny))
                if n > sw * sh * 0.002:  # ignore specks
                    blobs.append(box)
    parts = spec["parts"]
    if len(blobs) != len(parts):
        print(f"  ✗ {aid}: found {len(blobs)} objects, expected {len(parts)}"); return False
    rows = []  # group into rows by vertical centre, then read left to right
    for b in sorted(blobs, key=lambda b: (b[1] + b[3]) / 2):
        cy = (b[1] + b[3]) / 2
        if rows and abs(cy - rows[-1][0]) < (b[3] - b[1]) / 2:
            rows[-1][1].append(b)
        else:
            rows.append([cy, [b]])
    ordered = [b for _, r in rows for b in sorted(r, key=lambda b: b[0])]
    for pid, (l, t, r, b) in zip(parts, ordered):
        piece = im.crop((max(0, l * 8 - 16), max(0, t * 8 - 16), min(w, r * 8 + 24), min(h, b * 8 + 24)))
        piece = fit(trim(piece), max_h=600, max_w=600)
        dst = FINAL / LAYERS["assets"][pid]["file"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        piece.save(dst, "WEBP", quality=90, method=6)
        print(f"  ✓ {pid:34} → art/final/{LAYERS['assets'][pid]['file']}  {piece.width}x{piece.height}")
    sheet = FINAL / spec["file"]  # the keyed sheet itself: marks the sheet as processed (not shipped: build.py skips kind "sheet")
    sheet.parent.mkdir(parents=True, exist_ok=True)
    fit(im, max_w=800).save(sheet, "WEBP", quality=80)
    return True


def main(argv):
    force = "--force" in argv
    ids = [a for a in argv if not a.startswith("--")]
    if "--check" in argv:
        for aid, spec in LAYERS["assets"].items():
            ref, fin = find_ref(aid), (FINAL / spec["file"]).exists()
            print(f"  {'✓' if fin else ('●' if ref else '·')} {aid:34} {'processed' if fin else ('approved, not processed' if ref else 'missing')}")
        return
    n = sum(process(a, force) for a in (ids or [k for k, v in LAYERS["assets"].items() if v["kind"] != "part"]))
    print(f"processed {n} asset(s). Next: python3 tools/build.py")


if __name__ == "__main__":
    main(sys.argv[1:])

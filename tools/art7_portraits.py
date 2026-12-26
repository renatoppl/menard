#!/usr/bin/env python3
"""Case 7 portraits: head-and-shoulders squares cut from the approved standing poses (free, no generation).

    .venv/bin/python tools/art7_portraits.py [COL FEL …]   # art/refs/POSE-<ID>-standing.png → art/refs/PORTRAIT-<ID>.png (still on magenta)
then: .venv/bin/python tools/art_process.py && python3 tools/build.py 7

HEAD: (centre x, top y, side) of the square, as fractions of the figure's own bounding box (x, y) and of its height (side).
"""
import pathlib, sys
from PIL import Image

REFS = pathlib.Path(__file__).resolve().parent.parent / "art/refs"
HEAD = {"COL": (.5, -.02, .44), "FEL": (.5, -.02, .42), "MOL": (.5, -.02, .32), "JOL": (.5, -.02, .32), "FAU": (.5, -.02, .36), "HEL": (.5, -.02, .28),
        "REY": (.5, -.02, .29), "DEL": (.5, -.02, .30), "MAR": (.5, -.02, .30), "JOS": (.5, -.02, .33), "MAT": (.5, -.02, .33), "GAI": (.5, -.02, .34)}


def bbox(im):  # the figure: everything that is not magenta
    small = im.resize((im.width // 4, im.height // 4)); px = small.load()
    xs, ys = [], []
    for y in range(small.height):
        for x in range(small.width):
            r, g, b = px[x, y]
            if not (min(r, b) - g > 90): xs.append(x); ys.append(y)
    return min(xs) * 4, min(ys) * 4, max(xs) * 4, max(ys) * 4


for k in sys.argv[1:] or HEAD:
    src = REFS / f"POSE-{k}-standing.png"
    if not src.exists(): print("  no", src.name); continue
    im = Image.open(src).convert("RGB"); x0, y0, x1, y1 = bbox(im); cx, ty, side = HEAD[k]; h = y1 - y0; s = int(side * h)
    # the head's own centre: the middle of the figure's top band
    band = im.crop((x0, y0, x1, y0 + int(.10 * h))); bx0, _, bx1, _ = bbox(band); head = x0 + (bx0 + bx1) // 2 + int((cx - .5) * s)
    left, top = head - s // 2, y0 + int(ty * h)
    pad = Image.new("RGB", (s, s), (255, 0, 255)); w, H = im.size
    a, b = max(0, left), max(0, top); pad.paste(im.crop((a, b, min(w, left + s), min(H, top + s))), (a - left, b - top))
    pad.save(REFS / f"PORTRAIT-{k}.png"); print("  PORTRAIT-" + k, s)

#!/usr/bin/env python3
"""Generate art/NANO-BANANA-JOBS.md (every image job with its full, copy-ready prompt) and art/jobs.jsonl
(the same jobs for tools/batch_images.py: id, prompt, refs, aspect_ratio, size).

Single source for image prompts. Edit the job tables below (not the .md), then run:
    python3 tools/art_jobs.py
Character descriptions are the LOCKED specs from docs/characters.md — change them there first.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LAYERS = json.loads((ROOT / "art/layers.json").read_text(encoding="utf-8"))

STYLE = ("Style: classic European clear-line comic album illustration (\"ligne claire\"), Belgium 1934. Uniform black ink "
         "outlines of constant thickness on every shape, completely flat colours, no hatching, no cross-hatching, no gradients, "
         "no airbrush, no texture, no painterly effects; at most one flat darker tone for shadows. Simplified, expressive cartoon "
         "characters with small round eyes and expressive eyebrows; realistic, carefully researched period backgrounds. Bright, "
         "clean, printed-album finish.")
NEG = ("Do not include: any text, letters, numbers, speech bubbles, captions, signatures, watermarks, logos, panel borders, "
       "photographic rendering, 3D rendering, anime or manga style, modern objects, and no red anywhere except on the red suitcases.")
WHITE = "Plain pure white background (#FFFFFF), even flat lighting, nothing cropped."
MAGENTA = ("Background: one perfectly flat, solid magenta colour (pure #FF00FF, RGB 255,0,255) filling the whole image edge to edge — "
           "no gradient, no floor, no cast shadow, no vignette, no texture. Never use magenta or hot pink on the subject itself. "
           "The whole subject is visible with a generous empty margin on every side; nothing touches the image edges.")

# ---------------------------------------------------------------- characters (locked specs)
CH = {
    "ISI": ("Inspector Isidore Ménard", "a Parisian police inspector, 58 years old, very tall and thin, slightly stooped so his silhouette reads like a question mark. Long nose, clean-shaven, small round wire-rimmed glasses, very large bushy grey eyebrows. He ALWAYS wears his black bowler hat: never draw him hatless or bald-headed. Warm peach skin tone. Long grey overcoat buttoned to the knee, green wool scarf with one end hanging down his chest, dark grey trousers, black shoes. He carries a closed black umbrella and a small notebook with a pencil stub."),
    "GER": ("Madame Germaine", "a small, round-shouldered Belgian grandmother of 66 who looks sweet and harmless. White hair in a neat bun, small round glasses, rosy cheeks, gentle smile. Purple-grey woollen shawl crossed over her chest, long grey dress, black lace-up boots. She holds two knitting needles with a yellow-and-white striped scarf in progress, and carries a purple knitting bag."),
    "BAS": ("Henri Bastin", "a large, round Belgian jeweler of 55, bald on top with brown tufts of hair over the ears, pink face, big dark-brown handlebar moustache. Brown three-piece suit, white shirt, gold watch chain across the waistcoat, a small white railway ticket sticking out of his breast pocket, brown shoes."),
    "ODE": ("Odette Lavigne", "a small, lively Parisian music-hall singer of 28. Blonde curls, a very wide-brimmed green hat with a small soft-pink flower, fitted blue coat with big buttons, blue shoes, small handbag. Theatrical and cheerful."),
    "MOR": ("Doctor Paul Moreau", "a Parisian physician of 62, medium height, neat short grey beard, grey hair, round glasses, calm serious face. Dark charcoal suit, white shirt, dark tie, black shoes. He carries a folded newspaper."),
    "TOT": ("Toto", "a cheerful Belgian boy of 7, small, freckles, blue cap worn slightly sideways, blue-and-white horizontally striped shirt, navy short trousers, knee socks, scraped knees, brown shoes. He holds a few wax crayons."),
    "CON": ("the conductor", "a Belgian railway conductor of 45, 1934: navy-blue uniform jacket with brass buttons, navy cap with a gold band and peak, small neat moustache, whistle on a chain, a ticket punch in his hand. Officious but kindly."),
    "POR": ("the porter", "a burly Belgian railway porter of 40, 1934: blue-grey work smock, brown flat cap, a thick bushy brown walrus moustache that covers his upper lip (never a small square moustache), strong forearms, sturdy boots."),
    "JUL": ("Jules", "a slim young Belgian office assistant of 30, slick black hair parted in the middle, thin face, beige suit, white shirt, small dark-green bow tie, brown shoes."),
}
SHEET_LAYOUT = {
    "ISI": "Top row: four full-body standing views (front, three-quarter, side profile, back), same scale, evenly spaced. Bottom row: six head-and-shoulders expressions: neutral; curious (both eyebrows raised high); doubtful (one eyebrow raised); delighted (eyebrows up, big smile); frowning \"no\" (eyebrows pulled down); counting on his fingers with a sly smile.",
    "GER": "Top row: four full-body views (front, three-quarter, side, back) plus one view seated knitting. Bottom row: five head-and-shoulders expressions: sweet smile; shushing with a finger; innocent surprise; nervous, flustered; a cold, hard, steely stare (the mask drops).",
    "BAS": "Top row: four full-body views (front, three-quarter, side, back) plus one view seated. Bottom row: six head-and-shoulders expressions: proud; suspicious; headache (hand on forehead, eyes squeezed); asleep and snoring (mouth open, eyes closed); shocked; furious, pointing.",
    "ODE": "Top row: four full-body views (front, three-quarter, side, back) plus one view seated. Bottom row: five head-and-shoulders expressions: laughing; singing with eyes closed; delighted eating a chocolate; indignant (\"Me?!\"); grateful relief.",
    "MOR": "Top row: four full-body views (front, three-quarter, side, back) plus one view seated reading the newspaper. Bottom row: five head-and-shoulders expressions: calm; offering a pill; smoking a cigarette, thoughtful; offended; relieved.",
    "TOT": "Top row: four full-body views (front, three-quarter, side, back) plus one view seated drawing on a sheet of paper on his knees. Bottom row: five head-and-shoulders expressions: excited; hungry and pleading; concentrating with tongue out; asleep; proudly holding up a ball of blue wool, surprised by its weight.",
    "CON": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: blowing the whistle; announcing a station (mouth wide open); checking a ticket; stern.",
    "POR": "Front, three-quarter and side full-body views; two head-and-shoulders expressions with NO objects: straining under a heavy weight (cheeks puffed, eyes squeezed, face NOT red), and surprised at something very light. No suitcases or boxes anywhere on the sheet.",
    "JUL": "Front, three-quarter and side full-body views; two expressions: eager, smiling and waving; frozen in shock, mouth open.",
}

SEATED = ("Seated on an invisible bench of normal chair height, body facing the viewer straight on at eye level (the viewer sits on the "
          "opposite bench), feet resting on an invisible floor. Draw the character only: no bench, no seat, no furniture, no floor line. "
          "Body and face turned squarely to the viewer (not a three-quarter view).")
STANDING = "Standing, full figure from hat to shoes, seen from the front at eye level, feet on an invisible floor (no floor line)."
LOOSE = ("Draw ONLY the character and what the pose explicitly mentions: no umbrella, notebook, bag, suitcase, newspaper or any "
         "other loose object unless named in the pose. Nothing lies on the invisible seat or floor.")

# (asset/job ID, character, pose text, extra attachments)
POSES = [
    ("POSE-ISI-seated", "ISI", SEATED + " Hands resting on his knees, eyebrows raised in curiosity. His umbrella is NOT in his hands (it is a separate layer)."),
    ("POSE-ISI-standing", "ISI", STANDING + " Tipping his bowler hat politely with one hand, closed umbrella in the other, friendly half-smile."),
    ("POSE-ISI-umbrella", "ISI", STANDING + " Holding an OPEN black umbrella above his head with one hand, looking up at the rain with a resigned, theatrical sigh. The open umbrella is fully inside the image."),
    ("POSE-BAS-seated", "BAS", SEATED + " Sitting upright and proud, hands on his knees, chin up."),
    ("POSE-BAS-asleep", "BAS", SEATED + " Fast asleep: head tilted back against an invisible backrest, mouth open, eyes closed, hands folded on his belly. Do not draw any 'Z' letters."),
    ("POSE-BAS-standing", "BAS", STANDING + " Hands on his hips, chest out, a little pompous."),
    ("POSE-ODE-seated", "ODE", SEATED + " Laughing, one gloved hand raised theatrically, knees together."),
    # The dining-car chairs are drawn side-on, facing the table: a front-facing seated figure never sits in them
    # (2026-11-29). This pose matches the chair on the RIGHT of the table: body side-on facing left, face to the viewer.
    ("POSE-ODE-restaurant", "ODE", "Seated on an invisible chair of normal height, her BODY IN SIDE VIEW FACING LEFT (as if a table were to her left): "
     "back straight and upright as if against a tall backrest, thighs horizontal pointing to the left, lower legs straight down, both feet flat on an invisible floor, "
     "knees together. Her head is turned three-quarters toward the viewer so her face is fully readable. Laughing, her right gloved hand raised theatrically "
     "near her face, the other hand resting on her knee, small handbag on her lap. Draw the character only: no chair, no seat, no table, no floor line."),
    ("POSE-ODE-standing", "ODE", STANDING + " Cheerful, one hand on her hat, weight on one foot, small handbag on her arm."),
    ("POSE-MOR-seated", "MOR", SEATED + " Calm, holding a folded newspaper open in front of his chest, looking over it."),
    ("POSE-GER-seated", "GER", SEATED + " Knitting a yellow-and-white striped scarf with two needles, the scarf resting on her lap, sweet smile. No balls of wool and no bag (separate layers)."),
    ("POSE-GER-cold", "GER", SEATED + " Same as her seated knitting pose but the needles are still and lowered; she stares straight ahead with a cold, hard, steely look — the sweet mask has dropped."),
    ("POSE-GER-standing", "GER", STANDING + " Small and stiff, chin raised defiantly, both hands clasped together in front of her waist. She is NOT knitting: no needles, no scarf, no wool, no bag."),
    ("POSE-TOT-seated", "TOT", SEATED + " Legs dangling (his feet do not reach the floor), holding a wax crayon, cheerful. No paper in his hands (separate layer)."),
    ("POSE-TOT-asleep", "TOT", SEATED + " Asleep, head tilted on one side, mouth slightly open, hands loose on his lap, legs dangling. Do not draw any 'Z' letters."),
    ("POSE-CON-standing", "CON", STANDING + " Upright, blowing his whistle, ticket punch in his other hand."),
    ("POSE-POR-standing", "POR", STANDING + " Arms relaxed at his sides, good-natured."),
    # v2: the game drew a case into an open-palmed pose and it never read as carried. The case is now part of the pose
    # (exactly ONE red case: the engine still draws the other one on the ground, so the count of two stays right).
    ("POSE-POR-lift", "POR", STANDING + " He carries exactly ONE red suitcase — the one in the last attached image, same shape, colour and straps — "
     "hugged in both arms against his belly, his hands gripping its underside and the case held at waist height so his whole face stays visible above it. "
     "He leans back, knees slightly bent, straining comically under the weight: cheeks puffed, eyes squeezed, face NOT red. Only one suitcase."),
    # The light case (2026-12-06): the strain pose read wrong for "elle est légère". Same porter, same ONE red case, no effort.
    ("POSE-POR-light", "POR", STANDING + " He holds up exactly ONE red suitcase — the one in the last attached image, same shape, colour and straps — "
     "dangling from ONE raised index finger hooked through its handle, his arm lifted out to his side at shoulder height so the case hangs "
     "beside him and never covers his face or body. Upright and relaxed, his other hand on his hip, eyebrows raised in amused surprise, "
     "a little grin under his moustache: it weighs nothing. No strain at all. Only one suitcase."),
    ("POSE-JUL-standing", "JUL", STANDING + " Hurrying forward, smiling eagerly and waving one hand."),
    ("POSE-JUL-shock", "JUL", STANDING + " Frozen in shock, mouth open, hands half raised."),
]
POSE_EXTRA_REFS = {"POSE-POR-lift": ["art/refs/POSE-POR-standing.png", "art/refs/PROP-case-red.png"],
                   "POSE-POR-light": ["art/refs/POSE-POR-standing.png", "art/refs/PROP-case-red.png"],
                   "POSE-ODE-restaurant": ["art/refs/POSE-ODE-seated.png"]}
PORTRAITS = [(f"PORTRAIT-{k}", k) for k in CH]

# (ID, object description, note)
PROPS = [
    ("PROP-case-red", "a 1930s rigid leather suitcase in bright red with a black handle, two black straps and brass corners, seen from the front", "THE red. Attach this image to every later job that shows a red suitcase."),
    ("PROP-case-red-open-dress", "the attached red suitcase lying open on the floor, lid up and tilted back, showing a folded pink dress and a green wide-brimmed hat inside", "attach PROP-case-red"),
    ("PROP-case-red-open-books", "the attached red suitcase lying open on the floor, lid up and tilted back, showing three old leather-bound books and a tobacco pipe inside", "attach PROP-case-red"),
    ("PROP-case-black", "a 1930s black leather suitcase with a black handle and brass corners, seen from the front", ""),
    ("PROP-case-brown", "a 1930s brown leather suitcase with a blank cream luggage label tied to the handle, seen from the front", "label stays blank: the engine writes \"G. Grosjean\""),
    ("PROP-doctor-bag", "a black leather doctor's bag with a brass clasp, standing on the floor", ""),
    ("PROP-knitbag", "a purple cloth knitting bag with two round wooden handles, standing on the floor", ""),
    ("PROP-basket", "an empty small shallow wicker basket, seen from the front, slightly from above", "the balls of wool are separate layers"),
    ("PROP-wool-blue", "a single ball of blue wool", "the engine places 3 or 4 balls (never bake a count into art)"),
    ("PROP-wool-white", "a single ball of white wool with a thin black outline", ""),
    ("PROP-wool-yellow", "a single ball of yellow wool", ""),
    ("PROP-paper-folded", "a single small sheet of cream paper folded in two, like a note, lying flat on the floor, seen from slightly above — just paper: no string, no envelope, no parcel, no writing", ""),
    ("PROP-umbrella", "a closed black umbrella with a hooked wooden handle, standing upright, tip down", ""),
    ("PROP-umbrella-open", "an open black umbrella seen from slightly below, held upright by its straight wooden handle (no hand)", ""),
    ("PROP-chocolates", "a small open box of Belgian pralines, gold-and-brown box", ""),
    ("PROP-diamond", "a single brilliant-cut pale-blue diamond with one tiny white sparkle", ""),
    ("PROP-coffee", "a white porcelain coffee cup on a saucer with a wisp of steam", ""),
]
CLOSEUPS = [
    ("PROP-drawing", "a 7-year-old child's clumsy wax-crayon drawing of a very simple steam train — a box, a chimney and EXACTLY THREE round wheels in total, no more — with a puff of smoke, in blue, yellow, black and grey crayon only (no red), on a sheet of cream paper, filling the frame. Wobbly, naive shapes, like a real young child's drawing. The crayon scribble look is allowed INSIDE the drawing only; the paper edge keeps the clean ink outline. No writing on it.", "4:3"),
    ("PROP-book-hollow", "an old leather-bound book lying open, its pages cut out to form an empty secret compartment, filling the frame, on a plain cream background", "4:3"),
]

BG = {
    "BG-compartiment": ("compartment", "the interior of a 1934 Belgian first-class railway compartment, seen straight on at eye level from the opposite bench, like a theatre stage: warm varnished wood wall panels; one long bottle-green velvet bench along the back wall with six seat sections; above it a large window in two panes showing grey Flemish fields in pouring rain, with diagonal rain streaks on the glass; above the window an empty brass luggage rack running the full width; on the far right a wooden sliding door with a tall glass panel onto the corridor, an olive-green curtain gathered to the left side of that glass; a brass art-deco ceiling lamp; dark wooden floor in the foreground."),
    "BG-quai-ostende": ("platform", "an Ostend station railway platform in 1934 in pouring rain, eye-level wide view: a dark-green Belgian passenger carriage with a row of windows and a yellow stripe filling the right two-thirds; on the left in the distance the white cross-channel ferry with one funnel at the quay; iron canopy pillars; a round white station clock WITHOUT HANDS hanging at the upper right; a blank dark-blue enamel station sign hanging centre-top (no letters); wet stone platform in the foreground with a white edge line."),
    "BG-quai-bruxelles": ("platform", "a platform at Brussels-Midi station in 1934, rain falling beyond the glass-and-iron roof, eye-level wide view: a dark-green passenger carriage on the right; a blank dark-blue enamel station sign hanging centre-top (no letters); iron columns; a round white station clock WITHOUT HANDS at the upper right; a few distant porters' trolleys; stone platform in the foreground."),
    "BG-restaurant": ("dining car", "a 1934 Belgian dining car, eye level, symmetrical: warm wood panelling; a large window at the centre showing grey countryside in pouring rain; a small table for two in the centre foreground with a white tablecloth; two empty green velvet chairs facing each other on the left and right of the table; an art-deco lamp hanging above the table; a round wall clock WITHOUT HANDS on the right wall. No cups, nothing on the table."),
}
# Exact geometry of each layout guide (percent of image width / height, from the top-left), spelled out because
# the model tends to copy the style anchor's room instead of the guide. Matches art/layers.json.
BG_GEOM = {
    "BG-compartiment": ("Exact layout (percent of image width from the left, height from the top): the back wall is seen perfectly "
        "flat and frontal and fills the whole picture — no side walls, no perspective corridor. Luggage rack: a straight horizontal "
        "brass rack from 8% to 85% of the width, at 11–14% of the height. Window: ONE very wide window made of TWO equal panes side "
        "by side, separated by a single vertical bar at 44%; the window spans 16% to 72% of the width and 16% to 47% of the height. "
        "Bench: one long straight bench from 5% to 86% of the width, backrest top at 48% of the height, seat front edge at 78%. "
        "Door: the right-hand 14% of the picture (86% to 100% of the width, from 7% of the height down to the floor) is a wooden "
        "sliding door; its tall glass panel spans 88% to 98% of the width and 18% to 54% of the height; the olive-green curtain "
        "hangs on the INSIDE of that glass panel, gathered against its left edge, so most of the glass is clear. Floor: the bottom "
        "22% of the picture. The picture is full-bleed: no black frame or border around the image."),
}

BG_EDITS = [
    ("BG-compartiment-closed", "BG-compartiment", "Same image, change only one thing: the olive-green curtain on the door's glass panel is now fully drawn closed, covering the whole glass. Everything else stays pixel-identical."),
    ("BG-compartiment-station", "BG-compartiment", "Same image, change only the view through the window: the train is stopped at a station platform; a dark-blue enamel station sign is seen through the RIGHT pane of the window, a wide horizontal rectangle centred in that pane, about 80% of the pane's width and a fifth of its height, in the middle of the pane (not crossing the window divider). The sign is completely BLANK (no letters). Rain still on the glass. Everything else stays identical."),
    ("BG-compartiment-closed-station", "BG-compartiment-station", "Same image, change only one thing: the olive-green curtain on the door's glass panel is now fully drawn closed, covering the whole glass. Everything else stays identical."),
]


def block(*parts):
    return "\n\n".join(p for p in parts if p)


JOBS = []  # machine-readable copy of every job → art/jobs.jsonl (input of tools/batch_images.py)


def job(jid, *, purpose, aspect, attach, prompt, save_note="", edit_of=None):
    spec = LAYERS["assets"].get(jid)
    # batch jobs have no chat: an edit job attaches the approved image it starts from
    JOBS.append({"id": jid, "prompt": prompt, "refs": [a.partition(" (")[0] for a in attach], "aspect_ratio": aspect,
                 "size": "2K", "kind": spec["kind"] if spec else "reference", "edit_of": edit_of})
    final = f"`art/final/{spec['file']}`" if spec else "— (reference only)"
    def fmt(a):
        path, _, note = a.partition(" (")
        return f"`{path}`" + (f" ({note}" if note else "")
    att = "\n".join(f"  {i + 1}. {fmt(a)}" for i, a in enumerate(attach)) or "  (nothing)"
    how = f"**Edit** in the same chat as `{edit_of}` (send only the text below)" if edit_of else "**New image**"
    return (f"### {jid}\n{purpose}\n\n- {how} · aspect **{aspect}**\n- Attach:\n{att}\n"
            f"- Save raw results as `art/generated/{jid}_v1.png`, `_v2`… · approved → `art/refs/{jid}.png` · game file → {final}"
            + (f"\n- Note: {save_note}" if save_note else "") + f"\n\n```text\n{prompt}\n```\n")


def main():
    out = ["# Nano Banana Pro — image jobs (generated)", "",
           "Generated by `tools/art_jobs.py` from the locked specs. **Do not edit by hand** — edit the script and re-run.",
           "Read `art/NANO-BANANA.md` first (rules, file naming, review loop). Jobs are in production order.", ""]

    out += ["## 1 · Style anchor", "", job("STYLE-01", purpose="Fixes line weight, palette and finish for the whole series. Everything else attaches it.", aspect="16:9", attach=[],
        prompt=block("A single wide comic-album panel. Interior of a 1934 Belgian first-class railway compartment, seen at eye level from the opposite bench, like a theatre stage: warm varnished wood panelling, a long bottle-green velvet bench along the back wall, a large rectangular window above the bench showing grey Flemish countryside in pouring rain (diagonal rain streaks on the glass), a brass luggage rack above the window, a wooden sliding door with a glass panel on the right.",
                     "Seated on the far right of the bench: " + CH["ISI"][1] + " His umbrella leans against the bench. He is counting on his fingers, one eyebrow raised.",
                     "The rest of the bench is empty. Calm, slightly humorous mood.", STYLE, NEG))]

    out += ["## 2 · Model sheets", "", "Reference sheets (white background, not used in-game). Approve Isidore before the others; attach `CHAR-ISI` to the others for scale.", ""]
    for k, (nm, desc) in CH.items():
        att = ["art/refs/STYLE-01.png"] + ([] if k == "ISI" else ["art/refs/CHAR-ISI.png (for scale and line style only)"]) + ["art/layout/LINEUP.png (relative heights only)"]
        out.append(job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=att,
            prompt=block(f"Character model sheet for an original comic character, matching the drawing style of the first attached image exactly. {nm[0].upper() + nm[1:]}: {desc}",
                         "Layout: " + SHEET_LAYOUT[k], "Relative height: follow the line-up guide image (only for proportions; do not copy its crude drawing style).",
                         STYLE, NEG, WHITE)))

    out += ["## 3 · Backgrounds (empty sets)", "",
            "Attach the style anchor AND the matching layout guide from `art/layout/`. The guide is a crude placeholder of the game's current scene: **keep every element at the same place and size** (the game's tap zones, the station-sign text and the clock hands are positioned on it), but redraw everything properly. No people, no luggage, no small props — the game adds those as layers.", ""]
    for jid, (kind, desc) in BG.items():
        # Style anchor first, guide second. (Guide-first made the compartment as crude as the mock-up; style-first made it copy
        # the anchor's room. The approved compartment is style-first, with art/layers.json re-fitted to it.)
        out.append(job(jid, purpose=f"Empty {kind}.", aspect="16:9", attach=["art/refs/STYLE-01.png", f"art/layout/{jid}.png (composition guide)"],
            prompt=block("Using the first attached image as the exact style reference (line, colour and finish ONLY — do not copy its room "
                         f"layout or framing), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                         BG_GEOM.get(jid, ""),
                         "Composition: use the second attached image ONLY as a layout guide — keep the horizon, window, luggage rack, bench, door, sign and clock (whichever are present) at the same positions and sizes, and keep its framing; ignore its crude drawing style and colours.",
                         "No people, no luggage, no objects on the bench or floor.", STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(job(jid, purpose="Variant of an approved background (curtain and station are clues: they must be unmistakable).", aspect="16:9", attach=[f"art/refs/{base}.png (if starting a new chat)"], prompt=text, edit_of=base))

    out += ["## 4 · Poses (game layers)", "",
            "Attach the style anchor and the character's approved model sheet. Magenta background: the pipeline removes it (`tools/art_process.py`).", ""]
    for jid, k, pose in POSES:
        nm, desc = CH[k]
        att = ["art/refs/STYLE-01.png", f"art/refs/CHAR-{k}.png"] + POSE_EXTRA_REFS.get(jid, [])
        out.append(job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=att,
            prompt=block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}",
                         "Pose: " + pose, LOOSE, STYLE, NEG, MAGENTA)))

    out += ["## 5 · Portraits (dialogue box, buttons)", ""]
    for jid, k in PORTRAITS:
        nm, desc = CH[k]
        out.append(job(jid, purpose=f"{nm} — head-and-shoulders portrait.", aspect="1:1", attach=[f"art/refs/CHAR-{k}.png"],
            prompt=block(f"Using the attached model sheet as the exact design reference, draw a head-and-shoulders portrait of {nm}: {desc}",
                         "Framing: square, centred, facing the viewer, from the top of the head down to mid-chest only (a close bust, NOT a waist-up figure); a typical, readable expression for the character. Readable at 50 pixels. Headwear exactly as on the model sheet: if the sheet shows no hat, the character is bare-headed — never add a bowler or any other hat.",
                         STYLE, NEG, MAGENTA)))

    out += ["## 6 · Props", "", "Draw each object alone, front view, slightly from above, centred. Counts and text are added by the game — never draw several balls of wool, and keep labels blank.", ""]
    for jid, obj, note in PROPS:
        # Style ref for props is the approved red suitcase CUT-OUT, not the STYLE-01 scene: attaching a full room made the
        # model bleed a blurred ghost of the bench and floor behind every prop (2026-11-28 review).
        # No reference image for props: an attached room (STYLE-01) or even an attached cut-out bled into the magenta as a
        # blurred ghost behind small objects (2026-11-28 reviews). The style text alone is enough for a single object.
        att = []
        lead = "Draw a single object: "
        if "open" in jid and "case-red" in jid:
            lead = "Starting from the attached red suitcase (same suitcase, same colours and details), draw a single object: "
        out.append(job(jid, purpose=obj[0].upper() + obj[1:] + ".", aspect="1:1", attach=att, save_note=note,
            prompt=block(f"{lead}{obj}. Only the object on flat magenta: no floor, no bench, no room, no smoke or blur.", STYLE, NEG.replace("no red anywhere except on the red suitcases", "no red unless the object is the red suitcase"), MAGENTA)))
    for jid, desc, aspect in CLOSEUPS:
        out.append(job(jid, purpose="Close-up shown in the investigation.", aspect=aspect, attach=["art/refs/STYLE-01.png"],
            prompt=block(f"Using the attached image as the exact style reference, draw {desc}", STYLE, NEG)))

    out += ["## 7 · Cover (marketing, last)", "", job("KEY-COVER", purpose="Album-style cover. Title is added later in layout software, never by the model.", aspect="3:4",
        attach=["art/refs/STYLE-01.png", "art/refs/CHAR-ISI.png", "art/refs/CHAR-GER.png", "art/refs/CHAR-ODE.png", "art/refs/CHAR-BAS.png", "art/refs/PROP-case-red.png"],
        prompt=block("Using the attached images as exact references for the style and for each character's design, draw the cover of a 1930s European comic album. Night, a steam train crossing a rain-swept Flemish landscape; in the foreground, the lit window of a railway compartment. Inside, framed by the window: the tall, thin, CLEAN-SHAVEN inspector (no moustache at all, small round glasses, very bushy grey eyebrows) with the black bowler hat and green scarf (centre, leaning forward, one eyebrow raised, peering at the viewer); the sweet old lady knitting with blue wool (left, smiling a little too sweetly); the singer with BLONDE curls in the very wide green hat (right, looking worried); the bald jeweler with a big handlebar moustache, asleep with his mouth open (far right). Every face must match its model sheet exactly; nobody has a small square moustache. In the luggage rack above them, EXACTLY TWO identical red suitcases side by side and nothing else on that rack — the only red in the picture; the seats are bottle-green velvet, never red. The inspector looks amused and curious (one eyebrow raised, a sly half-smile), not angry. Leave the top fifth of the image as empty dark sky for the title.", STYLE, NEG))]

    # The last picture of the case: shown full-scene for Isidore's final line and behind the "Affaire résolue" card.
    out += ["## 8 · Ending (in game, last scene)", "", job("KEY-FIN", purpose="Isidore celebrates the solved case with his fries. Full scene (place `fin`), drawn edge to edge.", aspect="16:9",
        attach=["art/refs/STYLE-01.png", "art/refs/CHAR-ISI.png"],
        prompt=block("Using the first attached image as the exact style reference (line, colour and finish only) and the second as the exact design reference for the inspector, "
                     "draw one wide comic-album panel: the happy last panel of the album. Brussels, 1934, late morning, steady rain. A small wooden Belgian fries stall stands on a "
                     "cobbled square, old Flemish step-gabled houses behind it, under a green-and-cream striped awning; its signboard is blank.",
                     "Standing under the awning, left of centre, large in the frame, seen from the front at eye level from hat to shoes: " + CH["ISI"][1] +
                     " He celebrates the solved case: eyes closed in bliss, a big contented smile, eyebrows raised high. In one hand a paper cone of golden Belgian fries "
                     "topped with a dollop of white mayonnaise; with the other he lifts a single fry like a toast. His closed black umbrella hangs from his forearm. "
                     "He is dry under the awning while the rain falls just beyond it.",
                     "Behind the counter on the right, the fries seller (a jolly round man with a white apron and white cap) smiles. Nobody else. "
                     "The picture is full-bleed: no frame or border.", STYLE, NEG))]

    # The game's entry screen (game/dist/index.html): an open filing drawer of case folders. The tabs are left BLANK:
    # the drawer page writes each case's title on its tab (positions and angles in game/src/drawer.html, TABS).
    # The approved image had its thin black frame cropped off before approval.
    out += ["## 9 · Entry screen (le grand tiroir)", "", job("KEY-TIROIR", purpose="Entry screen: Ménard's office with an open drawer of six case folders with blank tabs. Case names are drawn by the page.", aspect="16:9",
        attach=["art/refs/STYLE-01.png", "art/refs/CHAR-ISI.png"],
        prompt='Using the first attached image as the exact style reference (line, colour and finish only) and the second as the exact design reference for the inspector, draw one wide comic-album panel. The inspector\'s small office at police headquarters in Paris, 1934, on a rainy afternoon: warm varnished wood panelling, a tall window on the far right with grey Paris rooftops and chimney pots in the rain, a coat stand with his closed black umbrella, a green-shaded brass desk lamp glowing on a heavy oak desk with a cup of coffee, a black candlestick telephone and a small notebook.\n\nBehind the desk on the right third of the picture: a Parisian police inspector, 58 years old, very tall and thin, slightly stooped so his silhouette reads like a question mark. Long nose, clean-shaven (no moustache at all), small round wire-rimmed glasses, very large bushy grey eyebrows. He ALWAYS wears his black bowler hat: never draw him hatless or bald-headed. Warm peach skin tone. Long grey overcoat buttoned to the knee, green wool scarf with one end hanging down his chest, dark grey trousers, black shoes. He leans forward with both hands on the desk, one eyebrow raised, peering kindly over his glasses at the viewer, as if asking "which case today?".\n\nIn the LEFT HALF of the picture, large in the foreground: one wide oak filing-cabinet drawer pulled fully open towards the viewer, seen from the front and a little from above, looking down into it. Inside stand EXACTLY SIX buff manila folders one behind the other, each a little higher than the one in front, so all six tops are visible. Each folder has ONE big wide cream paper tab, a third of the folder\'s width and tall enough for two lines of writing, and the tabs alternate position: front folder tab on the left, next in the centre, next on the right, then left, centre, right again, so no tab hides another. The tabs face the viewer squarely, flat and evenly lit, and every tab is completely BLANK. The drawer front has a brass pull handle and an empty brass card holder. Old wooden drawer, no metal rails or slides.\n\nNo glowing light cone or airbrushed light from the lamp: lighting is flat.\n\nStyle: classic European clear-line comic album illustration ("ligne claire"), Paris 1934. Uniform black ink outlines of constant thickness on every shape, completely flat colours, no hatching, no cross-hatching, no gradients, no airbrush, no texture, no painterly effects; at most one flat darker tone for shadows. Simplified, expressive cartoon characters with small round eyes and expressive eyebrows; realistic, carefully researched period backgrounds. Bright, clean, printed-album finish. The picture is full-bleed: no frame or border.\n\nDo not include: any text, letters, numbers, writing or scribbles on any label, tab, folder or paper (every label is perfectly blank), speech bubbles, captions, signatures, watermarks, logos, panel borders, photographic rendering, 3D rendering, anime or manga style, modern objects, and nothing red.')]

    (ROOT / "art/NANO-BANANA-JOBS.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in JOBS), encoding="utf-8")
    n = sum(1 for l in out if l.startswith("### "))
    print(f"wrote art/NANO-BANANA-JOBS.md and art/jobs.jsonl ({n} jobs)")


if __name__ == "__main__":
    main()

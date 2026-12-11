#!/usr/bin/env python3
"""Case 3 (Le Bruit dans la cave, Paris 1934) image jobs → art/NANO-BANANA-JOBS-3.md + art/jobs3.jsonl

Same rules and helpers as tools/art_jobs.py / art_jobs2.py: style text, magenta cut-outs, LOOSE rule, no text in art.
Character specs are locked in docs/characters-case3.md — change them there first.
    python3 tools/art_jobs3.py
    .venv/bin/python tools/batch_images.py prepare --input art/jobs3.jsonl --ids … --limit 20
Batch 1 (no dependency): CHAR sheets, BGs, props.   Batch 2 (after approving the CHAR sheets and BGs): poses, portraits, BG edits.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import art_jobs as A  # noqa: E402

STYLE = A.STYLE.replace("Belgium 1934", "Paris 1934, a rainy early November")
NEG = A.NEG.replace(", and no red anywhere except on the red suitcases", ", no blood, no gore")
DARK = ("A darker palette than the usual album, built from flat blocks of deep ink-blue, umber and near-black, with warm amber lantern light as the only bright colour; "
        "still completely flat colours and uniform black outlines.")

CH = {
    "ISI": A.CH["ISI"],
    "TOT": ("Toto", A.CH["TOT"][1].replace(" He holds a few wax crayons.", "")),
    "KER": ("Madame de Kerbriand", "a small, upright, energetic lady of 78. Sharp blue eyes, white hair in a neat chignon, small round glasses, a pearl necklace. A navy felt hat with a ribbon (NOT the straw sun hat), a dark navy travelling coat over a navy-and-white striped dress, white gloves, white shoes, a black walking cane with a silver knob. Bossy, funny and fearless."),
    "MAI": ("Maïwenn", "a Breton cook of 55, short and sturdy, round rosy cheeks, kind brown eyes, dark hair under a tall white lace Breton coiffe, a plain black dress with a long white apron, sleeves rolled up to the elbows."),
    "LAG": ("Madame Lagarde", "a Parisian concierge of 60, plump and round-faced, bright curious eyes, grey hair in a tight bun with a pencil stuck in it, a flowered apron over a plain brown dress, a knitted mustard-yellow cardigan, felt slippers, a big ring of keys at her belt. Nosy, warm, proud of seeing everything."),
    "HUB": ("Monsieur Hubert", "a nervous Parisian man of 32, slender and pale, slicked-back brown hair with a side parting, dark circles under restless eyes, a weak chin, clean-shaven. A loud 1930s brown-and-tan checked sports jacket, a mustard waistcoat, cream trousers with turn-ups, brown-and-white two-tone shoes, a white carnation in his buttonhole. He wrings his hands. No green and no blue anywhere on him."),
    "ROU": ("Monsieur Roussel", "a jovial Parisian printer of 50, stout and broad, bald on top with a ring of grey hair, big grey sideburns, clean-shaven, small round wire spectacles pushed up on his forehead, a folded newspaper hat, a long black-stained leather apron over rolled-up shirt sleeves, forearms and fingers smudged with black printing ink, heavy boots."),
    "LUL": ("Lulu", "a Parisian street girl of 11, small and wiry, a short messy black bob with a yellow ribbon, big dark eyes, a snub nose, a too-big grey wool cardigan with the sleeves rolled up over a mended brown dress, slipping knee socks, battered brown boots. Cheeky and fearless. No red, no green and no blue on her."),
    "FAB": ("Monsieur Fabre", "a notary's clerk of 45, thin and pale, round wire glasses with one cracked lens, grey stubble, messy hair, a crumpled black clerk's suit, a limp white wing collar, ink-stained cuffs, dusty knees, no hat. Quiet and very polite."),
}
SHEET_LAYOUT = {
    "LAG": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: five head-and-shoulders expressions: beaming gossip; peering sideways; triumphant ('I see everything!'); shocked, hands on cheeks; gently scolding.",
    "HUB": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: five head-and-shoulders expressions: smooth smile; wide-eyed nervous; sweating and lying; panicked; miserable, head in hands.",
    "ROU": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: booming laugh; friendly wave; puzzled; relieved.",
    "LUL": "Top row: four full-body views (front, three-quarter, side, back), with her bucket of chrysanthemums. Bottom row: five head-and-shoulders expressions: cheeky grin ('Hep!'); proud, fists on hips; whispering; delighted; salute.",
    "FAB": "Top row: four full-body views (front, three-quarter, side, back), hugging an empty dark-green wine bottle in his arms. Bottom row: four head-and-shoulders expressions: weak and hoarse; astonished joy; very polite pleading ('bread, please'); exhausted.",
}
POSES = [
    ("POSE-KER-lantern", "KER", A.STANDING + " Holding an old brass oil lantern up in front of her in one gloved hand (a small steady flame), and her black cane planted firmly with the other hand, chin up, fearless, determined. She holds exactly these two things."),
    ("POSE-KER-paris", "KER", A.STANDING + " Upright, both white-gloved hands resting on the silver knob of her cane planted in front of her, chin up, a bossy, amused smile. She wears the navy felt hat, the dark navy travelling coat over the striped dress described above (NOT the big straw hat)."),
    ("POSE-TOT-scared", "TOT", A.STANDING + " Eyes wide, shoulders hunched, both hands clutching the front of his own jacket, scared but brave, small and close to himself. Nothing in his hands."),
    ("POSE-LUL-standing", "LUL", A.STANDING + " Cheeky and proud, a tin bucket of bronze and gold chrysanthemums held in one hand at her side, the other hand raised in a wave, grinning. She holds exactly the bucket."),
    ("POSE-HUB-standing", "HUB", A.STANDING + " Nervous and smooth: both hands wringing together in front of his waist, a too-wide smile, eyes sliding sideways."),
    ("POSE-HUB-candle", "HUB", A.STANDING + " Out of breath and panicked, a short brass candlestick with a lit GREEN candle held out in one hand (the green candle is the only green in the picture), the other hand clutching his chest, eyes wide, mouth open."),
    ("POSE-LAG-standing", "LAG", A.STANDING + " Arms folded over her apron, chin up, a knowing, smug, delighted smile, one eyebrow raised."),
    ("POSE-ROU-standing", "ROU", A.STANDING + " Hands on his hips, chest out, beaming with a big friendly grin."),
    ("POSE-FAB-standing", "FAB", A.STANDING + " Hugging an empty dark-green wine bottle against his chest with both arms, swaying with exhaustion, a faint, grateful, polite smile. He holds exactly this one bottle."),
]
PROPS = [
    ("PROP-chapeau", "a black 1930s felt homburg hat, slightly crushed and dusty, lying on its side, seen from the front and slightly from above"),
    ("PROP-charrette", "a small old wooden two-wheeled handcart with a long handle bar, big wooden wheels with iron rims, loaded with three large rolls of white newsprint paper and tied with a rope; seen from the side"),
]
BG = {
    "BG-gare": ("The inside of Gare Montparnasse in Paris, a rainy afternoon in November 1934, seen at eye level like a theatre stage, no people: a high iron-and-glass station roof with rain streaming on the glass, "
                "a long wet platform under it, on the left a flower stall with buckets of bronze and gold chrysanthemums and a green awning, in the middle distance the front of a dark steam train at rest with steam rising, "
                "on the right a tall iron column with a large round station clock with a white face and NO HANDS and no numbers, hanging on a bracket; reflections on the wet stone floor.",
                "Exact layout (percent of image width from the left, height from the top): the clock is centred at 76% of the width and 20% of the height, diameter about 7% of the width. The flower stall spans 0–26% of the width, from 40% to 78% height. "
                "The train front spans 32–66% of the width, from 35% to 78% height. The bottom 22% of the picture is open, wet platform with nothing on it (characters stand there). Full-bleed, no frame or border."),
    "BG-rue": ("A narrow cobbled street in the 14th arrondissement of Paris, rue de la Tombe-Issoire, at dusk on a wet November evening in 1934, seen straight on at eye level, no people: "
               "on the left a tall grey stone townhouse of four storeys with tall shuttered windows and a heavy dark-green double door (number twelve) with a pot of bronze chrysanthemums on the step, "
               "and beside the door, at ground level, the small window of the concierge's lodge with a lace curtain and a lit lamp inside; "
               "on the right next door a small old printing shop with a big shop window lit warm yellow, through which the dark shape of a large iron printing press is visible, and above the window a BLANK wide dark-green sign board (completely empty: no letters, no numbers); "
               "a cast-iron gas street lamp lit in the middle; wet shining cobbles with reflections, a gutter, drizzle; a narrow dark lane opens between the houses at the far end.",
               "Exact layout (percent of image width from the left, height from the top): the townhouse spans 0–44% of the width, its door at 22–34% of the width. The lodge window spans 8–17% of the width, 62–74% height. "
               "The printing shop spans 52–100% of the width; its blank sign board spans 56–90% of the width and 30–40% of the height; the shop window 58–98% width, 46–80% height. The gas lamp at 47% width. "
               "The bottom 20% of the picture is open wet cobblestone with nothing on it (characters stand there). Full-bleed, no frame or border."),
    "BG-salon": ("The salon on the first floor of a Parisian townhouse, a rainy evening in 1934, seen straight on at eye level like a theatre stage, no people: warm yellow gaslight and lamplight, a dark wood panelled wall, "
                 "on the left a marble fireplace with a low fire and a clock-less mantel, in the middle of the back wall tall windows with heavy plum curtains showing a grey rainy night, "
                 "in the centre front a round dark-wood table with a green baize cloth, completely EMPTY (nothing on it), a worn velvet sofa and two armchairs against the walls, framed old paintings, a thick rug.",
                 "Exact layout (percent of image width from the left, height from the top): fireplace 4–24% of the width; windows 40–72%; round table spans 36–64% of the width with its top surface at 64% of the height and its legs reaching the floor at 80%; "
                 "the bottom 20% of the picture is open rug (characters stand there). Full-bleed, no frame or border."),
    "BG-cuisine": ("The big old kitchen of a Parisian townhouse, evening, 1934, seen straight on at eye level, no people: a large black cast-iron stove on the left with a copper kettle and a pot steaming, "
                   "copper pans hanging on the wall, in the middle of the back wall a window with a deep stone SILL (completely empty), the dark rainy night outside, "
                   "in the front centre a long scrubbed wooden table, completely EMPTY, shelves with jars, a sack of flour, flagstone floor, warm orange lamplight.",
                   "Exact layout (percent of image width from the left, height from the top): the window spans 40–62% of the width, 14–46% of the height, and its stone sill top is a clean horizontal ledge at 47% height from 38% to 64% of the width; "
                   "the long table spans 18–82% of the width with its top surface at 66% of the height; the bottom 18% is open floor (characters stand there). Full-bleed, no frame or border."),
    "BG-cave": ("The wine cellar of an old Parisian townhouse, seen straight on at eye level like a theatre stage, no people: a low vaulted ceiling of pale stone blocks; "
                "on the left half, a plain bare stone wall with NOTHING against it (completely empty wall: no racks, no bottles, no shelves); "
                "on the right half, an old brick-lined arch whose bricks have partly fallen away to make a ragged round hole about the size of a door, and behind the hole a narrow spiral stone staircase winding down into deep darkness; "
                "a heap of fallen bricks and plaster at the foot of the hole; packed-earth and flagstone floor; a hanging oil lamp giving a warm amber glow; cobwebs. " + DARK,
                "Exact layout (percent of image width from the left, height from the top): the empty bare wall spans 3–48% of the width, from 20% to 80% height. The ragged hole spans 58–80% of the width, 30–74% of the height, its centre at 69% of the width. "
                "The bottom 20% of the picture is open floor with only a little rubble near the hole (characters stand there). Full-bleed, no frame or border."),
    "BG-galerie": ("A rough underground quarry gallery under the streets of Paris, seen at eye level in strong one-point perspective, no people: a long tunnel of pale cut limestone with a low rounded ceiling, "
                   "old rough timber props, a damp earth floor with two parallel wheel ruts running down its length into the distance, a puddle, a drip; "
                   "on the left wall at eye height a rectangular carved stone panel set into the wall (BLANK: no letters, no numbers); "
                   "warm amber light from a lamp held out of sight in the foreground, the far end sinking into black. " + DARK,
                   "Exact layout (percent of image width from the left, height from the top): the vanishing point at 50% width and 44% height; the blank carved stone panel at 8–26% of the width, 30–46% of the height, on the left wall; "
                   "the bottom 20% of the picture is open earth floor (characters stand there). Full-bleed, no frame or border."),
    "BG-ossuaire-v1": ("A long low gallery of the Paris catacombs ossuary, seen in strong one-point perspective, no people: both walls are neat, orderly stacks of human skulls and long bones piled like firewood, "
                    "with bands of skulls set in regular patterns and rows of crossed bones, drawn in a simple stylised cartoon way (not gory, no faces, no flesh); "
                    "a rough rounded stone ceiling, damp floor with a shallow puddle reflecting a small, steady amber light from a single match flame out of sight in the foreground; deep blue-black beyond. " + DARK,
                    "Exact layout: the vanishing point at 50% width, 42% height; the bottom 20% of the picture is open floor (characters stand there). Full-bleed, no frame or border."),
    "BG-niche-shut-v1": ("The very end of a dead-end quarry gallery under Paris, seen straight on at eye level, no people: rough pale limestone walls, in the centre of the back wall a low, heavy, iron-banded wooden door with a big iron bolt on its right side sliding into a socket; "
                      "a thick old iron water pipe runs along the wall at head height and disappears into the ceiling; a dripping stain; packed-earth floor; one dim amber light from the left foreground. " + DARK,
                      "Exact layout (percent of image width from the left, height from the top): the door spans 38–62% of the width, 36–84% of the height; the iron pipe runs horizontally across the whole width at 22% height. "
                      "The bottom 18% of the picture is open floor (characters stand there). Full-bleed, no frame or border."),
}
BG_EDITS = [
    ("BG-niche-open-v1", "BG-niche-shut-v1", "Same image, same framing. The heavy door is now swung wide open towards the viewer on the left, and the bolt is slid back. Behind it we see a tiny bare stone cell: a heap of straw with a grey blanket, a tin cup, a crust of bread, "
     "a short candle stub burned low in a saucer, and the same iron water pipe running along its wall; the cell is dim and empty of people. Everything else stays identical."),
    ("BG-galerie-grille", "BG-galerie", "Same image, same framing. Add ONE thing: a heavy old black iron gate (a grille of vertical bars) closes the whole width of the tunnel about two thirds of the way down, fixed to the stone walls on both sides, "
     "locked with a big iron padlock hanging on a chain at its middle; the tunnel continues in darkness behind the bars. Everything else stays identical."),
    ("BG-rue-matin", "BG-rue", "Same street, same framing. Change only the time and the light: early morning, a pale grey-blue dawn sky behind the houses, the gas lamp now OFF, the lodge window and the printing shop window dark, a thin steady rain still falling, wet cobbles shining pale. Everything else stays identical."),
]

# Round 2 (owner notes): the catacomb sets more haunting (edits of the first approved versions, same framing so the
# character placement in art/layers.json still fits), and real art for the drawn props. Counts and lengths stay engine-drawn:
# each candle is one sprite shown at its exact length, the rack is built from one plank, one post and one bottle sprite.
HAUNT = ("Make the place more haunting and eerie, still in exactly the same clear-line comic style: cartoon skulls with empty black eye sockets, "
         "simple and readable, never gory (no blood, no flesh, no bodies). Deeper shadows, a cold blue-green darkness in the far corners, "
         "thick old grey cobwebs, while the warm amber light from the foreground stays as it is.")
SCARY = [
    ("BG-ossuaire", "BG-ossuaire-v1", "Same image, same framing, same one-point perspective and same light. " + HAUNT +
     " Add many more bones: untidy heaps of loose skulls and long bones along the foot of both walls, a few bones scattered on the floor near the walls, "
     "skulls set into the stone arch of the ceiling, a broken bone lying in the puddle, cobwebs hanging between the stacked skulls, "
     "and the far end of the gallery fading into a faint low mist. Keep the middle of the floor and the bottom fifth of the picture clear for people to stand "
     "(only a few small bones at its edges). No text anywhere."),
    ("BG-niche-shut", "BG-niche-shut-v1", "Same image, same framing. Keep the door, its bolt, the iron water pipe and the open floor in the bottom fifth exactly where they are. " + HAUNT +
     " This dead end lies next to the catacombs' ossuary, so add old bones: neat stacks of skulls and long bones piled like firewood against the left and right walls up to waist height, "
     "a few loose skulls and bones in the corners of the floor, cobwebs in the corners of the ceiling and around the door frame. No text anywhere."),
]
SCARY2 = [  # after BG-niche-shut is approved: the open door is an edit of the NEW shut picture, so the two match
    ("BG-niche-open", "BG-niche-shut", "Same image, same framing, same bones and cobwebs. The heavy door is now swung wide open towards the viewer on the left, and the bolt is slid back. "
     "Behind it we see a tiny bare stone cell: a heap of straw with a grey blanket, a tin cup, a crust of bread, a short candle stub burned low in a saucer, "
     "and the same iron water pipe running along its wall; the cell is dim and empty of people. Everything else stays identical."),
]
SIDE = "Seen exactly from the side at eye level: no perspective, no cast shadow, no floor."
PROPS2 = [
    # (id, aspect, description)
    ("PROP-bougies", "16:9", "exactly three separate objects side by side, with wide empty gaps of magenta between them: three plain UNLIT household wax candles standing upright, "
     "all exactly the same height and the same thickness, each about eight times as tall as it is wide and about three quarters of the picture height. "
     "Left: pure white wax. Middle: medium blue wax. Right: bright green wax (the green of a green apple). Each is a simple straight smooth cylinder, "
     "its top slightly melted into a shallow cup with a short black wick, and one small drip of its own wax running a little way down one side near the top; "
     "the bottom is cut perfectly flat and level. No holder, no saucer, no flame, no smoke. " + SIDE),
    ("PROP-bouteille", "3:4", "a single old bottle of fine French wine standing upright: dark bottle-green glass with one soft highlight, a tall neck capped with dark burgundy sealing wax, "
     "a plain cream paper label that is completely blank, a little grey cellar dust and one tiny cobweb on the shoulder; the bottom is flat. " + SIDE),
    ("PROP-planche", "16:9", "one long, plain, thick shelf plank of an old cellar wine rack, dark oak, about fourteen times as wide as it is tall, seen from the front and very slightly from above "
     "so a thin strip of its top surface shows, wood grain and a few worn nicks, nothing on it, perfectly horizontal and straight."),
    ("PROP-montant", "9:16", "one plain square upright post of an old cellar wine rack, dark oak, about twelve times as tall as it is wide, standing perfectly vertical and straight, "
     "seen straight from the front, wood grain and a few worn nicks, nothing attached to it."),
    ("PROP-livre", "4:3", "a thick old cellar ledger book, closed, lying flat, seen from the front and a little from above: a worn dark-brown leather cover with scuffed corners, "
     "a darker leather spine with raised bands, cream page edges, a dark red ribbon bookmark hanging out; the cover is plain (no title, no letters)."),
    ("PROP-livre-ouvert", "3:2", "the same kind of thick old leather-bound ledger lying wide open and flat, seen from straight above: two big plain cream paper pages, COMPLETELY BLANK "
     "(no writing, no ruled lines, no numbers), a soft shadow in the centre fold, the worn dark-brown leather cover showing as a thin border around the pages, "
     "a dark red ribbon bookmark lying along the outer edge of the right page."),
    ("PROP-chapeau-dedans", "4:3", "the same black 1930s felt homburg hat as in the attached reference, turned upside down and resting on its crown, seen from above at a "
     "three-quarter angle (NOT straight down), so the deep bowl of the hat clearly reads as a hat: the curled dark felt brim all around, a brown leather sweatband along the inside of the rim, "
     "the cream silk lining with a few soft folds deep inside, and on the far inside wall of the lining, facing the viewer, a small sewn-on cream cloth label, a flat RECTANGLE about a fifth "
     "of the hat's width, COMPLETELY BLANK (no letters, no numbers, no logo). A few raindrops on the felt."),
    ("PROP-carte", "3:2", "a small old printed trade card of 1934, cream card stock with slightly rounded corners and a thin double border line printed in dark ink near its edges, "
     "lying perfectly flat, seen from straight above; everything inside the border is COMPLETELY BLANK (no letters, no numbers, no pictures, no ornaments)."),
]
CLOSEUP_BG = [
    ("CU-table-dessus", "the top of a round salon table covered with a slightly worn green baize cloth, seen from straight above and filling the WHOLE picture edge to edge, "
     "a few soft creases, warm lamplight from the top left; nothing on it."),
    ("CU-table-face", "a close-up at eye level of the edge of a salon table covered with a green baize cloth: the flat table top is seen almost edge-on as a horizontal band "
     "filling the bottom fifth of the picture (its front edge a straight horizontal line at 80% of the picture height, the cloth hanging below it), and behind it a plain wall of dark, "
     "warm wood panelling in lamplight fills the rest of the picture; nothing on the table."),
]


def main():
    A.JOBS.clear()
    out = ["# Nano Banana Pro — case 3 image jobs (generated)", "",
           "Generated by `tools/art_jobs3.py`. **Do not edit by hand.** Same rules as `art/NANO-BANANA.md`. Machine-readable copy: `art/jobs3.jsonl`.", ""]
    out += ["## 1 · Model sheets", ""]
    for k, layout in SHEET_LAYOUT.items():
        nm, desc = CH[k]
        out.append(A.job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=["art/refs/STYLE-02.png", "art/refs/CHAR-ISI.png (for scale and line style only)"],
            prompt=A.block(f"Character model sheet for an original comic character, matching the drawing style of the first attached image exactly. {nm}: {desc}",
                           "Layout: " + layout, "Scale: the second attached sheet shows the inspector, who is very tall (about 1.95 m); draw this character at their own natural height relative to him.",
                           STYLE, NEG, A.WHITE)))
    out += ["## 2 · Backgrounds", ""]
    for jid, (desc, geom) in BG.items():
        dark = jid in ("BG-cave", "BG-galerie", "BG-ossuaire-v1", "BG-niche-shut-v1")
        att = ["art/refs/STYLE-02.png"] + (["art/refs/STYLE-03.png (the darker palette and the stone: use for colour and finish ONLY, never copy its people or framing)"] if dark else [])
        out.append(A.job(jid, purpose="Empty set (people and props are game layers).", aspect="16:9", attach=att,
            prompt=A.block(f"Using the attached image{'s' if dark else ''} as the exact style reference (line, colour and finish ONLY — do not copy {'their' if dark else 'its'} framing or people), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                           geom, "No people, no animals, no loose objects in the foreground.", STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(A.job(jid, purpose="Variant of an approved background.", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=text, edit_of=base))
    out += ["## 3 · Poses (magenta cut-outs)", ""]
    for jid, k, pose in POSES:
        nm, desc = CH[k]
        sheet = f"art/refs/CHAR-{k}.png"
        att = ["art/refs/STYLE-02.png", sheet]
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=att,
            prompt=A.block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}", "Pose: " + pose, A.LOOSE, STYLE, NEG, A.MAGENTA)))
    out += ["## 4 · Portraits", ""]
    for k in ("LAG", "HUB", "ROU", "LUL", "FAB"):
        nm, desc = CH[k]
        out.append(A.job(f"PORTRAIT-{k}", purpose=f"{nm} — head-and-shoulders portrait.", aspect="1:1", attach=[f"art/refs/CHAR-{k}.png"],
            prompt=A.block(f"Using the attached image as the exact design reference, draw a head-and-shoulders portrait of {nm}: {desc}",
                           "Framing: a TIGHT, square, centred CLOSE-UP of the face, facing the viewer: the head (with any hat or hair) fills at least 75% of the picture height, only the collar and the tops of the shoulders show at the very bottom edge, nothing below the shoulders. A typical, readable expression, mouth closed or lightly smiling. Readable at 50 pixels. Headwear exactly as on the reference. No text, no background marks, no rain streaks.", STYLE, NEG, A.MAGENTA)))
    out += ["## 5 · Props", ""]
    for jid, obj in PROPS:
        out.append(A.job(jid, purpose=obj[0].upper() + obj[1:] + ".", aspect="1:1", attach=[],
            prompt=A.block(f"Draw a single object: {obj}. Only the object on flat magenta: no floor, no table, no room, no blur.", STYLE, NEG, A.MAGENTA)))
    out += ["## 6 · Round 2: haunting catacombs (edits of the first versions)", ""]
    for jid, base, text in SCARY + SCARY2:
        out.append(A.job(jid, purpose="More bones, more haunting; same framing as " + base + ".", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=text, edit_of=base))
    out += ["## 7 · Round 2: props drawn by the engine until now (counts and lengths stay engine-drawn)", ""]
    for jid, aspect, obj in PROPS2:
        out.append(A.job(jid, purpose=obj[0].upper() + obj[1:80] + "…", aspect=aspect, attach=["art/refs/STYLE-03.png (colour and finish only)"] + (["art/refs/PROP-chapeau.png (the same hat)"] if jid == "PROP-chapeau-dedans" else []),
            prompt=A.block(f"Draw {'' if obj.startswith('exactly') else 'a single object: '}{obj} Only the object{'s' if obj.startswith('exactly') else ''} on flat magenta: no table, no room, no blur.", STYLE, NEG, A.MAGENTA)))
    for jid, desc in CLOSEUP_BG:
        out.append(A.job(jid, purpose="Close-up backdrop (the engine draws the objects and their text on it).", aspect="16:9", attach=["art/refs/BG-salon.png (colour and finish only)"],
            prompt=A.block(f"Using the attached image as the style reference (line, colour and finish ONLY), draw {desc}", "No people, no objects.", STYLE, NEG)))
    (ROOT / "art/NANO-BANANA-JOBS-3.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs3.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in A.JOBS), encoding="utf-8")
    print(f"wrote art/NANO-BANANA-JOBS-3.md and art/jobs3.jsonl ({len(A.JOBS)} jobs)")


if __name__ == "__main__":
    main()

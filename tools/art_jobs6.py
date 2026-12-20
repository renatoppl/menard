#!/usr/bin/env python3
"""Case 6 (Le Disque de Shanghai, the French Concession, January 1935) image jobs → art/NANO-BANANA-JOBS-6.md + art/jobs6.jsonl

Same rules and helpers as tools/art_jobs.py (case 1): style text, magenta cut-outs, LOOSE rule, no text in art.
Every prompt carries DIGNITY (art bible rule 9); backgrounds, edits, the style anchor and the ending also carry CITY.
Character specs are locked in docs/characters-case6.md — change them there first.
Clue-critical things are NOT in the art: the Customs House clock and Olga's wall clock have no hands (the engine draws them),
the studio cabinet is open and empty (the engine counts the blank wax discs and draws the labelled box), Olga's record
shelf is empty (the engine counts the records), the record label is engine text, and the chimes are an engine panel.
    python3 tools/art_jobs6.py
    .venv/bin/python tools/batch_images.py --state-dir art/batch6 prepare --input art/jobs6.jsonl --ids … --variants 2
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import art_jobs as A  # noqa: E402

STYLE = A.STYLE.replace("Belgium 1934", "the French Concession of Shanghai, January 1935: cool grey-blue winter light, river mist, warm lamplight")
NEG = A.NEG.replace(", and no red anywhere except on the red suitcases", "").replace("any text, letters, numbers,", "any text, letters, numbers, Chinese or Vietnamese characters, shop signs with writing,") + \
    " No skyscrapers or modern towers; no religious building or symbol."
# Art bible rule 9 (dignity): EVERY case 6 prompt carries DIGNITY; backgrounds and edits also carry CITY (the place itself, no exotic cliché).
DIGNITY = ("Draw every character, whether Chinese, Vietnamese, Russian or French, with the same respect and the same degree of cartoon simplification as the inspector: "
           "natural, individual faces and proportions, researched 1930s clothing, no ethnic caricature of any kind (no exaggerated lips, noses or eyes, no slanted-eye caricature), "
           "no exotic cliché, nobody drawn as a type. They are the experts of their own city.")
CITY = ("Draw Shanghai as it really was in 1935, a modern cosmopolitan port city: no exotic cliché (no dragons, no lanterns hung everywhere, no pagoda roofs on European buildings, "
        "no smoky opium-den mood). If any figure appears in the distance, the same respect applies: " + DIGNITY)

CH = {
    "ISI": A.CH["ISI"],
    "NGU": ("Brigadier Nguyen", "a slim young Vietnamese police sergeant of 25 with a calm, intelligent face, short black hair, clean-shaven. A dark navy-blue police uniform of the French Concession of Shanghai: a high-collared tunic with brass buttons, a dark peaked cap with a small brass badge, a black leather Sam Browne belt with a shoulder strap and a small closed holster pouch, dark trousers, black shoes."),
    "AHF": ("Ah-Fu the newspaper boy", "a lively Chinese boy of 10 with a round face, bright eyes and short black hair (no hat). A padded blue cotton jacket with a high collar and knotted cloth frog buttons, dark trousers, black cloth shoes."),
    "LIN": ("Lin Mei the singer", "a young Chinese singer of 22 with a gentle, expressive face, black hair in a 1930s finger-waved bob, small pearl earrings. A long dark-blue qipao with a small white flower pattern and a high collar, a short brown fur jacket worn over it, black heeled shoes."),
    "VAS": ("Vassiliev the violinist", "a tall, thin Russian émigré of 55 with a long, lined, sad face, deep-set eyes and swept-back grey-white hair, clean-shaven. A long, worn brown overcoat with a curly dark-brown astrakhan collar over a dark suit, dark grey trousers, old but polished brown shoes."),
    "BER": ("Monsieur Bertin, the record company director", "a round, short Frenchman of 55 with a pink face, slicked-back grey hair, a small pointed grey goatee and a curled grey moustache, a monocle on a thin black cord. A light-grey three-piece suit with a gold watch chain, a dark-red bow tie, a white wing-collar shirt, grey spats over black shoes."),
    "OLG": ("Madame Olga, the café owner", "a sturdy, energetic Russian woman of about 50: an oval face with a firm jaw (no double chin), a straight natural nose in the same skin colour as her face (no pink or red tip), a few smile lines at the eyes, bright grey eyes, fair hair streaked with grey and braided in a crown round her head. A dark-green wool dress, a red Russian shawl with a big printed flower pattern over her shoulders, a plain dark-grey work apron tied at the waist (no white bib apron, no cap)."),
}
PITCH = {k: f"art/refs/PITCH-SH-{k}.png (the same character in an earlier picture: keep this face, hair and clothing)" for k in ("NGU", "AHF", "LIN", "VAS")}
SHEET_LAYOUT = {
    "NGU": "Top row: four full-body standing views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: calm and attentive; a warm, amused smile; saluting; firm and serious.",
    "AHF": "Top row: four full-body standing views (front, three-quarter, side, back), a bundle of folded blank newspapers under his arm. Bottom row: four head-and-shoulders expressions: shouting cheerfully (selling papers); proud and knowing; surprised; very serious, counting on his fingers.",
    "LIN": "Top row: four full-body standing views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: a warm smile; singing with eyes closed; shocked and hurt; tender and moved.",
    "VAS": "Top row: four full-body standing views (front, three-quarter, side, back), holding a dark-brown leather violin case. Bottom row: four head-and-shoulders expressions: reserved and polite; playing the violin with eyes half closed; cold and controlled; ashamed and moved.",
    "BER": "Top row: four full-body standing views (front, three-quarter, side, back), an unlit cigar in one hand. Bottom row: four head-and-shoulders expressions: pompous and proud (monocle in place); furious; panicking (monocle fallen out); grudgingly sincere.",
    "OLG": "Top row: four full-body standing views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: a big welcoming laugh; scolding; astonished; sad and gentle.",
}
POSES = [
    ("POSE-NGU-standing", "NGU", A.STANDING + " Writing in a small notebook with a pencil, looking up with a calm half-smile."),
    ("POSE-NGU-stop", "NGU", A.STANDING + " Stopped dead, as if at an invisible line on the ground: one arm stretched out sideways, palm open, holding himself back; his face torn between duty and frustration. Nothing in his hands."),
    ("POSE-AHF-standing", "AHF", A.STANDING + " A bundle of folded newspapers (blank pages, no letters) under one arm; the other hand raised high, waving one newspaper, mouth open, shouting cheerfully."),
    ("POSE-AHF-count", "AHF", A.STANDING + " Teaching like a little schoolmaster: one hand held up showing four fingers, the other hand on his hip; the bundle of folded blank newspapers tucked under that arm; proud and serious."),
    ("POSE-LIN-standing", "LIN", A.STANDING + " Hands together in front of her, a warm, simple smile. Nothing in her hands."),
    ("POSE-LIN-sing", "LIN", A.STANDING + " Singing, eyes closed, chin slightly raised, both hands clasped softly against her chest; the fur jacket open. Nothing in her hands."),
    ("POSE-VAS-standing", "VAS", A.STANDING + " Holding his dark-brown leather violin case by the handle at his side, standing very straight, reserved and polite. Only the violin case."),
    ("POSE-VAS-violon", "VAS", A.STANDING + " Playing the violin: the violin under his chin, the bow drawn across the strings, eyes half closed, absorbed. His overcoat open. Only the violin and the bow."),
    ("POSE-VAS-carton", "VAS", A.STANDING + " Arriving in a hurry: his dark-brown leather violin case in one hand, and under the other arm a big flat dark-grey cardboard music portfolio tied with a black ribbon (about 40 cm square). Slightly out of breath, guarded expression."),
    ("POSE-VAS-disque", "VAS", A.STANDING + " Holding a flat square cardboard box (about 35 cm square, plain buff colour, no writing) tightly against his chest with both arms, like a treasure; his face torn, ashamed and defiant. Only the box."),
    ("POSE-BER-standing", "BER", A.STANDING + " Pompous: one thumb in his waistcoat pocket, the other hand holding an unlit cigar, chin up, monocle in place."),
    ("POSE-BER-panic", "BER", A.STANDING + " In a panic, early in the morning: no jacket and no bow tie, waistcoat half buttoned, grey hair standing up in tufts, monocle dangling on its cord, both hands raised in despair, mouth open."),
    ("POSE-OLG-standing", "OLG", A.STANDING + " The proud owner welcoming a guest into her café: she holds out ONE steaming glass of tea in a metal glass-holder towards the viewer with one hand, her other hand on her hip, a warm, open laugh. Only the glass of tea; no tray."),
]
BG = {
    "BG-quai6": ("The Quai de France, the riverside promenade of the French Concession of Shanghai, on a cold, misty January afternoon in 1935, eye level, no people: a wide stone-paved quay with a low granite parapet along the river, "
                 "bare plane trees and cast-iron gas lamps; on the LEFT, a row of three-storey red-brick and grey-stone buildings with shuttered windows and wrought-iron balconies; "
                 "behind the parapet, the wide grey-brown Huangpu river with a few wooden sampans, a junk with ribbed batten sails and a small black steamer with a thin plume of smoke; "
                 "in the middle distance, at the end of the waterfront, the tall square stone clock tower of the Customs House (a neoclassical building with columns and a stepped tower), "
                 "its LARGE round white clock face clearly visible, facing the viewer, with NO HANDS and no numbers (only twelve small tick marks). Thin river mist softens the distance.",
                 "Exact layout (percent of image width from the left, height from the top): horizon and river surface between 40% and 72% height on the right two-thirds. The buildings span 0–30% of the width. "
                 "The clock tower spans 52–62% of the width, its top at 5% height; the clock face is centred at 57% of the width and 22% of the height, its diameter about 7% of the image width. "
                 "The parapet runs from 30% to 100% of the width at 70% height. The bottom 24% of the picture is empty stone quay (characters stand there). Full-bleed, no frame or border."),
    "BG-avenue6": ("Avenue Édouard-VII in Shanghai, the wide avenue that is the border between the French Concession and the International Settlement, on a cold, misty January morning in 1935, eye level, no people: "
                   "a broad avenue running straight into the distance, double tram tracks with overhead wires down its middle; a green-and-cream tram with a trolley pole waiting at a stop on the LEFT side; "
                   "bare plane trees and gas lamps along both pavements; on both sides, three- and four-storey stone and brick buildings with arcades and balconies (the left side a little more French in style, the right side a little more British); "
                   "on each pavement, a small empty wooden police sentry box (the left one painted dark blue, the right one painted dark green).",
                   "Exact layout (percent of image width from the left, height from the top): one-point perspective, vanishing point at 50% width and 42% height. The tram at the stop: 8–40% of the width, 34–66% height. "
                   "Sentry boxes: the left one at 3–9% of the width, the right one at 88–95%, both standing between 50% and 72% height. The bottom 24% of the picture is empty roadway and pavement (characters stand there). Full-bleed, no frame or border."),
    "BG-cafe6": ("Inside a small Russian café on Avenue Joffre, in the French Concession of Shanghai, a cold January afternoon in 1935, seen straight on at eye level like a theatre stage, no people: warm wood panelling, a patterned wallpaper, two big windows misted at the corners showing a grey street with bare plane trees. "
                 "On the LEFT, a wooden counter with a big shining brass samovar, glasses in metal holders, a plate of small pastries and a round cake under a glass bell. "
                 "On the back wall in the centre, a round wooden wall clock with a white face and NO HANDS and no numbers (only tick marks). "
                 "On the RIGHT of the back wall, a long wooden wall shelf, completely EMPTY (nothing on it at all); below it, on a small side table, a wind-up gramophone with a big brass horn. "
                 "In the middle, two small round café tables with bentwood chairs, empty; an embroidered tablecloth on one. A corner near the gramophone with a music stand.",
                 "Exact layout (percent of image width from the left, height from the top): the back wall is flat and frontal. Counter and samovar: 0–30% of the width, 40–78% height (samovar top at 34% height). "
                 "Wall clock: centred at 47% of the width and 16% of the height, diameter about 7% of the width. Windows: 32–42% and 52–60% of the width, 10–50% height. "
                 "The EMPTY record shelf: a single wooden board from 64% to 92% of the width at 23% height, with a back panel from 12% to 23% height. Gramophone: 66–80% of the width, 42–66% height. "
                 "Floor: the bottom 20% of the picture is empty wooden floor (characters stand there). Full-bleed, no frame or border."),
    "BG-studio6": ("The recording studio of a small French record company in Shanghai, an evening in January 1935, seen straight on at eye level like a theatre stage, no people: a tall room with padded walls and heavy dark-red acoustic drapes, warm light from hanging lamps. "
                   "On the LEFT, a tall casement window with both panes swung OPEN onto the cold misty night: grey roofs and, far away above them, the silhouette of a tall square clock tower with a faintly lit round face. "
                   "Left of centre, a heavy 1930s disc-recording lathe on an iron table (a turntable with a cutting arm and a weight drive), with a blank amber wax disc on it. "
                   "In the centre, a big conical recording horn on a tall wooden stand, its mouth facing the room. "
                   "Right of centre, a black upright piano with its lid open and a stool. "
                   "On the RIGHT, a tall grey metal cabinet with its two doors swung wide OPEN, its inside completely EMPTY, with two bare shelves; a small electric heater glows orange at its foot. "
                   "High on the back wall in the centre, a small round red glass lamp in a metal cage (unlit), above a padded door.",
                   "Exact layout (percent of image width from the left, height from the top): the back wall is flat and frontal. Window: 0–18% of the width, 8–62% height. Recording lathe: 22–40% of the width, 48–76% height. "
                   "Recording horn: 42–52% of the width, 18–58% height. Piano: 54–74% of the width, 44–78% height. The open cabinet: its EMPTY inside spans 79–95% of the width and 24–74% height, the open doors on either side. "
                   "Red lamp: centred at 50% of the width and 7% of the height. Floor: the bottom 20% of the picture is empty dark floorboards (characters stand there). Full-bleed, no frame or border."),
}
BG_EDITS = [
    ("BG-cafe6-soir", "BG-cafe6", "Same café, same framing, same furniture at the same places. Change ONLY the light: evening; the windows now show a dark-blue night street with lit gas lamps; the café glows with warm yellow lamplight from hanging lamps; steam rises from the samovar. The record shelf stays completely EMPTY, the wall clock still has NO hands. Everything else stays identical."),
    ("BG-studio6-matin", "BG-studio6", "Same studio, same framing, same furniture at the same places. Change ONLY the light: early morning; the hanging lamps are off; cold pale grey daylight comes through the open window; the misty roofs and the distant clock tower are lighter. The cabinet stays open and EMPTY, the red lamp unlit. Everything else stays identical."),
]


# Props (magenta, no reference image: an attached room bleeds into the magenta). The engine keeps every count and lays them in
# the perspective of the real shelves (game/src/art6.js), so the art itself never carries a count or a word.
PROPS = [
    ("PROP-disques6", "16:9", "Thirteen separate gramophone-record sleeves of the 1930s, each seen exactly from the side so that only its SPINE shows: "
     "a tall, narrow, upright rectangle about ten times taller than it is wide, standing straight, drawn flat and frontal (no perspective). "
     "Top row, left to right, SEVEN spines in solid colours: dark red, navy blue, bottle green, ochre yellow, plum, sky blue, brown. "
     "Bottom row, left to right, FIVE spines: teal, orange, grey-blue, maroon, olive green; then, last on the right, ONE spine about three times wider than the others, "
     "of plain unprinted cream-buff paper with no colour band (a thick wax disc in a plain paper sleeve). "
     "On each coloured spine, a small cream paper strip near the top, completely blank: no letters, no numbers, no lines. "
     "All thirteen spines are the same height, evenly spaced with WIDE gaps of plain magenta between them: no two touch or overlap. Only the spines, nothing else."),
    ("PROP-cire6", "1:1", "ONE blank wax recording disc of 1935 (a wax master before recording): a thick, solid disc of smooth golden-amber wax, about 33 cm across and 3 cm thick, "
     "with a small hole in the centre, lying FLAT, seen from the front and a little from above, so that its top face is a wide flat ellipse and its thick edge shows as a band below it. "
     "No grooves, no label, no writing. Only the disc."),
    ("PROP-boite6", "1:1", "ONE flat square cardboard box made to hold one gramophone record, plain buff kraft colour, about 35 cm square and 4 cm thick, STANDING upright on its edge, "
     "seen from the front and a little from the left, so that its front face is almost square and its left edge shows as a narrow strip. "
     "In the middle of the front face, one rectangular white paper label, glued flat, completely BLANK: no letters, no numbers, no lines. Only the box."),
]


def main():
    A.JOBS.clear()
    out = ["# Nano Banana Pro — case 6 image jobs (generated)", "",
           "Generated by `tools/art_jobs6.py`. **Do not edit by hand.** Same rules as `art/NANO-BANANA.md`. Machine-readable copy: `art/jobs6.jsonl`.", ""]
    out += ["## 1 · Style anchor (case 6)", "", A.job("STYLE-06", purpose="Shanghai winter palette; every case 6 job attaches it.", aspect="16:9",
        attach=["art/refs/STYLE-01.png (line and finish)", "art/refs/CHAR-ISI.png"],
        prompt=A.block("Using the first attached image as the exact style reference (line, colour and finish ONLY) and the second as the exact design reference for the inspector, draw a single wide comic-album panel: "
                       "the Quai de France in Shanghai on a cold, misty January afternoon in 1935: a wide stone quay with bare plane trees and gas lamps, the grey-brown Huangpu river with wooden sampans and a junk with ribbed batten sails, "
                       "a green-and-cream tram with a trolley pole, and far along the waterfront a tall square stone clock tower in the mist.",
                       "In the foreground, large in the frame: " + CH["ISI"][1] + " He has just stepped off a steamer: he peers eagerly into the mist with one eyebrow raised, expecting mystery, his collar turned up against the cold.",
                       "Cool grey-blue winter light with a few warm lamps. The picture is full-bleed: no frame or border.", DIGNITY, CITY, STYLE, NEG))]
    out += ["## 2 · Model sheets", ""]
    for k, layout in SHEET_LAYOUT.items():
        nm, desc = CH[k]
        attach = ["art/refs/STYLE-06.png", "art/refs/CHAR-ISI.png (for scale and line style only)"] + ([PITCH[k]] if k in PITCH else [])
        out.append(A.job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=attach,
            prompt=A.block(f"Character model sheet for an original comic character, matching the drawing style of the first attached image exactly. {nm}: {desc}",
                           "Layout: " + layout, "Scale: the second attached sheet shows the inspector, who is very tall (about 1.95 m); draw this character at their own natural height relative to him.",
                           ("The third attached image shows this same character in an earlier picture: keep that face, hairstyle and clothing exactly, cleaned up into a model sheet. " if k in PITCH else ""),
                           DIGNITY, STYLE, NEG, A.WHITE)))
    out += ["## 3 · Backgrounds", ""]
    for jid, (desc, geom) in BG.items():
        out.append(A.job(jid, purpose="Empty set (people and clue props are game layers).", aspect="16:9", attach=["art/refs/STYLE-06.png"],
            prompt=A.block(f"Using the attached image as the exact style reference (line, colour and finish ONLY — do not copy its framing or its people), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                           geom, "No people, no animals, no loose objects in the foreground.", CITY, STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(A.job(jid, purpose="Lighting variant of an approved background.", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=A.block(text, CITY), edit_of=base))
    out += ["## 4 · Poses (magenta cut-outs)", ""]
    for jid, k, pose in POSES:
        nm, desc = CH[k]
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=["art/refs/STYLE-06.png", f"art/refs/CHAR-{k}.png"],
            prompt=A.block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}",
                           "Pose: " + pose, A.LOOSE, DIGNITY, STYLE, NEG, A.MAGENTA)))
    out += ["## 5 · Portraits", ""]
    for k in ("NGU", "AHF", "LIN", "VAS", "BER", "OLG"):
        nm, desc = CH[k]
        out.append(A.job(f"PORTRAIT-{k}", purpose=f"{nm} — head-and-shoulders portrait.", aspect="1:1", attach=[f"art/refs/CHAR-{k}.png"],
            prompt=A.block(f"Using the attached image as the exact design reference, draw a head-and-shoulders portrait of {nm}: {desc}",
                           "Framing: square, centred, facing the viewer, from the top of the head (or cap) down to mid-chest only; a typical, readable, friendly expression. Readable at 50 pixels. Headwear exactly as on the reference. Nothing in the hands.",
                           DIGNITY, STYLE, NEG, A.MAGENTA)))
    FACES = ("Every figure keeps the exact anatomy and proportions of its model sheet: natural heads, hands with five fingers, no distorted or melted faces or limbs. "
             "Every face has OPEN eyes with natural lids, drawn the same way for everyone as on the model sheets; children have natural almond eyes with lids and a natural smile, no gaping grin and no tongue; "
             "joy shows in the mouths, the eyebrows and the bodies, never with eyes squeezed shut.")
    out += ["## 6 · Ending (place `fin6`; regenerated 2026-12-19 after the edited version had gone soft and deformed)", "", A.job("KEY-FIN-6", purpose="A week later: the record plays in Olga's café, and everyone dances. Full scene.", aspect="16:9",
        attach=["art/refs/STYLE-06.png", "art/refs/BG-cafe6-soir.png (the café)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-OLG.png", "art/refs/CHAR-LIN.png", "art/refs/CHAR-VAS.png", "art/refs/CHAR-BER.png", "art/refs/CHAR-NGU.png", "art/refs/CHAR-AHF.png"],
        prompt=A.block("Using the first attached image as the exact style reference, the second as the exact café, and the next seven as the exact design references of the characters, draw one wide comic-album panel: the happy last panel of the album. "
                       "Evening in the little Russian café, warm lamplight, steam from the samovar. The gramophone with its brass horn is playing a record. In the middle of the floor, the very tall thin inspector (black bowler hat, grey coat, green scarf) dances stiffly and awkwardly with Madame Olga "
                       "(a sturdy woman of about 50 with a firm jaw, a natural nose, fair hair streaked with grey braided in a crown, red flowered shawl, green dress, dark-grey work apron), who smiles broadly and leads. "
                       "Right beside them, in the foreground, the young police sergeant Nguyen (dark-blue uniform and peaked cap) and the singer Lin Mei (blue flowered qipao, short brown fur jacket) clap along, smiling. "
                       "The tall grey-haired violinist Vassiliev stands by the gramophone holding up a gramophone record in its plain paper sleeve, moved; the round director Bertin raises a glass of tea; "
                       "the newspaper boy Ah-Fu holds up a folded newspaper, calling out cheerfully with a small open mouth.",
                       FACES, "No text anywhere (the record and the newspaper have no letters). Full-bleed, no frame or border.", DIGNITY, CITY, STYLE, NEG))]
    out += ["## 6b · The very last picture (place `fin6b`): the inspector eats", "", A.job("KEY-FIN-6b", purpose="Noon on the last day: Ah-Fu teaches the inspector to eat soup dumplings with chopsticks. Full scene.", aspect="16:9",
        attach=["art/refs/STYLE-06.png", "art/refs/CHAR-ISI.png", "art/refs/CHAR-AHF.png", "art/refs/CHAR-NGU.png"],
        prompt=A.block("Using the first attached image as the exact style reference (line, colour and finish), and the next three as the exact design references of the characters, draw one wide comic-album panel, the very last of the album. "
                       "Noon in a small, simple, busy dumpling restaurant in Shanghai's old town next to the French Concession, January 1935: plain whitewashed walls and dark wooden beams, square wooden tables and benches, "
                       "a counter at the back with tall stacks of round bamboo steamer baskets breathing clouds of steam, a big window onto the street with a green tram passing far away. A few other diners sit at the far tables, small and in the background. "
                       "At a table in the foreground: the very tall thin inspector (black bowler hat on his head, small round glasses, big grey eyebrows, grey coat, green scarf), SEATED on a bench, "
                       "holding a pair of chopsticks very clumsily in one hand and a white porcelain soup spoon in the other; between the chopsticks dangles one small pleated soup dumpling; his eyebrows are up, his cheeks puffed, surprised and delighted (the soup inside is hot!). "
                       "Standing beside him, the newspaper boy Ah-Fu (padded blue cotton jacket with frog buttons) shows him how to hold chopsticks with his own pair, proud and patient, a natural smile. "
                       "Across the table, Brigadier Nguyen (dark-blue uniform, his peaked cap set on the table) smiles warmly. On the table: an open round bamboo steamer full of small pleated soup dumplings, a little dish of dark vinegar with ginger strips, three cups of tea.",
                       FACES, "No text anywhere: no signs, no letters, no Chinese characters. Full-bleed, no frame or border.", DIGNITY, CITY, STYLE, NEG))]
    out += ["## 7 · Props (the engine counts and places them in the shelves' perspective)", ""]
    for jid, aspect, desc in PROPS:
        out.append(A.job(jid, purpose="Prop on magenta, laid out by the engine.", aspect=aspect, attach=[],
            prompt=A.block("Draw, as a simple comic-album object in clear-line style: " + desc, DIGNITY, STYLE, NEG, A.MAGENTA)))
    (ROOT / "art/NANO-BANANA-JOBS-6.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs6.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in A.JOBS), encoding="utf-8")
    print(f"wrote art/NANO-BANANA-JOBS-6.md and art/jobs6.jsonl ({len(A.JOBS)} jobs)")


if __name__ == "__main__":
    main()

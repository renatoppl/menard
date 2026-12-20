#!/usr/bin/env python3
"""Case 4 (Les Treize Desserts, Provence, Christmas 1934) image jobs → art/NANO-BANANA-JOBS-4.md + art/jobs4.jsonl

Same rules and helpers as tools/art_jobs.py (case 1): style text, magenta cut-outs, LOOSE rule, no text in art.
Character specs are locked in docs/characters-case4.md — change them there first.
Clue-critical things are NOT in the art: the tree is drawn bare (the engine hangs the baubles, candles, star and the key),
the table has no desserts (the engine counts them), the church bench is empty (the engine lays the shawl), the clock has no hands.
    python3 tools/art_jobs4.py
    .venv/bin/python tools/batch_images.py --state-dir art/batch4 prepare --input art/jobs4.jsonl --ids … --variants 2
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import art_jobs as A  # noqa: E402

STYLE = A.STYLE.replace("Belgium 1934", "France 1934, Provence in winter: cold bright mistral light")
NEG = A.NEG.replace(", and no red anywhere except on the red suitcases", "")

CH = {
    "ISI": A.CH["ISI"],
    "TOT": ("Toto", A.CH["TOT"][1].replace(" He holds a few wax crayons.", "")),
    "PEP": ("Pépé Fortuné, the old santon-maker", "a small, wiry, slightly bent Provençal old man of 80, a maker of clay crib figures. Tanned, weather-beaten face; a HUGE white handlebar moustache; bushy white eyebrows (smaller than the inspector's); sharp black eyes. A WIDE-BRIMMED, FLAT-CROWNED BLACK FELT HAT (a Provençal countryman's hat, never a bowler hat). A white collarless shirt, a black waistcoat, a wide RED flannel sash wound round his waist, brown corduroy trousers, heavy black boots. An olive-wood walking cane. Grey clay smudges on his thumbs."),
    "CLA": ("Tante Clarisse", "a tall, very straight Provençal woman of 52 who runs the house: a long pale face, thin lips, dark eyes, straight black eyebrows, black hair in a tight bun. Traditional Arles-style dress: a long black dress, a white lace fichu (shawl) crossed over the chest, a small black ribboned headdress on the bun. At her waist hangs a chatelaine chain with a ring of iron keys, a small pair of scissors and a little gold thimble. Severe, efficient, dignified."),
    "GTN": ("Oncle Gaston", "a stout, jovial man of 45 from Marseille: round red cheeks, slicked-back black hair with a side parting, a thin black moustache. A brown chalk-striped suit a little too tight over his belly, a loud orange-and-green tie, a gold watch chain, white-and-brown two-tone shoes. Always hungry, always smiling."),
    "MIR": ("Mireille", "a shy, slim Provençal girl of 17: dark eyes, dark-brown hair in ONE long braid over her shoulder, a gentle face. A simple blue wool dress with a small white collar; a little grey clay under her fingernails."),
    "TIT": ("Titin the shepherd", "a weather-beaten Provençal shepherd of about 60: grey stubble, a big grey moustache, a battered brown felt hat, a long cape of sheepskin worn with the white fleece outward over brown country clothes, a long wooden shepherd's crook. Kind, rough, slow."),
}
SHEET_LAYOUT = {
    "PEP": "Top row: four full-body standing views (front, three-quarter, side, back), with his cane and the small iron key on a red ribbon round his neck. Bottom row: five head-and-shoulders expressions: stern tyrant; tender (looking at a child); thundering (mouth open, shouting); asleep (eyes closed, snoring); ashamed and moved.",
    "CLA": "Top row: four full-body standing views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: precise and severe (reading); a small warm smile (for a child); cold and composed; tired and sad, eyes lowered.",
    "GTN": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: big jovial grin; chewing with his cheeks full; caught and embarrassed; indignant.",
    "MIR": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: shy smile; delighted, hands together; astonished ('for me?'); serious.",
    "TIT": "Top row: four full-body views (front, three-quarter, side, back), with his crook. Bottom row: three head-and-shoulders expressions: warm laugh; dismayed ('peuchère!'); proud.",
}
POSES = [
    ("POSE-TOT-winter", "TOT", A.STANDING + " Dressed for a cold, windy winter day: a navy-blue wool coat buttoned over his blue-and-white striped shirt (the stripes show at the collar), a long red knitted scarf, his blue cap, navy shorts, knee socks, brown shoes. Cheerful, waving one hand."),
    ("POSE-PEP-standing", "PEP", A.STANDING + " Both hands resting on the knob of his olive-wood cane planted in front of him, chin up, stern but with a twinkle. A small iron key hangs on a RED RIBBON round his neck, on his chest, clearly visible."),
    ("POSE-PEP-asleep", "PEP", "Seated, full figure, on an INVISIBLE armchair (draw no chair at all), facing the viewer, slumped deep asleep: head tilted to one side, eyes closed, mouth open, snoring; hands loose on his knees, his cane leaning against his leg. A small iron key hangs on a RED RIBBON round his neck, on his chest, clearly visible. His hat is still on his head."),
    ("POSE-PEP-nokey", "PEP", A.STANDING + " Furious and shocked, just woken in the night: one hand clutching his bare chest at the neck where a key used to hang; round his neck only a SHORT CUT END of red ribbon dangles (NO key at all); the other hand raises his olive-wood cane in the air; mouth wide open, shouting."),
    ("POSE-CLA-standing", "CLA", A.STANDING + " Holding a small handwritten card in both hands in front of her at chest height (we see only its blank back: no writing visible), reading it, precise and composed."),
    ("POSE-CLA-sad", "CLA", A.STANDING + " Hands empty and folded in front of her apron-less black dress, shoulders a little lowered, eyes cast down, tired and sad, very dignified. The keys, scissors and thimble still hang at her waist."),
    ("POSE-GTN-standing", "GTN", A.STANDING + " Holding a piece of nougat in one hand, about to bite it, a big jovial grin; the other hand on his belly. Only the nougat in his hand."),
    ("POSE-GTN-lamb", "GTN", A.STANDING + " Holding a small, fluffy WHITE LAMB in both arms against his chest, completely surprised, eyebrows up, his cheeks full (chewing). Only the lamb in his arms."),
    ("POSE-MIR-standing", "MIR", A.STANDING + " Holding out shyly in both hands a small painted clay crib figure (a little shepherd santon about 15 cm high), looking at it, a shy smile."),
    ("POSE-MIR-marie", "MIR", A.STANDING + " As the Virgin Mary in a village nativity play: a long white veil over her hair (her braid still visible), a long SKY-BLUE cloak over a plain white dress. In both hands, held gently against her chest, a tiny painted clay figure of a baby in swaddling clothes (a santon of the baby Jesus, about 10 cm). Serene, a little shy."),
    ("POSE-MIR-marie2", "MIR", A.STANDING + " As the Virgin Mary in a village nativity play, exactly the same costume: a long white veil over her hair (her braid still visible), a long SKY-BLUE cloak over a plain white dress. Her hands are now EMPTY and joined in front of her chest, palms together; she looks down gently and smiles. Nothing in her hands."),
    ("POSE-TIT-lamb", "TIT", A.STANDING + " A small fluffy WHITE LAMB tucked under one arm, his long wooden crook in the other hand, a warm proud smile."),
    ("POSE-TIT-nolamb", "TIT", A.STANDING + " Empty-handed except for his long crook in one hand; the other arm stretched out in dismay, mouth open ('Peuchère!'), eyebrows up. No lamb."),
    ("POSE-AGN-run", "AGN", "A small fluffy WHITE LAMB with a black nose and black hooves, seen from the side, galloping to the left at full speed, all four legs off the ground, ears flying, comic and lively. Full body, nothing else."),
]
BG = {
    "BG-gare4": ("The small railway station of Aubagne, Provence, on a bright, cold, windy December afternoon in 1934, eye level, no people: a stone platform with a cast-iron lamp post and a wooden bench; "
                 "a pale ochre station building with green shutters and a tiled roof on the left; fixed high on its wall, a long BLANK white enamel station nameboard with a dark-blue border (completely empty: no letters); "
                 "behind the platform, bare plane trees and two tall black cypresses bent by a strong wind; in the distance the rocky limestone peak of the Garlaban mountain under a hard, deep-blue sky with no clouds; dry leaves blowing.",
                 "Exact layout (percent of image width from the left, height from the top): horizon at 52% of the height. The station building spans 0–40% of the width. The blank nameboard spans 8–34% of the width and 18–26% of the height. "
                 "The Garlaban peak rises at 55–80% of the width, up to 22% height. The bottom 22% of the picture is empty stone platform (characters stand there). Full-bleed, no frame or border."),
    "BG-mas": ("The big main room of an old Provençal farmhouse (a mas) near Aubagne, Christmas Eve 1934, a sunny winter afternoon, seen straight on at eye level like a theatre stage, no people: ochre plaster walls, dark wooden beams, red terracotta floor tiles. "
               "On the LEFT: a huge stone fireplace with a big log burning, a brass plate and pottery on the mantel; in front of it, a high-backed rush-seated wooden armchair. "
               "In the CENTRE, against the back wall: a long wooden table covered with THREE white tablecloths (one over the other, their edges showing), three unlit white candles and three small saucers of bright green sprouted wheat tied with red ribbon; NOTHING else on the table (no food, no plates). "
               "Above the table on the back wall, a round wall clock with a white face and NO HANDS and no numbers; next to it a small window showing a hard blue sky and a black cypress bent by the wind. "
               "On the RIGHT: a carved walnut dresser with a Christmas crib of small painted clay figures (santons: villagers, shepherds, sheep, a little stable with an empty manger); and beside it, standing on the floor, a HUGE pine CHRISTMAS TREE that reaches up to the ceiling beams, completely BARE: green branches only, NO decorations at all (no baubles, no candles, no star, no garlands, no ribbons). "
               "At the foot of the tree, on the floor, an old iron-bound wooden strongbox with a big keyhole, CLOSED.",
               "Exact layout (percent of image width from the left, height from the top): the back wall is flat and frontal. Fireplace: 0–20% of the width, its opening from 42% to 76% height. Armchair: 18–28% of the width, 50–78% height. "
               "Table: 33–63% of the width, its top at 50% height (it stands against the back wall, so its legs end at 66% height). Wall clock: centred at 44% width and 16% height, diameter about 7% of the width. Window: 50–58% of the width, 12–36% height. "
               "Dresser with the crib: 63–76% of the width, top at 34% height, bottom at 72% height. Christmas tree: a tall slim cone from 76% to 98% of the width at its base, its tip at 3% height, its base at 74% height. "
               "Strongbox: 80–93% of the width, 66–80% height. Floor: the bottom 20% of the picture is empty terracotta tiles (characters stand there). Full-bleed, no frame or border."),
    "BG-atelier4": ("A santon-maker's workshop in a Provençal farmhouse, 1934, winter afternoon light from a small window, seen straight on at eye level, no people: whitewashed stone walls; on the left, tall wooden shelves crowded with rows of small painted clay crib figures (santons: shepherds, a baker, a fishwife, a man with a lantern, little sheep and donkeys) and unpainted grey ones drying; "
                    "in the centre, a big scarred wooden workbench with a lump of grey clay, small wooden modelling tools, little pots of paint and brushes, plaster moulds; at the back a small brick kiln; "
                    "on the right, on a high shelf, ONE tall figure (about 40 cm) completely hidden under a white cloth (only its tall, thin shape shows, with a rounded bump on top).",
                    "Exact layout (percent of image width from the left, height from the top): shelves 0–38% of the width, 8–72% height. Workbench 36–72% of the width, its top at 58% height. The covered figure on its shelf: 78–88% of the width, 18–42% height. "
                    "Floor: the bottom 20% of the picture is empty (characters stand there). Full-bleed, no frame or border."),
    "BG-eglise4": ("Inside a small Provençal village church at midnight on Christmas Eve 1934, seen from the side across the nave, eye level, no people: whitewashed walls, a simple stone vault, hundreds of small candles glowing warm gold. "
                   "On the LEFT, the big wooden church door at the back stands half open onto the dark starry night; right next to it, the LAST wooden pew, completely EMPTY (nothing on it). "
                   "In the middle, rows of rush-seated chairs, empty. On the RIGHT, on a low platform, a big Provençal Christmas crib: a little stable of wood and straw, large painted figures of an ox and a donkey, shepherds and villagers (santons), and in the middle of it an EMPTY wooden manger filled with straw (no baby in it). Golden, warm, festive light.",
                   "Exact layout (percent of image width from the left, height from the top): the door spans 0–14% of the width, 22–80% height. The last pew spans 14–36% of the width, its seat at 66% height. "
                   "The crib platform spans 58–100% of the width; the empty manger is at 76–88% of the width, 58–68% height. Floor: the bottom 20% of the picture is empty stone flags (characters stand there). Full-bleed, no frame or border."),
    "BG-oliviers": ("A Provençal country road at night in winter, 1934, under an enormous starry sky and a strong mistral wind, eye level, no people: a pale stony road winding between low dry-stone walls; silver-grey olive trees tossed by the wind and tall black cypresses bent over; "
                    "on the right, a narrow little footpath leaving the road and going straight through the olive grove; far away on a low hill, an old farmhouse with two warm lit windows; on the left horizon, the small dark bell tower of a village church.",
                    "Exact layout (percent of image width from the left, height from the top): horizon at 58% of the height. The farmhouse on its hill: 64–78% of the width, 46–56% height. The bell tower: 10–14% of the width, 38–58% height. "
                    "The bottom 20% of the picture is the empty road (characters stand there). Full-bleed, no frame or border."),
}
BG_EDITS = [
    ("BG-mas-soir", "BG-mas", "Same room, same framing, same furniture. Change ONLY the light: evening, the window now shows a deep blue dusk sky; the room is lit by warm golden lamplight and the fire; the three candles on the table are now LIT. The Christmas tree stays completely BARE (no decorations at all), the table still has NO food, the clock still has NO hands, the strongbox stays closed. Everything else stays identical."),
    ("BG-mas-nuit", "BG-mas", "Same room, same framing, same furniture. Change ONLY the light: late at night, the window shows a black starry sky; the room is lit only by the red glow of the fire (the log burns low) and long dark-blue shadows; the candles on the table are out. The Christmas tree stays completely BARE (no decorations at all), the table still has NO food, the clock still has NO hands, the strongbox stays closed. Everything else stays identical."),
]


def main():
    A.JOBS.clear()
    out = ["# Nano Banana Pro — case 4 image jobs (generated)", "",
           "Generated by `tools/art_jobs4.py`. **Do not edit by hand.** Same rules as `art/NANO-BANANA.md`. Machine-readable copy: `art/jobs4.jsonl`.", ""]
    out += ["## 1 · Style anchor (case 4)", "", A.job("STYLE-04", purpose="Provence winter palette; every case 4 job attaches it.", aspect="16:9",
        attach=["art/refs/STYLE-01.png (line and finish)", "art/refs/CHAR-ISI.png"],
        prompt=A.block("Using the first attached image as the exact style reference (line, colour and finish ONLY) and the second as the exact design reference for the inspector, draw a single wide comic-album panel: "
                       "a Provençal country road near Aubagne on a bright, cold December afternoon in 1934, a violent mistral wind blowing from the left: silver-grey olive trees tossed by the wind, black cypresses bent over, low dry-stone walls, a pale ochre farmhouse with a tiled roof in the distance, the rocky limestone peak of the Garlaban mountain under a hard deep-blue sky.",
                       "In the left foreground, large in the frame: " + CH["ISI"][1] + " He leans into the wind, one hand clamping his bowler hat firmly on his head, his green scarf and coat tails flying sideways, his closed umbrella under his arm, one eyebrow raised, comically determined.",
                       "Cold, bright, windy, cheerful mood. The picture is full-bleed: no frame or border.", STYLE, NEG))]
    out += ["## 2 · Model sheets", ""]
    for k, layout in SHEET_LAYOUT.items():
        nm, desc = CH[k]
        out.append(A.job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=["art/refs/STYLE-04.png", "art/refs/CHAR-ISI.png (for scale and line style only)"],
            prompt=A.block(f"Character model sheet for an original comic character, matching the drawing style of the first attached image exactly. {nm}: {desc}",
                           "Layout: " + layout, "Scale: the second attached sheet shows the inspector, who is very tall (about 1.95 m); draw this character at their own natural height relative to him.",
                           STYLE, NEG, A.WHITE)))
    out += ["## 3 · Backgrounds", ""]
    for jid, (desc, geom) in BG.items():
        out.append(A.job(jid, purpose="Empty set (people and clue props are game layers).", aspect="16:9", attach=["art/refs/STYLE-04.png"],
            prompt=A.block(f"Using the attached image as the exact style reference (line, colour and finish ONLY — do not copy its framing or its people), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                           geom, "No people, no animals, no loose objects in the foreground.", STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(A.job(jid, purpose="Lighting variant of an approved background.", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=text, edit_of=base))
    out += ["## 4 · Poses (magenta cut-outs)", ""]
    for jid, k, pose in POSES:
        if k == "AGN":
            out.append(A.job(jid, purpose="The lamb, running.", aspect="1:1", attach=["art/refs/STYLE-04.png"],
                prompt=A.block("In the style of the attached image, draw " + pose, STYLE, NEG, A.MAGENTA)))
            continue
        nm, desc = CH[k]
        sheet = "art/refs/CHAR-TOT.png" if k == "TOT" else f"art/refs/CHAR-{k}.png"
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=["art/refs/STYLE-04.png", sheet],
            prompt=A.block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}",
                           "Pose: " + pose, A.LOOSE, STYLE, NEG, A.MAGENTA)))
    out += ["## 5 · Portraits", ""]
    for k in ("PEP", "CLA", "GTN", "MIR", "TIT"):
        nm, desc = CH[k]
        out.append(A.job(f"PORTRAIT-{k}", purpose=f"{nm} — head-and-shoulders portrait.", aspect="1:1", attach=[f"art/refs/CHAR-{k}.png"],
            prompt=A.block(f"Using the attached image as the exact design reference, draw a head-and-shoulders portrait of {nm}: {desc}",
                           "Framing: square, centred, facing the viewer, from the top of the head (or hat) down to mid-chest only; a typical, readable expression. Readable at 50 pixels. Headwear exactly as on the reference."
                           + (" No key and no ribbon visible." if k == "PEP" else ""), STYLE, NEG, A.MAGENTA)))
    out += ["## 6 · Ending (last scene, place `fin4`)", "", A.job("KEY-FIN-4", purpose="Christmas noon: the new santon in the crib. Full scene.", aspect="16:9",
        attach=["art/refs/STYLE-04.png", "art/refs/BG-mas.png (the room)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-TOT.png", "art/refs/CHAR-PEP.png"],
        prompt=A.block("Using the first attached image as the exact style reference, the second as the exact room, and the next three as the exact design references, draw one wide comic-album panel: the happy last panel of the album. "
                       "Christmas Day at noon in the big room of the Provençal farmhouse, bright winter sunlight through the window. In the foreground, the carved walnut dresser with the Christmas crib of small painted clay santons, seen close: the little stable, shepherds, sheep, and the baby Jesus now in the manger; "
                       "and among the santons ONE NEW figure, a little taller than the others: a clay santon of a very tall thin man in a long grey coat, a black bowler hat, a green scarf and a black umbrella (a tiny clay version of the inspector).",
                       "Bending down to look at it, delighted and moved, eyebrows high: " + CH["ISI"][1] + " Beside him, " + CH["TOT"][1] + " points at the little figure, laughing. Behind them, " + CH["PEP"][1] + " watches with a proud, tender smile under his moustache. "
                       "In the background, the huge Christmas tree now decorated with gold baubles and little wax candles, and the long table with three white tablecloths laid for lunch.",
                       "No text. Full-bleed, no frame or border.", STYLE, NEG))]
    out += ["## 7 · The thirteen desserts (the engine lays them out and counts them)", "",
            "An empty table top, plus two magenta sheets of plated desserts that `tools/art_process.py` cuts into one layer per plate (kind `sheet`, parts in reading order).", ""]
    out.append(A.job("BG-table4", purpose="The supper table seen close: empty tablecloth where the engine sets the 13 plates.", aspect="16:9", attach=["art/refs/STYLE-04.png"],
        prompt=A.block("Using the attached image as the exact style reference (line, colour and finish ONLY), draw a close view of the top of a long Provençal farmhouse table laid for the Christmas Eve supper in 1934, "
                       "seen from a high three-quarter angle (looking down at about 40 degrees), warm golden lamplight: THREE white tablecloths laid one over the other (their three hems show along the front edge of the table); "
                       "along the BACK edge only, in a neat line: three tall white candles in brass candlesticks, LIT, and three small saucers of bright green sprouted wheat tied with red ribbon, and a sprig of holly; "
                       "behind the table, a strip of ochre plaster wall. The whole middle of the table is EMPTY white tablecloth: no food, no plates, no glasses, no cutlery, no bread, nothing.",
                       "Exact layout (percent of image height from the top): the back wall is the top 12%; the candles, saucers and holly stand along the back edge between 8% and 30% height; "
                       "the empty white tablecloth fills everything from 30% to 92% height across the full width; the hems of the tablecloths hang along the bottom 8%. Full-bleed, no frame or border.",
                       STYLE, NEG)))
    out.append(A.job("BG-table4-nuit", purpose="Same table late at night.", aspect="16:9", attach=["art/refs/BG-table4.png"], edit_of="BG-table4",
        prompt="Same table, same framing, same objects at the same places. Change ONLY the light: late at night, the three candles are blown OUT (a thin wisp of smoke on one), the room is dark, lit only by a dim red glow from the side and long dark-blue shadows. The middle of the table stays completely EMPTY white tablecloth. Everything else stays identical."))
    PLATE = ("Every plate is the same: a plain round white faience plate with a thin blue rim, all the same size, all seen from the same high three-quarter angle (looking down at about 40 degrees), the food heaped generously on it. "
             "The plates are arranged in a neat grid, FOUR in the top row and THREE in the bottom row, evenly spaced with WIDE gaps of plain magenta between them: no two plates touch or overlap, nothing between them. "
             "Each plate stands alone; no table, no tablecloth, no shadow.")
    for jid, items in (("PROP-desserts-a", "top row, left to right: dried figs; shelled almonds; walnuts in their shells; dark dried raisins in little bunches. Bottom row, left to right: brown dates; a slab of WHITE nougat studded with almonds, cut into a few pieces; a slab of BLACK nougat (very dark brown honey nougat with whole almonds), cut into a few pieces."),
                       ("PROP-desserts-b", "top row, left to right: a 'pompe à l'huile' (a flat round golden olive-oil sweet bread, slashed in a pattern); three bright oranges; five small mandarins with a few green leaves; a pale green winter melon cut into thick slices. Bottom row, left to right: diamond-shaped calissons (white iced almond sweets); squares of dark amber quince paste; and an EMPTY plate (the same plate with nothing on it at all, only a few crumbs).")):
        out.append(A.job(jid, purpose="Seven plated desserts on magenta (one sheet, cut into seven layers).", aspect="16:9", attach=[],
            prompt=A.block("Draw seven separate plates of traditional Provençal Christmas desserts (the 'treize desserts', 1934) as simple comic-album objects, " + items, PLATE,
                           "Only the plates on flat magenta: no floor, no table, no room, no smoke or blur.", STYLE, NEG, A.MAGENTA)))
    out += ["## 8 · Owner notes, v0.2 (2026-12-17)", "",
            "The baby Jesus in the manger, Toto's drawing (the engine still draws its twelve baubles), Pépé moved once he knows why, "
            "and a last picture of the inspector eating with everyone.", ""]
    out.append(A.job("PROP-jesus4", purpose="The clay baby Jesus that Mireille lays in the manger (the engine places it).", aspect="4:3", attach=[],
        prompt=A.block("Draw a single object: a small painted clay crib figure of the BABY JESUS, a traditional Provençal santon about 10 cm long, "
                       "lying on his back, seen from slightly above and from the side so the whole little body reads clearly, his head on the LEFT: a round chubby baby face with rosy cheeks, "
                       "eyes open and smiling, a little light-brown curly hair, both small arms raised and open in welcome; he is wrapped from the chest down in WHITE swaddling cloth with a few "
                       "pale blue folds, his bare feet just showing. Simple painted clay with a soft sheen, like the other santons of a village crib. "
                       "ONLY the baby: no manger, no straw, no halo, no cradle, no blanket under him, no shadow.",
                       "The figure is centred and fills about 70% of the picture width, with a generous empty margin all round.", STYLE, NEG, A.MAGENTA)))
    out.append(A.job("PROP-dessin-toto", purpose="Toto's crayon drawing of the tree for his mum (the engine draws the twelve baubles on it).", aspect="3:2", attach=[],
        prompt=A.block("A real child's drawing, made with thick WAX CRAYONS by a happy seven-year-old boy, on a sheet of slightly creased cream drawing paper, seen flat and straight on, "
                       "the paper filling the whole picture edge to edge: a BIG Christmas fir tree in the middle, drawn as one tall green triangle filled with energetic green scribbles that "
                       "go a little over the lines, on a short brown trunk, standing on a wobbly green line of ground; ONE big yellow five-pointed star on its very tip. "
                       "To the right of the tree, two cheerful stick-like crayon figures: a VERY tall thin man in a long grey coat with a black bowler hat and a green scarf, as tall as the tree, "
                       "and a very small boy in a blue cap and a blue-and-white striped shirt, holding the man's hand, both smiling. A little yellow crayon sun in the top left corner.",
                       "The tree is EMPTY of decorations: NO balls, NO baubles, NO round shapes, NO dots, NO candles, NO garlands on it at all (they will be added later), only its green scribbles and the star. "
                       "Exact layout (percent of the picture width from the left, height from the top): the star on the tip at 50% width, 6–14% height; the tree's green triangle from its tip at 50% width, 12% height "
                       "down to its wide base from 28% to 72% width at 82% height; the trunk 46–54% width, 82–92% height. The two figures stand at 76–95% of the width. Leave the bottom right corner (80–98% width, "
                       "88–98% height) empty paper.",
                       "Naive child's art: wobbly crayon lines, bright crayon colours with the paper grain showing through, no perspective. NOT a comic-album drawing, no ink outlines. "
                       "No text, no letters, no numbers, no signature, no name anywhere.")))
    out.append(A.job("POSE-PEP-moved", purpose="Pépé moved and ashamed, once he knows why (no key: its cut ribbon only).", aspect="3:4", attach=["art/refs/STYLE-04.png", "art/refs/CHAR-PEP.png"],
        prompt=A.block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {CH['PEP'][0]}: {CH['PEP'][1]}",
                       "Pose: " + A.STANDING + " No longer angry at all: deeply moved and ashamed, the old tyrant gone soft. He has taken off his wide black hat and holds it against his chest "
                       "with both hands (his white hair shows, a little untidy); his olive-wood cane hangs hooked over his forearm; his head is slightly bowed, his bushy white eyebrows lifted "
                       "in the middle, his eyes wet and gentle, his mouth closed under the big moustache in a sad, tender expression. Round his neck only a SHORT CUT END of red ribbon dangles "
                       "(NO key at all).", A.LOOSE, STYLE, NEG, A.MAGENTA)))
    out.append(A.job("KEY-FIN-4b", purpose="After the crib: Christmas lunch, the inspector eating with everyone. Full scene (place `fin4b`).", aspect="16:9",
        attach=["art/refs/STYLE-04.png", "art/refs/BG-mas.png (the room)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-TOT.png", "art/refs/CHAR-PEP.png",
                "art/refs/CHAR-CLA.png", "art/refs/CHAR-GTN.png", "art/refs/CHAR-MIR.png", "art/refs/CHAR-TIT.png"],
        prompt=A.block("Using the first attached image as the exact style reference, the second as the exact room, and the next seven as the exact design references for the characters, "
                       "draw one wide comic-album panel: the happy last panel of the album.",
                       "Christmas Day 1934, lunchtime, in the big room of the Provençal farmhouse, bright winter sun through the window, the fire crackling. ONE single long table with white tablecloths, "
                       "around which EVERYBODY sits together, laden with Provençal Christmas food: a round golden olive-oil sweet bread (pompe à l'huile) already broken into pieces BY HAND, "
                       "plates of dried figs, almonds, dates, oranges and mandarins, white nougat, calissons, a loaf of country bread, an earthenware jug, stemmed glasses of dark sweet wine. "
                       "The Christmas tree is OUT of the picture.",
                       "In the foreground, large in the frame, seated at the near side of that SAME table and seen from the front from the waist up: the inspector (third sheet), his black bowler hat ON his head, "
                       "a white napkin tucked into his collar, eyes closed in pure bliss, eyebrows raised high, happily biting into a big piece of the golden pompe held in his hand, crumbs on his napkin. "
                       "Next to him on one side, Toto (fourth sheet) laughing and pointing at him; on the other side, Oncle Gaston (seventh sheet) leaning towards him and holding out a piece of WHITE nougat, grinning. "
                       "At the head of the table, Pépé (fifth sheet, his wide black hat on, his small iron key back on a new red ribbon on his chest) with Tante Clarisse (sixth sheet) beside him, "
                       "his old hand resting on hers; both smiling, she a little moved. Mireille (eighth sheet) smiling and passing a plate; Titin the shepherd (ninth sheet) at the far end, "
                       "his little white lamb peeking out on his knees. Everyone smiling, warm and festive; each character exactly as on their sheet.",
                       "No text anywhere. Full-bleed, no frame or border.", STYLE, NEG)))
    out.append(A.job("KEY-FIN-4b-fix", purpose="Edit of KEY-FIN-4b v1 (approved result replaces art/refs/KEY-FIN-4b.png): Pépé on model, the inspector's glasses.", aspect="16:9",
        attach=["art/refs/KEY-FIN-4b.png", "art/refs/CHAR-PEP.png", "art/refs/CHAR-ISI.png"], edit_of="KEY-FIN-4b",
        prompt=("Same picture, same composition, same table, food, room, light and everybody else exactly as they are. Change ONLY two things. "
                "1) The old man at the head of the table, beside the woman in black, must be Pépé exactly as on the second attached sheet: a small wiry old Provençal "
                "countryman with a HUGE white handlebar moustache, bushy white eyebrows, his WIDE-BRIMMED flat black felt hat, a white collarless shirt, a BLACK WAISTCOAT "
                "and a wide RED flannel sash round his waist (NOT a black cassock or a priest's coat: no row of buttons, no clerical collar); his small iron key hangs on a "
                "red ribbon on his chest; same place, same smile, his hand still resting on her hand. "
                "2) The inspector in the foreground must match the third attached sheet: give him his small ROUND wire-rimmed glasses and his very large, bushy grey "
                "eyebrows, and show the end of his green wool scarf under the white napkin; keep his bowler hat, his blissful closed eyes and the bite of golden bread. "
                "Everything else stays identical. No text anywhere.")))
    out += ["## 9 · Owner notes (2026-12-19): Mireille empty-handed", "",
            "POSE-MIR-standing holds out a santon: right in the workshop only. Elsewhere she uses these.", ""]
    nm, desc = CH["MIR"]
    for jid, pose in (("POSE-MIR-calm", A.STANDING + " Indoors. Her hands are EMPTY, loosely clasped in front of her at waist height; a shy, gentle smile, her head tilted a little to one side. Nothing in her hands, nothing at her feet."),
                      ("POSE-MIR-shawl", A.STANDING + " Outdoors on a cold, windy winter night: over her simple blue wool dress she wears a long dark-brown knitted wool shawl wrapped round her shoulders, holding it closed at her chest with one hand; the other hand is empty, a little raised against the wind; her long braid and the fringe of the shawl blown sideways by the wind; laughing. Nothing in her hands.")):
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=["art/refs/STYLE-04.png", "art/refs/CHAR-MIR.png"],
            prompt=A.block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}",
                           "Pose: " + pose, A.LOOSE, STYLE, NEG, A.MAGENTA)))
    out += ["## 10 · Owner notes (2026-12-19): Clarisse empty-handed", "",
            "POSE-CLA-standing holds the programme card: right only while she reads it at supper. Elsewhere she uses this (and `sad` in the confession).", ""]
    nm, desc = CH["CLA"]
    out.append(A.job("POSE-CLA-calm", purpose=f"{nm} — calm, hands empty.", aspect="3:4", attach=["art/refs/STYLE-04.png", "art/refs/CHAR-CLA.png"],
        prompt=A.block(f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}",
                       "Pose: " + A.STANDING + " Standing very straight, chin up, composed and attentive, a faint polite smile. Her hands are EMPTY, one resting over the other in front of "
                       "her at waist height. The ring of iron keys, the small scissors and the little gold thimble hang at her waist from the chatelaine chain. Nothing in her hands: "
                       "no card, no paper, no cloth.", A.LOOSE, STYLE, NEG, A.MAGENTA)))
    (ROOT / "art/NANO-BANANA-JOBS-4.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs4.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in A.JOBS), encoding="utf-8")
    print(f"wrote art/NANO-BANANA-JOBS-4.md and art/jobs4.jsonl ({len(A.JOBS)} jobs)")


if __name__ == "__main__":
    main()

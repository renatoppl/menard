#!/usr/bin/env python3
"""Case 2 (Les Perles de Madame, Saint-Malo 1934) image jobs → art/NANO-BANANA-JOBS-2.md + art/jobs2.jsonl

Same rules and helpers as tools/art_jobs.py (case 1): style text, magenta cut-outs, LOOSE rule, no text in art.
Character specs are locked in docs/characters-case2.md — change them there first.
    python3 tools/art_jobs2.py
    .venv/bin/python tools/batch_images.py prepare --input art/jobs2.jsonl --ids … --variants 2
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import art_jobs as A  # noqa: E402  (job(), block(), STANDING, LOOSE, MAGENTA, WHITE, CH for Isidore and Toto)

STYLE = A.STYLE.replace("Belgium 1934", "France 1934, a sunny Breton summer")
NEG = A.NEG.replace(", and no red anywhere except on the red suitcases", "")

CH = {
    "ISI": A.CH["ISI"],
    "TOT": ("Toto", A.CH["TOT"][1].replace("Belgian boy", "Belgian boy on a seaside holiday,").replace(" He holds a few wax crayons.", "")),
    "KER": ("Madame de Kerbriand", "a small, upright, energetic Breton lady of 78, widow of a shipowner. Sharp blue eyes, white hair in a neat chignon, small round glasses, a pearl necklace. An enormous wide-brimmed straw sun hat with a navy-blue ribbon. A long navy-and-white striped 1930s summer dress, white gloves, white shoes. A black walking cane with a silver knob. Bossy, funny and fearless."),
    "LUC": ("Lucien the painter", "a Parisian painter of about 40, thin and nervous, dreamy and theatrical. A thin black moustache, dark eyebrows, a long face, black hair under a floppy black beret. A loose, mid-blue artist's smock splashed with small dots of many paint colours, a red neckerchief knotted at the throat, grey-blue trousers rolled up above the ankles (also paint-splashed), scuffed brown shoes."),
    "BRU": ("Monsieur Brunel", "a Parisian businessman of 50, medium height and lean, sleek black hair with grey temples, a thin pointed black goatee beard (no moustache), a sharp nose, a bright salesman's smile. Navy-blue double-breasted blazer with brass buttons, white shirt, navy tie, white trousers, brown-and-white two-tone shoes, a white handkerchief in his breast pocket. A flat straw boater hat with a navy band."),
    "MAI": ("Maïwenn", "a Breton cook of 55, short and sturdy, round rosy cheeks, kind brown eyes, dark hair under a tall white lace Breton coiffe, a plain black dress with a long white apron, sleeves rolled up to the elbows."),
    "LOI": ("Loïc", "a young Breton lifeguard of 22, tall and athletic, tanned skin, short curly black hair, an open friendly face. 1930s lifeguard outfit: a white sleeveless knitted vest with two horizontal navy stripes across the chest, white canvas trousers rolled up at the ankles, barefoot, a brass whistle on a cord round his neck."),
    "LEB": ("Brigadier Le Bihan", "a Breton gendarme sergeant of 50, short and round with a big belly, a large black moustache with waxed upturned tips, bushy sideburns. 1934 French gendarmerie uniform: dark-blue tunic with silver buttons and a white leather belt with a white strap across the chest, dark-blue trousers, black boots, a dark-blue kepi with a silver band. Pompous and self-important."),
    "PER": ("Surcouf the parrot", "a green Amazon parrot with a bright yellow head, a touch of blue on the wing tips, a curved grey beak, round cheeky eyes; very expressive."),
}
SHEET_LAYOUT = {
    "KER": "Top row: four full-body standing views (front, three-quarter, side, back), same scale. Bottom row: five head-and-shoulders expressions: bossy smile; laughing; furious (shaking her cane); soaked and outraged (hat drooping); grateful.",
    "LUC": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: enraptured ('magnificent!', eyes half closed, fingers pinched at his lips); sad and poor; nervous, sweating; ashamed.",
    "BRU": "Top row: four full-body views (front, three-quarter, side, back), wearing the straw boater. Bottom row: five head-and-shoulders expressions: wide salesman smile; smug; smile frozen for a second; nervous; caught, cold and furious.",
    "MAI": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: warm smile; amazed ('for me?!'); worried; moved.",
    "LOI": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: three head-and-shoulders expressions: blowing his whistle; friendly grin; frowning, puzzled.",
    "LEB": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: three head-and-shoulders expressions: pompous; accusing (pointing); embarrassed.",
}
POSES = [
    ("POSE-TOT-standing", "TOT", A.STANDING + " Cheerful, waving one hand, the other hand at his side. Nothing in his hands."),
    ("POSE-TOT-beach", "TOT", A.STANDING + " Barefoot on an invisible beach, holding a small tin bucket in one hand and a little wooden spade in the other, beaming. He holds exactly these two things."),
    ("POSE-KER-standing", "KER", A.STANDING + " Upright, both gloved hands resting on the silver knob of her cane planted in front of her, chin up, a bossy, amused smile."),
    ("POSE-KER-wet", "KER", A.STANDING + " Soaked and furious after a night stranded outdoors: dripping wet dress, white hair coming loose from its chignon, her big straw hat drooping and soggy, a grey woollen blanket around her shoulders, glasses crooked, shaking her cane in the air with one hand."),
    ("POSE-KER-night", "KER", A.STANDING + " At night, ready for bed: NO hat, NO glasses-chain, NO necklace (her neck is bare: no pearls at all), NO gloves. She wears a long quilted navy-blue dressing gown tied at the waist over a white nightdress, felt slippers; her white hair is loose in a long plait over one shoulder. She keeps her round glasses. Both hands raised to her bare throat, outraged and shocked."),
    ("POSE-KER-jour2", "KER", A.STANDING + " The next morning, dressed again with care but in a DIFFERENT chic 1930s outfit: an elegant pale rose silk day dress with a white lace collar and a narrow belt, a small cream cloche hat with a rose ribbon (NOT the big straw hat), white gloves, white shoes, her round glasses, her black cane with the silver knob. NO necklace at all: her neck is bare (no pearls anywhere). Upright, both gloved hands resting on the knob of her cane planted in front of her, chin up, determined."),
    ("POSE-LUC-standing", "LUC", A.STANDING + " Holding by its handle a small flat wooden artist's paint box (closed) in one hand at his side; the other hand raised, fingers pinched at his lips, eyes half closed, enraptured. Nothing else in his hands."),
    ("POSE-LUC-paint", "LUC", A.STANDING + " Seen in three-quarter view, standing at a tall wooden folding easel on his right, painting: a brush in his raised right hand touching the canvas, a wooden palette with dabs of paint on his left thumb. The canvas on the easel is seen almost edge-on from the side, so its picture is NOT visible (only its thin edge and wooden stretcher). Only the painter, the easel with its canvas, the brush and the palette."),
    ("POSE-LUC-canvas", "LUC", A.STANDING + " Proudly holding out a rectangular framed canvas with both hands, turned so that we see only its plain wooden BACK (the stretcher bars and the back of the canvas: the painting itself is NOT visible). A smug, nervous smile. Nothing else in his hands."),
    ("POSE-LUC-caught", "LUC", A.STANDING + " Caught: shoulders slumped, head bowed, ashamed, holding an OPEN flat wooden paint box in both hands in front of his chest, its lid open towards the viewer; inside, tubes of paint and a long string of white pearls spilling over the edge."),
    ("POSE-BRU-standing", "BRU", A.STANDING + " Wearing his straw boater hat ON his head, rubbing his hands together, a wide salesman's smile."),
    ("POSE-BRU-nohat", "BRU", A.STANDING + " Bare-headed: NO hat on his head and NO hat in his hands; his sleek black hair with grey temples is visible. Rubbing his hands together, a wide salesman's smile."),
    ("POSE-BRU-caught", "BRU", A.STANDING + " Wearing his straw boater hat on his head. Caught: the smile is gone, eyes narrowed, cold and furious, arms stiff at his sides, fists clenched."),
    ("POSE-MAI-standing", "MAI", A.STANDING + " Holding out, in both hands, a white plate with a small stack of folded brown buckwheat galettes, a warm smile."),
    ("POSE-LOI-standing", "LOI", A.STANDING + " Barefoot, blowing his brass whistle, one arm raised pointing to the side (towards the sea)."),
    ("POSE-LOI-soir", "LOI", A.STANDING + " Dressed for a dinner at the villa, NOT in his lifeguard clothes: a clean pale-blue short-sleeved cotton shirt open at the collar, tucked into belted cream linen trousers, brown leather sandals. NO whistle, NO vest. Facing the viewer, both arms relaxed down by his sides, an open, friendly, slightly shy smile."),
    ("POSE-LOI-duty", "LOI", A.STANDING + " In his lifeguard outfit exactly as on the sheet, barefoot. Turned three-quarters towards the viewer's RIGHT (as if facing someone standing on his left side), both arms relaxed down by his sides, mouth closed, a friendly open face. His brass whistle hangs on its cord on his chest: it is NOT in his mouth and NOT in his hand. No arm raised, no pointing."),
    ("POSE-LEB-standing", "LEB", A.STANDING + " Chest out and belly forward, thumbs hooked in his white belt, chin raised, very self-important."),
    ("POSE-PER-perch", "PER", "Surcouf the parrot sitting on top of a tall wooden T-shaped perch stand (a single wooden pole about 1.2 m high on a round wooden base, with a horizontal bar at the top), the whole stand visible from its base to the bird, seen from the front at eye level. The parrot faces the viewer, head tilted, beak open as if talking. No cage, no floor line."),
]
PROPS = [
    ("PROP-boater", "a flat 1930s straw boater hat with a navy-blue ribbon band, lying on its brim, seen from the front and slightly from above"),
    ("PROP-sandcastle", "a child's sandcastle of golden sand: one round tower with crenellations on a small mound, a little moat around it, a scallop shell on top (no flag, no text)"),
]
BG = {
    "BG-plage": ("Plage du Sillon, Saint-Malo, August 1934, a blazing sunny afternoon, eye-level wide view along the beach towards the open sea, no people. "
                 "Left third, in the distance: the granite ramparts and the slender church spire of the walled town of Saint-Malo. Right of centre, out in the sea: "
                 "Fort National, a granite fort with high walls on a rocky islet; a strip of wet sand leads from the beach to the fort with the sea coming in on both sides. "
                 "A row of four old weathered oak breakwater posts stands in the sand on the left. On the far right, a small white wooden lifeguard post on stilts with a ladder, "
                 "and fixed to its front a BLANK white rectangular wooden board with a thin blue frame (completely empty: no letters, no numbers). Turquoise sea, pale blue sky with two small white clouds, golden sand.",
                 "Exact layout (percent of image width from the left, height from the top): horizon at 46% of the height. The walled town spans 0–30% of the width, its top at 22% height. "
                 "Fort National spans 58–80% of the width, its walls between 30% and 46% height. The lifeguard post spans 82–99% of the width, from 32% to 82% height; its blank board spans "
                 "85–96% of the width and 44–56% of the height. The bottom 22% of the picture is open, dry golden sand with nothing on it (characters stand there). The picture is full-bleed: no frame or border."),
    "BG-villa": ("The sunny salon of a seaside villa on the Sillon, Saint-Malo, 1934, seen straight on at eye level like a theatre stage, no people: cream walls with a pale blue dado; "
                 "a large bay window in the middle of the back wall showing the turquoise sea and Fort National on its rock; on the left wall a BLANK dark-green slate chalkboard in a plain wooden frame "
                 "(completely empty, no chalk marks, no letters) with a small chalk ledge; on the right wall a round wall clock with a white face and NO HANDS and no numbers; at the front right a small round "
                 "wooden pedestal table, empty; two wicker armchairs by the window; a ship model on a shelf; polished honey-coloured wooden floor.",
                 "Exact layout (percent of image width from the left, height from the top): the back wall is flat and frontal (no side walls). Chalkboard: 9–27% of the width, 15–36% of the height. "
                 "Bay window: 35–68% of the width, 10–55% of the height. Wall clock: centred at 77% width and 20% height, diameter about 7% of the width. Pedestal table: 76–92% of the width, its round top at 58% "
                 "height, its foot on the floor at 80% height. Floor: the bottom 22% of the picture, empty (characters stand there). Full-bleed, no frame or border."),
    "BG-fort": ("At low tide on the wet sand at the foot of Fort National, Saint-Malo, a bright summer afternoon, no people: the massive granite walls and a stone stair of the fort fill the right half; "
                "in the foreground, rippled wet sand with shallow tide pools, seaweed and a few rocks; across the bay on the left, far in the distance, the long Sillon beach with its villas and the granite ramparts "
                "and spire of the walled town; the sea glitters between them.",
                "Exact layout: horizon at 48% of the height; the fort occupies 52–100% of the width from the top down to 70% height; the bottom 25% of the picture is open wet sand with nothing on it. Full-bleed, no frame."),
}
BG["BG-terrasse"] = ("The stone terrace of a seaside villa on the Sillon, Saint-Malo, a summer evening in 1934, just after sunset, seen straight on at eye level like a theatre stage, no people: "
                 "deep blue sky fading to a last orange glow on the horizon; a low pale stone balustrade runs across the whole picture; beyond it the sea at HIGH TIDE, calm and dark blue: Fort National is a dark island surrounded by water. "
                 "Far away on the left, at the very end of a long granite jetty that reaches into the sea beside the distant walled town, the little harbour lighthouse: a small, slender round white stone tower with a red lantern top. "
                 "Its lamp is NOT lit: the lantern glass is dark, no light, no glow, no beam. On the right, a long dinner table with a white tablecloth, two lit candles in brass candlesticks, plates of folded crêpes and galettes, glasses and a cider jug; wooden chairs pushed in. Grey stone flagstones.",
                 "Exact layout (percent of image width from the left, height from the top): horizon at 42% of the height. The walled town spans 0–22% of the width. The lighthouse tower stands at 12–15% of the width, from 20% to 42% height, its red lantern at 20–25% height. "
                 "Fort National spans 48–70% of the width, between 30% and 42% height. The balustrade top is at 55% height. The dinner table spans 66–99% of the width, its top at 64% height, its legs down to 84%. "
                 "The left two thirds of the floor (bottom 20% of the picture) is empty flagstones (characters stand there). Full-bleed, no frame or border.")
BG_EDITS = [
    ("BG-plage-soir", "BG-plage", "Same image, change only the light and the sea: early evening, warm golden-orange low sunlight from the left, long shadows, pale orange and pink sky; the sea has risen a little so the sandy strip to the fort is now very narrow with water lapping on both sides. The lifeguard board stays completely blank. Everything else stays identical."),
    ("BG-plage-basse", "BG-plage", "Same image, change only the sea, and add one small thing: LOW TIDE in the afternoon: the sea has gone far out, so a wide stretch of wet, shining golden sand now joins the beach to Fort National (you could walk to it), with a few shallow pools and seaweed-covered rocks; the waterline is far away, beyond the fort. Add, far away on the left beyond the walled town, at the very end of a long granite jetty, a small slender white lighthouse tower with a red lantern top (its lamp not lit). The lifeguard board stays completely blank. Everything else stays identical."),
    ("BG-villa-nuit", "BG-villa", "Same room, at night: the bay window now shows a dark-blue night sky with a full moon and a dark sea, Fort National a black island; the room is lit only by warm yellow lamplight, with soft dark-blue shadows in the corners. The chalkboard stays completely blank and the clock still has NO hands. Everything else (furniture, positions, framing) stays identical."),
    ("BG-plage-montante", "BG-plage", "Same image, change only the sea and the light: a fresh, pale early morning (soft low sunlight from the right, pale sky); the tide is COMING IN: a narrow strip of wet sand still joins the beach to Fort National, with the sea lapping in on both sides of it, the waterline a little closer than in the original. No boat. The lifeguard board stays completely blank. Everything else stays identical."),
    ("BG-villa-mi", "BG-villa", "Same room, same light. Change ONLY what is seen through the bay window: the tide is half out, so a strip of wet golden sand now runs from the beach to Fort National's rock (the fort is NOT an island: you could walk to it), with sea on both sides of the strip. The chalkboard stays completely blank and the clock still has NO hands. Everything else stays identical."),
    ("KEY-FIN-2-basse", "KEY-FIN-2", "Same picture, same rain, same inspector, same table. Change ONLY the sea behind the terrace wall: it is LOW TIDE, so wide wet sand stretches from the beach to Fort National on its rocks (no water between them), the sea a thin grey line far behind the fort, all in the steady rain. Everything else stays identical."),
    ("BG-plage-coucher", "BG-plage-soir", "Same image, same framing. Change the light and the sea: SUNSET, the sun a big orange disc just touching the sea horizon, the sky orange, pink and violet, the sand glowing warm. HIGH TIDE: the sea covers the whole strip of sand, so Fort National stands alone as an ISLAND with water all around it (no sand path to it at all); the waterline is closer, with dry sand only in the bottom quarter. Add, far away on the left beyond the walled town, at the very end of a long granite jetty, a small slender white lighthouse tower with a red lantern top, its lamp NOT lit (dark glass, no glow, no beam). The lifeguard board stays completely blank. Everything else stays identical."),
    ("BG-plage-matin", "BG-plage", "Same image, change only the sea and the light: a fresh, pale early morning; HIGH TIDE: the sea now covers the whole strip of sand, so Fort National stands alone as an island surrounded by water, and the waterline is much closer to the viewer (dry sand only in the bottom fifth). A small wooden Breton fishing boat with a brown sail floats in the middle distance between the fort and the beach. The lifeguard board stays completely blank. Everything else stays identical."),
]


def main():
    A.JOBS.clear()
    out = ["# Nano Banana Pro — case 2 image jobs (generated)", "",
           "Generated by `tools/art_jobs2.py`. **Do not edit by hand.** Same rules as `art/NANO-BANANA.md`. Machine-readable copy: `art/jobs2.jsonl`.", ""]
    out += ["## 1 · Style anchor (case 2)", "", A.job("STYLE-02", purpose="Summer palette for Saint-Malo; every case 2 job attaches it.", aspect="16:9",
        attach=["art/refs/STYLE-01.png (line and finish)", "art/refs/CHAR-ISI.png"],
        prompt=A.block("Using the first attached image as the exact style reference (line, colour and finish ONLY) and the second as the exact design reference for the inspector, draw a single wide comic-album panel: "
                       "the Plage du Sillon at Saint-Malo, Brittany, a blazing sunny August afternoon in 1934: wide golden sand, a row of weathered wooden breakwater posts, the turquoise sea, the granite ramparts of the walled town on the left in the distance, Fort National on its rock out at sea on the right, two or three striped beach tents far away.",
                       "Standing on the sand in the left foreground, large in the frame: " + CH["ISI"][1] + " He holds his OPEN black umbrella above his head as a parasol and mops his brow with a white handkerchief, still in his long grey coat buttoned up: comically overdressed in the heat, one eyebrow raised, amused.",
                       "Cheerful summer mood. The picture is full-bleed: no frame or border.", STYLE, NEG))]
    out += ["## 2 · Model sheets", ""]
    for k, layout in SHEET_LAYOUT.items():
        nm, desc = CH[k]
        extra = ["art/refs/PITCH-LUC.png (the painter's approved look)"] if k == "LUC" else []
        out.append(A.job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=["art/refs/STYLE-02.png", "art/refs/CHAR-ISI.png (for scale and line style only)"] + extra,
            prompt=A.block(f"Character model sheet for an original comic character, matching the drawing style of the first attached image exactly. {nm}: {desc}"
                           + (" The third attached image shows him (the painter at the easel): keep exactly that face, moustache, beret and clothes." if extra else ""),
                           "Layout: " + layout, "Scale: the second attached sheet shows the inspector, who is very tall (about 1.95 m); draw this character at their own natural height relative to him.",
                           STYLE, NEG, A.WHITE)))
    out += ["## 3 · Backgrounds", ""]
    for jid, (desc, geom) in BG.items():
        out.append(A.job(jid, purpose="Empty set (people and props are game layers).", aspect="16:9", attach=["art/refs/STYLE-02.png"],
            prompt=A.block(f"Using the attached image as the exact style reference (line, colour and finish ONLY — do not copy its framing or its people), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                           geom, "No people, no animals, no loose objects in the foreground.", STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(A.job(jid, purpose="Variant of an approved background (the tide is part of the story: it must be unmistakable).", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=text, edit_of=base))
    out += ["## 4 · Poses (magenta cut-outs)", ""]
    for jid, k, pose in POSES:
        nm, desc = CH[k]
        sheet = "art/refs/CHAR-TOT.png" if k == "TOT" else ("art/refs/STYLE-02.png" if k == "PER" else f"art/refs/CHAR-{k}.png")
        att = ["art/refs/STYLE-02.png"] + ([sheet] if sheet != "art/refs/STYLE-02.png" else [])
        lead = (f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}" if k != "PER"
                else f"In the style of the attached image, draw {nm}: {desc}")
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=att,
            prompt=A.block(lead, "Pose: " + pose, A.LOOSE, STYLE, NEG, A.MAGENTA)))
    out += ["## 5 · Portraits", ""]
    for k in ("KER", "LUC", "BRU", "MAI", "LOI", "LEB", "PER"):
        nm, desc = CH[k]
        ref = "art/refs/POSE-PER-perch.png" if k == "PER" else f"art/refs/CHAR-{k}.png"
        out.append(A.job(f"PORTRAIT-{k}", purpose=f"{nm} — head-and-shoulders portrait.", aspect="1:1", attach=[ref],
            prompt=A.block(f"Using the attached image as the exact design reference, draw a head-and-shoulders portrait of {nm}: {desc}",
                           "Framing: square, centred, facing the viewer, from the top of the head (or hat) down to mid-chest only; a typical, readable expression. Readable at 50 pixels. Headwear exactly as on the reference."
                           + (" For the parrot: head and upper body only, no perch." if k == "PER" else ""), STYLE, NEG, A.MAGENTA)))
    out += ["## 6 · Props", ""]
    for jid, obj in PROPS:
        out.append(A.job(jid, purpose=obj[0].upper() + obj[1:] + ".", aspect="1:1", attach=[],
            prompt=A.block(f"Draw a single object: {obj}. Only the object on flat magenta: no floor, no table, no room, no blur.", STYLE, NEG, A.MAGENTA)))
    out += ["## 6b · Lucien's paintings (clue-critical: review the sand and the unlit lamp by eye)", ""]
    out.append(A.job("PAINT-jour", purpose="Lucien's painting as he paints it at 15h00 (low tide). Shown on the easel and as a close-up.", aspect="3:2",
        attach=["art/refs/BG-plage-basse.png (composition and geography only, NOT the style)"],
        prompt=A.block("A real OIL PAINTING on canvas that fills the whole image edge to edge (no frame, no easel, no wall, no border): Impressionist in feeling, but fairly realistic and well drawn, "
                       "like a 1930s French seaside painting: visible, confident brushstrokes, thick paint, rich warm light, soft edges. NOT a comic, NOT clear-line, NO black outlines.",
                       "Subject (use the attached image only for the geography): Fort National at Saint-Malo seen from the Plage du Sillon at LOW TIDE on a sunny August afternoon. "
                       "Wide golden sand surrounds the fort's rocky islet on every side, with a few shallow tide pools reflecting the sky: there is NO water between the beach and the fort; the sea is only a thin blue band far behind, on the horizon. "
                       "On the left, in the distance, the granite ramparts and spire of the walled town; at the end of a long granite jetty, a small slender white lighthouse with a red lantern top, its lamp clearly NOT lit (dark glass, no light, no glow). "
                       "Bright blue sky with a few white clouds; strong afternoon sunlight. No people, no animals, no boats.",
                       "No text, no letters, no signature, no frame.")))
    out.append(A.job("PAINT-nuit", purpose="The same canvas after Lucien repainted only the sky (his false alibi). Shown at 22h00, hung in the salon, close-up.", aspect="3:2",
        attach=["art/refs/PAINT-jour.png"], edit_of="PAINT-jour",
        prompt="Same oil painting, same brushwork, same composition. The painter has repainted ONLY THE SKY: it is now a deep night-blue sky with a few small stars and a big, glowing full moon in the upper right. "
               "Everything below the horizon stays EXACTLY as it is, still in bright DAYLIGHT colours: the sunny golden sand all around the fort, the tide pools, the fort and its rocks, the town, the jetty, and the little lighthouse with its lamp DARK (not lit, no beam, no glow). "
               "It should look slightly wrong: a night sky over a sunlit low-tide beach. No text, no signature, no frame."))
    out += ["## 6c · The jewel box (state shut/empty chosen by the engine)", ""]
    BOX = ("Madame's antique jewel box: a small rectangular box about the size of a shoebox, covered in deep navy-blue leather with fine gold tooling along the edges, "
           "little gold corner fittings, small gold ball feet and a small gold clasp at the front; elegant, old and precious")
    out.append(A.job("PROP-box-shut", purpose="The jewel box, lid shut (on the salon pedestal table).", aspect="1:1", attach=[],
        prompt=A.block(f"Draw a single object: {BOX}. The lid is CLOSED. Seen in three-quarter view from the front, slightly from above. Only the object on flat magenta: no floor, no table, no room, no pearls, no blur.", STYLE, NEG, A.MAGENTA)))
    out.append(A.job("PROP-box-empty", purpose="The same jewel box, open and EMPTY (after the theft).", aspect="1:1", attach=["art/refs/PROP-box-shut.png"], edit_of="PROP-box-shut",
        prompt="Same box, same view, same colours and line. The lid is now OPEN, tilted back, showing its inside: a soft white satin lining with an empty little hollow shaped for a necklace. The box is completely EMPTY: no pearls, no jewels, nothing inside. Draw the box a little smaller so that the WHOLE box, including the top edge of its open lid, fits inside the picture with a clear margin of magenta all round (nothing touches the edges). Flat magenta background, nothing else."))
    out += ["## 6d · After dinner (key picture, place `cartes`)", ""]
    out.append(A.job("KEY-CARTES", purpose="Brunel and Le Bihan play cards on the terrace; the inspector looks at the sea. Full scene (their alibi).", aspect="16:9",
        attach=["art/refs/STYLE-02.png", "art/refs/BG-terrasse.png (the place)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-BRU.png", "art/refs/CHAR-LEB.png"],
        prompt=A.block("Using the first attached image as the exact style reference, the second as the exact place (the stone terrace of the villa, its balustrade and the long dinner table), and the next three as the exact design references for the three men, draw one wide comic-album panel.",
                       "The same terrace a little later in the night, about half past nine: a deep night-blue sky with a big full moon over the sea and a silver path of moonlight on the water. It is HIGH TIDE: Fort National is a dark island with calm sea all around it (no sand anywhere near it). The lighthouse is NOT in the picture.",
                       "At the near end of the long table (on the right), the dinner is cleared; two candles burn low. Seated face to face at the table, playing cards by candlelight: " + CH["BRU"][1] + " (his boater lies on the table) holding a fan of playing cards, smiling a smooth salesman's smile; and " + CH["LEB"][1] + " frowning at his own fan of cards, scratching his head (he is losing). A few cards lie face up on the white tablecloth, two small glasses of cider.",
                       "On the left, standing alone at the balustrade, seen from behind in three-quarter back view, hands clasped behind his back, looking out at the moonlit sea and the fort: " + CH["ISI"][1] + " Calm, peaceful, on holiday.",
                       "Nobody else in the picture. No text. Full-bleed, no frame or border.", STYLE, NEG)))
    out += ["## 7 · Ending (last scene, place `fin2`)", "", A.job("KEY-FIN-2", purpose="Isidore's holiday at last, in the Breton rain. Full scene.", aspect="16:9",
        attach=["art/refs/STYLE-02.png", "art/refs/CHAR-ISI.png"],
        prompt=A.block("Using the first attached image as the exact style reference and the second as the exact design reference for the inspector, draw one wide comic-album panel: the happy last panel of the album. "
                       "Saint-Malo, 1934, evening, steady summer rain. The terrace of a small crêperie on the Sillon promenade, under a navy-and-white striped awning; behind, the grey sea and Fort National in the rain.",
                       "Seated at a small round café table in the centre, large in the frame: " + CH["ISI"][1] + " He holds his OPEN black umbrella over himself with one hand (finally, for the rain) and lifts a bowl of cider with the other; on the table a plate with a folded brown galette and a sugared crêpe. "
                       "Eyes closed in bliss, eyebrows raised high, a big contented smile. Nobody else in the picture. Full-bleed, no frame or border.", STYLE, NEG))]
    (ROOT / "art/NANO-BANANA-JOBS-2.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs2.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in A.JOBS), encoding="utf-8")
    print(f"wrote art/NANO-BANANA-JOBS-2.md and art/jobs2.jsonl ({len(A.JOBS)} jobs)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Case 5 (L'Affaire du Diable rouge, Fort-de-France, carnival 1935) image jobs → art/NANO-BANANA-JOBS-5.md + art/jobs5.jsonl

Same rules and helpers as tools/art_jobs.py (case 1): style text, magenta cut-outs, LOOSE rule, no text in art.
Character specs are locked in docs/characters-case5.md: change them there first. Every prompt carries DIGNITY
(docs/art-bible.md rule 9). Style anchor: art/refs/STYLE-05.png. It was the Martinique mood picture (PITCH-OM-MQ, kept as art/generated/STYLE-05-crowd-retired.png); since the dignity rounds it is the people-free BG-rue5, so a style reference can never teach a face or a head-tie: faces come from the CHAR-* sheets.
Clue-critical things are NOT in the art: every devil mask is mirrorless (the engine counts the mirrors), the harbour
chalkboard and the warehouse sign are blank (the engine writes them), the strongbox, the wedding dress and the purse are
separate cut-outs (the engine places them and draws the stitches that sew the pocket shut).
    python3 tools/art_jobs5.py
    .venv/bin/python tools/batch_images.py --state-dir art/batch5 prepare --input art/jobs5.jsonl --ids … --variants 2
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import art_jobs as A  # noqa: E402

STYLE = A.STYLE.replace("Belgium 1934", "Fort-de-France, Martinique, carnival 1935: hot, bright tropical light, saturated but flat colours")
NEG = A.NEG.replace(", and no red anywhere except on the red suitcases", ", any religious building or symbol")
DIGNITY = ("Draw every Martinican character with the same respect and the same degree of cartoon simplification as the inspector: natural, individual faces "
           "and proportions, accurate 1930s clothing, no ethnic caricature of any kind (no exaggerated lips, noses or eyes), no exotic cliché. They are the experts of their own town.")
TETE = ("a traditional Martinican TÊTE EN MADRAS: a stiff, starched madras scarf wrapped smoothly round the head, its folded ends standing up as two or three neat pointed tips on top, to one side, pinned with a small gold brooch (NO bow knot at the front, NO floppy loops or 'ears')")
NOMIRROR = "The devil mask has NO mirrors at all: a plain red painted surface (the little mirrors are added later)."

CH = {
    "ISI": A.CH["ISI"],
    "ROS": ("Rosette", "a small, wiry Martinican girl of 9 with dark brown skin, a round lively face, natural almond-shaped eyes with lids (never round white-ringed eyes), a natural smile with the lips mostly closed (one missing milk tooth only as a small detail); neat short black braids. "
            "A knee-length dress of YELLOW MADRAS (yellow-and-orange checked cotton) with puffed short sleeves and a white collar, a matching yellow madras headband tied with a small flat knot at the side (no big bow on top), simple brown sandals."),
    "SIM": ("Siméon the clarinettist", "a lean, long-limbed Martinican man of about 28 (a head shorter than the inspector), dark brown skin, a calm long face, clean-shaven, short black hair. "
            "A battered wide-brimmed straw panama hat with a black band, a white collarless shirt with the sleeves rolled up, a BLACK WAISTCOAT, black trousers, black shoes. He carries a black wooden clarinet with silver keys."),
    "MLU": ("Man Lucie the seamstress", "a solid, upright Martinican woman of about 60, dark skin, a broad strong face with laugh lines, small gold creole hoop earrings. "
            "On her head, in orange, red and yellow checks, " + TETE + "; a long Creole dress of orange-and-red madras over a white lace-edged petticoat, "
            "a white blouse with lace at the collar; a red pincushion on her wrist, a needle and thread in her fingers."),
    "LAR": ("Monsieur Larcher the rum merchant", "a portly Martinican gentleman of about 55, light-brown skin, a round face, small eyes, a NEAT BLACK MOUSTACHE, short greying black hair. "
            "A spotless WHITE LINEN three-piece suit, a black tie, black shoes; across the waistcoat a GOLD WATCH CHAIN from which hangs, next to the gold watch, ONE small iron key. "
            "He holds a white handkerchief to mop his brow. Pompous and cheerful."),
    "ALC": ("Alcide", "a slim, elegant young man of about 24 from Guadeloupe, light-brown skin, a narrow face, a thin pencil moustache, a big easy smile, hair slicked back. "
            "A cream-white linen suit with wide trousers, a black bow tie, a straw BOATER with a black band, and conspicuous BLACK-AND-WHITE TWO-TONE SHOES (spectator shoes). No watch."),
}
SHEET_LAYOUT = {
    "ROS": "Top row: four full-body standing views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: laughing; singing with her eyes closed; curious; very serious, telling the truth.",
    "SIM": "Top row: four full-body views (front, three-quarter, side, back), clarinet in hand. Bottom row: four head-and-shoulders expressions: calm; playing the clarinet, eyes half closed; proud and offended; a warm smile.",
    "MLU": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: a big laugh; calling out at the market; arms-crossed sceptical; tender.",
    "LAR": "Top row: four full-body views (front, three-quarter, side, back). Bottom row: four head-and-shoulders expressions: pompous and beaming; mopping his brow, nervous; shouting in alarm; ashamed, eyes down.",
    "ALC": "Top row: four full-body views (front, three-quarter, side, back), the two-tone shoes clearly visible. Bottom row: four head-and-shoulders expressions: charming smile; caught, embarrassed; laughing; earnest.",
}
DEVIL = ("a red devil of the Martinique carnival: a one-piece bright red suit, a red cape, red gloves, a long red tail, a small wooden fork, "
         "and a red devil mask with real curved cow horns. " + NOMIRROR)
POSES = [
    # (job id, character, pose text, extra refs)
    ("POSE-ISI-noirblanc", "ISI", A.STANDING + " He has finally taken off his long grey coat AND his green scarf: he wears a white shirt with the sleeves rolled up, a BLACK waistcoat, dark grey trousers, black shoes and his black bowler hat (always). "
     "Delighted, arms open as if starting to dance, eyebrows high. No coat, no scarf, no umbrella: nothing in his hands.", []),
    ("POSE-ROS-standing", "ROS", A.STANDING + " Laughing, one hand raised as if singing a rhyme, the other on her hip.", []),
    ("POSE-ROS-masque", "ROS", A.STANDING + " The same yellow madras dress. On top of her head, pushed up like a hat so that her WHOLE FACE shows under it, a BIG RED DEVIL MASK with curved cow horns, "
     "almost too big for her, held steady with one hand; she grins proudly. " + NOMIRROR + " Only the mask, nothing else in her hands.", ["art/refs/PROP-masque5.png"]),
    ("POSE-ROS-noirblanc", "ROS", A.STANDING + " Wednesday's costume: a WHITE dress with a black sash and a black hem, a black-and-white checked madras headband knotted at the side, the same sandals. Twirling happily, the skirt flaring.", []),
    ("POSE-SIM-standing", "SIM", A.STANDING + " Holding his clarinet in one hand along his side, the other hand in his pocket, calm and proud.", []),
    ("POSE-SIM-clarinette", "SIM", A.STANDING + " Tuesday's costume: a red devil suit with a red cape and red gloves, but NO mask and NO hat (his face fully visible), playing his black clarinet, eyes half closed, swaying to the music.",
     ["art/refs/PROP-diable5.png"]),
    ("POSE-MLU-standing", "MLU", A.STANDING + " Holding up a needle with a long red thread in one hand, the other on her hip, a big amused laugh.", []),
    ("POSE-MLU-noirblanc", "MLU", A.STANDING + " Wednesday's costume: the same cut of long Creole dress but in BLACK, with a white blouse with lace (NO apron), and on her head, in black-and-white checked madras, " + TETE + "; the red pincushion still on her wrist. Arms crossed, sceptical, a half-smile.", []),
    ("POSE-LAR-standing", "LAR", A.STANDING + " Chest out, one thumb in his waistcoat pocket next to the gold watch chain (the small iron key hanging from it clearly visible), the other hand holding a white handkerchief; pompous and beaming.", []),
    ("POSE-LAR-mariee", "LAR", A.STANDING + " For the carnival's burlesque wedding he wears, over his clothes, a HUGE WHITE WEDDING DRESS with lace, a long skirt to the ground and a long white veil on his head; "
     "his moustache shows, his black shoes peek out under the hem, and his GOLD WATCH CHAIN with the small iron key is pinned across the lace bodice. He twirls, delighted, holding a small bouquet. No hat.", []),
    ("POSE-LAR-honte", "LAR", A.STANDING + " Ashamed: shoulders sagging, head bowed, eyes down, his white handkerchief crumpled in both hands in front of him. White suit, gold watch chain with the small key. Dignified, not comic.", []),
    ("POSE-ALC-standing", "ALC", A.STANDING + " Tipping his boater with one hand, the other in his pocket, a charming smile; feet apart so the BLACK-AND-WHITE TWO-TONE SHOES are clearly visible. Nothing else in his hands.", []),
    ("POSE-ALC-diable", "ALC", A.STANDING + " Disguised as " + DEVIL + " The mask covers his whole face. He dances wildly, balanced on one leg, arms flung up, cape flying, the wooden fork in one hand; "
     "on his feet, very visible, his BLACK-AND-WHITE TWO-TONE SHOES (white with black toe caps), the only thing that is not red.", ["art/refs/PROP-diable5.png"]),
]
CROWD = [
    ("PROP-diable5", "An adult carnival dancer disguised as " + DEVIL + " RED shoes. The mask covers the face. Dancing, one knee raised, the fork held high, the cape swinging. Full figure."),
    ("PROP-mariee5", "A tall, lean Martinican man, clean-shaven, short hair, dressed for the carnival's burlesque wedding in a white wedding dress with lace and a long veil over his head, a bouquet of hibiscus in his hand, "
     "beaming, his arms natural and alike, black shoes under the hem. Full figure, standing, front view."),
    ("PROP-pleureuse5", "A Martinican woman in the carnival's mock mourning costume for the last day, when the carnival king is burned: a long BLACK dress, a white shawl, and on her head, in black-and-white checked madras, " + TETE + "; wailing theatrically into a big white handkerchief, "
     "one hand thrown up to the sky. Comic and lively. Full figure, standing, front view, NO shadow on the ground."),
]
PROPS = [
    ("PROP-coffre5", "A small heavy iron strongbox (a little safe on four short feet), painted dark green-black, with brass corners and a brass keyhole plate on its door; the door CLOSED. Three-quarter front view. No text, no numbers."),
    ("PROP-coffre5-ouvert", "The same small iron strongbox (dark green-black, brass corners, brass keyhole plate) with its heavy door wide OPEN to the left, showing that it is completely EMPTY inside (bare dark metal shelves, nothing in it). Three-quarter front view. No text."),
    ("PROP-robe5", "A huge white carnival WEDDING DRESS with lace and a long veil, hanging empty from a wooden clothes hanger on a hook (the hook at the top of the picture, nothing else). "
     "On the right side of the long skirt, at hip height, ONE large plain patch POCKET (a white rectangle sewn onto the skirt, its opening a straight line along the top, with nothing showing out of it). Front view."),
    ("PROP-bourse5", "A small drawstring purse of shiny GOLD brocade embroidered with flowers, fat with banknotes inside (none showing), its gold cord tied in a bow with two tassels. Three-quarter view. No text, no numbers."),
    ("PROP-masque5", "A carnival red devil mask seen straight from the front, as an object on its own: a bright red painted face with two eye holes, arched black eyebrows, a wide grin with white teeth, "
     "two real curved cow horns on top, a fringe of red raffia at the bottom. " + NOMIRROR + " Big, clear, symmetric."),
    ("PROP-charrette5", "A carnival band cart of Martinique, 1935: a flat wooden platform on two big spoked wooden wheels with two long shafts in front, decorated with palm fronds and ribbons of yellow and red madras; "
     "a big drum and a small stool standing on the platform. EMPTY: no people, no animals. Three-quarter side view."),
]
BG = {
    "BG-port5": ("The harbour quay of Fort-de-France, Martinique, on a bright morning in March 1935, eye level, no people: a wide paved quay with iron bollards and coiled ropes; "
                 "on the RIGHT, a big passenger steamer moored alongside (black hull, white superstructure, one buff funnel) with its gangway down to the quay; out on the turquoise bay, small brightly painted wooden fishing boats; "
                 "in the distance, green volcanic hills, royal palms and the pastel houses of the town with corrugated tin roofs and wooden balconies. "
                 "On the LEFT, the small white harbour office with a green-shuttered door, and fixed on its wall, facing the viewer, a big BLANK black chalkboard in a wooden frame (completely empty: no writing, no chalk marks). A few barrels and crates.",
                 "Exact layout (percent of image width from the left, height from the top): horizon at 46% of the height. The harbour office spans 0–36% of the width. The blank chalkboard spans 9–33% of the width and 20–50% of the height, facing the viewer squarely. "
                 "The steamer spans 55–100% of the width, 16–62% of the height. The bottom 22% of the picture is empty paved quay (characters stand there). Full-bleed, no frame or border."),
    "BG-marche5": ("Inside the covered market of Fort-de-France, 1935, a sunny morning, eye level, no people: a tall market hall of slender green cast-iron columns under a glass-and-iron roof; "
                   "in the background, stalls of tropical fruit (bananas, mangoes, pineapples), baskets of spices, hanging bunches of bananas. "
                   "In the RIGHT half, in front: a seamstress's stall: a long wooden table piled with folded madras fabrics in yellow, orange and red checks, spools of thread, a sewing basket and scissors; "
                   "above it, a line strung with five bright RED devil capes hanging side by side. At the LEFT end of the stall, a tall wooden pole with ONE EMPTY hook near the top (nothing hanging on it).",
                   "Exact layout (percent of image width from the left, height from the top): the seamstress's table spans 56–98% of the width, its top at 62% of the height. The capes hang on their line at 58–96% of the width, 16–44% of the height. "
                   "The pole with the empty hook stands at 45–48% of the width, from 14% to 64% of the height. The bottom 22% of the picture is empty floor (characters stand there). Full-bleed, no frame or border."),
    "BG-bureau5": ("The upstairs office of a rum merchant in Fort-de-France, 1935, late-afternoon sun, seen straight on at eye level like a theatre stage, no people: wooden floorboards, walls of pale green painted wooden planks, a ceiling fan. "
                   "On the LEFT, a heavy wooden desk with ledgers, an inkwell and a brass lamp, a wooden chair; behind it, shelves of rum bottles. "
                   "In the CENTRE of the back wall, an EMPTY stretch of wall with ONE big iron hook at head height (nothing on it). "
                   "On the RIGHT, a tall French window with open louvred green shutters and a small wrought-iron balcony, showing the pastel facades across the street, a palm and a blue sky. "
                   "Below the window and to its right, empty bare floor.",
                   "Exact layout (percent of image width from the left, height from the top): the desk spans 2–30% of the width, its top at 58% of the height. The empty wall with the hook spans 34–56% of the width; the hook is at 45% of the width, 20% of the height. "
                   "The window spans 60–82% of the width and 6–66% of the height (balcony rail at 56%). The floor from 64% to 100% of the width is empty. The bottom 22% of the picture is empty floorboards (characters stand there). Full-bleed, no frame or border."),
    "BG-rue5": ("A street in Fort-de-France, Martinique, 1935, a bright sunny morning, eye level, seen straight on across the street, no people: "
                "in the CENTRE, a two-storey rum warehouse of pale yellow stone with a wide open double doorway on the ground floor (inside, in the shadow, wooden barrels and the foot of a wooden staircase going up); "
                "above the doorway a long BLANK wooden signboard (completely empty, no letters); on the first floor, ONE tall French window with open green louvred shutters and a small wrought-iron balcony, high above the street. "
                "On the LEFT and RIGHT, two-storey Creole town houses painted pink and pale green with wooden balconies, louvred shutters and corrugated tin roofs; a royal palm; the street is grey stone with a raised pavement.",
                "Exact layout (percent of image width from the left, height from the top): the warehouse spans 34–68% of the width. Its doorway spans 42–60% of the width and 54–86% of the height. "
                "The blank signboard spans 40–62% of the width and 44–51% of the height. The office window spans 46–56% of the width and 10–36% of the height, its balcony rail at 34%. "
                "The bottom 18% of the picture is empty street (characters and the crowd stand there). Full-bleed, no frame or border."),
    "BG-savane5": ("La Savane, the big park on the seafront of Fort-de-France, at sunset in March 1935, eye level, no people: royal palms and big tamarind trees, the bay glowing orange and pink, the sun low over the sea, hills on the far shore. "
                   "In the CENTRE, on a pyre of wood and palm fronds, VAVAL, the giant papier-mâché king of the carnival (about five metres tall, a comic grumpy king with a gold crown, a red-and-gold robe and a big painted face), "
                   "already burning at the base, flames and sparks rising into the sunset.",
                   "Exact layout (percent of image width from the left, height from the top): horizon at 50% of the height. Vaval and his pyre stand at 38–62% of the width, from 6% to 80% of the height. "
                   "The bottom 22% of the picture is empty grass (characters and the crowd stand there). Full-bleed, no frame or border."),
}
BG_EDITS = [
    ("BG-bureau5-nuit", "BG-bureau5", "Same office, same framing, same furniture. Change ONLY the light: night, lit warm by the brass desk lamp; the window now shows a dark blue night sky, and the street below glows red and orange with torchlight (a glow only, no people visible). "
     "The hook on the wall stays EMPTY and the floor under the window stays empty. Everything else stays identical."),
    ("BG-rue5-nuit", "BG-rue5", "Same street, same framing, same buildings. Change ONLY the light: Mardi gras night: a deep blue night sky with stars, strings of paper lanterns across the street, flaming torches on the walls casting warm orange light, "
     "the warehouse doorway dark, the first-floor office window LIT warm yellow from inside, the signboard still completely BLANK. The street itself stays EMPTY: no people, no carts. Everything else stays identical."),
]

# ---------------------------------------------------------------- §7 dignity round (2026-12-17)
# An independent review failed images that the first review passed (docs/art-bible.md rule 9). Each fix is an EDIT of the
# approved image (same pose, size and position), so the placement in art/layers.json and the mask boxes still fit.
FACE = "Change ONLY her face: natural almond-shaped eyes with upper lids and small dark irises, drawn like the adult characters' eyes in this album (NOT round eyes ringed in white), and a gentle natural smile with the lips mostly closed (NOT a wide-open grin, no tongue); the missing milk tooth may show only as a tiny detail or not at all. Also change her head tie into a yellow madras headband tied with a small flat knot at the side (no big bow on top). Keep her braids, skin tone, face shape and expression of joy."
KEEP = "Keep EVERYTHING else exactly as it is: the pose, the clothes, the colours, the size and position in the frame, the line style, and the perfectly flat magenta background."
FIX_EDITS = [
    ("STYLE-05-fix", "STYLE-05", "Same picture, same composition, same people, same colours. Change ONLY: (1) the red devil in front of the inspector no longer bows with his hands pressed together: he leans in to tease him, wooden fork raised in mock menace, laughing; "
     "(2) every woman's head tie becomes " + TETE + "; (3) the little girl's face: " + FACE.replace("Change ONLY her face: ", "") + " Everything else stays identical."),
    ("CHAR-ROS-fix", "CHAR-ROS", "This is a character model sheet. In EVERY view and expression on the sheet, " + FACE[0].lower() + FACE[1:] + " Keep the layout of the sheet, the white background and everything else identical."),
    ("POSE-ROS-standing-fix", "POSE-ROS-standing", FACE + " " + KEEP),
    ("POSE-ROS-masque-fix", "POSE-ROS-masque", FACE + " Keep the red devil mask exactly where it is (and still without mirrors). " + KEEP),
    ("POSE-ROS-noirblanc-fix", "POSE-ROS-noirblanc", FACE.replace("a yellow madras headband", "a black-and-white checked madras headband") + " " + KEEP),
    ("PORTRAIT-ROS-fix", "PORTRAIT-ROS", FACE + " " + KEEP),
    ("CHAR-MLU-fix", "CHAR-MLU", "This is a character model sheet. In EVERY view and expression, change ONLY her head tie: replace the bow-knotted cloth with " + TETE + ", in the same orange, red and yellow madras. Keep her face, expressions, dress, the layout of the sheet and the white background identical."),
    ("POSE-MLU-standing-fix", "POSE-MLU-standing", "Change ONLY her head tie: replace the bow-knotted cloth with " + TETE + ", in the same orange, red and yellow madras. " + KEEP),
    ("POSE-MLU-noirblanc-fix", "POSE-MLU-noirblanc", "Change ONLY her head tie: replace the white bow-knotted cloth with " + TETE + ", in black-and-white checked madras. " + KEEP),
    ("PORTRAIT-MLU-fix", "PORTRAIT-MLU", "Change ONLY her head tie: replace the bow-knotted cloth with " + TETE + ", in the same orange, red and yellow madras. " + KEEP),
]
FIX_ROUND_B = [  # need the round-A results as references
    ("KEY-FIN-5-fix", "KEY-FIN-5", ["art/refs/POSE-MLU-noirblanc.png", "art/refs/POSE-ROS-noirblanc.png"],
     "Same picture, same composition, same people, same colours. Change ONLY: (1) the woman in black right of centre (Man Lucie): remove the white apron completely; she wears a long black Creole dress with a white lace blouse, "
     "and on her head " + TETE + " in black-and-white checked madras, exactly like the second attached image; (2) the little girl in white: her face as in the third attached image (natural almond eyes with lids, a gentle smile); "
     "(3) at the far right edge, the partly cut-off face in the crowd: redraw it as a complete, natural face, or replace it with a palm trunk. Everything else stays identical."),
]

# §7b second dignity round (2026-12-17): a fresh reviewer failed or questioned images the first fix round approved.
KNOT = "a madras headband with a small flat knot just behind her right ear, short tails lying flat; nothing standing up on top of her head, no bow, no loops"
EYES = "shown with raised eyebrows, widened almond eyes with lids and small dark irises, mouth slightly open: the way the tall inspector's surprise is drawn (NO round white saucer eyes, no gaping mouth)"
FIX2 = [  # (job id, base, variants, prompt)
    ("PROP-pleureuse5-fix2", "PROP-pleureuse5", 2, "Change ONLY her head tie and her eyes. Head tie: a tête en madras in black-and-white checked madras, wrapped smooth and stiff round the head, with two or three NARROW starched tips standing up together on her LEFT side only and a small gold brooch at that side; nothing tied, splayed or centred at the front or on top. Eyes: natural lidded almond eyes under raised brows of theatrical grief (not round eyes ringed in white). " + KEEP),
    ("PORTRAIT-ROS-fix2", "PORTRAIT-ROS", 2, "Change ONLY how her headband is tied: " + KNOT + ". " + KEEP),
    ("KEY-FIN-5-fix2", "KEY-FIN-5", 2, "Same picture. Change ONLY the older man in the crowd just behind and to the right of the man in the white suit with the raised handkerchief: give him natural lidded eyes and a closed-mouth natural smile like everyone else; no face anywhere may be a wide band of teeth. Everything else stays identical."),
    ("POSE-MLU-standing-fix2", "POSE-MLU-standing", 2, "Change ONLY her face: a composed, knowing, closed-mouth smile with her eyes open (natural lidded almond eyes), a proud craftswoman showing her needle; not a laugh, not squeezed-shut eyes. Keep her tête en madras exactly as it is. " + KEEP),
    ("PROP-mariee5-fix", "PROP-mariee5", 2, "Change ONLY the costume: the veil becomes OPAQUE white fabric (not see-through, no pink tint), and the gown becomes a 1930s wedding dress: a long bias-cut white satin gown with long sleeves, a lace yoke at the neck and a train (no strapless or sweetheart bodice). Keep his face, short hair, bouquet, pose and size identical, on a perfectly flat magenta background."),
    ("CHAR-ROS-fix2", "CHAR-ROS", 1, "In EVERY view of this model sheet (the four full-body views and the four close-ups alike), her headband is tied the same way: " + KNOT + ". Keep her faces, clothes, the layout of the sheet and the white background identical."),
    ("CHAR-LAR-fix", "CHAR-LAR", 1, "On this model sheet change ONLY the shocked expression (the third head in the bottom row): the shock is " + EYES + ". Keep everything else identical."),
    ("CHAR-ALC-fix", "CHAR-ALC", 1, "On this model sheet change ONLY: the panicked expression (the second head in the bottom row): the alarm is " + EYES + " (a light blush is fine); and the three-quarter full-body view in the top row: calm lidded almond eyes. No round white saucer eyes anywhere. Keep everything else identical."),
    ("CHAR-MLU-fix2", "CHAR-MLU", 1, "On this model sheet change ONLY: natural lidded almond eyes in EVERY view (the three-quarter full-body view has round white-ringed eyes); the front full-body view gets a composed, knowing closed-mouth smile instead of the open laugh; in the bottom row, the laughing head laughs with a smaller mouth and no tongue, and the calling-out head shows no tongue. Keep her tête en madras, dress, the layout and the white background identical."),
    ("PROP-pleureuse5-fix3", "PROP-pleureuse5", 2, "Change ONLY her head tie: give her EXACTLY the head tie of the woman in the second attached image (a black-and-white checked tête en madras: a smooth, stiff wrap with its narrow starched tips standing up together on one side and a small gold brooch at that side; nothing splayed or centred on top). Keep her face, her lidded eyes, her pose, her clothes, her size and the flat magenta background identical."),
    ("CHAR-ALC-fix2", "CHAR-ALC", 1, "On this model sheet change ONLY the second head in the bottom row (the worried one with a blush): draw his EYES exactly like the eyes of the first head in the same row (almond-shaped, with upper lids and small dark irises, NO white ring around the iris), with eyebrows raised high in worry and the mouth slightly open. Keep everything else identical."),
    ("STYLE-05-fix2", "STYLE-05", 1, "Same picture. Change ONLY the little girl at the bottom right: her yellow madras headband is tied with a small flat knot just behind her right ear, short tails lying flat, nothing standing up on top of her head, no bow. Everything else stays identical."),
]

# §7c third dignity round (2026-12-17): the last concerns of a third fresh review.
FIX3 = [  # (job id, base, variants, extra refs, prompt)
    ("KEY-FIN-5-fix3", "KEY-FIN-5", 2, [], "Same picture. Change ONLY two crowd figures: (a) the grey-haired older man just left of the man in the white suit: a neat grey moustache over a closed, natural smile with visible lips (no white band across the mouth); "
     "(b) the young woman in black and white standing left of the little girl: replace her white hairband with a small black-and-white madras head-tie whose tips point to one side, and dress her in a 1930s black cotton dress with a white lace collar (nothing that looks like a maid's uniform). Everything else stays identical."),
    ("PROP-pleureuse5-fix4", "PROP-pleureuse5", 2, [], "Change ONLY her headwear: a black-and-white checked madras scarf wrapped smooth and FLAT round her head with its ends tucked in at the back (NOTHING standing up, no tips, no knot, no brooch at the front), and over it a small black lace mourning veil falling to her shoulders. Keep her face, her lidded eyes, her pose, her clothes, her size and the flat magenta background identical."),
    ("PROP-mariee5-fix2", "PROP-mariee5", 2, [], "Change ONLY: his hair becomes short 1930s hair with a neat side parting; the gown becomes a 1930s bias-cut white satin wedding dress with long sleeves and a high lace neckline, and the veil a 1930s cap veil of opaque tulle; draw it all in flat colours with black outlines, with no glossy shading. Keep his face, his smile, the bouquet, the pose, the size and the flat magenta background identical."),
    ("POSE-MLU-noirblanc-fix2", "POSE-MLU-noirblanc", 2, ["art/refs/CHAR-MLU.png"], "Redraw ONLY her face so that it matches the second attached model sheet exactly: the same line weight, the same features, natural lidded eyes looking at the viewer, a calm knowing closed-mouth smile (no side-eye smirk). Keep her black-and-white tête en madras, her crossed arms, her clothes, her size and the flat magenta background identical."),
    ("STYLE-05-fix3", "STYLE-05", 1, [], "Same picture. Change ONLY the women in the crowd on the left: make them clearly different from one another (different ages and builds, 1930s cotton dresses in different colours, one in a straw hat instead of a head-tie), and every madras head-tie has two or three stiff tips swept to ONE side (never a single tall cone in the middle). Everything else stays identical."),
]

# §7d fourth dignity round (2026-12-17, owner approved ~$1 past the budget): Larcher's and Alcide's faces had dot eyes with an
# open white crescent grin (the minstrel pair, docs/art-bible.md rule 9 "Mouths and eyes"); the inspector's shirtsleeves pose had drifted.
LIDS = ("Change ONLY his face: draw his eyes exactly the way the eyes of the man in the second attached image are drawn (almond-shaped, with whites, upper lids "
        "and small dark irises), and give him a warm smile with clearly drawn lips; if any teeth show, draw them with tooth lines; NO white crescent grin, no dot eyes. ")
FIX4 = [  # (job id, base, variants, extra refs, prompt)
    ("POSE-LAR-standing-fix", "POSE-LAR-standing", 2, ["art/refs/POSE-SIM-standing.png"], LIDS + "Keep his moustache, his handkerchief gesture, his clothes, the gold watch chain with the key, his pose, his size and the flat magenta background identical."),
    ("POSE-ALC-standing-fix", "POSE-ALC-standing", 2, ["art/refs/POSE-SIM-standing.png"], LIDS + "Keep his pencil moustache, his boater and the hat-tipping gesture, his clothes, his black-and-white shoes, his pose, his size and the flat magenta background identical."),
    ("POSE-LAR-mariee-fix", "POSE-LAR-mariee", 1, ["art/refs/POSE-SIM-standing.png"], LIDS + "Keep his moustache, the drop of sweat, the veil, the wedding dress, the gold watch chain with the key, the bouquet, his pose, his size and the flat magenta background identical."),
    ("PORTRAIT-LAR-fix", "PORTRAIT-LAR", 1, ["art/refs/POSE-SIM-standing.png"], LIDS + "Keep his moustache, his handkerchief, his clothes, the framing and the flat magenta background identical."),
    ("PORTRAIT-ALC-fix", "PORTRAIT-ALC", 1, ["art/refs/POSE-SIM-standing.png"], LIDS + "Keep his pencil moustache, his boater, his clothes, the framing and the flat magenta background identical."),
    ("POSE-ISI-noirblanc-fix", "POSE-ISI-noirblanc", 1, ["art/refs/CHAR-ISI.png"], "Change ONLY his face, back to his usual design on the second attached model sheet: his long thin nose, his small eyes behind round wire glasses, his huge bushy grey eyebrows, and a delighted smile with drawn lips, the mouth only a little open, NO tongue. Keep his bowler hat, white shirt, black waistcoat, open arms, pose, size and the flat magenta background identical."),
]

# §8 the very last picture (2026-12-19, owner's request: every case ends with the inspector eating)
FIN_B = ("Using the first attached image as the exact place and style (the harbour quay of Fort-de-France) and the next three as the exact design references, draw one wide comic-album panel: the happy last panel of the album. "
         "Thursday morning after the carnival, early: the quay is almost empty (the whole town is asleep), gentle bright sunlight; the big steamer waits at the quay behind, its gangway down. "
         "Frame it on the quay in front of the steamer: the harbour office and its chalkboard are OUT of frame on the left. "
         "In the centre foreground, the very tall thin inspector exactly as on his model sheet (his own long nose, round wire glasses, huge bushy grey eyebrows, his black bowler hat ON his head) sits on a wooden crate "
         "in his white shirt with rolled sleeves and his black waistcoat, his long grey coat and green scarf folded over his knee; he holds a cone of brown paper full of small round golden accras (salt-cod fritters) "
         "and has just bitten one: the hot pepper has arrived, his eyes water and he fans his open mouth with his free hand, comic. "
         "Beside him, the nine-year-old girl Rosette in her yellow madras dress and a yellow madras headband knotted at the side laughs (natural lidded almond eyes, a natural smile with drawn lips). "
         "Just behind them, Man Lucie in her orange-and-red madras dress with a white lace collar and her tête en madras (stiff tips to one side, a small gold brooch, NO bow knot, NO apron) "
         "holds a round basket of more accras on her arm and laughs, her other hand on her hip (natural lidded eyes, drawn lips). No other people. ")


def main():
    A.JOBS.clear()
    out = ["# Nano Banana Pro — case 5 image jobs (generated)", "",
           "Generated by `tools/art_jobs5.py`. **Do not edit by hand.** Same rules as `art/NANO-BANANA.md`, plus the dignity rule (`docs/art-bible.md` rule 9). Machine-readable copy: `art/jobs5.jsonl`.",
           "", "Style anchor: `art/refs/STYLE-05.png` is the people-free BG-rue5 (it was the Martinique mood picture until the dignity rounds: a style reference must not teach faces or head-ties).", ""]
    out += ["## 1 · Model sheets", ""]
    for k, layout in SHEET_LAYOUT.items():
        nm, desc = CH[k]
        out.append(A.job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=["art/refs/STYLE-05.png", "art/refs/CHAR-ISI.png (for scale and line style only)"],
            prompt=A.block(f"Character model sheet for an original comic character, matching the drawing style of the first attached image exactly. {nm}: {desc}",
                           "Layout: " + layout, "Scale: the second attached sheet shows the inspector, who is very tall (about 1.95 m); draw this character at their own natural height relative to him.",
                           DIGNITY, STYLE, NEG, A.WHITE)))
    out += ["## 2 · Backgrounds", ""]
    for jid, (desc, geom) in BG.items():
        out.append(A.job(jid, purpose="Empty set (people and clue props are game layers).", aspect="16:9", attach=["art/refs/STYLE-05.png"],
            prompt=A.block(f"Using the attached image as the exact style reference (line, colour and finish ONLY — do not copy its framing or its people), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                           geom, "No people, no animals, no loose objects in the foreground.", STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(A.job(jid, purpose="Lighting variant of an approved background.", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=text, edit_of=base))
    out += ["## 3 · The crowd and the props (magenta cut-outs; props take no reference image)", ""]
    for jid, desc in CROWD:
        out.append(A.job(jid, purpose="Crowd figure, reused and flipped by the engine.", aspect="3:4", attach=["art/refs/STYLE-05.png"],
            prompt=A.block("In the drawing style of the attached image (line, colour and finish ONLY), draw " + desc, DIGNITY, A.LOOSE, STYLE, NEG, A.MAGENTA)))
    for jid, desc in PROPS:
        out.append(A.job(jid, purpose="Prop, placed by the engine.", aspect="1:1", attach=[],
            prompt=A.block("Draw, as a simple comic-album object on its own, " + desc, "Only the object on flat magenta: no table, no floor, no wall, no shadow.", STYLE, NEG, A.MAGENTA)))
    out += ["## 4 · Poses (magenta cut-outs)", ""]
    for jid, k, pose, extra in POSES:
        nm, desc = CH[k]
        sheet = f"art/refs/CHAR-{k}.png"
        refs = ["art/refs/STYLE-05.png", sheet] + extra
        extra_txt = ""
        if "PROP-masque5" in " ".join(extra): extra_txt = " The third attached image is the exact design of the mask she wears (without its mirrors)."
        if "PROP-diable5" in " ".join(extra): extra_txt = " The third attached image shows the exact red devil costume (and mask) of this carnival."
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=refs,
            prompt=A.block(f"Using the first attached image as the style reference and the second (model sheet) as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm}: {desc}{extra_txt}",
                           "Pose: " + pose, DIGNITY, A.LOOSE, STYLE, NEG, A.MAGENTA)))
    out += ["## 5 · Portraits", ""]
    for k in ("ROS", "SIM", "MLU", "LAR", "ALC"):
        nm, desc = CH[k]
        out.append(A.job(f"PORTRAIT-{k}", purpose=f"{nm} — head-and-shoulders portrait.", aspect="1:1", attach=[f"art/refs/CHAR-{k}.png"],
            prompt=A.block(f"Using the attached image as the exact design reference, draw a tight head-and-shoulders portrait of {nm}: {desc}",
                           "Framing: square, centred, facing the viewer; the head fills about 75% of the picture, from the top of the head (or hat) down to the collar only; a typical, readable expression. Readable at 50 pixels. Headwear exactly as on the reference.",
                           DIGNITY, STYLE, NEG, A.MAGENTA)))
    out += ["## 6 · Ending (last scene, place `fin5`)", "", A.job("KEY-FIN-5", purpose="Wednesday night on the Savane: everyone dances round Vaval's fire. Full scene.", aspect="16:9",
        attach=["art/refs/BG-savane5.png (the place)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-ROS.png", "art/refs/CHAR-SIM.png", "art/refs/CHAR-MLU.png", "art/refs/CHAR-LAR.png"],
        prompt=A.block("Using the first attached image as the exact place and style, and the next five as the exact design references, draw one wide comic-album panel: the happy last panel of the album. "
                       "Dusk on the Savane of Fort-de-France: the giant carnival king Vaval burns on his pyre in the background, sparks rising into a violet sky; a joyful crowd dressed in black and white dances round the fire. "
                       "In the foreground, the very tall thin inspector (round glasses, huge grey eyebrows, black bowler hat) has taken off his grey coat and his scarf: white shirt with rolled sleeves, BLACK waistcoat; "
                       "he dances, a little stiffly but delighted, holding the hands of the nine-year-old girl Rosette, who wears a white dress with a black sash and a black-and-white head tie and laughs. "
                       "Next to them the clarinettist Siméon (straw hat, white shirt, black waistcoat) plays his clarinet, eyes closed; Man Lucie, in a black Creole dress with a white lace blouse (NO apron) and a black-and-white checked tête en madras with stiff points (no bow knot), claps and sings; "
                       "and the portly Monsieur Larcher in his white suit dances clumsily, his handkerchief in the air.",
                       DIGNITY, "No text. Full-bleed, no frame or border.", STYLE, NEG))]
    out += ["## 7 · Dignity round (edits of approved images; see docs/art-bible.md rule 9)", ""]
    for jid, base, text in FIX_EDITS:
        out.append(A.job(jid, purpose=f"Dignity fix of {base}.", aspect="16:9" if base.startswith(("STYLE", "CHAR")) else ("1:1" if base.startswith("PORTRAIT") else "3:4"), attach=[f"art/refs/{base}.png"], prompt=text, edit_of=base))
    for jid, base, extra, text in FIX_ROUND_B:
        out.append(A.job(jid, purpose=f"Dignity fix of {base}.", aspect="16:9", attach=[f"art/refs/{base}.png"] + extra, prompt=text, edit_of=base))
    for jid, base, _n, text in FIX2:
        out.append(A.job(jid, purpose=f"Second dignity fix of {base}.", aspect="16:9" if base.startswith(("STYLE", "CHAR", "KEY")) else ("1:1" if base.startswith("PORTRAIT") else "3:4"), attach=[f"art/refs/{base}.png"] + (["art/refs/POSE-MLU-noirblanc.png"] if jid == "PROP-pleureuse5-fix3" else []), prompt=text, edit_of=base))
    for jid, base, _n, extra, text in FIX3:
        out.append(A.job(jid, purpose=f"Third dignity fix of {base}.", aspect="16:9" if base.startswith(("STYLE", "CHAR", "KEY")) else "3:4", attach=[f"art/refs/{base}.png"] + extra, prompt=text, edit_of=base))
    for jid, base, _n, extra, text in FIX4:
        out.append(A.job(jid, purpose=f"Fourth dignity fix of {base}.", aspect="1:1" if base.startswith("PORTRAIT") else "3:4", attach=[f"art/refs/{base}.png"] + extra, prompt=text, edit_of=base))
    out += ["## 8 · The very last picture (place `fin5b`)", "", A.job("KEY-FIN-5b", purpose="Thursday morning at the harbour: the inspector eats accras before the boat home. Full scene.", aspect="16:9",
        attach=["art/refs/BG-port5.png (the place)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-ROS.png", "art/refs/CHAR-MLU.png"],
        prompt=A.block(FIN_B, DIGNITY + " An open smile always has drawn lips; every Martinican face has lidded eyes.", "No text, no letters anywhere. Full-bleed, no frame or border.", STYLE, NEG))]
    (ROOT / "art/NANO-BANANA-JOBS-5.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs5.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in A.JOBS), encoding="utf-8")
    print(f"wrote art/NANO-BANANA-JOBS-5.md and art/jobs5.jsonl ({len(A.JOBS)} jobs)")


if __name__ == "__main__":
    main()

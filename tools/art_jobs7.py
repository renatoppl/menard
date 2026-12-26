#!/usr/bin/env python3
"""Case 7 (Le Passager du brouillard, Chamonix, February 1935) image jobs → art/NANO-BANANA-JOBS-7.md + art/jobs7.jsonl

Same rules and helpers as tools/art_jobs.py (case 1): style text, magenta cut-outs, LOOSE rule, no text in art.
Every prompt carries DIGNITY (art bible rule 9). Character specs are locked in docs/characters-case7.md: change them there first.
Clue-critical things are NOT in the art (game/src/art7.js draws them): the bolt of the roof hatch, the machine-room lever,
the keys and labels of the key board, the skis and names on the ski rack, every document, the seating plan, the footprints
on the cabin roof, the untouched snow in the telescope, and how many people are in the cabin.
Portraits are cropped from the approved standing poses (tools/art7_portraits.py), not generated.
    python3 tools/art_jobs7.py
    .venv/bin/python tools/batch_images.py --state-dir art/batch7 prepare --input art/jobs7.jsonl --ids …
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import art_jobs as A  # noqa: E402

STYLE = A.STYLE.replace("Belgium 1934", "Chamonix in the French Alps, February 1935: crisp winter light, deep blue sky, violet shadows on snow, warm varnished wood indoors")
NEG = A.NEG.replace(", and no red anywhere except on the red suitcases", "") + " No modern ski lifts, cable cars, skis or clothes; no religious building or symbol; no weapons."
DIGNITY = ("Draw every character with the same respect and the same degree of cartoon simplification as the inspector: natural, individual faces and proportions, "
           "open eyes with natural lids, hands with five fingers, researched 1930s mountain clothing, nobody drawn as a type.")
CH = {
    "ISI": A.CH["ISI"],
    "COL": ("Colette", "a small, lively girl of 8 with a round face, bright brown eyes, a few freckles and chestnut hair in two short plaits. A cream knitted hat with a small pompom, a sky-blue wool coat with a cream collar and big buttons, mustard-yellow mittens, thick navy stockings, brown laced boots."),
    "FEL": ("Félix", "a boy of 10, freckled, with short brown hair under a red knitted cap with a pompom, a thick russet-brown cable-knit turtleneck jumper, brown corduroy knickerbockers, grey wool socks, brown boots."),
    "MOL": ("Monsieur Mollard the mechanic", "a sturdy man of 45 with a square, weathered face and a short brown moustache. A blue work jacket and matching blue trousers, a blue flat cap, a white undershirt showing at the collar, brown boots, a cream rag hanging from his trouser pocket."),
    "JOL": ("Monsieur Joly the cabin conductor", "a small, neat man of 50, clean-shaven and round-cheeked, grey hair at the temples. A navy-blue uniform jacket with a double row of brass buttons, navy trousers, a navy peaked cap with a silver band, a brown leather strap across his chest holding a steel ticket punch, black shoes."),
    "FAU": ("Edmond Faure the engineer", "a big, broad man of 52 with a thick dark beard, dark hair going grey at the temples and heavy eyebrows. A huge shaggy grey wolf-fur coat down to his knees with a wide collar, a dark-red scarf, dark-grey trousers, brown boots, a grey fur hat."),
    "HEL": ("Madame Hélène Faure", "a tall, slim, elegant woman of 45 with a fine, pale face and black hair in a low wave behind the ears, pearl earrings. A fitted black coat-dress to mid-calf with a light-beige fur collar and cuffs, a deep indigo-violet silk scarf (colour close to #5b4a9c, a BLUE violet, never pink or purple-red), black heeled shoes."),
    "REY": ("Armand Rey the engineer", "a thin, precise man of 40 with a long face, slicked-back black hair and a thin waxed moustache. A brown three-piece suit, white shirt, dark-green tie, brown shoes."),
    "DEL": ("Delphine Arnaud", "a trim woman of 35 with an alert, intelligent face and a chestnut bob. A grey felt cloche hat with a dark band, a slate-blue belted coat with a white blouse collar, a grey skirt, black strap shoes, a small folding camera hanging on a leather strap."),
    "MAR": ("Marcel Pelletier", "a slim young man of 28 with wavy ginger-blond hair and a pale, boyish, clean-shaven face with a natural peach skin tone. A light-grey suit, a dark tie, a mustard-yellow scarf, brown shoes, dark-blue knitted gloves."),
    "JOS": ("Josette Pelletier", "a pretty young woman of 24 with curly auburn hair under a rust-coloured felt hat and a rosy face. A rust-orange wool coat with a round collar, a cream scarf, beige stockings, brown ankle boots."),
    "MAT": ("Père Mathurin the old mountain guide", "a lean, upright old man of 70 with a tanned, lined face, white hair and a big white moustache. A dark-green loden jacket, a wide dark beret, brown wool trousers tucked into thick cream socks, nailed leather boots, a worn brown leather satchel on a strap across his chest."),
    "GAI": ("Brigadier Gaillard the gendarme", "a broad, solid gendarme of 45 with a ruddy face and a big black moustache. A dark navy gendarme's cape over a navy tunic with silver buttons, a dark kepi with a silver band, black leather gaiters and boots."),
}
PITCH = {"FEL": "FEL", "MOL": "MOL", "FAU": "FAU", "HEL": "HELN", "REY": "REY", "DEL": "DEL", "MAR": "MAR", "JOS": "JOS", "MAT": "MAT"}
SHEET = {
    "COL": "curious, head tilted; coughing politely behind a mitten; wide-eyed and whispering; triumphant",
    "FEL": "a proud grin; explaining with one finger up; worried; delighted",
    "MOL": "calm; embarrassed, looking away; alarmed; moved, a small smile",
    "JOL": "a professional smile; counting, one finger up; horrified; sheepish",
    "FAU": "a booming laugh; cold and threatening; nervous, eyes sideways; caught, crestfallen",
    "HEL": "a gracious smile; weeping with a violet handkerchief; cold and hard; tired and sincere",
    "REY": "dry and sceptical; furious; shocked; a rare proud smile",
    "DEL": "an amused half-smile; suspicious, one eyebrow up; 'hush', finger on her lips; sharp and professional",
    "MAR": "a charming smile; pale and nervous; confessing, hands up; relieved",
    "JOS": "radiant; a hand over her mouth, shocked; crying; firm and determined",
    "MAT": "a chuckle; grumbling; frightened and sincere; a wink",
    "GAI": "stern; triumphant; baffled; looking at the ceiling, pretending to see nothing",
}
SEAT = A.SEATED if hasattr(A, "SEATED") else "Seated on an invisible bench, full figure, seen from the front, feet on an invisible floor."
ST = A.STANDING
POSES = [
    ("POSE-ISI-vertige", "ISI", ST + " In a cable car, terrified of the drop: eyes tightly shut behind his glasses, shoulders hunched, he hugs his CLOSED black umbrella upright against his chest with both hands like a lifebelt. Only the umbrella."),
    ("POSE-ISI-luge", "ISI", "Full figure, seen from the front and a little from the side, racing downhill towards the viewer: he sits stiffly upright on ONE small old wooden sled with curved runners, knees up near his chin, coat-tails and green scarf flying behind him, holding his bowler hat on with one hand and his OPEN black umbrella up in the other; mouth open, half terror, half joy. Only the sled and the umbrella; no snow, no ground."),
    ("POSE-COL-standing", "COL", ST + " Curious and bright, one mittened finger raised as if she has just noticed something. Nothing in her hands."),
    ("POSE-COL-seated", "COL", SEAT + " Her short legs dangle above the floor. Mittens on her knees, looking up at the ceiling with wide, natural eyes."),
    ("POSE-COL-luge", "COL", "Full figure, seen from the front and a little from the side: she sits on ONE small old wooden sled with curved runners, holding its rope in both mittens, leaning back, laughing with a natural smile, plaits flying. Only the sled; no snow, no ground."),
    ("POSE-COL-nuit", "COL", ST + " At night: a long white flannel nightdress and grey slippers instead of coat and boots, no hat, her two plaits loose; she holds ONE lit candle in a brass candlestick in front of her, on tiptoe, mouth a small 'o', astonished."),
    ("POSE-FEL-standing", "FEL", ST + " Proudly spreading both arms wide, as if showing the size of something very long, chin up. Nothing in his hands."),
    ("POSE-FEL-luge", "FEL", "Standing, full figure, seen from the side and a little from the front, climbing to the right: leaning forward with effort, pulling ONE small old wooden sled with curved runners behind him by a rope over his shoulder, cheeks puffed, smiling. Only the sled and rope; no snow, no ground."),
    ("POSE-MOL-standing", "MOL", ST + " Wiping his hands on a cream rag, a small, shy, honest smile."),
    ("POSE-MOL-inquiet", "MOL", ST + " Deeply worried and guilty: one hand behind his neck, eyes looking away to the side, shoulders sunk. Nothing in his hands."),
    ("POSE-JOL-standing", "JOL", ST + " Very straight, a professional smile, one hand raised with one finger up, counting; the other hand on his ticket punch."),
    ("POSE-JOL-panique", "JOL", ST + " Horrified, cap slightly askew, holding the black handset of an old wall telephone to his ear with one hand (a short cord hanging loose), the other hand raised. Only the handset."),
    ("POSE-FAU-standing", "FAU", ST + " Jovial and loud: fur hat on, one arm thrown wide in welcome, laughing; under the other arm ONE fat brown leather satchel."),
    ("POSE-FAU-seated", "FAU", SEAT + " Wrapped tightly in his enormous fur coat, fur hat on, hands deep in the opposite sleeves, a polite, closed smile, eyes glancing sideways. Nothing in his hands."),
    ("POSE-FAU-skis", "FAU", ST + " In the attic, about to flee: NO fur coat and no fur hat; a cream collarless shirt with rolled sleeves, dark-grey trousers with braces, the dark-red scarf, a small green knitted ski cap; a grey wool blanket over his shoulders. Long wooden 1930s skis strapped to his boots (pointing towards the viewer and a little to the left), a ski pole in one hand, red nose, wild and cornered expression."),
    ("POSE-FAU-neige", "FAU", "Full figure, sitting on an invisible floor, legs apart, seen from the front, covered in lumps of snow from head to foot: cream shirt, braces, dark-red scarf, small green knitted ski cap full of snow, one long wooden 1930s ski still on one foot, the other ski lying broken off beside him with its loose leather strap; red nose, about to sneeze, completely defeated. No snowy ground."),
    ("POSE-HEL-standing", "HEL", ST + " Graceful and composed, hands lightly joined, a gracious, slightly distant smile. Nothing in her hands."),
    ("POSE-HEL-pleure", "HEL", ST + " Weeping elegantly: dabbing one eye with a deep indigo-violet silk handkerchief (colour close to #5b4a9c), the other hand on her heart."),
    ("POSE-HEL-froide", "HEL", ST + " Arms crossed, chin raised, cold and hard, one eyebrow slightly up; the mask is off. Nothing in her hands."),
    ("POSE-REY-standing", "REY", ST + " Dry and sceptical, one roll of plain white technical drawings (blank outside) under his arm, the other hand adjusting his tie."),
    ("POSE-REY-colere", "REY", ST + " Furious: both arms thrown up, mouth open, a lock of black hair out of place. Nothing in his hands."),
    ("POSE-REY-seated", "REY", SEAT + " Very upright, legs crossed, arms folded, watching the person beside him out of the corner of his eye (towards the right of the picture). Nothing in his hands."),
    ("POSE-DEL-standing", "DEL", ST + " Writing quickly in a small notebook with a pencil, looking up with an amused, sharp half-smile; her camera on its strap."),
    ("POSE-DEL-seated", "DEL", SEAT + " One arm slightly open to the side, as if around a child sitting next to her on the left of the picture; attentive, her camera on its strap. Nothing in her hands."),
    ("POSE-DEL-telephone", "DEL", ST + " Speaking low into the black handset of an old wall telephone held to her ear (a short cord hanging loose), her other hand shielding her mouth, eyes glancing sideways. Only the handset."),
    ("POSE-DEL-lampe", "DEL", ST + " At night, tiptoeing: a long dark-green dressing gown tied at the waist and slippers instead of coat and shoes, no hat, no camera; ONE small metal electric torch, switched on, in her hand (no visible light beam); one finger on her lips."),
    ("POSE-MAR-standing", "MAR", ST + " Charming but nervous, twisting his dark-blue gloves in both hands, a weak smile, eyes to the side."),
    ("POSE-MAR-seated", "MAR", SEAT + " Knees together, gloved hands clasped tightly, pale and tense, staring at the floor. Nothing in his hands."),
    ("POSE-MAR-aveu", "MAR", ST + " Confessing: both gloved hands raised, palms open, eyebrows up in despair, mouth open. Nothing in his hands."),
    ("POSE-JOS-standing", "JOS", ST + " Radiant, a pair of old ice skates tied by their laces over one shoulder, one hand lifted in a cheerful greeting."),
    ("POSE-JOS-seated", "JOS", SEAT + " Leaning a little towards someone beside her on the left of the picture, hands on her lap, a dreamy smile. Nothing in her hands."),
    ("POSE-JOS-choc", "JOS", ST + " Shocked: one hand over her mouth, the other clutching her scarf, wide natural eyes. Nothing in her hands."),
    ("POSE-MAT-standing", "MAT", ST + " Leaning on a plain wooden walking stick, his brown leather satchel across his chest, a sly chuckle under his moustache."),
    ("POSE-MAT-manteau", "MAT", ST + " Coming in from a snowstorm, snow on his beret and shoulders: he carries over both forearms ONE enormous shaggy grey wolf-fur coat, empty and heavy, and ONE grey fur hat on top of it; grave, out of breath."),
    ("POSE-GAI-standing", "GAI", ST + " Feet planted apart, thumbs in his belt, chest out, stern and self-important."),
    ("POSE-GAI-accuse", "GAI", ST + " Triumphant: one arm stretched out, pointing straight to the left of the picture, the other hand holding up ONE dark-blue knitted glove by a fingertip."),
    ("POSE-FAN-fantome", "FAU", "Full figure, seen from the side, tiptoeing to the left: a large, bulky person completely hidden under ONE long plain grey wool blanket that covers the head and falls to the shins (no face, no beard, no hair, no hands visible except four fingertips holding the blanket shut), brown boots below; tucked under one arm, half sticking out of the blanket, ONE big pink cured ham on the bone. Comic and mysterious: nobody could tell who it is."),
]
NOPEOPLE = "No people, no animals, no loose objects in the foreground. All signs, cards, boards and labels are completely blank."
BG = {
    "BG-sommet7": ("A bright, cold February morning in 1935 on the snowy summit of the Brévent above Chamonix, at 2,500 metres, above a sea of white cloud that fills the valley. Across the valley, on the LEFT half of the picture, the Mont Blanc massif glitters against a deep blue sky: the great snow dome, blue glaciers, jagged granite needles. "
                   "On the RIGHT, the upper station of a 1930s aerial cable car: a solid building of grey stone and concrete with a wide opening where thick steel cables come in, a small red cabin with cream window frames parked inside; an outside wooden staircase; joined to it on the far right, a small mountain hotel of stone and dark wood with green shutters. "
                   "On the snowy terrace in front, on the far LEFT, a brass telescope on a wooden tripod; a wooden railing. In the middle ground, between the railing and the station, a short, smooth, empty snow slope just right for a sled.",
                   "Exact layout (percent of width from the left, height from the top): telescope on its tripod 4–14% of the width, 48–84% height. Station building 58–84%, 8–62% height, its opening with the red cabin 62–76%, 22–54%. Hotel 84–100%. The bottom 26% of the picture is flat empty snow (characters stand there).", ["art/generated/PITCH-T-MATIN.png (the same place in an earlier picture: keep this station, hotel, terrace and view, but remove every person, the sled, the suitcase and the loose skis)"]),
    "BG-cabine7": ("The inside of a small 1930s aerial cable car cabin, seen straight on like a theatre stage, at dusk: walls of varnished wood below and cream-painted metal above, riveted red window frames; ONE long varnished wooden bench with a slatted backrest runs along the back wall; above it, THREE large square windows side by side showing a glowing orange-pink evening sky, a sea of clouds BELOW, and a few dark peaks. "
                   "On the far LEFT, a closed sliding door with a small window, and beside it an old black wall telephone. The ceiling is visible at the top: cream-painted boards, ONE round frosted lamp, lit, and ONE large square wooden roof hatch with a metal frame and two hinges, closed, with NO bolt, NO handle and no lock on it.",
                   "Exact layout (percent of width from the left, height from the top): ceiling 0–14% height. Lamp centred at 42% of the width, 8% height. The square hatch is set in the ceiling directly above the bench at 58–72% of the width, 2–13% height. Windows: 25–47%, 50–72% and 75–97% of the width, 20–50% height. Bench: from 23% to 98% of the width, backrest 52–64% height, flat seat surface at 66–71% height, legs down to 84%. Door 2–17% of the width, 18–84% height; telephone at 18–22%, 40–54%. The bottom 16% is empty wooden floor.", []),
    "BG-machines7": ("The machine room of a 1930s aerial cable car station, seen straight on like a theatre stage: raw concrete and stone walls, dark steel beams. On the LEFT, ONE huge spoked iron wheel taller than a man, painted dark green, with a thick steel cable running over it and out through a slot. "
                     "In the CENTRE, a waist-high cast-iron control stand, dark grey, with a polished steel top plate and a long empty vertical SLOT in its front; there is NO lever, NO handle and nothing sticking out of it. On the back wall to its right, ONE plain rectangular varnished wooden board, completely EMPTY and bare (no hooks, no keys, no writing), and an old black wall telephone. "
                     "On the RIGHT, a narrow steep wooden staircase going up through an opening in the wall. High up across the whole back wall, a narrow iron walkway with a railing; at its right end, an iron ladder up to a small closed wooden trapdoor in the ceiling. One hanging lamp with a green enamel shade.",
                     "Exact layout (percent of width from the left, height from the top): wheel 3–36% of the width, 18–82% height. Control stand 43–51%, 48–82% height, its slot centred at 47%. Bare wooden board 56–70%, 24–46% height. Telephone 73–77%, 30–46%. Staircase 82–98%, 24–82%. Walkway at 10–16% height. The bottom 18% is empty concrete floor.", []),
    "BG-skis7": ("The ski room of a small mountain hotel in 1935, seen straight on like a theatre stage: rough pine walls, one small frosty window on the left with cold morning light, a stone floor with small puddles of melted snow, a wooden bench with a row of leather boots, a coil of rope and two old snowshoes on the wall. "
                 "On the back wall, right of centre, ONE big wooden ski rack: a top rail and a bottom rail with SIX equal upright slots, completely EMPTY (no skis at all); above the slots, a plain, flat wooden board, blank.",
                 "Exact layout (percent of width from the left, height from the top): window 4–18% of the width, 14–42% height. Boot bench 3–34%, 60–80%. Ski rack 46–94% of the width, 10–80% height, six equal empty slots; the blank board above the slots at 10–18% height. The bottom 20% is empty stone floor.", []),
    "BG-restaurant7": ("The elegant, warm dining room of a Chamonix hotel at noon in February 1935, seen straight on like a theatre stage: wood panelling, cream walls, brass wall lamps, a big window in the centre framing snowy Mont Blanc in bright sun; long tables with white cloths at the back, laid with plates of trout, bread, water carafes; mounted old wooden skis and an alpine landscape painting on the wall; a potted palm.",
                       "Exact layout (percent of width from the left, height from the top): the big window 32–68% of the width, 8–46% height. A long table with a white cloth runs across the back from 6% to 94% of the width, its top at 56% height, the cloth hanging to 74%. The bottom 24% is empty polished wooden floor.", []),
    "BG-salon7": ("The small, cosy salon of a mountain hotel at the top of a cable car, on a stormy February morning in 1935, seen straight on like a theatre stage: a low ceiling of dark wooden beams with ONE small square wooden trapdoor in it, pine-panelled walls, old wooden skis crossed on the wall. On the LEFT, two windows with small panes, thick snow blowing past outside in grey-white daylight; under them a wall bench. An old black wall telephone between the windows and a door. "
                  "In the CENTRE back, a wooden staircase going up to the right. On the RIGHT, a big stone fireplace with a low fire, a mantel with a clock that has NO hands and no numbers.",
                  "Exact layout (percent of width from the left, height from the top): ceiling 0–16% height, trapdoor at 42–54% of the width, 3–12% height. Windows 3–13% and 17–27%, 22–50% height. Telephone at 31–34%, 34–48%. Staircase 42–64%, 22–72%. Fireplace 68–88%, 30–74%; clock on the mantel at 78%, 27% height. Free wall space 89–100% (nothing there). The bottom 26% is empty wooden floor.", ["art/generated/PITCH-T-NUIT.png (the same room in an earlier picture: keep this room, its fireplace, staircase, beams and windows, but remove every person, the fur coat, the bag, the chair and the ice axes)"]),
    "BG-grenier7": ("The freezing attic of a mountain cable car station at night in February 1935, seen straight on like a theatre stage: heavy roof beams with frost, plank walls with icicles, a big old wooden cable drum and coils of steel cable on the left; in the middle, a straw mattress with a crumpled grey wool blanket, an upturned crate with a lit storm lantern, HALF a pink cured ham on the bone, a small black leather wallet and an empty soup bowl; on the RIGHT, a wide wooden snow door swung open onto the night: a white snow slope and thick falling snow.",
                    "Exact layout (percent of width from the left, height from the top): cable drum 3–24% of the width, 40–78% height. Mattress and crate 30–54%, 58–78%. Snow door opening 66–96%, 16–78% height. The bottom 22% is empty planks with a dusting of snow.", []),
    "BG-gare7": ("The valley station of the Brévent cable car in Chamonix, late afternoon in February 1935, eye level: a small, neat 1930s station building of stone and dark wood with a wide blank sign board and a ticket window, two thick steel cables rising steeply from its roof to the upper right towards the mountain; a small red cable car cabin with cream window frames waiting at its platform. "
                 "On the LEFT, a snowy street with alpine hotels, green shutters, snow on the roofs, and a little red-and-cream electric mountain train at a stop; above everything, the great white dome of Mont Blanc in golden light.",
                 "Exact layout (percent of width from the left, height from the top): Mont Blanc 8–48% of the width, 6–34% height. Train and street 0–40%, 40–68%. Station building 52–94%, 24–72%; the red cabin 56–70%, 40–70%. The bottom 26% is trodden snow, empty.", ["art/refs/BG-sommet7.png (the red cabin of this line: same design)"]),
    "BG-planpraz7": ("The middle station of Planpraz on the Brévent cable car line at nightfall in February 1935, in thick grey-blue fog: a bare concrete platform with an iron railing and two lit lamps with foggy halos; on the RIGHT, the small red cable car cabin with cream window frames, its door open and its windows glowing warm yellow; two thick steel cables rise from it to the upper left and vanish completely in the fog after a few metres. Nothing else can be seen.",
                     "Exact layout (percent of width from the left, height from the top): cabin 58–86% of the width, 26–74% height. Lamps at 12% and 46%. The bottom 26% is empty concrete platform with a little snow.", ["art/refs/BG-sommet7.png (the red cabin of this line: same design)"]),
    "CU-toit7": ("Close view from above, from a walkway: the flat roof of a small red 1930s cable car cabin parked in its station. The roof is a wide rectangle covered with an even, untouched layer of white-blue FROST, perfectly smooth (no footprints, no marks); at the left end, a closed square roof hatch with a metal frame; in the middle of the far edge, the steel arm that hangs the cabin from its cable. Around it, the dark shaft of the station, stone walls, an iron railing in the near corner.",
                 "Exact layout (percent of width from the left, height from the top): the frosty roof fills 12–90% of the width and 22–86% of the height, seen from above at an angle. The hatch at 18–34% of the width, 34–58% height.", ["art/refs/BG-sommet7.png (the red cabin of this line: same design)"]),
}
BG["CU-scope7"] = ("A view of a high mountain snowfield as seen through a powerful telescope on a bright, still winter morning: ONE wide, smooth, gently curving slope of completely UNTOUCHED fresh snow fills the lower two thirds of the picture, perfectly even, with soft violet shadows in its hollows only; a few small snow-laden fir trees at the left and right edges; behind it, jagged snowy peaks and a deep blue sky.",
                 "Exact layout (percent of width from the left, height from the top): sky and peaks 0–34% height, snow slope 34–100% height, the trees at 6–14% and 88–95% of the width. The snow is perfectly clean: no footprints, no ski tracks, no lines, no marks, no animals, no huts, no round telescope frame.", [])
BG_EDITS = [
    ("BG-sommet7-soir", "BG-sommet7", "Same place, same framing, everything at the same position. Change ONLY the light: dusk; a deep pink and violet sky, the peaks glowing pink, the sea of clouds blue-violet, the snow in blue shadow, warm yellow light in the hotel windows and in the station opening."),
    ("BG-sommet7-nuit", "BG-sommet7", "Same place, same framing, everything at the same position. Change ONLY the time and weather: night in a rising snowstorm; a dark blue-black sky, no mountains and no clouds visible any more, dense snow blowing sideways across the whole picture; one strong lamp lights the station opening and the red cabin; warm yellow hotel windows; blue-grey snow on the ground."),
    ("BG-cabine7-brume", "BG-cabine7", "Same cabin, same framing, everything at the same position. Change ONLY what is outside: every window (the three on the back wall, the ones on the right wall and the one in the door) shows nothing but flat, thick grey fog at nightfall (no sky, no clouds, no peaks). The lamp stays lit, the light inside a little warmer. The hatch still has no bolt, no handle and no lock."),
    ("BG-cabine7-ouverte", "BG-cabine7-brume", "Same cabin, same fog, same framing. Change ONLY the THIRD of the three square windows on the back wall (the right-hand one, below the hatch, at 61–79% of the width): it is now wide OPEN, its red-framed pane swung inwards on its left hinge, and cold white mist drifts in through it. Everything else is identical."),
    ("BG-salon7-nuit", "BG-salon7", "Same room, same framing, everything at the same position. Change ONLY the light: night; the windows are dark blue-black with snow blowing past; the fire in the fireplace is big and bright; two oil lamps glow on the walls; warm orange light on the wood, deep brown shadows. The mantel clock still has NO hands."),
]
BG_EDITS.append(("CU-toit7-ferme", "CU-toit7", "Same view, same framing, same cabin, everything at the same position. Change ONLY three things: (1) the roof hatch is now CLOSED: one flat, solid, opaque grey metal lid with two hinges fills the whole frame (no glass, no opening, nothing visible inside); (2) the cabin is parked INSIDE its dark stone station: behind it a plain dark stone wall instead of the blue sky; (3) the roof is one even, pale blue-white layer of frost with no violet shadow across it, perfectly smooth, no marks."))
PROPS = [
    ("PROP-manteau7", "3:4", "ONE enormous shaggy grey wolf-fur coat hanging, empty, on ONE plain dark wooden coat stand with three feet, a grey fur hat on top of the stand, seen from the front; the coat hangs open a little, like an empty person. A few drops of melted snow on the hem. Nothing else."),
    ("PROP-luge7", "4:3", "ONE small old wooden child's sled of the 1930s with two curved runners shod with iron and a loop of rope, seen from the side and a little from the front, standing flat. Nothing else."),
    ("PROP-sac7", "4:3", "ONE worn brown leather satchel lying wide open, seen from the front and a little from above, stuffed with about ten small paper packets of tobacco in cream, brick red and blue-grey, tied with string, their labels completely blank; a little loose brown tobacco. Nothing else."),
    ("PROP-skis7", "3:4", "ONE pair of long wooden skis of the 1930s, light honey-coloured ash wood, pointed upturned tips at the top, simple leather-strap bindings in the middle, standing perfectly upright side by side, seen exactly from the front, the two skis parallel and close together. No poles. Nothing else."),
]


# calm variants: the same figure, empty-handed, for the quiet scenes (edits of the approved poses)
CALM = [
    ("POSE-FEL-calm", "POSE-FEL-standing", "his two arms now hang relaxed at his sides, hands open and empty; a serious, attentive face, mouth closed"),
    ("POSE-COL-calm", "POSE-COL-standing", "her raised arm now hangs down like the other one, both mittens relaxed at her sides; a curious, attentive face, mouth closed"),
    ("POSE-JOS-calm", "POSE-JOS-standing", "remove the ice skates and their laces completely; her two arms are down and her empty hands are loosely joined in front of her coat; a quiet, slightly worried face, mouth closed"),
    ("POSE-FAU-calm", "POSE-FAU-standing", "his raised arm now hangs down, that hand in the pocket of his fur coat; he still holds the briefcase under the other arm; a small self-satisfied smile, mouth closed, eyes open"),
    ("POSE-DEL-calm", "POSE-DEL-standing", "remove the notebook and the pencil completely; both her hands are in the pockets of her coat; the camera still hangs on its strap; an attentive, thoughtful face, mouth closed"),
    ("POSE-REY-calm", "POSE-REY-standing", "remove the roll of paper completely; his two hands are behind his back; the same stern face"),
    ("POSE-JOS-peur", "POSE-JOS-seated", "still seated in the same place with the same legs, coat and hat, but frightened: one hand over her mouth, the other hand still on her lap, wide natural eyes"),
]


def main():
    A.JOBS.clear()
    out = ["# Nano Banana Pro — case 7 image jobs (generated)", "", "Generated by `tools/art_jobs7.py`. **Do not edit by hand.** Same rules as `art/NANO-BANANA.md`. Machine-readable copy: `art/jobs7.jsonl`.", ""]
    ANCHOR = "art/refs/BG-sommet7.png"  # the style anchor is people-free on purpose (a style reference must not teach faces)
    out += ["## 1 · Backgrounds", ""]
    for jid, (desc, geom, more) in BG.items():
        first = "art/refs/STYLE-06.png" if jid == "BG-sommet7" else ANCHOR
        more = [m for m in more if first not in m] or []
        out.append(A.job(jid, purpose="Empty set (people and clue props are game layers).", aspect="16:9" if not jid.startswith("CU") else "4:3", attach=[first] + more,
            prompt=A.block(f"Using the first attached image as the exact style reference (line, colour and finish ONLY; do not copy its place, framing or people), draw this EMPTY scene as a detailed, well-researched illustration: {desc}",
                           ("The other attached image shows " + more[0].partition(" (")[2].rstrip(")") + "." if more else ("The red cable car cabin has the same design as in the attached image." if "red cable car cabin" in desc and jid != "BG-sommet7" else "")),
                           geom + " Full-bleed, no frame or border.", NOPEOPLE, STYLE, NEG)))
    for jid, base, text in BG_EDITS:
        out.append(A.job(jid, purpose="Variant of an approved background.", aspect="16:9", attach=[f"art/refs/{base}.png"], prompt=A.block(text, "Keep the clear-line comic style: uniform black outlines, flat colours. No people, no text."), edit_of=base))
    out += ["## 2 · Model sheets", ""]
    for k, faces in SHEET.items():
        nm, desc = CH[k]
        attach = [ANCHOR, "art/refs/CHAR-ISI.png (for scale and line style only)"] + ([f"art/refs/PITCH-CHX-{PITCH[k]}.png (the same character in an earlier picture)"] if k in PITCH else [])
        out.append(A.job(f"CHAR-{k}", purpose=f"{nm} — model sheet.", aspect="16:9", attach=attach,
            prompt=A.block(f"Character model sheet for an original comic character, matching the line, colour and finish of the first attached image. {nm}: {desc}",
                           f"Layout: top row, four full-body standing views (front, three-quarter, side, back). Bottom row, four head-and-shoulders expressions: {faces}.",
                           "Scale: the second attached sheet shows the inspector, who is very tall (about 1.95 m); draw this character at their own natural height relative to him. Do not draw the inspector.",
                           ("The third attached image shows this same character in an earlier picture: keep that face and build; where it differs from the description above, the description wins. Ignore the other people and the room in it." if k in PITCH else ""),
                           DIGNITY, STYLE, NEG, A.WHITE)))
    out += ["## 3 · Poses (magenta cut-outs)", ""]
    for jid, k, pose in POSES:
        nm, desc = CH[k]
        ghost = jid == "POSE-FAN-fantome"
        out.append(A.job(jid, purpose=f"{nm} — {jid.split('-', 2)[2]}.", aspect="3:4", attach=[ANCHOR] + ([] if ghost else [f"art/refs/CHAR-{k}.png"]),
            prompt=A.block("Draw, in the line, colour and finish of the attached image, one single figure." if ghost else f"Using the attached model sheet as the exact design reference (same face, proportions, clothes, colours and line weight), draw {nm} ONCE: {desc}",
                           "Pose: " + pose, "" if ghost else A.LOOSE, DIGNITY, STYLE, NEG, A.MAGENTA)))
    for jid, base, change in CALM:
        out.append(A.job(jid, purpose="Calm variant of an approved pose.", aspect="3:4", attach=[f"art/refs/{base}.png"],
            prompt=A.block("Edit the attached image. Keep the SAME person: same face, hair, hat, clothes, colours, line weight, body proportions, feet, size and position in the frame. Change ONLY this: " + change + ". Two arms and two hands in all, five fingers on each hand.",
                           DIGNITY, STYLE, NEG, A.MAGENTA), edit_of=base))
    out += ["## 4 · Props (magenta, no reference image)", ""]
    for jid, aspect, desc in PROPS:
        out.append(A.job(jid, purpose="Prop on magenta, laid out by the engine.", aspect=aspect, attach=[], prompt=A.block("Draw, as a simple comic-album object in clear-line style: " + desc, STYLE, NEG, A.MAGENTA)))
    out += ["## 5 · Painted moments", ""]
    out.append(A.job("KEY-LUGE-7", purpose="Monday: the inspector finally rides the sled (place `luge7`). Full scene.", aspect="16:9",
        attach=[ANCHOR + " (style and place)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-COL.png", "art/refs/CHAR-FEL.png"],
        prompt=A.block("Using the first attached image as the exact style reference and place, and the next three as the exact design references of the characters, draw one wide comic-album panel. A dazzling Monday morning on the snowy slope in front of the summit station, the sea of clouds and Mont Blanc behind. "
                       "In the middle, large: the very tall thin inspector (black bowler hat, small round glasses, big grey eyebrows, grey coat, green scarf) races down the slope towards the viewer on ONE tiny old wooden sled, knees up by his ears, scarf and coat-tails flying, his open black umbrella held high in one hand, the other holding his hat on; terrified and overjoyed; a spray of snow behind him. "
                       "At the top of the slope behind him, small: the boy Félix (red pompom cap, russet jumper) and the girl Colette (cream pompom hat, sky-blue coat) jump and cheer with raised arms.",
                       "Exactly these three people. Full-bleed, no frame or border.", DIGNITY, STYLE, NEG)))
    out.append(A.job("KEY-VUE-7", purpose="The first ride up: the cabin above the sea of fog at sunset (place `vue7`), a variant of the mood picture the owner loved. Full scene.", aspect="16:9",
        attach=["art/refs/MOOD-vue7.webp (the picture to vary)", "art/refs/SHEET-vue7-cast.webp (the seven passengers)", "art/refs/BG-planpraz7.png (the cabin's hanger)"],
        prompt=A.block("Edit the first attached image, a wide comic-album panel. Keep its composition, its framing, the snowy mountains lit pink by the setting sun, the deep blue sky, the sea of fog, the rocks on the right, the red and cream cable-car cabin with its lit lamp at the same place and size, the clear black outlines and the colours. Change ONLY these three things. "
                       "(1) REMOVE completely the steel lattice tower that stands in the middle of the picture, and every cable attached to it: there is no tower and no support anywhere, only the open sky, the mountains and the fog behind it. Instead, the cabin hangs from ONE long free pair of parallel cables: they come from the top left corner, pass through the wheels above the cabin, and run on in one straight, unbroken, gently sagging line down to the right, thinner and thinner, until they vanish far away in the fog. "
                       "(2) The arm that joins the cabin's roof to the wheels is a plain, short, solid grey steel A-shaped hanger, as on the cabin of the third attached image, not a lattice tower. The roof is empty. "
                       "(3) The passengers. Remove all the people of the first image. In their place, seen through the cabin's windows from the waist up, are EXACTLY SEVEN people, the seven of the second attached image, same faces, hair, hats, clothes and colours, no one else. In the front windows, from left to right: the conductor in his navy uniform and cap; the ginger-haired young man in a light-grey suit and mustard scarf beside the young woman with red curls in a rust-orange coat and hat; the very tall thin inspector in his black bowler hat, round glasses, grey coat and green scarf, eyes shut tight, clutching his closed black umbrella. In the side windows, from left to right: the woman in the grey-blue cloche hat and coat; just in front of her the little girl in the cream pompom hat and sky-blue coat, both mittens on the window sill, looking down at the fog, amazed and delighted; then the big bearded man in the shaggy grey fur coat and grey fur hat, smiling. Nobody leans out, nobody holds a rope.",
                       "Exactly seven people, each complete and separate, with natural faces. Full-bleed, no frame or border.", DIGNITY, STYLE, NEG)))
    out.append(A.job("KEY-FIN-7", purpose="The very last picture (place `fin7`): the inspector eats the fondue. Full scene.", aspect="16:9",
        attach=[ANCHOR + " (style only)", "art/refs/CHAR-ISI.png", "art/refs/CHAR-COL.png", "art/refs/CHAR-FEL.png", "art/refs/CHAR-MOL.png", "art/refs/CHAR-MAT.png", "art/refs/CHAR-DEL.png"],
        prompt=A.block("Using the first attached image as the style reference (line, colour, finish), and the next six as the exact design references of the characters, draw one wide comic-album panel, the very last of the album. "
                       "Evening in the Mollards' small, warm kitchen at the top of the mountain, 1935: pine walls, a cast-iron stove, copper pans, checked curtains, a window with a starry night and moonlit snowy peaks. Around ONE long wooden table: in the middle of it, a big red-brown earthenware fondue pot of melted golden cheese on a small burner, baskets of bread cubes, glasses, a jug. "
                       "In the centre, facing the viewer: the very tall thin inspector (black bowler hat on his head, small round glasses, big grey eyebrows, grey coat, green scarf tucked in like a napkin), SEATED at the table and EATING: he holds a long fork high above his head with a cube of bread, and from it ONE very long string of melted cheese, a metre long, loops down to the pot and across his nose; his cheeks are full, his eyebrows up, delighted. "
                       "On his left, the girl Colette (sky-blue coat, no hat, two chestnut plaits) and the boy Félix (russet jumper, red cap) laugh with natural smiles, each holding a fork. On his right, the mechanic Mollard (blue work clothes, brown moustache) stirs the pot; the old guide Mathurin (big white moustache, dark beret) raises a tiny glass; Delphine (chestnut bob, slate-blue coat, no hat) smiles, chin on her hand.",
                       "Exactly these six people, all with natural faces, open eyes and five fingers on each hand. Full-bleed, no frame or border.", DIGNITY, STYLE, NEG)))
    (ROOT / "art/NANO-BANANA-JOBS-7.md").write_text("\n".join(out), encoding="utf-8")
    (ROOT / "art/jobs7.jsonl").write_text("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in A.JOBS), encoding="utf-8")
    print(f"wrote art/NANO-BANANA-JOBS-7.md and art/jobs7.jsonl ({len(A.JOBS)} jobs)")


if __name__ == "__main__":
    main()

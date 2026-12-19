# Review log

| Date | ID | Version | Verdict | Notes / follow-up instruction |
|---|---|---|---|---|
| 2026-11-27 | STYLE-01 | v1 | ✗ | Good clear line and period compartment (brass net rack, panelling). But he's writing in the notebook instead of counting on his fingers, he's perched on the edge of the seat, and the brows are pulled down into a grumpy look. |
| 2026-11-27 | STYLE-01 | v2 | ✏️ edit → v4 | **Best base.** Stage-like frontal framing, window centred, counting on his fingers as asked, hooked umbrella against the bench, notebook on his lap. Clean, constant line; flat colour; no red; nothing modern. One problem: the face is angry (both brows down, scowl). The anchor gets attached to every later prompt, so the default face must be the warm, curious Isidore. |
| 2026-11-27 | STYLE-01 | v3 | ✗ | Nice open corridor door, but a sad, tired expression and off-centre framing. |
| 2026-11-27 | STYLE-01 | v4 | ✅ approved → art/refs/STYLE-01.png | The v2 edit worked: warm, amused half-smile, one brow raised, everything else unchanged. Note for CHAR-ISI: the eyebrows are still moderate; the spec wants them *very large and bushy* (his main acting tool). |
| 2026-11-27 | CHAR-ISI | v1 | ✗ | The expression heads are hatless and bald, so his head looks different from the full-body views (and too close to Bastin, who is the bald one). The front scarf is tucked in rather than hanging down. |
| 2026-11-27 | CHAR-ISI | v2 | ✏️ edit → v4 | **Best base.** The face matches the approved anchor (warm, long nose, round wire glasses), the bowler is on in every view, the scarf hangs down the front, the umbrella has a hooked handle, and there's a slight stoop in profile. All six expressions are correct. Problem: the eyebrows are small. In *curious* they almost vanish, so the brows can't carry the acting. |
| 2026-11-27 | CHAR-ISI | v3 | ✗ | Its eyebrows are the right size (keep as the target), but 4 of the 6 heads are hatless and bald, the skin is pinker, and the nose differs between the rows. |
| 2026-11-27 | CHAR-ISI | v4 | ✗ (edit of v2) | Eyebrows are now the right size and the full-body row is unchanged and good. But the edit also took the hat off all six heads (bald again), turned the skin pink, swapped *delighted* and *frowning*, and dropped the counting fingers from the last head. Next: redo the edit from v2 with the hat locked. |
| 2026-11-27 | CHAR-ISI | v5 | ✅ approved → art/refs/CHAR-ISI.png | Expression order is now right, the counting hand is back, and the big bushy eyebrows carry every expression. The heads are still hatless and pinker than the full-body row (third time the model has done this), so I accepted the sheet and locked the hat in the prompts instead: every ISI prompt now says 'ALWAYS wears his black bowler hat, never hatless or bald-headed; warm peach skin' (tools/art_jobs.py, docs/characters.md). Check for this in every POSE-ISI-* and PORTRAIT-ISI. |
| 2026-11-28 | BG-compartiment | v1 (batch test) | ✗ | First image from tools/batch_images.py. The style is right: clean constant line, flat colour, period panelling, net luggage rack, rain, and no people or text. It does not follow the layout guide: the window is one narrow pane instead of a wide two-pane window (the station sign region would overflow it), the curtain hangs beside the door instead of on its glass, and a black panel border is baked in. Next: regenerate. |
| 2026-11-28 | BG-compartiment | v2, v3 | ✗ (v3 kept as fallback) | Good clear line and period detail, but both copy the style anchor's room again (narrower two-pane window at 29–59%, side walls, baked-in black border, curtain beside the door rather than on its glass) despite explicit percentages. Next: put the layout guide FIRST as the image to redraw, style anchor second. |
| 2026-11-28 | CHAR-GER | v1 / v2 | ✅ v2 → art/refs/CHAR-GER.png | Both on-spec. v2 has exactly the five requested heads and sits on a bench (matches the game). Bag is a modern-looking shoulder bag, irrelevant (bag is a separate prop layer). v1 had a sixth, duplicate head. |
| 2026-11-28 | CHAR-BAS | v1 / v2 | ✅ v2 → art/refs/CHAR-BAS.png | v2 is cleaner clear-line, closer to the anchor; ticket in breast pocket, watch chain, handlebar moustache. The furious head goes full red: never use that in a game pose (red is for the suitcases). v1 is rougher with wrinkle hatching. |
| 2026-11-28 | CHAR-ODE | v1 / v2 | ✅ v2 → art/refs/CHAR-ODE.png | v2 has the very wide green brim, blonde curls, blue coat and lots of charm (one extra head, harmless). v1 is too childlike, the brim isn't wide, and the chocolate wrapper is red. Watch the pink flower when keying magenta. |
| 2026-11-28 | CHAR-MOR | v1 / v2 | ✅ v2 → art/refs/CHAR-MOR.png | v2: charcoal suit, grey beard, round glasses, newspaper, seated on a green bench. v1 has a baked-in black frame. |
| 2026-11-28 | CHAR-TOT | v1 / v2 | ✅ v1 → art/refs/CHAR-TOT.png | v1 matches the locked spec: freckles, cap slightly sideways, navy knee socks, crayons. v2 has no freckles, white socks and a backwards cap. |
| 2026-11-28 | POSE-ISI-seated | v1 / v2 | ✏️ edit v2 | v1 is turned three-quarter (must face the viewer) and holds the umbrella. v2 is frontal and on-model (hat on, peach skin) but adds the umbrella and notebook on the invisible bench, and the face is flat rather than curious. Next: edit v2 to remove the props and raise the brows. Pose prompts now forbid unlisted props and three-quarter turns. |
| 2026-11-28 | PROP-case-red | v1 / v2 | ✏️ edit v1 | v1 is the right front view but a grey fog cloud hides its base. v2 is a nice three-quarter view, but the spec (and the rack layer) wants it from the front. Next: edit v1 to remove the fog and finish the bottom edge. |
| 2026-11-28 | BG-compartiment | v4 / v5 | ✅ v3 → art/refs/BG-compartiment.png | v4 (guide first) still copied the anchor; v5 followed the guide exactly but stayed as crude as the mock-up. The model won't do both, so v3 is approved: the 1% baked-in border is cropped off (2600×1456, same 1000:560 ratio), and art/layers.json is re-fitted to it (window/rain/fenêtre hotspot 293–600 × 97–260, sign inside the right pane, curtain/door hotspot from x 815, seats re-centred at 143/265/388/511/633/755, rack y 57, floor props shifted). Station-variant prompt now places the sign relative to the right pane. |
| 2026-11-28 | POSE-ISI-seated | v3 / v4 (edits of v2) | ✅ v3 | Props gone, hat on, peach skin, brows raised, warm half-smile. v4 is nearly identical. |
| 2026-11-28 | PROP-case-red | v3 / v4 (edits of v1) | ✅ v3 | Fog gone, clean front view, brass corners, two black straps. v4 kept a fog smear. |
| 2026-11-28 | POSE-GER-seated | v1 / v2 | ✅ v1 | Frontal, sweet, knitting the striped scarf, no wool or bag. v2 is turned slightly. |
| 2026-11-28 | POSE-GER-cold | v1 / v2 | ✏️ edit GER-seated v1 | Neither matches the approved seated pose (different body, both add the bag; v2's background isn't pure magenta). The two poses swap in place, so the next version is an edit of POSE-GER-seated v1 changing only the face and needles. |
| 2026-11-28 | POSE-BAS-seated | v1 / v2 | ✅ v2 | Frontal, matches the sheet, ticket in pocket. |
| 2026-11-28 | POSE-BAS-asleep | v1 / v2 | ✏️ edit BAS-seated v2 | Both are turned three-quarter, so they won't line up with the seated pose they replace; v2 also has a dark purple shadow halo. Next: edit of the approved seated pose. |
| 2026-11-28 | POSE-ODE-seated | v1 / v2 | ✅ v1 | Laughing, gloved hand raised, knees together, wide green brim. v2 is a pin-up-style three-quarter pose. |
| 2026-11-28 | POSE-MOR-seated | v1 / v2 | ✅ v1 | Calm, frontal, newspaper open on his chest. v2 frowns and is larger. |
| 2026-11-28 | POSE-TOT-seated / asleep | v1 / v2 each | ✅ seated v1, asleep v2 (cleaned) | On-model with freckles and knee socks, but every variant had a black seat line drawn across the knees. Removed in code (the line's rows blanked outside the legs) before approval; checked keyed over wood: clean. |
| 2026-11-28 | CHAR-CON | v1 / v2 | ✅ v2 | Exactly the four requested expressions, gold cap band, whistle, punch. v1 gave two heads a small square moustache: avoid. |
| 2026-11-28 | CHAR-POR | v1 / v2 | ✗ | Both drew a small square "toothbrush" moustache (an unfortunate historical likeness) and reddish suitcases (red is reserved). Spec changed to a thick walrus moustache, with no objects on the sheet; regenerate. |
| 2026-11-28 | CHAR-JUL | v1 / v2 | ✅ v2 | Slick hair parted in the middle, beige suit, green bow tie; clear eager and shocked heads. |
| 2026-11-28 | POSE-GER-cold | v3 / v4 (edits of GER-seated v1) | ✅ v4 | Body, size and framing identical to the seated pose; hard, cold stare; keeps the rosy cheeks of the seated version. The needles didn't lower, but the face carries it. |
| 2026-11-28 | POSE-BAS-asleep | v3 / v4 (edits of BAS-seated v2) | ✅ v4 | Frontal and aligned with the seated pose: head back, eyes closed, mouth open, hands folded on his belly. No Z letters, no halo. |
| 2026-11-28 | CHAR-POR | v3 / v4 | ✅ v4 | Walrus moustache, brown flat cap, blue-grey smock, boots; both heads without objects. v3 has hatched hair on the forearms. |
| 2026-11-28 | BG-compartiment-closed | v1 (edit of approved) | ✅ | Curtains drawn over both corridor-side panes; everything else identical to the approved room. |
| 2026-11-28 | BG-compartiment-station | v1 (edit of approved) | ✅ | Platform through the window, blank dark-blue sign. The sign spans both panes (behind the mullion) instead of the right pane only; accepted, and art/layers.json sign = [393,146,186,50] to match it. |
| 2026-11-28 | PROP-case-red-open-dress / -open-books / case-brown / wool-blue / wool-white / wool-yellow | v1 | ✅ | Clean cut-outs. The brown suitcase's label is blank; the white wool has its black outline. |
| 2026-11-28 | PROP-case-black / doctor-bag / knitbag / basket / paper-folded / umbrella / umbrella-open / diamond | v1 | ✗ | Blurred ghost of the compartment's bench and floor bleeding in behind the object (folded paper and closed umbrella are mostly ghost). Cause: prop prompts attached STYLE-01, a full room. Props now attach the approved PROP-case-red cut-out as the style reference instead, with "no floor, no bench, no blur". Regenerate. |
| 2026-11-28 | PROP-case-black / doctor-bag / knitbag / basket | v2 | ✅ | Clean on magenta now that the room reference is gone. |
| 2026-11-28 | PROP-paper-folded / umbrella / umbrella-open / diamond | v2 | ✗ | A faded red suitcase (the new style reference) ghosted in behind each. Props now attach NO reference image. |
| 2026-11-28 | PROP-chocolates / coffee / book-hollow | v1 | ✅ | Clean. Hollow book: empty cut-out compartment, cream background as asked. |
| 2026-11-28 | PROP-drawing | v1 | ✗ | Too accomplished for a 7-year-old, the wrong wheel count and a red buffer. Prompt tightened. |
| 2026-11-28 | PORTRAIT-ODE / POR / JUL | v1 | ✅ | Head-to-chest, on model. |
| 2026-11-28 | PORTRAIT-ISI / GER / TOT / CON | v1 | ✅ (cropped) | Came out waist-up; cropped to head-and-shoulders from the 2K image (faces read well at small size). Portrait prompt now insists on a close bust. |
| 2026-11-28 | PORTRAIT-BAS / MOR | v1 | ✗ | Both given bowler hats (bled from the STYLE-01 / Isidore look). Portraits now attach only the character sheet and keep headwear exactly as on the sheet. |
| 2026-11-28 | POSE-ISI-standing | v1 / v2 | ✅ v2 | Tipping the bowler, closed umbrella, peach skin. |
| 2026-11-28 | POSE-ISI-umbrella | v1 / v2 | ✅ v2 | v1 has rain streaks drawn on the magenta (they would survive keying). |
| 2026-11-28 | POSE-BAS-standing | v1 / v2 | ✅ v1 | Hands on hips, chest out. |
| 2026-11-28 | POSE-ODE-standing | v1 / v2 | ✅ v2 | Hand on hat, handbag. v1's background is a gradient. |
| 2026-11-28 | POSE-GER-standing | v1 / v2 | ✗ | Both knitting with the bag instead of the requested pose. Prompt rewritten (hands clasped, no needles, scarf or bag). |
| 2026-11-28 | POSE-CON-standing / POR-standing | v1 / v2 | ✅ v2 / v2 | On model. |
| 2026-11-28 | POSE-POR-lift | v1 / v2 | ✅ v1 | Arms raised, strain face, no suitcase. v2's background is dark purple, not magenta. |
| 2026-11-28 | POSE-JUL-standing / JUL-shock | v1 / v2 | ✅ v1 / v1 | Shock v2 added a bowler hat. |
| 2026-11-28 | BG-quai-ostende | v1 / v2 | ✅ v2 | Blank sign, hand-less clock, ferry, carriage, wet platform. v1's clock has hands and the ferry funnel is red. layers.json re-fitted (sign, clock, ferry/train hotspots). |
| 2026-11-28 | BG-quai-bruxelles | v1 / v2 | ✅ v1 (border cropped) | Glass-and-iron hall, blank sign, hand-less clock. v2 has a "1" painted on the carriage. layers.json re-fitted. |
| 2026-11-28 | BG-restaurant | v1 / v2 | ✅ v2 (border cropped) | Table for two, two green chairs, window rain, hand-less clock. v1's lamp has a gradient light cone. layers.json re-fitted (window, clock, table, seats 285/715). |
| 2026-11-28 | BG-compartiment-closed-station | v1 | ✗ → built in code | The edit drifted to a new framing. Built instead from the two approved variants (pixel-aligned): station image with the closed version's curtain side (x ≥ 2150 px) pasted in. Seamless. |
| 2026-11-28 | KEY-COVER | v1 | ✗ | Isidore drawn with a small square moustache; Odette brunette. Prompt now spells out each face. |
| 2026-11-28 | PROP-umbrella | v3 | ✅ (recoloured) | Good drawing on a mauve background with a cast shadow; flood-filled the background to pure magenta in code; keys cleanly. |
| 2026-11-28 | PROP-umbrella-open / diamond | v3 | ✅ | No ghost now. Diamond background is a lighter magenta but keys cleanly. |
| 2026-11-28 | PROP-drawing | v2 | ✅ | Childlike, three wheels, no red. |
| 2026-11-28 | PROP-paper-folded | v3 | ✗ | Drawn as a string-tied parcel. Spec now: a single sheet folded in two, no string or envelope. |
| 2026-11-28 | PORTRAIT-BAS / MOR | v2 | ✅ | Bare-headed, on model. |
| 2026-11-28 | POSE-GER-standing | v3 | ✏️ edit v3 | Hands clasped, no knitting, as asked, but she smiles sweetly instead of the requested stiff, chin-up expression. |
| 2026-11-28 | KEY-COVER | v2 | ✗ | All faces on model now, but four red suitcases on the rack and a red seat. Prompt now demands exactly two and green seats. |
| 2026-11-28 | PROP-paper-folded | v4 | ✅ | A plain sheet folded in two, cream, no string. |
| 2026-11-28 | POSE-GER-standing | v4 (edit of v3) | ✅ | Same pose, hands clasped; stiff, unsmiling, hard look as specified. |
| 2026-11-28 | KEY-COVER | v3 | ✅ | All four faces on model (Isidore clean-shaven, sly half-smile, one brow up; Odette blonde; Bastin bald and asleep). Exactly two red suitcases, green seats, dark sky at the top for the title. Germaine's shawl is blue rather than purple; acceptable for marketing art. |

## 2026-11-28 · Fix round after the owner's first playtest
- **POSE-POR-lift v2** (respec: carries exactly one red case, hugged at waist height). v3 ✗ background not pure magenta, three-quarter turn. **v4 ✓ approved**: one case, straps match PROP-case-red, face visible, comic strain. The engine no longer draws the lifted case (`props.porter_lift.baked`). Cost $0.142.
- Layout fixes in `art/layers.json` (no new art): Toto and Odette seated on their seats (`dy`), knitting bag, basket and doctor's bag on the floor, wool balls inside the basket (front rim redrawn over them), station name clipped behind the window bar, newspaper tap target without the drawn square.

## 2026-11-29 · Ending picture + placement touch-ups

- **KEY-FIN** (new, 2 variants, $0.144): Isidore celebrating with his fries at a Brussels fries stall in the rain.
  - **v1 approved.** Isidore is on the left, so the end card (bottom-right) leaves him visible. He is clean-shaven, with his bowler, glasses and green scarf, and the signboards are blank.
  - v2 was just as clean, but it mirrors the scene and puts Isidore on the right, under the card.
  - Both came with a thin black frame despite "full-bleed". It was cropped before approval (the engine draws its own frame).
- **Layout (art/layers.json):**
  - Odette in the dining car moved right and slightly down (x 735, dy −8). Her back is now against the chair back and her feet are at or below the chair legs.
  - The chocolates moved onto the bench between her handbag and the doctor's knee ([558,446,28]), where before they floated by his arm.
- New `tools/scene_states.py` renders every scene state to a contact sheet and tries layers.json tweaks side by side. See docs/new-case-checklist.md §4.

## 2026-11-29 · Odette's dining-car pose

- The dining-car chairs are drawn side-on, facing the table. Odette's front-facing seated pose could never sit in them: her body hid the chair back and her legs hung where the chair has none. No placement fixed it.
- New job **POSE-ODE-restaurant** (2 variants, $0.142): body side-on, face turned to the viewer.
  - **v1 approved.** It is on-model, but it faced right, so it was mirrored to face the table (it contains no text, so mirroring is safe). A stray floor stroke under her seat was erased.
  - v2 had the wrong (small) hat.
- The engine uses `POSE-<ID>-restaurant` in the dining car when the file exists. Placement after the owner's check ("her bottom doesn't touch the chair"): x 697, dy −14, h 352. She moves left and up so her rear is on the seat in front of the chair back, and a bit taller so her shoes still reach the floor.
- Lesson for new places: when the furniture is drawn side-on, make a pose for that furniture (docs/new-case-checklist.md §3).

## Case 2 · La Dame du Fort (2026-11-30)
- STYLE-02 → **v3** approved: full-bleed (v1 and v2 drew a panel frame), clean flat palette, Isidore on-model (bowler, clean-shaven, green scarf), parasol-umbrella gag reads. v1: oversaturated sky; v2: frame and a notebook he wasn't asked to hold.
- Batch 2 (28 images, $1.989):
  - CHAR-KER v1 (v2's three-quarter views grew a long train). CHAR-GAS v1. CHAR-BRU v1 (v2 added a thin moustache). CHAR-MAI v1. CHAR-LOI v2 (v1 drew floor shadows). CHAR-LEB v2 (cleaner, three expressions as asked).
  - BG-plage v1: the lifeguard post's blank board is large and clear. BG-villa v1: v2 wrote the layout percentages into the picture. BG-fort v2: open sand on the left where people stand; v1 had seaweed and water across it.
  - POSE-PER-perch v1: v2's background was off-magenta, so it would key badly. POSE-TOT-standing v1. POSE-TOT-beach v1. PROP-boater v2: v1 drew a black frame. PROP-sandcastle v1: v2 had a frame and a pink, non-magenta ground.
- Portraits (7 images, $0.504): all v1 approved, but drawn waist-up rather than head-and-shoulders. Rather than regenerating, each ref is a centred square crop around the head (art/refs/PORTRAIT-*.png), so faces read at chip size. PER's ground is slightly off-magenta (228,0,207) but still keys cleanly.
- Batch 3 (26 images, $1.837):
  - Poses: KER-standing v2, KER-wet v1, GAS-standing v1, GAS-swim v1, BRU-standing v1, BRU-nohat v1 (same face as standing v1), BRU-caught v2, MAI-standing v1, LOI-standing v1, LEB-standing v2. Every rejected variant but one drew a dark floor shadow under the feet, which keys badly; BRU-caught v1 was the exception (rejected only because it reads less angry).
  - BG-plage-soir v1: v2 tinted the blank board pink. BG-plage-matin v2: unmistakable high tide, fort an island, palette consistent with the day version; v1 was washed out.
  - KEY-FIN-2 v1: v2 drew a second, closed umbrella.

## KEY-TIROIR (entry screen, 2026-11-30)
- v1 (MOCK-DESK-drawer): too many small tabs to write case names on; a modern metal drawer slide. Rejected.
- v2 (MOCK-DESK-drawer2): six big blank tabs, staggered, wooden drawer. **Approved** after cropping the thin black frame (38 px). Tab corners and angles measured into `TABS` in game/src/drawer.html (−15° front, −12° back).

## POSE-POR-light (case 1, the light red case, 2026-12-06)
- The porter used the straining lift pose for both red cases, so the light one did not look light. New pose: the same ONE red case hanging from one finger, other hand on his hip, no strain. The engine uses it for the second lift only (`basePose` in game/src/art.js) and still draws the other case on the ground.
- 2 images, $0.143. v1 **approved**: finger clearly hooked through the handle, reads effortless. v2 rejected: the case hung from his wrist while the hand pointed, confusing.

## Case 2 rebuilt: Les Perles de Madame (2026-12-06)
Story pitches first: 8 sample images ($0.578, `art/jobs-pitch.jsonl`, raw in art/generated/pitch/). PITCH-A1 v2 (the painter on the beach) became the look reference for Lucien (`art/refs/PITCH-LUC.png`).
- Round 1 (10 images, $0.711):
  - BG-terrasse v2: table fully in frame, lighthouse lamp unlit and clearly drawn; v1 cropped the table. The engine draws the lit lamp and beam at `backgrounds.terrasse.phare`.
  - BG-plage-basse v2: wide sand all the way to the fort, small lighthouse far left; v1 similar but busier.
  - BG-villa-nuit v2: same framing as the day salon, moon and stars in the window; v1 fine too.
  - CHAR-LUC v2: v1 drew a speech bubble with a word in it.
  - POSE-KER-night v1: keeps her cane, bare neck; v2 lost the cane.
- Round 2 (9 images, $0.637): POSE-LUC-standing v2, POSE-LUC-paint v1 (v2's easel ran off the right edge), POSE-LUC-canvas v2 (the back of the canvas reads as a back; v1 looked like a blank front), POSE-LUC-caught v1.
  - PORTRAIT-LUC: the generated one looked nervous and sweaty, which would point at him on the suspect buttons. Rejected; the portrait is a crop of POSE-LUC-standing (his "magnifique" gesture) instead.

- Round 3, tides and paintings (8 images, $0.558). Every scene's sea now matches its clock (high tide 21 h 00, fort an island from 19 h to 23 h; next day high 9 h 25):
  - PAINT-jour v2: a real oil painting (impressionist, realistic); sand all round the fort, lighthouse lamp unlit (checked at full size); bigger, clearer fort than v1.
  - BG-villa-mi v1: the window shows a sand strip to the fort (17 h and 7 h). BG-plage-montante v2: morning, sea coming in, a sand strip still reaches the fort (6 h 45; v1's strip was unclear). KEY-FIN-2-basse v2: sand right up to the fort (the ending is the same afternoon as the low-tide fort scene).
- Round 4 (2 images, $0.140): PAINT-nuit v1, an edit of PAINT-jour: only the sky repainted (night, moon), the sand still in daylight, lamp dark (checked at full size). v2 darkened the tide pools, which made the "wrong" look less obvious.
- Round 5, owner notes (12 images, $0.852):
  - KEY-CARTES v2: Brunel and Le Bihan at cards by candlelight, the inspector seen from behind at the balustrade, full moon, fort an island, no lighthouse in frame; v1 turned the inspector's head towards the table.
  - BG-plage-coucher v2 (edit of BG-plage-soir): sunset, high tide, fort an island, small lighthouse far left with its lamp unlit (the engine lights it at `backgrounds.plage.phareAt.coucher`); v1 darker, the lighthouse lost against the sun.
  - POSE-KER-jour2 v1: rose silk dress, cloche hat, bare neck; v2's background was dark pink, not keyable magenta.
  - POSE-LOI-soir v2: shirt, belted trousers, sandals, arms down. POSE-LOI-duty v1: whistle on his chest, mouth closed, turned to the viewer's right (towards Le Bihan); v2 grinned.
  - PROP-box-shut v2: clean navy leather box with gold fittings; v1 looked like a travel trunk.
- Round 6 (2 + 2 images, $0.278): PROP-box-empty, an edit of PROP-box-shut. v1/v2 cut the open lid at the top edge; retried with a margin. v3 kept (whole box in frame, empty satin lining).

## Case 4 — Les Treize Desserts (2026-12-10, Nano Banana Pro, state in art/batch4/)
- Round 1 (2 images, $0.143): STYLE-04 v2 kept (cleaner flat colours; v1 a little busier). Isidore holds his hat in the mistral, Garlaban behind.
- Round 2 (24 images, $1.71):
  - Sheets: CHAR-PEP v2 (hat on in every expression), CHAR-CLA v1 (headdress, thimble; v2 added glasses), CHAR-GTN v1, CHAR-MIR v1 (v2 wrote "for me?"), CHAR-TIT v2 (hat consistent).
  - Backgrounds: BG-mas v2 (full-bleed, sparse bare tree for the engine's baubles; v1 framed). BG-gare4 v2, BG-eglise4 v1 (v2 already had the baby in the manger), BG-atelier4 v2 (floor free), BG-oliviers v2. Gare/église/atelier/oliviers had a thin drawn frame, cropped off before approval.
  - POSE-TOT-winter v1, POSE-AGN-run v2 (v1 had a dust cloud).
- Round 3 (42 images, $2.84):
  - Poses: PEP standing/asleep/nokey v1 (key on the ribbon / cut ribbon and no key; nokey v2 dark-pink ground), CLA standing/sad v1, GTN standing v1, GTN-lamb v2 (v1 ground not magenta), MIR standing v1, MIR-marie v1, MIR-marie2 v2 (v1 cut at the feet), TIT lamb/nolamb v1.
  - Portraits: PEP v1, CLA v1, GTN v1, MIR v2, TIT v1.
  - BG-mas-soir v1 and BG-mas-nuit v1 (tree still bare, table without food, candles lit/out); KEY-FIN-4 v1 (the clay santon of the inspector in the crib). PROP-santon-isi is a crop of KEY-FIN-4 for the workshop close-up.
- Round 4, the desserts (2026-12-11, 7 images, $0.50): the thirteen desserts were geometric shapes; now real art, still counted by the engine. BG-table4 v2 (straight-on table top; v1 at a slant, no room for two rows of plates). PROP-desserts-a v1 and PROP-desserts-b v1, two magenta sheets cut into one layer per plate by tools/art_process.py (new kind `sheet`); the v2 sheets had black cast shadows and a loaf instead of the flat pompe; b v1 had a drawn frame and a stray caption under it, cropped off. The b-sheet plates are seen more from above: the engine draws every plate at one aspect. BG-table4-nuit: night edit of BG-table4.
- Case 4 art total: $5.19 (73 images).

## Case 3 — Le Bruit dans la cave (2026-12-10, Nano Banana Pro, state in art/batch/)
- Pitch (2 images, $0.148): PITCH3-A (the opened cellar wall) kept as STYLE-03, the darker palette reference for the underground backgrounds. PITCH3-B (the ossuary) for mood only.
- Round 1 (15 images, $1.068): CHAR-LAG, CHAR-HUB, CHAR-ROU, CHAR-LUL (the model wrote "Hep!" in one expression: harmless on a sheet), CHAR-FAB v1 all kept. BG-gare (its clock has hands: the engine paints the face over it), BG-rue, BG-salon, BG-cuisine, BG-cave (left wall left bare for the engine's racks), BG-galerie, BG-ossuaire, BG-niche-shut v1 kept. PROP-chapeau (dull magenta ground: tools/art_process.py now snaps a dull magenta to #FF00FF before keying), PROP-charrette v1 kept.
- Round 2 (16 images, $1.129): all 8 poses v1 kept (POSE-KER-lantern also had a dull magenta ground). BG-niche-open, BG-galerie-grille, BG-rue-matin edits v1 kept. PORTRAIT-HUB, PORTRAIT-FAB kept; LAG and ROU came out full-figure (useless as portraits).
- Round 3 (3 images, $0.142): PORTRAIT-LAG, PORTRAIT-ROU re-done as tight close-ups (prompt now says the head fills 75%). PORTRAIT-LUL was refused by the image filter (PROHIBITED_CONTENT, a child): round 2's version kept (rain streaks on the ground key out).
- Round 4 (1 image, $0.071): POSE-KER-paris (navy hat and coat instead of the summer straw hat) kept.
- Case 3 art total: $2.56 (37 images).
- Round 5, owner notes (15 images, $1.05): the catacomb sets made more haunting as edits of the first versions (same framing, so character placement still fits; the first versions kept locally as art/refs/*-v1.png): BG-ossuaire and BG-niche-shut v1 kept (heaped bones, skulls on the arch, cobwebs, a cold mist); BG-niche-open re-made as an edit of the NEW shut picture so the two match, v1 kept. Real art for props the engine used to draw as shapes, all v1 kept: PROP-bougies (one sheet cut into three candles; the engine cuts each to its exact length), PROP-bouteille, PROP-planche, PROP-montant (the rack is built from these, so shelf and bottle counts stay the engine's), PROP-livre, PROP-livre-ouvert, PROP-carte (blank: the engine writes the text), CU-table-dessus and CU-table-face (close-up backdrops; the eye-level table top sits at 66% height, not the 80% asked). PROP-chapeau-dedans v1 was flat and abstract (straight down); re-rolled as a three-quarter view, v3 kept (flat blank label facing the viewer, the engine writes the name on it).
- Case 3 art total: $3.61 (52 images).
- Round 6, the plot rework (2026-12-16, 12 images, $0.772; jobs in tools/art_jobs3.py §8):
  - POSE-LAG-nopencil v1 (edit of POSE-LAG-standing flattened on magenta): the model left a short pencil stub poking out of the bun; it sat on the magenta only, so it was painted out with flat magenta by hand (kept as `_v3`). v2 was refused by the image filter (PROHIBITED_CONTENT).
  - PORTRAIT-LAG-nopencil v1 (v2 identical). POSE-LAG-candle v1 (green candle in Hubert's brass candlestick, no pencil, dusty hem; v2 similar, stiffer).
  - BG-niche-vin v2 (edit of BG-niche-open: the cell is now a wine store, crates and bottles in straw, a lamp on a crate; v1 showed fewer bottles). Both lit the lamp although "unlit" was asked: the script says nothing about lighting it.
  - PROP-crayon v2 (v1 had a drawn frame round the picture). PROP-cartes v1 (five red backs, clean magenta; v2 dull ground).
- Case 3 art total: $4.38 (64 images).
- Round 7, the ending (2026-12-16, 3 images, $0.227): KEY-FIN-3, the dinner in the dining room of the Paris house (place `fin3`). v2 kept: the inspector in front, bowler and green scarf, napkin in his collar, sipping the husband's wine with his eyes closed, coq au vin on his plate; the whole cast round the table (Madame with the dusty bottle, blank label). v1 lost the green scarf; v3 drew Madame as a young brunette and wrote on the bottle's label.
- Case 3 art total: $4.60 (67 images).
- Round 8, owner note (2026-12-16, 4 images, $0.290): the inspector must sit at the SAME table as everyone (v2 had him at a small table of his own). Two edits of v2 (`KEY-FIN-3-onetable`) kept a separate table on the left; two fresh runs with the prompt now asking for one single table: v4 again drew a little table in front, v5 kept: one long table, the inspector at its near end (glass raised, eyes closed, coq au vin), Madame standing beside him with the dusty bottle, the whole cast round the same cloth. It replaces v2 as art/refs/KEY-FIN-3.png. Tap zones re-placed (`backgrounds.fin3.hotspots`).
- Case 3 art total: $4.89 (71 images).
- Round 9, owner notes (2026-12-17, 2 images, $0.142): the iron pipe of the cellar and the gallery was a flat grey bar drawn by the engine. PROP-tuyau (tools/art_jobs3.py §10): one upright cast-iron pipe cut by the top edge, two bolted joints, a wall bracket, a floor plate. v1 kept (rust streaks and drips, reads old); v2 cleaner, equally usable. The engine stands it in its floor plate at the foot of `backgrounds.<place>.pipe` (`props.tuyau.axis` = the pipe's axis across the cut-out); the gallery's pipe moved onto the right wall so its plate stands on the floor. Same round, no new art: the five things on the salon table now stand on the cloth's top (`backgrounds.salon.tableSpots`, contact shadows) instead of on its front drape.
- Case 3 art total: $5.03 (73 images).

## « Qui est Ménard ? » page picture (2026-12-19)
Three ideas for the top of game/dist/who.html, two takes each (art/jobs-who.jsonl, refs KEY-TIROIR + CHAR-ISI; $0.442, 6 images). His office with a shelf of souvenirs from the cases, and a few from future ones (Senegal pirogue, Guiana morpho, Québec snowshoes), plus a Don Quixote statuette for Borges's Pierre Menard. Sheet of the best of each: art/generated/KEY-QUI-SHEET.jpg. **Owner approved A v1** (2026-12-19): art/refs/KEY-QUI.png (+ WebP twin) → art/final/key/qui.webp. The page shows it as a banner, cropped to 3:1 on wide screens and 2:1 on phones (CSS `object-position` in game/src/who.html), so the top shelf and the snowshoes are partly cut on wide screens.
- **A v1 (provisional pick):** every object present and readable, the knight on his horse, the pirogue long and painted, the snowshoes on the floor; he sits facing the visitor. Small flaw: a second umbrella on the coat stand. A v2: trousers and shoes brown (off-model), the knight on foot, the pirogue became a sailing boat.
- **B v1:** strongest composition (centred, night Seine through the window, fingertips together), but two ginger jars and two hourglasses, and the knight on foot. B v2: two devil masks, a light cone from the lamp.
- **C v2:** the brightest; he holds the mask, the knight is on his horse. Second umbrella on the coat stand. C v1: sun rays drawn as soft light (off style), and a mask with bared teeth that reads less Caribbean.
- Every devil mask is a generic red devil with a goatee, not a Martinican carnival devil (cow horns, mirrors): fine as a souvenir, an edit can fix it on the chosen picture.
- Dignity: no person but the inspector; the objects are drawn as craft objects, with no cliché.

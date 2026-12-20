# Art bible

## Style in one sentence
European clear-line comic style ("ligne claire"), 1930s: **uniform black outlines of constant weight, flat colours, no hatching, no gradients**, simplified characters against realistic, well-researched backgrounds.

> Never write "Hergé" or "Tintin" in prompts or marketing. Describe the style.

## Rules
1. **Line:** one constant line weight, pure black, closed shapes. No sketchy lines, no cross-hatching, no feathering.
2. **Colour:** flat fills. At most one flat shadow tone per surface. No airbrush, no texture, no gradients, no lens effects.
3. **Characters:** simplified, readable faces (dot or small round eyes, expressive brows). Recognisable by silhouette alone.
4. **Backgrounds:** realistic and documented: 1934 Belgian State Railways carriage (varnished wood panels, green velvet bench, brass luggage rack, art-deco lamps), Ostend station and ferry, Brussels-Midi.
5. **Colour script:** outside = rainy grey-blue; inside = warm varnished wood and bottle-green velvet. **Red is reserved for the two suitcases.** Clue colours (blue, white, yellow wool; Odette's green hat) must be unmistakable at phone size.
6. **Readability:** every clue object must read at 375 px width. Things the player counts never overlap.
7. **Composition:** eye-level, stage-like framing (the player sits opposite the bench). Leave clear space above heads for speech bubbles.
8. **Text:** no text baked into images except signage (OSTENDE · OOSTENDE, BRUGGE · BRUGES, BRUXELLES-MIDI). Telegram, ticket, label and all dialogue are rendered by the engine so accents (É, Ê) are always correct.
9. **Dignity (every case, and above all the faraway ones, from case 5 on):** the clear-line tradition has its own history of colonial caricature, and this series refuses it. Every face gets the **same degree of simplification as the inspector's**: natural, individual features and proportions, researched period clothing, no exaggerated lips, noses or eyes, no exotic cliché, nobody drawn as a "type". Local people are the experts of their own place. Every prompt carries this rule (`DIGNITY` in `tools/art_jobs5.py`), and every image is reviewed against it; one failure means the image is rejected, however good the rest is.
   - **Describe, never just name, what a costume is.** The word "headwrap" makes the model draw a bow-knotted rag with two floppy "ears": the mammy silhouette. A Martinican woman's head-tie is a *tête en madras*: a stiff, starched madras scarf wrapped smoothly round the head, its folded ends standing up as two or three neat pointed tips on top, to one side, often pinned with a small gold brooch; never a bow knot at the front. A child wears a madras headband tied with a small flat knot at the side.
   - **No servant shorthand** on a local woman unless the script makes her a servant: no white bib apron, no mop cap, no tray.
   - **Children's faces** follow the adults' rules: natural almond eyes with lids (never round white-ringed "saucer" eyes), a natural smile (never a gaping grin with the tongue showing). A missing milk tooth is a small detail, not the joke.
   - **Comedy comes from the situation**, never from a body: a man in a wedding dress is funny; a fur-pelt arm is not.
   - **Mouths and eyes:** an open smile always has drawn lips (and tooth lines if the teeth show). Dot eyes with an unlined white crescent grin are never acceptable on a Black or brown-skinned face: that pair is the minstrel signal, even when each part alone is house style. Give local characters lidded eyes, as Siméon has.
   - **One cut-out repeated is a crowd of clones:** use few copies, mirror them, vary their size, and mix in other figures.
   - **Check at the size the player sees.** A face that passes at 2K can read as a caricature at 1000 px; review the rendered scenes (`tools/scene_states.py`), not only the masters.
   - **Review with fresh eyes.** Case 5's first round passed my own review and failed an independent one (2026-12-17: Rosette's front-facing grin, Man Lucie's head-tie, an apron in the last picture). Have every new cast reviewed against this rule by someone (or an agent) who did not approve it.

## Production approach: layers, not finished panels
Generate and approve **separately**:
- **Backgrounds** (empty rooms, no people): quai Ostende, compartiment (curtain open), compartiment (curtain closed), wagon-restaurant, quai Bruxelles.
- **Characters** on a flat **magenta (#FF00FF)** background, full figure, in the poses we need (seated / standing, key expressions). `tools/art_process.py` keys out the magenta to transparent WebP. (Magenta rather than white: white keying would erase white hair, white wool and Toto's shirt.)
- **Props** individually (suitcases, balls of wool, telegram paper, etc.).

The engine composes them, so counts, positions and states (asleep, curtain, open suitcase) stay under code control and match the puzzle. Full illustrated panels are only for marketing: cover, key art, store screenshots.

## Asset list — Case 1
**Style anchor:** 1 image (the compartment with Isidore) that defines line, palette and finish; attach it to every prompt.
**Model sheets (7):** Isidore, Bastin, Odette, Moreau, Germaine, Toto, conductor (+ porter and Jules: simpler sheets).
**Poses:**
| Character | Poses |
|---|---|
| Isidore | standing with open umbrella · seated · pointing with umbrella · counting on fingers · writing in notebook · holding the diamond |
| Bastin | standing · seated awake · seated asleep · hand on forehead · pointing in anger · holding hollow book |
| Odette | standing laughing · seated · seated singing · shocked |
| Moreau | seated with newspaper · giving a pill · standing in corridor smoking |
| Germaine | seated knitting (sweet) · seated knitting (cold smile) · held by the conductor (epilogue) |
| Toto | seated drawing · seated asleep · holding up a ball of wool |
| Conductor | standing with whistle · holding Germaine's arm |
| Porter | lifting heavy suitcase (strain) · lifting light suitcase with one finger |
| Jules | running, smiling · frozen, shocked |

**Backgrounds (5)** as listed above.
**Props:** red suitcase (closed / open with pink dress and green hat / open with books and pipe), black doctor's bag, brown suitcase with label, purple knitting bag, wicker basket, balls of wool (blue, white, yellow), folded paper, Toto's drawing (crayon train), hollow book (empty / with diamond), blue diamond, aspirin box, chocolate box, newspaper, pocket watch, umbrella.
**Marketing:** album-style cover *La Valise rouge*.

## Review checklist (used by Claude on every generation)
- [ ] Clear-line: constant outline weight, flat colour, no hatching or gradients
- [ ] Matches the character's **locked visual spec** (docs/characters.md): every listed item present, nothing extra
- [ ] Silhouette readable; face reads at thumbnail size
- [ ] Palette rule respected (red only on suitcases)
- [ ] Period-correct (1934): no modern objects, clothes or signage
- [ ] Not derivative: does not resemble any existing comic character
- [ ] Dignity (rule 9): same simplification as the inspector's face, no caricature of any kind
- [ ] Usable as a layer: plain background, full figure, nothing cropped, no stray text

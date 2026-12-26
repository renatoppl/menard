# New case checklist

What to do, in order, when we make a new case (or a big revision of one). Every item here is something we had to fix by hand in case 1, so it should be done from the start next time.

Claude: read this together with `CLAUDE.md` before starting a new case. Tick the items in the session's task list, not in this file.

---

## 0 · Working with the owner

- [ ] **No spoilers.** The owner plays every build blind, as a learner. When a puzzle, clue, plant or deduction changes, say only *that* it was fixed. The details stay in `script/*`. This applies to chat, the README, `docs/review-*` and the roadmap.
- [ ] **Money.** Images, voices and music cost credits.
  - Before every `submit`, state the number of items and the estimated cost.
  - After `download`, report the real cost and the running total (`art/batch/spend.csv`).
  - Keep batches small (default `--limit 5`; usually 2 variants per job).
  - Stay inside the budget the owner gave and ask before going over.
- [ ] **Secrets.** Never read `.env`, and never print or log an API key. The tools read the key themselves.
- [ ] Commit only when the owner asks, and push only when the owner writes the word PUSH: a commit stays local, a push publishes the site. Leave out files from other sessions or threads that you didn't make.

## 1 · Script (`script/caseN.json`)

- [ ] **One source of truth.** Every line, clue, deduction, render state, time and music cue lives in the case JSON. The `.md`, `lines.csv` and `vocab.md` files are generated.
- [ ] **Permanent line IDs** (`S02-GER-03`). Audio files are named after them. Append new IDs; never renumber.
- [ ] **A1 budget.**
  - Short present-tense sentences, high-frequency words and cognates.
  - After every script change, run the build and read `script/vocab.md`.
- [ ] **Fair play.** Every clue is planted earlier in a harmless context.
  - Isidore counts, asks and raises an eyebrow; he never gives the answer.
  - The player recognizes, chooses and connects, and never types unseen French.
- [ ] **Clue-critical facts are drawn by the engine, never baked into art.** This covers counts (cases, balls of wool), text (telegrams, tickets, labels, station names), accents and clock times.
- [ ] **Gendered lines** use `{prêt}` / `{anglais}`, and their audio has `.m` / `.f` variants.
- [ ] **The player always knows where, when and why.** (Owner note on case 7, 2026-12-25.)
  - When the characters go somewhere, or go back to a place they have already seen, one line says so and says why, before they leave and again on arrival.
  - A case that lasts several days has a `day` on every scene: the title card shows « Samedi · 12h30 ».
  - Test it: give only the text of the opening to a reader who knows nothing, and ask where everyone is and why.
- [ ] **A brisk opening.** Every scene before the crime must carry the story. A grammar lesson never gets a scene of its own: it rides on something the story needs. Cut a line that repeats a fact the player will read again in the investigation.
- [ ] **The last scene: Ménard eats.** Every case ends with the inspector eating or drinking the local speciality (frites, a crêpe, the great wine, the thirteen desserts, accras), in a last painted picture.
- [ ] **Edit JSON as text.** `script/case1.json` has a hand-made compact layout. Re-dumping it with `json.dumps` rewrites thousands of lines. Insert lines as text and parse the result to check it.

## 2 · English glosses (`script/gloss.json`)

- [ ] **Words.** The build warns about every on-screen word without English. Fix every warning; a gloss is one short English meaning.
- [ ] **Expressions.** Add a multi-word expression whenever the single words would mislead a learner.
  - Examples: *s'il vous plaît*, *j'ai mal à la tête*, *il y a*, *ce n'est pas*, times like *dix heures moins dix*, and anything idiomatic.
  - An expression is one tap target: the player hears it whole and sees its English.
  - Matching is longest first and never crosses punctuation.
- [ ] **Per-line overrides.** When a word means something else in one line, add it under `"lines": {"<line-id>": {"word": "meaning"}}`.
- [ ] **Expression audio.** Every expression gets an audio ID `E-<slug>`. These are listed in `lines.csv` under "EXPRESSIONS" and need voice files like any other line.

## 3 · Art prompts (`tools/art_jobs.py` → `art/jobs.jsonl`)

Edit prompts in `tools/art_jobs.py`, never in the generated `.md`. Character specs are locked in `docs/characters.md`.

- [ ] **Style.** Describe it as "European clear-line comic style". Never name the artist or the series in prompts, code or marketing.
- [ ] **Backgrounds.**
  - Attach the style anchor first and the layout guide second (`tools/render_layouts.py`).
  - Spell out the exact geometry as percentages of the image (`BG_GEOM`): window, bench, door and rack positions.
  - Leave signs blank and clocks without hands; the engine writes the text and draws the hands.
- [ ] **Background variants** (curtain closed, a station outside) are *edits* of the approved image (`edit_of`), so everything else stays pixel-identical. The variant is a clue: it must be unmistakable.
- [ ] **Cut-outs.**
  - Use a flat magenta (#FF00FF) background, and no magenta on the subject.
  - Leave a generous margin, with nothing touching the edges.
  - Add "no red except the red suitcases" (red is reserved for clue objects).
- [ ] **Props** take **no reference image.** An attached room or cut-out bleeds into the magenta as a blurred ghost behind small objects.
- [ ] **Seated poses** sit on an *invisible* bench, face the viewer, and have feet on an invisible floor.
  - A small child's legs dangle.
  - Draw no furniture, floor line or loose objects unless the pose names them (the `LOOSE` rule).
- [ ] **Match the pose to the furniture.** A front-facing seated pose only works on a bench seen from the front. If a chair is drawn side-on (as in the dining car), make a pose for it: body side-on, facing the same way as the chair, face turned to the viewer. Name it `POSE-<ID>-<place>`; the engine uses it in that place when the file exists (dining car only, so far: extend `basePose()` in `game/src/art.js` for other places). Mirroring an approved pose is fine when it contains no text.
- [ ] **Anything a character holds goes into the pose art.** An engine-drawn object in front of open hands never reads as carried; this was the porter's suitcase in case 1.
  - Attach the object's approved image as an extra ref (`POSE_EXTRA_REFS`).
  - Say *exactly how many* the character holds, and let the engine draw the rest.
- [ ] **Watch the usual failures:** text or letters the model adds, a missing hat (Isidore always wears his bowler), a moustache on the clean-shaven inspector, extra copies of a counted object, and hands with extra fingers.
- [ ] **Review loop.**
  - `prepare` → `submit` (after stating the cost) → `status --wait` → `download` to `art/generated/`.
  - Look at every image.
  - Copy the approved one to `art/refs/<ID>.png`.
  - Log the verdict and the reason in `art/prompts/review-log.md`.
  - Run `tools/art_process.py`, then `tools/build.py`.

## 4 · Placement pass (after any new art: do this every time)

Run:

```bash
python3 tools/build.py && .venv/bin/python tools/scene_states.py
```

Then open `tools/shots/states/SHEET.jpg`. It has one tile for every distinct state the game shows, including every `set` step. Check every tile against this list:

- [ ] **Seated characters.**
  - Hips on the seat and back against the backrest.
  - Feet at or below the chair-leg bottoms; feet above them look like floating.
  - A child's feet dangle above the floor (`characters.<place>.dy`).
  - Tune each character with `x` and `dy` until they sit *in* the chair, not in front of it.
- [ ] **Props on the floor.** The prop's bottom is on the floor line, not at the front edge of the bench.
- [ ] **Props on the bench.** The bottom is on the seat cushion, in a free gap between people, not on someone's arm or knee.
- [ ] **Containers.** Contents sit *inside*: the basket's front rim is drawn over the balls of wool. Counts must still be easy to read.
- [ ] **Held objects.** Each one is in the character's hands (see §3). If it isn't, fix the art, not the coordinates.
- [ ] **Signs behind window bars.** The bar hides part of the name (`backgrounds.<place>.occlude`), and the name stays readable.
- [ ] **Text on a board follows the board's perspective.** Every engine-drawn text laid on a painted surface (chalkboards, signs, labels) must sit inside that surface and lean, tilt and shrink with it. Measure the surface's four corners in scene units and map the text onto them: an affine fit for a nearly flat sign (case 4 `signQuad`), one affine matrix per line for a board seen at an angle (case 5 `boardQuad`, `boardQuadSVG` in game/src/art5.js). The shared helper is `ART_LIB.quadText` (cases 2 and 7): use it even when the tilt looks small, the owner sees it. Check it zoomed in, in every scene where the surface appears.
- [ ] **Tap targets on real art.** Use invisible hot rectangles, never a drawn square over the art (this was the doctor's newspaper). Every tappable word still works.
- [ ] **Clue variants.** Check every curtain, station, asleep and open-case variant in its exact form.
- [ ] **Scale.** People in the same place keep consistent relative heights (`docs/characters.md` line-up), and props are sized to the people.

Tuning: try several numbers side by side, then copy the winner into `art/layers.json`. Numbers live in `art/layers.json`, never in code. For example:

```bash
.venv/bin/python tools/scene_states.py --tune S05 --crop 560,200,860,560 "" "CH.restaurant.x.ODE=735" "CH.restaurant.x.ODE=735; CH.restaurant.dy.ODE=-8"
```

## 5 · Audio

- [ ] Every row of `script/lines.csv` needs a voice: story lines, `W-`, `E-`, `TAP-`, `CLUE-`, `DED-`, `TIME-` and question options.
- [ ] After any script or gloss change, re-run the build and generate only the new or changed IDs.
- [ ] Voices are pinned to French. Run the transcription check after a voice batch.
- [ ] Music and ambience: one cue per place (`PLACE_CUES`), or `"music"` on a scene. They are ducked under the voices.

## 5b · Entry screen

- [ ] Add the case to `CASES` in `tools/build.py` (`html`: `game/dist/caseN.html`), in play order. The drawer (`game/dist/index.html`) gets a folder for it automatically, with `meta.title` and `meta.level`.
- [ ] Give the case its own `meta.saveKey`.
- [ ] The drawer art has 8 folder tabs (`TABS` in `game/src/drawer.html`). A 9th case needs new art or a second drawer.
- [ ] Check `tools/shots/00-drawer.png` after the play-through: the title must sit on its tab, along the tab's slant.

## 6 · Before handing a build to the owner

- [ ] `python3 tools/build.py`: no gloss or vocabulary warnings.
- [ ] `.venv/bin/python tools/playtest.py` prints `PLAYTEST OK` with no JS errors.
- [ ] `tests/test_cases.py` passes: every clue can be found, every reaction can be shown, and no set hidden from the notebook is needed at the gathering.
- [ ] **The notebook alone leads to the end.** Following only its 🔎 buttons finds every clue. A clue that comes from showing one object to one person must never be a guess.
- [ ] `.venv/bin/python -m pytest -q tests` passes.
- [ ] Placement pass (§4) done on the final art.
- [ ] Update `CLAUDE.md` (status, new keys or tools) and the README. Then tell the owner what changed, **without spoilers**.

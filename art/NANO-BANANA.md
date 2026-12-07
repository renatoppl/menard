# Brief for the image model (Nano Banana Pro)

> Images are now generated with `tools/batch_images.py` (see `BATCH-IMAGES.md`), which sends these same rules and prompts from `art/jobs.jsonl`. The sections below still apply to every image.

You are the illustrator for **Les Enquêtes de l'inspecteur Ménard**, a French-learning detective game. Case 1, *La Valise rouge*, takes place on a train from Ostend to Brussels in **1934**, in pouring rain. You make the images; Claude Code reviews them and wires them into the game.

**Your job list, with full prompts, is in [`NANO-BANANA-JOBS.md`](NANO-BANANA-JOBS.md).** Work through it in order. The user sends you batches from [`NANO-BANANA-SESSION.md`](NANO-BANANA-SESSION.md). Write only to `art/generated/`. This page has the rules that apply to every job.

## Read first
- [`docs/art-bible.md`](../docs/art-bible.md): the style, colour script and readability rules.
- [`docs/characters.md`](../docs/characters.md): who each character is. Their **visual specs are locked**: every listed item must be present, and nothing should be added.

## The look in one line
A European clear-line comic album from the 1930s ("ligne claire"): **uniform black outlines, flat colours, no hatching, no gradients**. Characters are simplified and expressive; backgrounds are realistic and well researched. Don't imitate or name any existing comic, artist or character.

## Hard rules (the puzzle depends on them)
1. **Red belongs to the two red suitcases only.** No red clothes, hats, lips or props.
2. **No text in images.** The game writes all text itself: signs, the telegram, the ticket, the luggage label and every accent (the Ê in PRÊTE is a clue). Station signs stay **blank**, and clocks have **no hands**.
3. **Never bake in a count.** Balls of wool, suitcases and people are separate layers, and the game decides how many appear.
4. **Backgrounds are empty**, with no people and no luggage. Keep the composition of the attached `art/layout/BG-*.png` guide, because the game's tap zones are placed on it.
5. **Cut-outs** (poses, portraits, props) go on a **flat magenta background, #FF00FF**, filling the whole frame: no floor, no shadow, no gradient. Never use magenta or hot pink on the subject itself. The pipeline removes the magenta automatically.
6. **Consistency beats novelty.** Always attach `art/refs/STYLE-01.png`, plus the character's approved model sheet for poses and portraits. When possible, keep one chat per character and use edits ("same image, change only…") rather than regenerating.
7. Show the **whole figure**, uncropped, with a margin, facing the viewer at eye level. Seated poses sit on an *invisible* bench; the game supplies the bench.

## Files
| Folder | What goes there | Who writes it |
|---|---|---|
| `art/generated/<JOB-ID>_v<n>.png` | every raw result (2–4 variants per job). Never overwrite; bump `v`. | you |
| `art/refs/<JOB-ID>.png` | the **approved** version, which becomes a reference for later jobs | the user, after Claude's review |
| `art/final/…` | game-ready layers (keyed, trimmed .webp) | `tools/art_process.py` |
| `art/layout/` | composition guides and the cast line-up (read-only) | `tools/render_layouts.py` |

## Review loop
1. Generate a job into `art/generated/`.
2. Claude reviews it against the art bible and the locked spec, logs the verdict in `art/prompts/review-log.md`, and replies with one of:
   - ✅ **approve**: copy it to `art/refs/<JOB-ID>.png`
   - ✏️ **edit**: a one-line instruction to send in the same chat
   - 🔁 **regenerate**: a revised prompt
3. Once approved, it reaches the game with:
   ```
   python3 tools/art_process.py && python3 tools/build.py
   ```
   Any layer that's missing keeps its placeholder drawing, so art can land one piece at a time.

## Order
`STYLE-01` → `CHAR-ISI` → `BG-compartiment` (+ 3 edit variants) → `POSE-ISI-seated` → other `CHAR-*` → their `POSE-*` → `PROP-*` → `PORTRAIT-*` → platforms and dining car → `KEY-COVER`.
The compartment and its six seated passengers fill most of the game, so they come first.

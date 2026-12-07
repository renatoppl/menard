# Image workflow — Nano Banana Pro ⇄ Claude

## The loop
1. **You** copy a prompt (by ID) into Nano Banana Pro, **attach the listed reference images**, and generate 2–4 variants.
2. **You** save them as `art/generated/<ID>_v<n>.png` (or paste them into the chat with Claude).
3. **Claude** reviews each image against `docs/art-bible.md` (checklist) and the character's locked spec in `docs/characters.md`, then answers with one of:
   - ✅ **Approve** → you save it as `art/refs/<ID>.png`. It becomes a reference for later prompts.
   - ✏️ **Edit**: a short follow-up instruction to send *in the same Nano Banana chat* (conversational edits keep the image; prefer them to regenerating).
   - 🔁 **Regenerate** with a revised prompt.
4. Claude logs the decision in `art/prompts/review-log.md`.

## Order (each step's output becomes the next step's reference)
1. `STYLE-01` style anchor → **lock the look first**
2. `CHAR-ISI` Isidore model sheet → then his poses
3. `CHAR-GER`, `CHAR-BAS`, `CHAR-ODE`, `CHAR-MOR`, `CHAR-TOT`, `CHAR-CON` (+ `CHAR-POR`, `CHAR-JUL`)
4. Backgrounds `BG-*`
5. Poses `POSE-*`, props `PROP-*`
6. Key art `KEY-COVER` last, using all approved refs

## Settings
- Backgrounds and key panels: **16:9**. Model sheets: **16:9** or **3:2**. Single poses and props: **1:1** or **3:4**.
- Always attach `art/refs/STYLE-01.png` once it exists. Attach the character's model sheet for every pose.
- Characters and props are generated on **pure white** and cut out later (background removal) to transparent PNG.
- Keep the same Nano Banana chat per character when possible; it holds consistency better across edits.

## Files
- `style.md` — the STYLE and NEGATIVE blocks pasted into every prompt
- `00-style-anchor.md` — STYLE-01
- `characters.md` — model sheets CHAR-*
- `poses.md` — POSE-*
- `backgrounds.md` — BG-*
- `props.md` — PROP-*
- `key-art.md` — KEY-COVER
- `review-log.md` — decisions

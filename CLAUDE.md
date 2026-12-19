# CLAUDE.md — Les Enquêtes de l'inspecteur Ménard

Context for Claude Code sessions on this project. Read this first. Starting a new case (or reworking art)? Follow `docs/new-case-checklist.md`.

## What this is
A French-learning **detective game** built on comprehensible input (CI). The player starts with zero French; every word on screen and in the audio is French; the player must *understand* the French to solve real mysteries. Art is European clear-line comic style ("ligne claire"). Case 1 (*La Valise rouge*, level A1, a Belgian train) and case 2 (*Les Perles de Madame*, A1, Saint-Malo in summer) are playable prototypes, each with its own HTML entry point.

Owner: the user (a French learner, ~A1/A2 themselves, and the designer). They test every build as a real learner.

## Non-negotiables (design rules)
1. **No English during play.** English exists only behind the "EN" toggle (tap a word → the English of that word or expression only, never a whole line) and in the docs.
2. **Recognize, choose, connect — never produce unseen French.** Deductions use word tiles; the player never types French they haven't heard.
3. **Every clue is planted earlier in a harmless context** (e.g. *prêt/prête* at ticket check before the telegram). Fair play is mandatory.
4. **Isidore never gives the answer.** He counts, asks, raises an eyebrow. The player deduces.
5. **Clue-critical facts live in code, not in images.** Counts (suitcases, balls of wool), text (telegram, ticket, label) and accents (the Ê in PRÊTE) are rendered by the engine so art can never contradict the puzzle.
6. **Don't name Hergé or Tintin** in prompts, code, store text or marketing. Describe the style: "European clear-line comic style".
7. **A1 language budget**: short sentences, present tense, high-frequency words, cognates. Check `script/vocab.md` after every script change.
8. **No spoilers for the owner.** The owner playtests as a real learner. When changing puzzles, clues, deductions or plants, don't describe the change in chat or in docs they read (README, docs/review-*, roadmap). Say only *that* something was fixed. The script files (`script/*`) hold the details.

## Layout
```
script/case1.json      ← SINGLE SOURCE OF TRUTH for case 1 (all lines, IDs, clues, deductions, music cues, times)
script/case2.json      ← same for case 2 (IDs prefixed C2-, deduction items M1a…; + gloss2.json, lines2.csv, vocab2.md, perles-de-madame.md; the first draft, La Dame du Fort, is in script/archive/)
script/valise-rouge.md ← generated readable script (FR + EN + directions)
script/lines.csv       ← generated line sheet: every utterance with a stable audio ID + recorded/todo status
script/vocab.md        ← generated vocabulary audit
script/gloss.json      ← English per word + multi-word expressions for EN mode (build warns on any untranslated word)
game/src/              ← drawer.html (entry screen: the drawer of case folders), who.html (« Qui est Ménard ? »: who he is + how to play, FR and EN side by side, one at a time on phones; linked from the drawer), template.html, style.css, art.js (case 1 scenes + shared helpers), art2.js (case 2 scenes), engine.js (every case)
game/dist/             ← generated: index.html (entry screen, the drawer), who.html, case1.html, case2.html + shared assets/ (art + audio copied in by the build). Not in git: GitHub Actions rebuilds it on push.
tools/build.py         ← builds all generated files, embeds the art/audio manifests
tools/playtest.py      ← headless full play-through (Playwright + your Chrome), screenshots in tools/shots/
tools/scene_states.py  ← every distinct scene state → tools/shots/states/SHEET.jpg (placement pass); --tune tries layers.json tweaks side by side
tools/art_jobs.py      ← generates art/NANO-BANANA-JOBS.md (every image prompt) + art/jobs.jsonl (same jobs, machine-readable)
tools/art_jobs2.py     ← case 2 jobs → art/NANO-BANANA-JOBS-2.md + art/jobs2.jsonl (batch_images.py --input art/jobs2.jsonl)
tools/batch_images.py  ← Nano Banana Pro via Gemini Batch API: prepare → submit → status → download (art/BATCH-IMAGES.md)
tools/render_layouts.py← art/layout/*.png composition guides from the placeholder scenes
tools/art_process.py   ← art/refs/<ID>.png (approved) → art/final/*.webp (magenta keyed, trimmed)
tools/voices.py        ← Gemini TTS → audio/voice/<line-id>.m4a (+ .slow)
tools/music.py         ← Lyria → audio/music/<cue>.mp3
tools/sfx.py           ← synthesizes the train one-shots → audio/sfx/depart|arrive.m4a (free, stdlib only)
tools/amb.py           ← synthesizes the case 2 ambience loops → audio/amb/mer|pluie.m4a (free, stdlib only)
docs/                  ← design, characters, art bible, voice casting, roadmap, review
art/NANO-BANANA.md     ← brief for the image model (rules, naming, review loop)
art/layers.json        ← art integration spec: asset IDs → files, placements, hotspots, sign/clock positions
art/refs/              ← APPROVED images (references + inputs to art_process). Git keeps STYLE-*, CHAR-*, KEY-TIROIR as PNG and every other master as a WebP twin (cut-outs keyed to transparency, quality 95; the full-size PNGs stay local). art_process and batch_images use the WebP when the PNG is absent
art/generated/         ← raw generations awaiting review (git-ignored)
art/final/             ← game-ready layers (.webp)
audio/cast.json        ← voices + per-line acting for Gemini TTS
audio/music-cues.json  ← Lyria prompts per music cue, ambience/SFX prompts
audio/voice|music|amb|sfx/ ← game audio (any file present is used; missing → browser TTS / silence)
```

## Commands
- Setup once: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`
- Build: `python3 tools/build.py` (every case; `python3 tools/build.py 2` for one). It warns if two cases use one audio ID for different French.
- Test: `.venv/bin/python tools/playtest.py` and `--case 2` (each must print `PLAYTEST OK`; fix any JS error it reports) · `--phone` (also with `--case 2`) replays it on a phone held sideways and fails if anything needs scrolling · `.venv/bin/python -m pytest -q tests` (batch tool, mocked)
- Case 2 audio: `python3 tools/game_audio_csv.py --case 2` → audio/voices2.csv, music2.csv (then the batch tools with `--input`); placement: `tools/scene_states.py --case script/case2.json` → tools/shots/states2/
- Publish: push `main` to GitHub (`renatoppl/menard`, public; pushes use the repo's deploy key `~/.ssh/menard_deploy` via `core.sshCommand`) → `.github/workflows/pages.yml` runs `tools/build.py` and publishes `game/dist` to https://renatoppl.github.io/menard/. Push only `main`, never `archive-before-github` (it holds the full 480 MB history).
- Play: open `game/dist/index.html` (the drawer; each folder opens `caseN.html`) in Chrome or Safari (browser TTS needs a French system voice until audio exists).
- Art: `python3 tools/art_jobs.py` (prompts) · `.venv/bin/python tools/batch_images.py prepare|submit|status|download` (generate into art/generated/; costs credits: keep batches small, check the printed estimate) · `.venv/bin/python tools/render_layouts.py` (guides) · `.venv/bin/python tools/art_process.py && python3 tools/build.py` (after approving art) · `.venv/bin/python tools/scene_states.py` (placement pass: check SHEET.jpg after any new art)
- Audio: `GEMINI_API_KEY=… .venv/bin/python tools/voices.py --sample` / `tools/music.py` (see audio/VOICES-AND-MUSIC.md)

## Data model (script/case1.json)
- `scenes[]` → `steps[]` with `t` = `line` | `q` (question: `opts`, `ans` or `any`+`replies`, `wrong`) | `look` (freeze-frame) | `set` (change scene render state).
- Render state keys: `place` (`quai_ostende`, `compartiment`, `restaurant`, `quai_bruxelles`, `fin` = the last picture, KEY-FIN), `who[]`, `asleep[]`, `curtain`, `pelotes`, `paper` (`none|floor|toto`), `cases` (`rack|open1|open2`), `chocolates`, `station`, `umbrella`, `porterLift`, `diamond`, `time`.
- `investigation`: `people[ID].{ou,quoi,qui}` answers (optional `clue`), `objects[]` close-ups, `show["CLUE:PERSON"]` reactions (`show.default` = the reply when none is written; each witness has their own take `<id>-<WHO>`, listed by build.py, and the engine falls back to `<id>`).
- `clues{}`, `deductions[]` (fill-the-blank sets, all visible in the notebook from the start; an item whose `hint` clue isn't found yet shows 🔎; `requires` = the clues that make a set complete; `hint` = clue ID or `SOUVENIR:<sceneId>`), `reunion`, `finale[]`, `ui{}`.
- Line IDs (`S02-GER-03`) are permanent: audio files are named after them. Never renumber; append new IDs.
- `{prêt}` / `{anglais}` are gendered by the player's choice on the title screen.

## Engine notes
- Audio: `speak(id, text, who)` plays `AUDIO.voice[id]` (`.slow` / `.simple` variants; gendered lines use `<id>.m|.f`) and falls back to browser TTS. Engine utterances use derived IDs: `W-<word>`, `E-<expression>`, `TAP-<who>`, `CLUE-<id>`, `DED-<item>[-O<n>]`, `TIME-<t>`, `<question-id>-O<n>`. All are listed in `script/lines.csv`.
- Music: two looping channels (music + ambience), cross-faded per scene (`PLACE_CUES` in engine.js, or `"music"` on a scene), ducked under voices, 🎵 toggle.
- Art: `art.js` draws every element from real art when `ART.has(ID)` (file present in art/final, listed in art/layers.json), else from the SVG placeholder, so art can arrive piece by piece. Clue-critical states (curtain, station, asleep) use art only in their exact variant. Counts and text are always engine-drawn. Hotspots keep `data-w`, `data-c`, `data-o`.
- Placement tweaks live in `art/layers.json`: per-character `dy`, sign `occlude` (window bars in front of the station name), `props.porter_lift.baked` (the lift pose holds one case).
- Poses: `basePose()` (seated / asleep / standing / umbrella / lift) + `R.pose = {ID: 'cold'}` set-steps for expressions.
- Every word of the dialogue line is tappable (hear it alone; notebook words get collected). Expressions from `script/gloss.json` are one tap target (heard whole, ID `E-<slug>`); EN mode shows that tap's English only. Keyboard: Space/Enter/→, R, P, 1–9, C, Esc.
- Phones: a short, wide screen (`orientation: landscape` and height ≤ 520px in style.css) gets the side layout (picture left, bar/dialogue/investigation right); touch-only rules sit under `pointer: coarse`, so the desktop layout is untouched. On Android, starting a case (or ⛶) goes full screen and locks landscape (`goLandscape` in engine.js).
- Save: localStorage key `valise-rouge-save-v1` (case 2: `meta.saveKey`), wrapped in try/catch.
- Entry screen: `game/src/drawer.html` → `game/dist/index.html` (built from `CASES` in tools/build.py, in play order). Each case's title is written on a folder tab of art KEY-TIROIR at that tab's angle (`TABS` in drawer.html: 8 tabs, front = case 1). A title longer than its tab shrinks to fit. A case with `"hidden": True` in `CASES` gets its page but no folder. The engine records `menard-affaires-v1` = {case number: progress|solved} for it; browser only, no login.

## Adding a case
One engine, one art helper library, shared audio folder. A new case N needs: `script/caseN.json` (every explicit ID prefixed `CN-`, unique deduction item IDs), an entry in `CASES` in `tools/build.py`, `game/src/artN.js` (its places; reuses `window.ART_LIB`), `meta.saveKey`/`meta.motto`, `placeCues` + `music` cues, `bonus`, and its own `tools/art_jobsN.py`. Character looks for case 2: `docs/characters-case2.md` (no secrets there).

## Current status (v0.2)
- ✅ Case 1 script, playable prototype, automated play-through passing.
- ✅ Art pipeline: brief + 65 jobs, layout guides, keying/processing, engine layers with SVG fallback.
- ✅ Audio pipeline: Gemini TTS + Lyria tools, cast/acting file, engine plays files + music/ambience with ducking.
- ✅ Art: all 65 jobs approved and in the game (2026-11-28, ~$9 via tools/batch_images.py; verdicts in art/prompts/review-log.md). Backgrounds were re-fitted in art/layers.json to the art, not the other way round.
- ⏳ Voice test (`tools/voices.py --sample`), then full audio.
- ✅ Case 2 rebuilt as *Les Perles de Madame* (2026-12-06), replacing the first draft *La Dame du Fort* (2026-11-30, archived in script/archive/dame-du-fort/; its art and cast are reused). New: Lucien (replaces Gaspard), the villa terrace at dusk, the low-tide beach, the salon at night, Madame's dressing gown, a dinner cue. Every line voiced (539/539) and transcription-checked; play-throughs passing. Rebuild spend ≈ $2.34 (story samples $0.58, new art $1.35, voices $0.24, voice check $0.09, music $0.08); then real oil paintings and tide-matched backgrounds (every scene's sea matches its clock) ≈ $0.70; then owner notes round (new poses for Loïc and Madame, the jewel box, the after-dinner card picture, a sunset beach for the ending) ≈ $1.14; case 2 total with the first draft ≈ $9.43. Parked story idea for a later case: script/ideas/.
- ⏳ Learner playtest of case 2 by the owner (spoiler-free: details only in script/case2.json).
- ✅ Case 4 *Les Treize Desserts* (A1+, Provence, Christmas 1934; case 3 is another episode) playable as `game/dist/case4.html`, filed in the drawer (2026-12-16). Files: script/case4.json (+ gloss4.json; drafted once by tools/make_case4.py, now edit the JSON), game/src/art4.js, tools/art_jobs4.py, docs/characters-case4.md, design notes in script/ideas/treize-desserts.md. Art by Nano Banana Pro, batch state in art/batch4/ (≈ $5.19, the 13 desserts included: cut from two sheets, laid out and counted by the engine). Voices: all 664 lines by Gemini TTS (cast PEP/CLA/GTN/MIR/TIT in audio/cast.json, sheet audio/voices4.csv, batch + QA state in state/case4/, ≈ $0.32 + $0.40 QA; transcription-checked, 9 takes re-recorded). An investigation object can stay shut until a clue is found (`needs` + `locked` in engine.js).
- ✅ Case 3 *Le Bruit dans la cave* (A1+, Paris, Toussaint 1934, the darker one: a cellar, the quarries, the ossuary) playable as `game/dist/case3.html`, filed in the drawer (2026-12-16). Files: script/case3.json (+ gloss3.json; drafted once by a scratch generator, now edit the JSON and append new line IDs), game/src/art3.js, tools/art_jobs3.py (+ art/jobs3.jsonl), docs/characters-case3.md, tools/sfx3.py (synthesized knocks, cart, press, draught, match, cave ambience). The script went through three rounds of independent blind-solve and logic audits before art and voices. Art 52 images ≈ $3.61 with the pitch and the owner's round (log in art/prompts/review-log.md; candles, bottles, rack, book and card are real art cut or laid out by the engine, so lengths and counts stay in code), voices 634/634 transcription-checked ≈ $0.53 with the checks (state in state/case3*), 8 Lyria cues $0.32; case 3 total ≈ $4.46. New engine step `{"t":"sfx","name":…}` plays a one-shot sound; the finale can hold questions (playtest.py answers them). Pitch notes in script/ideas/paris-dark-cases-brainstorm.md.
- ✅ Case 3 v0.2 (2026-12-16): the plot reworked to the owner's own design (save key v2; changed lines got new IDs, `meta.retiredAudio` lists the unused old takes). New art in `tools/art_jobs3.py` §8 (Round 6 in art/prompts/review-log.md); voices for the new lines by Gemini TTS. A deduction set can carry `"hideUntilReady": true`: it stays out of the notebook until every set the gathering needs is solved (engine.js `dedShown`).
- ⏳ Learner playtest of case 3 by the owner (spoiler-free: details only in script/case3.json).
- ✅ Case 4 v0.2 (2026-12-16): the plot reworked to the owner's own design (save key v2; changed lines got new IDs, `meta.retiredAudio` lists the 91 unused old takes). Design notes: §0 of script/ideas/treize-desserts.md. The réunion can ask more questions after `qWhere` (`reunion.qMore`: character IDs or `{fr, icon}` options; engine.js `askMore`, also handled by build.py and playtest.py). Voices for the new lines (`audio/voices4-v0.2.csv`, 259 takes) recorded 2026-12-17 by Gemini TTS and transcription-checked, 12 re-recorded (≈ $0.21 with the checks; batch + QA state in state/case4-v0.2/). ⏳ Two re-takes (C4-S11-PEP-07, C4-HUB-SHOW-CAHIER-GTN.slow) wait in output_voices/case4-v0.2-redo2/: verify them (`check_voices.py --state-dir state/case4-v0.2 verify --audio-dir output_voices/case4-v0.2-redo2 --ids …`), then `batch_voices.py install`.
- ⏳ Learner playtest by the owner → revise script (see docs/review-v0.2.md).

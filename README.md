# Les Enquêtes de l'inspecteur Ménard — Affaire n° 1 : *La Valise rouge*

Learn French by solving a real mystery. Everything is in French; you understand it from pictures, voices, gestures and repetition, and you need that understanding to catch the thief.

## Play the prototype
Open **`game/dist/index.html`**: Inspector Ménard's office, with a drawer of case folders. Click a folder, then **Enquêter**.
- **Affaire n° 1 · *La Valise rouge*** (a train from Ostend to Brussels), `game/dist/case1.html`.
- **Affaire n° 2 · *Les Perles de Madame*** (Saint-Malo, summer), `game/dist/case2.html`.
- **Affaire n° 6 · *Le Disque de Shanghai*** (Shanghai, January 1935), `game/dist/case6.html`.
- **Affaire n° 7 · *Le Passager du brouillard*** (Chamonix, February 1935; the first A2 case), `game/dist/case7.html`.

The drawer remembers which cases you started or solved (*RÉSOLUE*), in this browser only: no account, nothing leaves your device. 🗄 in the game goes back to the drawer.

Use Chrome or Safari. Choose *Monsieur* or *Madame*, turn the sound on, and tap everything. Each case keeps its own save.

| Button | What it does |
|---|---|
| ▶ | Next |
| 🔁 | Hear the line again |
| Pardon ? | Simpler and slower |
| 🐢 | Slow mode for all voices |
| EN | Tap a word to see its English (only that word; expressions like *s'il vous plaît* gloss as one). No full-line translation |
| 📓 Carnet | Words you collected, clues, deductions, and *Souvenirs* (replay any scene) |
| 🕰 | Hear the time |
| 🎵 | Music and ambience on/off |
| any word in the dialogue | Hear that word alone |
| ⌨ | Space/Enter next · R repeat · P *Pardon ?* · 1–4 choose · C notebook |

**Voices:** the prototype uses your device's built-in French voice. If you hear nothing, install a French voice (macOS: System Settings → Accessibility → Spoken Content → System voice → Manage Voices → French; Windows: Settings → Time & Language → Speech).

**Stuck?** In the notebook, the 💡 *Indice* button points you to the right clue. *Deux erreurs* tells you how many blanks are wrong without saying which.

## How the game plays
1. **The journey** (scenes 1–7): a motion comic. Isidore asks you quick questions (*Combien ? Qui ?*). When he says *Regardez bien !*, the panel freezes and you can explore it.
2. **The investigation**: ask everyone **Où ? Quoi ? Qui ?**, examine objects, and **Montrer** (show) objects to people.
3. **The notebook**: fill in French sentences to make your deductions.
4. **La réunion**: name the thief and find the diamond.

## Project
See `CLAUDE.md` for structure and rules and `docs/` for design, characters and the latest review (`docs/review-v0.2.md`).

- **Art:** `art/NANO-BANANA.md` is the brief for the image model; `art/NANO-BANANA-JOBS.md` has every prompt. `tools/batch_images.py` generates them in batches through the Gemini Batch API (`art/BATCH-IMAGES.md`, including cost). Approved images go in `art/refs/`, then run `tools/art_process.py`.
- **Voices and music:** `audio/VOICES-AND-MUSIC.md` covers Gemini TTS (`tools/voices.py`) and Lyria (`tools/music.py`).
- **Batch audio (cheaper, cost-capped):** `python3 tools/game_audio_csv.py` writes `audio/voices.csv` and `audio/music.csv` from the script, cast and music cues.
  - Voices, through the Gemini Batch API (half price): `tools/batch_voices.py prepare --input audio/voices.csv --limit 20` (no API call, prints the cost) → `submit --yes` → `status --wait` → `download` (WAV in `output_voices/`) → `install` (compressed into `audio/voice/`) → `python3 tools/build.py`. `list-voices` shows prebuilt and designed voices.
  - Music, through Lyria (live calls, flat fee: $0.04 per 30-s clip, $0.08 per full track): `tools/batch_music.py plan --input audio/music.csv` → `run … --yes` (resumable; `--takes`, `--concurrency` up to 3, `--format wav`, `--no-store`). Copy the take you like to `audio/music/<cue>.mp3`.
  - Both read `GEMINI_API_KEY` from `.env`, default to small limits (5 clips, 3 tracks), and log what was spent in `state/` (`voice_spend.csv`, `music_manifest.jsonl`). Tests: `.venv/bin/python -m pytest tests/`.
- Art and audio arrive piece by piece: anything missing falls back to the placeholder drawing or the browser voice.

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # once (tooling only)
python3 tools/build.py              # rebuild game + script + line sheet + vocab audit
.venv/bin/python tools/playtest.py  # automated full play-through
```

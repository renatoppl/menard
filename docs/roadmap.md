# Roadmap

## v0.1 (done)
- [x] Case 1 script as data (`script/case1.json`), readable script, line sheet, vocab audit
- [x] Playable prototype with placeholder art and browser voices
- [x] Automated full play-through test

## Next — v0.2: learner playtest
- [ ] Owner plays as a learner (EN toggle **off**). Note every moment of confusion, boredom or "too easy".
- [ ] 3–5 testers with **zero French**. Watch silently. Measure: solved? time? hints used? where stuck?
- [ ] Revise script: trim the vocabulary (currently ~250 word forms; target ~150 for A1 Case 1), add repetition where words are heard once, rebalance clue difficulty.

## v0.3: art pipeline
- [ ] Style anchor approved (`art/refs/style-anchor.png`)
- [ ] Isidore model sheet approved, then the other 6 main characters
- [ ] Backgrounds ×5, props
- [ ] Swap art.js placeholders for layered PNGs (keep `data-w/c/o` hotspots)

## v0.4: voices
- [ ] Voice test: 10 lines each from Isidore, Germaine, Toto
- [ ] Full Case 1 audio (normal + slow) → `audio/`, `USE_AUDIO_FILES = true`

## v1.0: Case 1 vertical slice
- [ ] Final art + audio, mobile polish, PWA install, analytics (hint use, time per deduction)

## Later
- Case 2 *Le Tableau disparu* (A1+): script → prototype → test (art pipeline reused)
- Engine: move dialogue to Ink if branching grows; app-store wrapper (Capacitor)
- Speaking/output mode from B1 (read the accusation aloud)

## v0.2 (done, 2026-11-27)
- [x] Art pipeline: Nano Banana brief + 65 generated jobs, layout guides, magenta keying → layered .webp, engine layers with SVG fallback
- [x] Audio pipeline: Gemini TTS (`tools/voices.py`, cast + per-line acting), Lyria music (`tools/music.py`), engine plays files, music/ambience with ducking
- [x] UX: tappable words, voiced answer choices, deduction picker, keyboard, hub progress, hub speech chaining
- [x] v0.2.1: D1 fair-play fix (spoiler-free note in docs/review-v0.2.md)
- Open design items: see `docs/review-v0.2.md`

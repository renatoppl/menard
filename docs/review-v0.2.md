# Game review: v0.1 → v0.2

What I changed in this pass, and what's left that needs the designer's call, most important first.

## Fixed in v0.2 (engine and tooling)
| Area | Problem in v0.1 | Now |
|---|---|---|
| Audio | Flipping `USE_AUDIO_FILES` would still have left the hub answers, word taps, clues, hints and times on browser TTS, because they called it directly. | Every utterance has a stable ID (342 in `script/lines.csv`). The game plays whatever file exists and falls back to TTS line by line. There's no flag. |
| Audio | Gendered lines (`{prêt}`) had only one file name. | One take per player gender: `<id>.m` / `<id>.f`. |
| Hub | The witness's answer started on a fixed 1.4 s timer, overlapping or lagging Isidore's question. | The answer starts when the question finishes speaking. A new tap cancels the pending answer. |
| Questions | The chosen option's word was cancelled at once, so the player never heard what they picked. | The player hears their choice (Isidore repeats it), then the reaction. |
| Notebook | Blanks cycled through options blindly, one tap at a time. | Tapping a blank opens a picker showing all tiles; each is spoken when chosen (*recognize and choose*). |
| Input | You could hear a line again, but not a single word in it. | **Every word in the dialogue box is tappable** and spoken alone; notebook words get collected. |
| Input | No keyboard support. | Space/Enter/→ next · R repeat · P *Pardon ?* · 1–9 options · C notebook · Esc. |
| Atmosphere | Silence apart from the voice. | Music plus ambience channels, cross-faded per scene and ducked under voices, with a 🎵 toggle. Nine cues are mapped to the story. |
| Hub | No sign of what you'd already asked. | Each portrait shows a 1/2/✓ badge, and asked questions show ✓. |
| Art | Placeholder SVG only; swapping in art meant rewriting `art.js`. | Layered art from `art/layers.json`, piece by piece with SVG fallback. Poses come from state (seated, asleep, umbrella, lift, cold, shock). Clue states use exact variants only. |
| Data | Some English-free UI strings were hard-coded in the engine and had no IDs. | They're in `case1.json → ui`; times are in `case1.json → times`. |
| Tooling | The playtest only ran on Linux (hard-coded Chrome path). | It auto-detects Chrome on macOS too and covers the new picker, option voicing and word taps. |

## Needs your call (script and design)

### 1. Fair-play gap in deduction D1 — ✅ fixed (v0.2.1)
Fixed in the script without revealing the change here, so the designer can playtest it blind. The details are in `script/case1.json` and `script/valise-rouge.md` (spoilers).

### 2. Vocabulary load is above A1 target
There are 254 distinct word forms, and **98 are heard only once**; the roadmap target is about 150. Easy cuts or recycles: *achète, bois, lis, rentre, terre, vide, euh, alors, normal, beau*. Words that only need a second hearing: *fenêtre, noire, jaune, blanche, gare, fatigué* (each can come back once in a hub answer). The rare words that carry the plot (*voisine, grand-mère*) are fine heard once at the reveal, because the picture supports them.

### 3. *Pardon ?* rarely has a simpler version
Only 3 of 117 story lines have a `simple` rephrasing; the rest just replay slower. Add `simple` to the longest lines first: S01-BAS-04, S07-ISI-02/03, S09-ISI-01/03/06, and every hub answer longer than six words.

### 4. Onboarding: "touch everything" is only a tip on the title screen
Make the first `Regardez bien !` (S02) a guided one: a pulsing hand over the umbrella; the player taps it, hears *le parapluie*, and sees the 📓 badge bump. Then Isidore says *« Touchez tout ! »*. Teaching that loop in the first minute matters more than any other mechanic.

### 5. Show who's talking inside the picture
With real art, the dialogue-box portrait isn't enough in a six-person compartment. Add a small comic-style speech tail or a ▼ marker over the speaker (the engine already knows `R.speaking`).

### 6. Progressive hints
💡 currently names the clue behind the first wrong blank. A second press could replay the exact souvenir moment, and a third could highlight the right tile among the options. That keeps "no fail states" while protecting the deduction.

### 7. Playtest instrumentation (before the zero-French testers)
Log per session (in localStorage, exportable from a hidden key): time per scene, wrong answers per question, hints per deduction, words tapped, *Pardon ?* count. That turns the v0.2 tester sessions into data.

### 8. Small things
- Mobile: the hub uses about half the height. Consider collapsing the objects row behind a 🔎 tab.
- Sound effects (whistle, snore, stamp on *CORRECT*, clue chime): prompts are in `audio/music-cues.json → sfx`; only the wiring is missing.
- Bastin's snore line (`S04-BAS-04`, "Zzzz…") should become a sound effect rather than a voice take.

# Voices, music and ambience

The game already plays any audio file that exists and falls back to the browser's French voice for everything else, so audio can land gradually. Run `python3 tools/build.py` after adding files.

| What | Where the game looks | Made with |
|---|---|---|
| Character lines | `audio/voice/<line-id>.m4a` (+ `.slow.m4a`) | Gemini TTS, `tools/voices.py` |
| Background music (9 cues) | `audio/music/<cue>.mp3` | Lyria, `tools/music.py` |
| Ambience loops (rain, train, platform) | `audio/amb/<cue>.mp3` | an SFX generator or CC0 library (Lyria is for music) |

The line IDs come from `script/lines.csv`, which `tools/build.py` regenerates. It has 342 utterances: the story lines, *Pardon ?* rephrasings, both genders of gendered lines (`.m`/`.f`), answer options, and the words, clues and times Isidore reads aloud. The `status` column shows what's recorded.

---

## 1 · Voices with Gemini TTS (automated)

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export GEMINI_API_KEY=...        # Google AI Studio → Get API key. Never commit it.

.venv/bin/python tools/voices.py --audition ISI   # Isidore's first 3 lines in each candidate voice → audio/_raw/audition/
.venv/bin/python tools/voices.py --sample         # voice test: 10 lines each of Isidore, Germaine, Toto (+ slow takes)
.venv/bin/python tools/voices.py --story-only     # every story line
.venv/bin/python tools/voices.py                  # everything still missing (words, clues, options too)
python3 tools/build.py
```

**How the acting works.** Gemini reads the text as a literal transcript, so stage directions never go in the text. Each request sends:
- the **voice**: a prebuilt voice per character, set in [`cast.json`](cast.json);
- a **style** (`speech_metadata.style`): the character's default delivery, replaced per line where the scene needs it, e.g. Germaine's reveal *"cold, hard, steely and slow; the sweet old-lady voice is completely gone"*;
- optional **inline sounds** in a per-line text override: `<sigh>`, `<laugh>`, `<gasp>`, `<breath>`, `<short pause>`, `<long pause>`.

All of it is in `cast.json`: `characters.*.style` for defaults and `lines.<ID>` for per-line acting. Edit it, then re-run with `--ids <ID> --force`.

**Slow takes.** Each story line also gets a slow take (`.slow.m4a`), performed slowly rather than time-stretched. The 🐢 button and *Pardon ?* use it.

### Better voices: design one per character
The prebuilt voices are good, but a designed voice can *be* the character. Each character in `cast.json` has a `design` description, for example:

> *A warm Parisian baritone, about 58 years old, a former primary-school teacher turned detective. Slow, beautifully articulated French, theatrical and dryly amused, savouring each word…*

In **Google AI Studio → Voice design**, paste that description, listen to the preview, and keep the voice you like. Then paste its ID (`voice_…`) into `cast.json` as that character's `"voice"`. Do Isidore first: he's the brand.

### Casting (starting point; audition and change freely)
| ID | Character | Voice | Default style |
|---|---|---|---|
| ISI | Isidore Ménard | Sadaltager (alt: Charon, Algieba) | warm, theatrical, gently amused schoolteacher |
| BAS | Henri Bastin | Algenib, gravelly (alt: Orus, Fenrir) | loud, blustery, self-important |
| ODE | Odette Lavigne | Zephyr, bright (alt: Laomedeia, Autonoe) | bubbly music-hall singer |
| MOR | Docteur Moreau | Schedar, even (alt: Iapetus, Charon) | calm, low, clipped, dry |
| GER | Madame Germaine | Gacrux, mature (alt: Vindemiatrix, Achernar) | soft, trembly, sweet; **cold steel** at the reveal |
| TOT | Toto | Leda, youthful (alt: Puck) | cheerful, quick 7-year-old |
| CON | Le contrôleur | Alnilam, firm | nasal, official, projecting |
| POR | Le porteur | Fenrir, excitable | gruff, comic effort |
| JUL | Jules | Puck, upbeat | eager, then cracking |

**QA every file by ear:** *Ménard, Grosjean, Bastin*, liaisons (*vous‿êtes*), numbers, and *Bruges* said the French way. Bastin's snore (`S04-BAS-04`) is skipped on purpose; a sound effect works better.

---

## 2 · Voices by hand (AI Studio or the Gemini app)
To audition a character without the script, paste this into AI Studio's speech generation and pick a voice:

```text
Read this in French, exactly as written, with no added words.
Character: Inspector Isidore Ménard — a warm Parisian baritone, 58, a former schoolteacher turned detective; slow, beautifully articulated, theatrical and dryly amused.
Delivery: a long theatrical sigh of fond exasperation.

Il pleut. <short pause> Toujours. <sigh> Ah, la Belgique !
```

Swap in any character's `design` text and any line from `script/lines.csv`. Name each file after its line ID (`S01-ISI-06.m4a`, or `.mp3`/`.wav`), drop it into `audio/voice/`, and run `python3 tools/build.py`.

---

## 3 · Music with Lyria

```bash
.venv/bin/python tools/music.py --dry-run          # see the 9 prompts
.venv/bin/python tools/music.py --takes 3 titre    # 3 variants of the theme → audio/_raw/music/, keep the best
.venv/bin/python tools/music.py                    # all missing cues as 30-s clips (they loop)
.venv/bin/python tools/music.py enquete --long     # a longer piece for the cue you hear most (the investigation)
```

The palette is a small 1930s Franco-Belgian café ensemble (accordion, clarinet, pizzicato strings, upright bass, brushes, muted trumpet), so the whole case sounds like one album. The prompts in [`music-cues.json`](music-cues.json) name instruments, key, BPM and mood, and ask for seamless loops with room for a speaking voice.

| Cue | Plays during |
|---|---|
| `titre` | title screen |
| `voyage` | platform and compartment, S01–S04 |
| `restaurant` | dining car, S05 |
| `tension` | the curtain is closed, S06 |
| `drame` | the theft is discovered, S07 |
| `enquete` | the investigation hub |
| `reunion` | the gathering and accusation |
| `solution` | Isidore explains, S09 |
| `fin` | Brussels platform and the end screen |

The engine cross-fades between cues and **ducks the music under every voice line**. The 🎵 button mutes music and ambience. A scene can switch cue with `"music": "<cue>"` in `script/case1.json`.

## 4 · Ambience
Rain, wheels and platform loops sit under the music at low volume (`amb` cues: `train`, `quai`). Lyria is a music model, so use a sound-effects generator (ElevenLabs Sound Effects, Stable Audio) or a CC0 library such as freesound.org. Prompts are in `music-cues.json → amb`. Save 30–60 s seamless loops as `audio/amb/train.mp3` and `audio/amb/quai.mp3`.

## Alternatives
- **ElevenLabs v3** has very expressive acting tags (`[whispers]`, `[sighs]`) and native French voices. Export files named by line ID and they work the same way.
- **Final release:** consider a real French actor for Isidore and a real child for Toto. Same file names, no code change.

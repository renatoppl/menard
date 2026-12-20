# Case 5 · *L'Affaire du Diable rouge* — design notes

Fort-de-France, Martinique, carnival week, Sunday 3 to Wednesday 6 March 1935 (Easter 1935 was 21 April, so these dates are right). Level A1. Source of truth: `script/case5.json` (drafted once by `tools/make_case5.py`; edit the JSON from now on). Looks and voices: `docs/characters-case5.md`. Art jobs: `tools/art_jobs5.py`.

**The solutions are at the bottom of this file, under a SPOILER heading.** Everything above it is safe to read.

## What the case teaches
**The days of the week, through colours.** Each carnival day has its colour, sung by Rosette as a skipping rhyme in the first scene:
- *Dimanche : toutes les couleurs !*
- *Lundi : les mariages ! Blanc, blanc, blanc !* (the burlesque weddings: men dressed as brides)
- *Mardi : rouge, rouge, rouge ! Les diables !* (Mardi gras, the red devils with horned masks and little mirrors)
- *Mercredi : noir et blanc… et Vaval brûle !* (black and white; at sunset the carnival king, Vaval, is burned on the Savane)

Every scene title starts with its day. Witnesses who lose track of the days during carnival remember the colours instead, and the player turns a colour back into a day. The harbour chalkboard of arrivals (engine text) is a second day-reading exercise.

## Shape
- Seven story scenes (Sunday ×3, Monday, Tuesday ×2, Wednesday morning), an investigation hub in the committee office on Wednesday morning, the gathering, four finale scenes (Wednesday 17 h, Vaval at sunset, the rhyme round the fire, and Thursday morning at the harbour, where the inspector eats accras de morue before the boat home: every case ends with him eating).
- Hub: five witnesses (Monsieur Larcher, Alcide, Siméon, Man Lucie, Rosette) × three questions about Tuesday evening; seven objects (the strongbox, which flips to its lock; the watch; the window; the wedding dress; Siméon's mask; the harbour board; the programme); show reactions.
- Notebook: five sets needed for the gathering (R1–R5) and a bonus (R6).
- Gathering: who, where the purse is now, and on which day it left the strongbox.

## Engine-drawn (clue-critical, never baked into the art)
The mirrors on every mask (Siméon's mask has seven, no other has seven), the chalkboard text, the warehouse sign, the strongbox closed/open (two cut-outs), the wedding dress and the stitches that sew its pocket shut, the golden purse and its tag, the measured drop under the office window, the programme.

## Relation to the brainstorm
The setup, cast, places and set-pieces are pitch I of `script/ideas/outremer-brainstorm.md`. **The solution is new** and differs from the one in the brainstorm's spoiler section, so the owner can play it blind even after reading that.

## Reviews before art and voices (2026-12-17)
- A blind-solve audit (an agent that saw only what the player sees) found the right answer by fair reasoning and flagged: the culprit was guessable on Monday; nothing proved where the purse is now; two blanks had two defensible answers; two innocents' behaviour was unexplained; a timing gap. All fixed in the script.
- A French/A1 review: real errors (*il se casse les jambes*), natural phrasing (*je ne peux pas jouer*, *Ça marche ?*, *une rue pleine de*), two blanks that grammar alone could answer, simpler words (*char* for the band cart, *le coffre n'est pas cassé*), and Creole from adults too (Man Lucie's *Bonjou*, the crowd's *Vaval, pa kité nou !*). Taken.

## Spend (Gemini, 2026-12-17 to 19): ≈ $11.35 (the owner's $10, plus ~$1 approved for the last dignity fixes, plus $0.46 for the owner's notes: the accras scene)
- Art: $10.36 (147 images, Nano Banana Pro batch; log in `art/prompts/review-log.md`). $4.77 for the first full set, then $5.16 for six dignity rounds after the owner's note: independent reviews failed images my own review had passed (head-ties, Rosette's face, an apron and crowd faces in the last picture, dot eyes with white crescent grins on Larcher and Alcide). See rule 9 in `docs/art-bible.md`.
- Voices: $0.38 (919 takes plus 14 re-takes, Gemini TTS batch; state in `state/case5/`, takes in `output_voices/case5/` and `case5-redo/`).
- Voice transcription check: $0.18. 871 of 919 passed on the first listen, 34 more on the second; 14 confirmed bad takes were re-recorded and verified.
- Music: $0.40 (10 Lyria clips: titre5, port5, carnaval, diables, drame5, enquete5, reunion5, solution5, vaval, fin5).

---

## SPOILER: the solution

<details><summary>Open only after playing</summary>

**Monsieur Larcher**, the treasurer, took the prize himself. Nobody buys his rum any more and the bank wants its money on Thursday; *un Larcher ne demande pas d'argent*.

- **Saturday/Sunday:** he has Man Lucie sew a big pocket into the wedding dress she is making for him, "for his handkerchief".
- **Sunday 17 h:** he shows the purse to the inspector and locks it in the strongbox. The only key hangs on his gold watch.
- **Monday (the white day):** in the burlesque wedding he is the bride, gold watch chain pinned across the lace. "The bride is hot: a glass of water!" He goes into the warehouse, takes the purse, puts it in the pocket. Rosette, hiding on the warehouse stairs, sees a bride with the little golden bag and a gold watch. Afterwards he sews the pocket shut, badly, and hangs the dress in his office.
- **Tuesday (the red day), 21 h 30:** he stages the theft. He shouts « Au voleur ! » from his window, opens the empty strongbox, and says a tall red devil came in, took the purse and jumped out of the window, and that it had seven mirrors: Siméon's mask (he heard about it on Sunday). Everyone is a red devil on Tuesday, so anyone could be blamed, and he points at the poor clarinettist who has been asking him for last year's pay.

**Why his story fails (the five notebook sets):**
1. The colour code (R1).
2. The seven-mirror mask was on Rosette's head all evening; Siméon was playing on the float without a mask (R2).
3. Four metres to the street; Man Lucie (watching the window because Larcher never pays for her capes) and Alcide (dancing right under it) both say nobody jumped and nothing fell (R3).
4. Alcide's lie: he said he arrived on Wednesday, but the only Guadeloupe schooner came on Monday. His secret is innocent: his uncle hates the carnival, so he hid his arrival to dance two nights as a red devil (black-and-white shoes, three mirrors) (R4).
5. The purse left the strongbox on Monday, with a bride wearing a gold watch; the strongbox was opened with the key, not forced; the pocket that was open on Sunday is now sewn shut, badly, and heavy (R5).

Bonus (R6): the motive.

**Gathering:** *Monsieur Larcher* / *dans la robe de mariée* / *lundi*. Wrong answer on purpose among the options: *dans Vaval* (the brainstorm's hiding place).

**Finale:** Man Lucie cuts the stitches; the purse drops out. Siméon: *Ici, on demande. Et on aide.* Alcide will sell his uncle's rum in Guadeloupe. At sunset the inspector gives the prize to Siméon's band and Man Lucie's capes, Larcher throws the dress onto Vaval's fire, and the inspector finally takes off his grey coat: white shirt, black waistcoat, black bowler: black and white. *Et jeudi ? — Jeudi… on dort !*

**Innocents' secrets:** Siméon has none to hide, only an unpaid debt owed to him. Alcide hid his Monday arrival to dance. Man Lucie watches Larcher's window because he owes her for capes.
</details>

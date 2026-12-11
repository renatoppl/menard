# Puzzle dynamics brainstorm: harder puzzles, same A1 French

2026-12-09. Four parallel brainstorms, each from a different angle, merged here. The companion file `next-cases-brainstorm.md` covers themes and settings; this one covers **how the puzzles play**.

Spoiler-free: nothing here describes a solution, clue or deduction from case 1 or case 2. Every example is newly invented.

Goal (owner): the puzzles are good but too obvious. Make the player work harder to find and connect things, while the French stays A1 (with the occasional A2-edge item).

---

## 1. What all four agree on: why it feels obvious

The four angles reached the same diagnosis independently. Language difficulty is not the problem; the problem is **guidance**.

1. **The notebook works like a walkthrough.** Every deduction set is visible from the start, and the frames already ask the right questions. The player never has to *notice* what is suspicious. They only fill in blanks.
2. **Clues announce themselves.** A clue is collected the moment it is heard, and 🔎 and 💡 show which blank it belongs to. Anything flagged matters and nothing else does, so there is no noise to sort through.
3. **Each blank needs one clue and one step.** The tiles offer 2–3 options, and often grammar or common sense rules out all but one. When the tiles show two grammatical forms side by side, they reveal *what* to look at.
4. **The lie and the culprit are the same thing.** There is one contradiction, it points straight at the culprit, and no plausible false solution is built up along the way.
5. **Nothing is at stake.** Retries are free, and by the time of the réunion the accusation is a formality.

**Key insight:** difficulty can come from *structure* while the French gets *more* repetitive. A grid of twenty sentences in the same frame (*À ___ heures, je suis ___. Je vois ___.*) is both perfect comprehensible input and a real logic puzzle.

### Fixes every direction needs (the foundation)
- **Record every statement; the player decides what matters.** Every hub answer becomes a quote card, nothing is auto-flagged, and the player pins things themselves.
- **Hidden deductions.** A notebook set opens only once the player has *noticed* the problem (see 2A).
- **Neutral tiles.** Tiles answer the meaning, not the grammar (not *prêt/prête* side by side), and draw from a pool shared by the whole set.
- **Use each feature several times.** A grammar point or object appears 3–4 times and only one of them matters.
- **Isidore gives graded hints and never the answer.** First he raises an eyebrow at a *person*, then he *counts or asks*, then he *replays the souvenir*. Hints never run out, but each one lowers the end rank.

---

## 2. Direction A: how the mystery is built (deduction architecture)

**2A. Le fil rouge / le carnet fermé (top pick of two angles).** A *Témoignages* tab holds every statement. The player drags two cards together and presses « Ça ne va pas ! ». If they really contradict, Isidore raises an eyebrow and a hidden deduction set opens. Otherwise he says « Et alors ? ».
> Paul : « À vingt heures, je suis au café. Avec Marie. »
> Marie : « Au café ? Non. À vingt heures, je suis dans la loge. Seule. »
> → opens « Paul ___. » [ment / dort / chante]

Safety net: after several wrong pairs, Isidore taps one card (« Celui-ci… et ? ») but never the second. Data: `contradictions[] {a, b, unlocks}`, plus `hidden` on deductions. Medium cost, about 150 lines in the notebook code.

**2B. Le tableau des heures (timeline grid).** A grid of people × times (20 h / 20 h 30 / 21 h). The player fills each cell with place tiles taken from testimony. A cell two witnesses disagree on, or an empty cell, is the lead. It is checked one row at a time. Several people can have gaps, so it takes elimination. Medium–high cost (new deduction `type: "grid"`, phone layout).

**2C. Le menteur innocent.** A second suspect lies to hide a harmless secret (cards, a love affair, poaching). That lie is easy to find and points the wrong way, and a second fact clears them. The player has to ask *why* someone lies, not just *whether*.
> Le facteur : « Je dors. » — Toto : « Il est au café ! Il joue aux cartes. » — La patronne : « Il joue. Il perd. Toujours. Mais il est ici. Toute la soirée. »

Script only, zero engine work. The réunion gains « Qui ment ? » as a separate question from « Qui ? ».

**2D. Moyen / mobile / occasion (suspect board).** Each suspect has 🔑 means, 💰 motive and 🕘 opportunity, marked ✔ or ✘. One clue can fill a slot for several people, and a later clue can reopen a slot that looked closed (*la fenêtre est ouverte*). Only one suspect ends with three ✔. Checked as a whole board (« Une erreur »). Medium cost; it can share code with 2B.

**2E. La relecture (a clue that flips).** An early harmless fact changes meaning once a second fact is known.
> Early, as a joke: « La pendule du salon ? Elle dit neuf heures… il est huit heures et demie ! »
> Later: « À neuf heures, la pendule du salon, je suis ici. »

The alibi is true as stated. Plant the quirk twice; the engine draws the clock. Script only, plus an `after:` dependency between deduction sets.

**2F. Le portrait (fragments).** Each witness saw one feature (a hat, a wet umbrella, left-handed). Each feature fits 2–3 people and only one person fits them all. The engine draws the accessories as state, and every suspect is shown in a freeze-frame beforehand.

**2G. Objection ! (the official version is wrong).** Halfway through, a brigadier arrests someone on a plausible case built from *real* clues and gives his argument line by line. The player shows the right clue against the right line. This is the **false solution** the game has never had. → merges with 4G and 3B below.

Language guardrail: **new logic, not new words.** At most one new sentence frame per case, and every frame used in a puzzle is heard at least three times first.

---

## 3. Direction B: the French itself is the clue

**3A. L'oreille (audio-only lines, top pick of this angle).** Some lines are *heard* without text: an ear icon, « … », 🔁 and 🐢. Slow and replay become detective tools. Example: through a door, « Ils‿arrivent à minuit. » The liaison /z/ is the only evidence that more than one person is coming. Later twist: « il mange » and « ils mangent » sound the same, so a witness who claims to know how many people there were is lying. Engine: a `heard: true` flag on lines, with text revealed after N listens or never. Check that the TTS actually voices the liaison.

**3B. Le pronom de trop (guilty knowledge).** The police only ever say « le colis » (the parcel). A suspect protests « Je ne **la** touche pas ! », so they are thinking of a feminine object nobody has mentioned. Plant: « La pomme ? Je la prends. Le pain ? Je le prends. » Script only. The EN gloss for *le/la* must stay neutral.

**3C. Son ou sa ?** « Il prend **sa** veste. » An English reading ("her jacket") points at a woman, and that is the trap: *sa* agrees with *la veste*, not with the owner. The deduction is « *sa* veste = la veste de ___ » with portrait tiles. This turns the classic learner mistake into the red herring.

**3D. Plus / pas / jamais.** « Je ne fume **plus** » means they used to smoke, so the old cigarette case could be theirs. « Je ne vais **jamais** à la plage » contradicts an earlier chat (« Le mardi, je vais à la plage »). The key word comes at the end of the sentence, and spoken French often drops the *ne*. Tiles stay A1: *Avant : oui. Maintenant : non.*

**3E. Le chiffre écrit (written vs spoken numbers).** On the phone someone says « quatre-vingt-dix-sept ». The note reads **4 20 17**, so whoever wrote it doesn't know French numbers. Variant: *nonante* shows a Belgian or Swiss writer. The note is drawn by the engine.

**3F. Vert / verre / vers (homophones).** The phone call says « vers minuit » and the clerk's telegram reads « VERRE MINUIT ». The player restores the meaning with picture tiles 🟢 / 🥛 / ➡️, then realises that only someone who *heard* the call knows the place. Plant each meaning harmlessly beforehand; *vers* is at the A2 edge.

**3G. Qui dit tu à qui ?** A notebook grid where the player marks *tu* or *vous* for each pair. One cell breaks the pattern: two "strangers" say *tu* in an overheard moment (3A). Medium cost (grid widget). This could be the core of the tu/vous pitch in the themes file.

**3H. Le premier mot (concordance).** Tap a notebook word to see every line it was heard in, with the speaker. Then: « Qui dit *poison* en premier ? », meaning before anyone told them. `build.py` builds the word → line index. Introduce it on a harmless word (« Qui dit *parapluie* ? »).

**Grammar-as-clue curriculum (proposed order):**

| Case | Features |
|---|---|
| 3 | Pronoun slip (3B), son/sa (3C); the concordance tool (3H) |
| 4 | Overheard lines (3A), written vs spoken numbers (3E): the first case where text isn't given |
| 5 | Negation (3D) + homophone telegram (3F): the first deduction that chains two features |
| 6 | tu/vous grid (3G) with an overheard key cell; one deduction needs three earlier features, and earlier features return as decoys |

---

## 4. Direction C: investigation as play (agency, less hand-holding)

**4A. Le carnet fermé.** Same as 2A (both angles chose it as their top pick). Case 3 would make the first pairing a tutorial with Isidore: « Ça… et ça. Ça ne va pas ! »

**4B. Le témoignage (press / present).** A key witness's statement is played sentence by sentence. On any sentence the player can **Insister** (the witness adds a detail) or **Montrer** a card. The right card *on the right sentence* breaks it; anywhere else it gets « Et alors ? ». Isidore counts the sentences so each one is a step you can name.
> « À dix heures, je suis au café. » → « Je bois un thé. » → « Je ne vois personne. »

**4C. Le témoin muet.** « Je ne parle pas. » Unlocking her depends on *who* asks (bring Toto), *what* you show (her lost cat's collar) or *where* you talk (away from her husband). It is planted by « Elle aime les chats ». Low cost (`gate` on people).

**4D. L'horloge (limited actions).** « Le bateau part à midi. » Each question costs 5 minutes and each move costs 10. Suspects leave at fixed times, and the player chooses rooms on a small map. Safety net: every critical clue has two routes, and when time runs out Isidore's « Personne ne part ! » lets play continue at a lower rank. It practises clock times constantly.

**4E. Les questions en tuiles.** The player builds the question: [Vous voyez qui] + [à dix heures | à onze heures] + [dans le jardin | dans la cuisine]. Only one combination gets the key answer, and the rest get short natural replies. About 12 questions instead of 3, using only heard French. Voice lines grow about 3×.

**4F. Le tableau (hypothesis board).** Portraits with Où / Quand / Pourquoi rows. The accusation needs three pinned cards: *l'occasion, le mensonge, le mobile*. There are no sentence frames, so the player builds the argument. High UI cost (3–4 days). This is the late-game replacement for fill-the-blanks.

**4G. Le chapeau d'Isidore (hint economy and consequences).** Three hint tiers and an end stamp: **Commissaire ★★★ / Inspecteur ★★ / Stagiaire ★**. A wrong accusation has consequences: the accused protests, the real culprit moves an object (a small second search), and the rank drops. The player can always retry. Hints never stop, so a zero-French player is never stuck.

**Difficulty modes:** *Inspecteur* keeps 🔎, a generous clock and free tier-1 hints. *Commissaire* hides 🔎, closes the notebook, tightens the clock and drops the « Regardez bien ! » label (the scene just pauses).

---

## 5. Direction D: new puzzle types and set pieces

**5A. Le registre (documents to cross-check, top-2 pick).** Engine-drawn papers of 10 rows or fewer: a hotel register, a timetable, a menu, a receipt, a small ad. Nothing is flagged. The player pins rows and links two of them.
> Registre : *Chambre 12 — M. Roux — arrivée : 18 h.*
> Horaire : *Lyon → Annecy : départ 16 h 40, arrivée 19 h 10.*
> Roux : « J'arrive de Lyon. En train. »

Every row is read aloud on tap. All engine-drawn (rule 5), and it can be reused in every case. About one art job.

**5B. Le plan.** A top-down plan of rooms with a time switch (20 h / 21 h / 22 h). The player places portraits from testimony, and the one placement nobody's statement supports is the deduction. Tap-to-place on phones. About zero art jobs.

**5C. À travers le mur.** The scene dims to a door with a line of light, and two unseen voices talk:
> « — Tu as la clé ? — Oui, dans ma poche. — Demain, huit heures, au port. — D'accord, mon frère. »

Isidore: « Qui parle ? » The answer comes from earlier plants (who is someone's brother, who says *tu* to whom), never from voice timbre alone. A `listen` step type (same family as 3A).

**5D. Le téléphone (hearing one side).** « Oui, c'est moi. » … « Non, pas ce soir. » … « À la gare. Six heures. » … « Oui. Le sac bleu. » The player rebuilds the missing questions with tiles (*Tu es là ? / C'est ce soir ? / Où ? / Quel sac ?*). Genuine discourse comprehension, using question words the player already knows.

**5E. Avant / après.** The same freeze-frame at *dix heures* and *onze heures*. The player taps what changed (including decoy changes), then states the important one: « Le ___ n'est plus sur la ___. » Nearly free: props and counts are already engine-drawn.

**5F. La lettre déchirée.** Arrange scraps in order (« Rendez-vous » / « sous le pont » / « à minuit » / « — M. »), with one decoy scrap in different ink. Variant: order the witnesses' event cards into a timeline. An acrostic variant exists but is a big jump for A1; plant it harmlessly first. Zero art.

**5G. La reconstitution (top-2 pick, proposed signature for case 3).** Isidore stages a suspect's statement in the real scene. The figures move and an engine clock runs, one sentence per beat:
> « Je ferme la boutique à sept heures. Je prends le pont. Dix minutes. À sept heures et quart, je suis au café. »

At any beat the player can press **« Objection ! »** and pick a reason tile (« Le pont est fermé. », a sign planted earlier). The beats wait for the player, so it isn't a reflex test. It fits Isidore the retired teacher who stages things and never tells. Uses existing places and poses; about 1–2 art jobs (a walking pose).

**5H. Le dossier « La Pie » (across cases).** A recurring fence leaves a calling card and a habit (green ink, a feather, *toujours le mardi*). The drawer screen gets a folder that collects them, with one optional bonus deduction per case, and case 5 or 6 asks the player to link the dossier. It works as spaced repetition. It must stay a bonus: no case may need an earlier one to be solved.

---

## 6. Where the angles converge

Some ideas came up independently in several angles. These are the strongest signals:

- **Notice-to-unlock notebook** (2A = 4A, also recommended by 3 and 5). Three of four angles picked it, or asked for it as a prerequisite.
- **The "objection" verb**, in three forms: Le témoignage (4B), Objection ! against a wrong arrest (2G), La reconstitution (5G). All three are one mechanic: *catch the false sentence and show what disproves it*. Build it once as a `press` step type and give it three stagings.
- **Listening without text** (3A L'oreille, 5C À travers le mur, 5D Le téléphone). This is one `heard`/`listen` step type. It tests a skill the game doesn't test yet, and it fits comprehensible input best of all.
- **Grids** (2B timeline, 2D suspect board, 3G tu/vous, 5B plan). One grid widget, four uses.

So the whole brainstorm reduces to about **four engine features**: the notice-to-unlock notebook, the objection step, the listening step and a grid. On top of that come script-only techniques that cost nothing: the innocent liar, the flipped clue, pronoun and possessive slips, negation, homophones and written numbers.

## 7. A possible ramp (one guide rail removed, one new verb added per case)

| Case | Removed | Added |
|---|---|---|
| 3 | « Regardez bien ! » on one freeze-frame; half the sets start hidden | **Le fil rouge** (tutorial pairing) · one **innocent liar** · the **objection** verb debuts as a reconstitution · graded hints + ★ ranks · grammar: pronoun slip / son–sa |
| 4 | 🔎 marker; every set starts hidden | **Listening step** (overheard lines) · timeline **grid** · one **flipped clue** · documents to cross-check · wrong accusations have consequences |
| 5 | Linear room order | Clock + small map · tile-built questions · suspect board · a mid-case **wrong arrest** to overturn · two features chained in one deduction |
| 6 | Fill-the-blank frames for the accusation | **Hypothesis board** · tu/vous grid · one deduction needs three earlier features · Commissaire mode recommended |

**Rules that hold throughout:**
- New logic, not new words.
- Every frame that matters is heard 3+ times first.
- Every critical clue can be reached by two routes.
- Hint tier 3 always exists.
- Isidore points and counts, never answers.
- Clue-critical facts stay engine-drawn.

## 8. Rough costs
- Script-only techniques (2C, 2E, 3B–3F): free.
- Engine:
  - Notice-to-unlock notebook: about 2 days.
  - Objection step: medium.
  - Listening step: small.
  - Grid widget: medium–high, mostly the phone layout.
  - Hypothesis board: 3–4 days.
- Art: almost everything is engine-drawn. Case 3 with reconstitution and documents needs about 2–3 new jobs (about $0.45).
- Voice: a few dozen extra lines (under $0.10). Tile-built questions roughly triple the hub voice lines.

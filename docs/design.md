# Game design — Les Enquêtes de l'inspecteur Ménard

## The promise
*You start with no French. By the end of the case, you understood a whole crime story in French — and you solved it.*

## Pillars
1. **Comprehension is the gameplay.** Every puzzle is solved by understanding French: grammar, numbers, words, contradictions.
2. **Grammar is evidence.** A single letter (*prête*) clears a suspect. The player remembers the grammar because it solved a crime.
3. **Fair play.** Every clue is planted early in an innocent context and can be replayed (*Souvenirs*).
4. **Isidore is a teacher, not an oracle.** A retired schoolteacher turned detective: slow, theatrical, gestures, counts out loud, never gives the answer.
5. **Comprehensible input first, output late.** Players recognize and choose for many cases before they ever produce French.

## The core loop
| Mode | What the player does | CI purpose |
|---|---|---|
| **Regarder** (story panels) | Taps to advance; taps anything to hear its name (it goes into the notebook) | Massive, image-supported input |
| **Questions d'Isidore** | Answers quick checks by tapping numbers, faces, objects | Comprehension checks that feel like being a good assistant |
| **Regardez bien !** | Freeze-frame; explore freely. Some contain clues, some don't | Attention; plants visual clues without flagging them |
| **Interroger** | Où ? Quoi ? Qui ? to each witness; *Montrer* an object to someone | Repetition of the same structures with different people |
| **Le carnet** | Fills French sentences with word tiles; set-level feedback ("Deux erreurs") | The deduction *is* the comprehension test |
| **Souvenirs** | Replays any past scene | Re-listening is learning; keeps the puzzle fair |
| **La réunion** | Names the culprit and the diamond's hiding place; then hears Isidore narrate the solution | The reward: understanding a full explanation in French |

## Difficulty and hints
- Deductions give feedback **per set** only ("Une erreur"), so players can't brute-force one blank at a time.
- 💡 *Indice* names the clue (or the memory) behind the first wrong blank, without giving the answer.
- *Pardon ?* → simpler rephrase (if the line has `simple`), otherwise a slower read.
- No fail states. A wrong answer makes Isidore raise an eyebrow and rephrase.

## Case 1 logic (La Valise rouge)
| Step | Clue | Where it's planted | Where it pays off |
|---|---|---|---|
| A woman is involved | *prêt / prête* | S02, ticket check | Telegram: « Tu es **prête** ? » (D1) |
| Odette is innocent | The player was with her | S05, dining car (with a check: *Qui est ici ?*) | Hub: Odette « avec vous ! » (D2) |
| The doctor is innocent | Corridor + closed curtain | S04 (*Je fume. Dans le couloir.*) | Hub: doctor + conductor (D2, D3) |
| Germaine lied | *Il pleut. Toujours.* | S01 (Isidore's joke) | Toto: « Elle dit : le soleil ! » (D3) |
| Where is the diamond | 3 → 4 balls of wool | S02 (Isidore counts 3), S06 (counts 4) | Notebook (D4); Toto: « Elle est lourde ! » |
| Bonus: who is J.? | *Jules, mon assistant* | S01 (Bastin) | Ticket "J. Grosjean" + label "G. Grosjean" (D5) |
| Bonus: not his grandma | Toto says *Madame Germaine*, never *grand-mère* | S02 | Finale: « C'est la voisine ! » |

Red herrings: Odette (identical suitcase, her dress in his), the doctor (gave the pill, alone in the corridor), the sweet old lady herself.

## Level progression (series plan)
| Case | Level | Grammar as evidence | Setting |
|---|---|---|---|
| 1 · La Valise rouge | A1 | gender agreement, numbers, *il pleut* | Train Ostende → Bruxelles |
| 2 · Le Tableau disparu | A1+ | possessives, rooms of a house, times | A Brussels boarding house |
| 3 · Meurtre au Grand Hôtel | A2 | passé composé vs imparfait alibis, *tu/vous* | Geneva lakeside hotel (Swiss French) |
| 4 · L'Héritage | A2+ | family tree, comparatives, letters | Liège |
| 5 · Le Rapide de Marseille | B1 | reported speech, conditional, *septante/soixante-dix* | Paris → Marseille |
| 6 · Le Café des Arts | B1+ | subjunctive (doubt), gossip vs testimony | Montmartre |
| 7 · La Lettre anonyme | B2 | register, passé simple, a forged style | Lausanne |
| 8 · Le Milieu | C1 | argot, verlan, wordplay | Marseille |

Isidore is Parisian, so he notices regional French (*septante, nonante, huitante, une drache*). Regional words become clues from Case 3 onward.

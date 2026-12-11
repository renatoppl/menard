# Darker cases: Paris and the catacombs (brainstorm, 2026-12-10)

Mood and general ideas only, not scripts. The brief from the owner: a case with a **darker theme and a darker turn**, set in **Paris**, with **at least one scene in the catacombs**. Ménard is called to Madame de Kerbriand's Paris residence, and something takes him underground. The tone should be darker than cases 1 and 2 but still light, still *ligne claire*, still Hergé-like.

**The solutions are at the bottom of this file, under a SPOILER heading.** Everything above it is safe to read.

**Mood images** (Nano Banana Pro, 2 images, $0.148): `art/generated/PITCH3-A.png` (the opened cellar wall, G) and `art/generated/PITCH3-B.png` (the ossuary gallery, G and H). Prompts in `art/jobs-pitch3.jsonl`.

(Madame's name in the case 2 bible is **Adélaïde de Kerbriand**; I've used that spelling.)

---

## How "dark" works here (the dial)

Hergé's darkest albums (the Inca mummy curse, the Black Island, the Unicorn's cellar) are scary because of **atmosphere and what you can't see**, never because of what is shown. The same rules here:

- **Fear is darkness, silence and being lost.** Nobody is hurt on screen. No blood, no weapons drawn at the player. The danger is a lamp going out, water in a gallery, a gate that shuts, a missing person.
- **Dread comes from sound.** The engine already plays voice + ambience. Dark scenes can be **audio-first**: a near-black picture with only a lantern pool, and the player must *understand the French they hear* to find the way. That is comprehensible input at its most urgent, and it fits our design rules (every clue spoken earlier in a harmless context).
- **Every scare has a comic partner.** Madame marches down first, cane raised. Toto narrates. Isidore counts the skulls. The scare is released by a joke within one beat.
- **The monster is always explained**, like Hergé's curses. The "ghost" is a person, and the person is a human motive.
- **Palette:** the albums so far are bright. Paris underground is deep ink-blue, umber and near-black with **one amber lantern pool**, and the surface Paris is wet grey, gaslight yellow and chrysanthemum bronze.

**Era check (1934–35):** Paris Ossuary (the "Catacombes", entrance at Place Denfert-Rochereau) was a real tourist visit, and visits by candlelight on special days were a tradition. The underground quarries have been inspected since 1777 by the *Inspection générale des carrières*, and the old galleries carry **street-name plaques that match the streets above**. Electricity is in the ossuary visit only in part, so oil lanterns and candles are period-correct. The Métro exists (lines 1–10, closes ~1 am). Toussaint (1 Nov) and the Jour des Morts (2 Nov) are when Parisians carry chrysanthemums to the cemeteries: a ready-made, **secular-folk** season for the story (no church scenes, as in the Arab-world pitch's "no religion" rule).

## Where Ménard comes from
Isidore is Parisian (11th arr., ex-schoolteacher). This is the first case **at home**: his old street, his bakery, the corner café where nobody believes he is a detective. A nice change of colour from cases 1–2, and a chance for Toto to see Paris for the first time.

---

## G · *Le Bruit dans la cave* (the house, the knocking, the descent)

**Place & date:** Madame de Kerbriand's Paris house, **rue de la Tombe-Issoire** (14th; a real street, on top of the old quarries), night of 1–2 November 1934, Toussaint rain. **Level:** A1+. **Grammar as evidence:** **directions and ordinals** (*tout droit, à gauche, à droite, en bas, la deuxième porte*) + counting.

**Logline:** Every night at eleven, something knocks under Madame's house: three knocks, a pause, two. Her cook says it is the Ankou, the Breton death, and his cart is creaking. Madame says it is nonsense and wants it stopped before breakfast.

**Hook:** A telegram reaches Isidore: *« Venez à Paris. Il y a un bruit dans ma cave. »* He gets off the train at Montparnasse in the rain, among stalls of chrysanthemums. Toto, who has never seen Paris, asks for the Eiffel Tower and gets a cellar.

**Cast:**
- **Madame de Kerbriand**: in Paris for Toussaint, back in her town house. Fearless, commanding. This time she is the bravest person in the cellar, and she is *annoyed* by the dead.
- **Maïwenn**: the cook from case 2, now terrified in Paris. Breton folklore (the Ankou's creaking cart) is her whole worldview. Funny and a little sad.
- **A missing man**: a young notary's clerk who came to the house three days ago and has not been seen since. His bowler hat is in the cellar.
- **The concierge**, **the neighbour (a printer)**, and **a nephew** who is too nervous. Suspects with a reason each to lie.
- **A Paris gamin** (a street boy, Toto's rival and then friend) who knows the old galleries because he plays there. He is the only one who has been underground.

**Mood:** wet cobbles, gas lamps, fog, steam from a café window, crisp black umbrellas; inside the house a thick quiet. Underground, deep blue-black with one amber lamp. The ossuary walls are stacked orderly like firewood, which is **uncanny and calm rather than gory**.

**Shape of the story (three acts):**
1. **Above ground.** Isidore interviews the house. Every character says *when* they heard the knocks (clock times, counts: the A1 core). Nothing is explained to the player; the knocks pulse on screen and in the audio.
2. **The cellar and the stair.** A bricked-up wall has been opened from the other side. Count the steps (the engine counts aloud). Plaques on the gallery walls name the streets above: the player can *place the house on the map*.
3. **The dark gallery (the darker turn).** The lamp goes out. **A black screen with only voices**: someone calls from far off, through a pipe, and gives directions in A1 French. The player chooses a direction tile at each junction, and a wrong turn only leads back (never a death). Then the ossuary, a locked gate, a rising puddle, and the knock, close now.

**The puzzle dynamics it can use** (see `puzzle-dynamics-brainstorm.md`): the player must **decide what matters** from a pile of recorded statements (who heard what, when); the "ghost" appears three times, and only one of them is real.

**Engine-drawn (never in the art):** the knock rhythm, step counts, the street plaques, the map of the cellar and the gallery, junction arrows, the clock, the candle length.

**Art:** ~16 images. Cellar, stair, gallery, ossuary hall, two rue backgrounds, the Paris kitchen, six new poses (Maïwenn scared, the gamin, the clerk, the printer, the nephew, the concierge). New: the **Ankou's cart** as a cartoon (Maïwenn's imagined version).

**Risks:** (1) the darkness scenes need an audio-only look that still works on a phone; (2) skull walls must stay **stylised** (rows and crosses, no faces); (3) the Breton Ankou must be kept as a **folk figure**, with no church or prayer; (4) the "ghost" must be fair and explained.

---

## H · *Huit bougies* (the candlelit visit, the headcount)

**Place & date:** Paris, a private candlelit visit to the Ossuary on the evening of 2 November 1934, organised by Madame de Kerbriand (a patron of the Ossuary's restoration fund). **Level:** A1+. **Grammar as evidence:** **numbers to 20, times, and *plus long / plus court*** (comparing candle lengths).

**Logline:** Eight guests go down the spiral stair, each with a candle. Isidore counts them: eight. In the far gallery a draught blows every flame out for a minute. When the candles are relit, Isidore counts again: **nine**.

**Hook:** Madame hands Isidore a candle at the top of the stair: *« Vous êtes le huitième. »* Toto is told to stay at the gate (and does not).

**Cast:** Madame; **old Monsieur Gaudin**, the guide (a retired quarry inspector, with a ring of keys); a **young archaeologist** with a notebook; a **journalist** who whispers to nobody; a **doctor**; a **pair of newlyweds** who chose the wrong honeymoon; a **veiled lady**; and the **ninth person** nobody remembers entering.

**Mood:** the most contained and the most "Agatha Christie". A line of eight little flames going down a spiral, then a long gallery of bones and one clue in every candle. A joke every ten seconds, because the dread is high.

**The idea that carries it:** **candle length is time.** Each guest's candle is drawn by the engine at its real burned length. The ninth candle is the **wrong length**, so the player must *notice and compare* (this is a pure A1 observation puzzle, with *long/court/plus* as the only new grammar), then connect it to the times people gave earlier in a harmless context.

**Engine-drawn:** the candles (length = burned minutes), the headcount, the ledger of names, the clock, the route.

**Art:** ~12 images. The stair seen from above, the ossuary hall, the long gallery, nine guests as poses (eight new + the ninth), a close-up of the keys.

**Risks:** a ten-person cast is a lot for A1 voices (~8 distinct voices); the "closed circle" format risks being static unless the route and the dark keep moving.

---

## Recommendation

**Do G, and steal H's candle-length idea for one puzzle in act 3.** G is the right darker turn for the series: it starts at home in Paris, uses the cast the player already loves (Madame, Maïwenn), and has the best use of our unique tool (audio-first darkness for comprehensible input). H is a great single set-piece but a thinner story; as its own case it needs a larger cast.

If you want a lighter, quicker next step, **G's act 3 can be prototyped on its own** (the black-screen gallery with spoken directions) before committing to the whole case, since it is the riskiest piece for the engine and for phones.

**Suggested next steps:** decide G vs H · pick the culprit direction in the spoiler section (or ask for another) · one design pass for the audio-only scene · then the usual `docs/new-case-checklist.md`.

---

## SPOILER: solutions (stop here if you want to play these blind)

<details><summary>G · Le Bruit dans la cave</summary>

G was developed into case 3 (`script/case3.json`), and the story changed a lot on the way. The pitch's original solution is withdrawn; the real one lives only in the case file.

</details>

<details><summary>H · Huit bougies</summary>

**The ninth person:** the **guide's own double**, a man who slipped in while the lights were out, because he was already hiding in the gallery since the afternoon (his candle is **half burned**, much shorter than the others', which were all lit together at the stair). He is a **forger's courier / a man wanted by the police** using the visit as a way to leave the quarries unnoticed by blending into the group of eight.

**How the player finds him:** compare the candle lengths (his is the shortest); match the times people gave earlier (*« à huit heures »*) to when each lit their candle; the ninth has no name in the ledger.

**Why the dark:** he blows the flames out (a draught from a gallery he opened), so he can join.

</details>

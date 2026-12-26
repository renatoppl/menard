# Le Passager du brouillard — design notes (case 7, A2)

**Status:** built (2026-12-22) as `game/dist/case7.html`. `script/case7.json` is the source of truth; where these notes differ from it, the JSON wins (for one, the child is Colette, not Toto). The seed is idea T of `script/ideas/a2-brainstorm.md`.

**Mood images** (Nano Banana Pro, mood only, not game art):
- `art/generated/PITCH-A2-ALP.png`: the cabin stopped above the fog.
- `art/generated/PITCH-T-MATIN.png`: Saturday morning on the summit terrace.
- `art/generated/PITCH-T-NUIT.png`: the night of the storm in the hotel salon.

The prompts are in `art/jobs-pitch-a2.jsonl` and `art/jobs-pitch-t.jsonl`. The two new images cost $0.147; the running total for all batches is $3.257.

Where they miss:
- **Morning:** the station and cabin look a little later than 1930, and Faure has grown a beard. Faure carrying the long bag up the outside stairs came out as asked: a hidden clue in plain sight.
- **Night:** Isidore looks sideways instead of up at the trapdoor, and two women are writing instead of one.

**Sections 1–4 are safe to read. From section 5 on, everything is the solution.**

**Owner's decisions (2026-12-21):**
- **A new child instead of Toto:** **Colette Arnaud**, 8, Delphine's daughter. She is part of her mother's cover ("the doctor said: mountain air for her cough"), and she keeps half-giving it away (*« Maman, tu es journaliste… maintenant ? »*). Every Toto moment in this file belongs to her: the steps on the roof, the violet and the tobacco, the ghost, the cough. Félix stays as the summit's own child.
- **Two culprits:** kept.
- **The real Brévent line:** kept.
- **Delphine:** written so she can come back as a recurring rival (*« À la prochaine fois, inspecteur. »*).
- **Marcel's ending (my choice):** he owns up, pays his debt back little by little to the court, and Josette makes him swear off the casino. Isidore: *« Dire la vérité, c'est le plus difficile. »*
- **The script** (`script/case7.json`, drafted by `tools/make_case7.py`) is now the source of truth. Where it differs from this file, the script wins.

**Revisions after the first blind-solve audit (2026-12-21).** The auditor solved the draft with high confidence, mostly because the notebook gave the conclusions away. Changes:
- **The notebook** states facts only, and every conclusion sits in a blank. The motive set (*Pourquoi ?*) and the bonus (*Les petits mensonges*) stay hidden until the other sets are solved. The skis and the ghost are now two separate sets, so no title links the ghost to Faure.
- **The auxiliary is load-bearing.** Félix: *« Papa a monté la malle de Madame Faure. Et Madame Faure, elle, est descendue. Par le petit escalier. »* Mollard (honest but wrong): *« Le levier est descendu. Tout seul ! »* The notebook asks who *a descendu le levier*. The little staircase from the hotel to the machine room is planted on the Saturday tour, and the hotel and the station are *« la même maison »*.
- **Mathurin's sighting** is now possible: he came to the back door at 17:30 to deliver Mollard's tobacco (arranged in a whisper on Saturday morning), and saw a man on the roof as the cabin slid into the lit station. He found the coat afterwards, further down. He no longer walks up from Planpraz.
- **Félix** was in the hall at 17:10, then at the telescope, and saw nothing in the fog.
- **The letter's purpose:** Delphine says La Prévoyante pays double for an accident and nothing for a suicide. A threat, then a fall, rules out suicide. Isidore says so in the finale.
- **New plants:** Faure's satchel (*sacoche*, Friday) and the brigadier handing it to Isidore (Sunday); Faure sneezing at lunch, so the finale's *« À vos souhaits, monsieur Faure »* is a callback; the purpose of the skis (to leave on Monday, down the other side) is said in the finale.
- **Quieter:** Faure no longer studies the hatch. He takes the corner without naming the hatch, and the seating plan shows it. Rey's hub line is about Faure checking his watch, and Isidore no longer raises an eyebrow at *« Edmond est tombé ! »*.
- **Red herrings last longer:** Josette sticks to *« Je l'ai vu ! »*, and Marcel is released only *« pour le moment »*.
- **The A2 French** fixes the auditor listed are in (*le courant s'est arrêté*, *la poste*, *pendant une minute*, *sacoche*, and so on).

---

## 1 · The case in one paragraph
A cable-car engineer receives an anonymous letter: *« Si vous montez samedi, vous ne descendrez pas. »* He invites the famous Inspecteur Ménard to Chamonix to protect him. On Saturday at five o'clock the last cabin of the day climbs to the Brévent. Halfway across 1,320 metres of empty air, with no pylon, the cabin stops in the fog and the lamp goes out. A window bangs open and somebody cries out. When the lamp comes back on, the engineer is gone. Eight people were in the cabin, Isidore and Toto among them, and seven arrive. That night a storm shuts the mountain, and everyone is stuck in the little hotel at the top until the wind drops.

## 2 · Setting
**Checked:**
- **The line.** The Brévent cable car was built in two sections: Chamonix → Planpraz (1928, seven concrete pylons) and Planpraz → Brévent (1930). The upper section crosses **1,320 m with no intermediate pylon**. The original cabin was built by a Chamonix workshop. The summit, at about 2,525 m, was *the* fashionable viewpoint for Mont Blanc. Sources: [chamonix.net, 100 years of the Brévent cable car](https://www.chamonix.net/english/news/brevent-cable-car-100-years-history) and [remontees-mecaniques.net](https://www.remontees-mecaniques.net/bdd/reportage-4839.html).
- **Swiss tobacco** was smuggled into Haute-Savoie until the late 1950s ([Annecy, history of the smugglers](https://www.annecy-ville.fr/2023/11/histoire-contrebandiers-haute-savoie/)).
- **Dates:** in 1935, 15 February is a Friday, 16 a Saturday and 17 a Sunday.

**Invented:**
- The little hotel with rooms at the summit station, the machine room, the attic and the people.
- The council's vote on a *new* line to a made-up peak, *l'Aiguille Grise*.
- No real accident happened on this line in our story. If the owner prefers, the line can get a fictional name.

**To check:**
- The cabin's size, and whether a conductor rode in it.
- Where the machine room of the upper section was.
- What stood at the summit in 1935.
- The sunset time (about 17:00 legal time by my estimate, since France kept GMT in winter).
- How a death without a body could be declared in 1935 France.

**Look:**
- Above the clouds: dazzling sun and violet shadows.
- Below: the grey sea of fog.
- At night: the orange firelight of the salon against a blue blizzard.

**Sound:** the hum of the cable, the clack of the carriage, wind, the telephone bell between the cabin and the station, a sled on snow, a fire, the storm.

## 3 · Cast (as the player first meets them)
| Code | Who | First impression |
|---|---|---|
| ISI | **Isidore Ménard** | Hired as a bodyguard, which is not his job. Vertigo. Counts everything. |
| COL | **Colette Arnaud**, 8 | Delphine's daughter, "in the mountains for her cough". A good nose, and no idea how to keep a secret. |
| FEL | **Félix Mollard**, 10 | The summit mechanic's son. Owns the brass telescope (*« Avec la longue-vue, je vois tout ! »*) and the sled. |
| MOL | **Joseph Mollard** | Mechanic and porter of the summit station. Runs the machine, carries the luggage, says little. |
| JOL | **Monsieur Joly** | The conductor of the upper cabin. Counts heads, punches tickets, keeps the telephone to the station. |
| FAU | **Edmond Faure**, 52 | Engineer, *Faure & Cie, Grenoble*. Loud, rich, in a huge wolf-fur coat. Has received the letter. *« Je ne skie pas. Je suis ingénieur. »* |
| HEL | **Hélène Faure** | His wife. Tall, elegant, migraines, violet perfume. |
| REY | **Armand Rey** | The rival engineer from Lyon. Thin and precise. Thinks Faure's cable is too thin, and says so loudly. |
| DEL | **Delphine Arnaud** | "Journalist" from Paris, with a cloche hat, a camera and too many questions. |
| MAR | **Marcel Pelletier** | Young husband on honeymoon. Nervous, charming, owes Faure money. |
| JOS | **Josette Pelletier** | His wife. Romantic, and sure of what she saw. |
| MAT | **Père Mathurin** | Old guide. Hates cable cars (*« La montagne, c'est à pied ! »*) and carries a flask of génépi. |
| GAI | **Brigadier Gaillard** | Chamonix gendarmerie. Arrests first, thinks later. |

Extras with no portrait: the mayor of Chamonix, and Madame Mollard (an offstage voice in the kitchen).

## 4 · A2 French
**The evidence: the passé composé with *être* or *avoir*.**
- *Il **est** monté* means he went up himself.
- *Il **a** monté le sac* means he carried something up.

The same goes for *descendre* and *sortir*. A small word makes a big difference. Isidore: *« Est… ou a. Un petit mot. Une grande différence. »*

> **Owner note (2026-12-25): the sled is gone from the opening**, and the reason for the two rides is said out loud. The lesson (*est* / *a*) now sits in S03, carried by the suitcases: Colette *« Elle est montée toute seule ? »*, Félix *« Une valise ne monte pas toute seule ! Papa a monté ta valise. »* S01 gives the plan (sleep up there on Friday, down on Saturday for the mayor's lunch, up again in the evening: the Saturday of the letter), S07 and S08 say where we are and where we go. The register is read in the investigation only. The sled ride of the last morning (S18) stays. The script file is right where these notes differ.

The plant comes three times in harmless scenes:
1. **Friday, the porter:** *« Vos valises ? Je les ai montées. »*
2. **Saturday, Félix and Toto on the sled:** *« Toto est descendu en luge ! — Et qui a monté la luge ? — Félix a monté la luge ! »*
3. **Toto:** *« Et la luge… elle est montée toute seule ? »*

**Around the evidence:**
- Testimony in the past (*je suis arrivé, j'ai vu, il faisait noir, il y avait*).
- Negations (*je n'ai rien vu, personne n'est sorti*).
- The *futur proche* in a quarrel (*il va tomber*).
- One *futur simple* to recognize, in the letter (*vous ne descendrez pas*).

**New words:**
- On the line: *le câble, la cabine, le vide, le pylône, la trappe, le verrou, le toit*.
- In the station: *le levier, le courant, la salle des machines, le grenier, la malle*.
- Outside: *la luge, la longue-vue, le brouillard, la tempête, la fixation, cassé*.
- And: *le jambon, éternuer, le tabac, la dette, l'assurance, le tampon de la poste*.

Check them all in the vocab audit once the script exists.

---

# SPOILERS FROM HERE ON

## 5 · What really happened
**Edmond Faure staged his own death, and his wife Hélène helped him.**

**Why.** Faure & Cie is bankrupt. Towns have paid him advances for lines he can't build, and his cable calculations are false. At the council on Sunday, Rey would prove it, and that means prison for fraud.

So Faure made a plan:
- In January he insured his life with La Prévoyante for **500,000 francs, doubled for an accident**, with Hélène as the beneficiary.
- He would "fall" from the cabin over the void, in front of eight witnesses, one of them the famous inspector.
- A court accepts a death without a body more easily when the witnesses are good ones. That is why he invited Isidore, and why he wrote the threat letter himself.
- In a year, Hélène would join him abroad.

**The timeline:**
- **Thursday 14 February.**
  - At 7:00 in Grenoble, Faure posts the anonymous letter to himself, at his own office. The postmark reads GRENOBLE 14-2-35 8 H.
  - It arrives the same afternoon. Faure telegraphs Isidore at once: *« On veut me tuer. Venez demain à Chamonix. »* Isidore and Toto take the night train.
- **Friday 15.**
  - The Faures arrive at the summit hotel at noon. Rey arrives in the afternoon from Lyon, Delphine from Paris. The Pelletiers have been in Chamonix since Monday and come up for the sunrise.
  - At 16:30 Faure meets Isidore and Toto at the valley station and shows them the letter (he keeps the envelope).
  - The 17:00 ride up is uneventful: the rehearsal.
- **Saturday 16.**
  - **7:00.** Faure takes the attic key from the board in the machine room. He takes **Rey's skis** from the ski room in a long canvas bag and carries them up to the attic. They are left there for his escape down the back of the mountain on Monday at dawn. His fur coat leaves grey hairs on the ski rack. Félix sees him on the attic stairs: *« Il a monté un grand sac. »* Faure doesn't know that Rey's left binding is broken.
  - **11:00.** Everyone goes down for the mayor's lunch, except Hélène ("a migraine"), Mollard and Félix.
  - **17:00.** The last upper cabin leaves Planpraz with eight people: Joly, Faure, Rey, Marcel, Josette, Delphine, Isidore and Toto. Faure sits in the far corner, right under the roof hatch. Mathurin is already walking up the path under the line, carrying Swiss tobacco for Mollard.
  - **17:05.** Hélène asks Mollard to carry her heavy trunk up to her room. **17:10** He leaves the machine room. Félix sees it: *« Papa a monté la malle de Madame Faure. »*
  - **17:12.** Hélène pulls the lever. The cabin stops in the middle of the 1,320 m of void, and its lamp goes out. She leaves at once, and her violet perfume stays.
  - **17:12–17:16, in the dark.**
    - Faure opens the window, which bangs as a decoy and lets in the cold.
    - He takes off his coat and lays it on the bench. Marcel, in the dark, reaches into it for his IOU and finds the coat empty.
    - Faure slides the bolt of the roof hatch, climbs onto the roof, and pulls the coat and hat up after him: *« le manteau est monté tout seul »*. Toto hears steps on the roof.
    - He throws the coat and hat into the fog and cries out from above.
  - **17:18.** Mollard comes back, finds the lever down and is sure Félix played with it. He phones the cabin. Joly: *« Un passager est tombé ! »* **17:22** Mollard puts the power back on.
  - **17:30.** The cabin enters the summit station. On the platform, Hélène cries *« Edmond est tombé ! »* before anyone has said who fell. Lying flat on the roof, Faure steps across onto the gallery under the machine-room ceiling and climbs to the attic.
  - **18:00.** The storm begins.
  - **18:30.** Mathurin arrives with the coat and hat. He found them on the snow under the line, and in a gap in the fog he saw *une ombre sur le toit de la cabine*.
- **The night.** Hélène's "untouched" dinner tray comes back empty. At two in the morning Faure, frozen, raids the kitchen for the ham. Toto, on his way to the toilet, sees *un fantôme avec un jambon* and hears *« Atchoum ! »*: Faure caught a cold on the roof.
- **Sunday 17.**
  - At 10:00 the wind drops for an hour. Brigadier Gaillard and the mayor come up, and the storm closes in again.
  - The investigation, two false arrests and the gathering at 18:00.
  - From the ceiling: *« Atchoum ! »*
- **Faure's plan,** which fails: on Monday at dawn, ski down the back of the Brévent on Rey's skis, then take the train to Geneva. With the broken binding he would not have got far anyway.

## 6 · How it misleads: five hypotheses in a row
The player goes through five answers, and the first four are wrong:

| # | Hypothesis | Who believes it | What breaks it |
|---|---|---|---|
| 1 | **An accident.** He leaned out and fell. | Everyone on Saturday night | Isidore: nobody opens that window by accident; it latches from inside. |
| 2 | **A murder by Marcel,** who owed him money and sat opposite. Wolf hair on his glove, the IOU in his pocket, and his wife says he let go of her hand. | Gaillard, who arrests him on Sunday morning | The coat was empty, then "went up". Steps on the roof, a cry from above, the hatch bolt open, boot prints on the cabin roof. Marcel only took back his own IOU. |
| 3 | **A robbery by Mathurin,** who found the coat, is poor, lies about why he was on the slope, and the wallet is missing. | Gaillard, second arrest | His sack holds Swiss tobacco, not a wallet: he is a smuggler, not a thief. His "drunk" story of a shadow on the roof becomes believable. |
| 4 | **A kidnapping or murder by Rey,** the rival. He sat next to Faure, threatened him at lunch (*« … et vous avec ! »*), and his skis vanished the same morning: did he plan an escape? | The player, nudged by Josette's retelling | Rey's "threat" was about the cable car. The skis are the very thing that was taken from him. His calculations give Faure the motive. |
| 5 | **Faure staged his death and is hiding in the building.** Hélène stopped the cabin. | The truth | See the clue map. |

### The minor crimes: every small crime hides a piece of the big one
1. **Rey's skis are stolen on Saturday morning.** This is the tutorial investigation, and it closes unsolved (*« Mystère. »*). It is Faure preparing his escape.
2. **Marcel picks the IOU from the coat in the dark.** It is why he lies, and it is how we learn the coat was empty.
3. **Mathurin smuggles tobacco,** which Mollard sells under the counter. It is why both men lie, and why Mathurin was under the cabin to see the shadow on the roof.
4. **Mollard leaves his post and hides it,** to protect Félix, who he thinks pulled the lever. His lie hides the empty machine room.
5. **Delphine searches Faure's room at night under a false identity.** She is an inspector for La Prévoyante, and her secret holds the motive: the insurance policy.
6. **The ham is stolen from the kitchen.** The "dead" man is hungry.

### The unreliable witnesses
- **Believed, but wrong:**
  - **Josette:** *« J'ai vu Monsieur Faure tomber ! »* It was pitch dark, and her memory filled it in.
  - **Joly:** *« Personne ne peut monter sur le toit. Le verrou est toujours fermé. »* He closes it every morning and didn't check it after.
- **Not believed, but right:**
  - **Mathurin,** with his génépi: *« une ombre sur le toit »*.
  - **Toto:** *« Quelqu'un marche sur le toit ! »*, and later *« un fantôme avec un jambon »*. Everyone tells him he was dreaming.
- **Retellings that change one word:**
  - *« Mollard a monté la malle »* becomes *« Mollard est monté »*, which drops the object and who asked.
  - *« Faure a monté un grand sac »* becomes *« Faure est monté »*.
  - Rey's *« Votre téléphérique va tomber »* becomes Josette's *« Monsieur Rey a dit : vous allez tomber ! »*

The case's moral, which Isidore says at the end: the people nobody listens to (a child, an old drinker, a porter's son) were right.

## 7 · Clue map
| Clue | Planted (harmless) | Pays off | Proves |
|---|---|---|---|
| No pylon over 1,320 m | Friday ride, Joly | The "impossible" fall | Nobody can leave the cabin… except upwards |
| The roof hatch and its bolt | Friday ride, Joly: *« Pour réparer. Moi seul. »* Toto: *« Je peux monter sur le toit ? » — « Non ! »* | Sunday: Joly finds the bolt open | Someone went through the hatch |
| Steps on the roof | — (heard live in the dark) | The dark scene, replayable | — |
| The cry from above | — (heard live; Delphine: *« Le cri vient d'en haut. »*) | Gathering | He didn't go out the window |
| *« Le manteau est monté tout seul »* | Toto's sled joke (*« la luge est montée toute seule ? »*) | Marcel's confession | Faure *a monté* his coat; it didn't fall with him |
| Boot prints in the frost on the cabin roof | The station gallery above the parked cabin, seen on Saturday's machine-room tour | Sunday, from that gallery (the cabin sits under shelter) | Someone stood on the roof |
| Shadow on the roof | — | Mathurin, believable once his smuggling is out | Same |
| The lever: *« On arrête tout »* | Saturday, the machine-room tour (Félix: *« Moi, je ne touche jamais »*) | Mollard's confession | The stop was done by hand |
| *« Papa a monté la malle de Madame Faure »* | The sled game teaches *a monté* + object | Mollard vs Félix | The machine room was empty 17:10–17:18, at Hélène's request |
| Hélène's room was empty | — | Mollard: *« Il n'y avait personne. »* | Her alibi (*« J'étais dans ma chambre »*) is false |
| Violet | Friday, Hélène hugs Toto: *« Ça sent la violette ! »* | Toto at the lever | She touched the lever |
| *« Edmond est tombé ! »* on the platform | — | Gathering (supporting) | She knew who before anyone said |
| The letter's postmark: GRENOBLE 14-2-35 8 H | Where everyone was on Thursday morning: the register (the Pelletiers in Chamonix since Monday), Rey's Lyon newspaper photo, Delphine's Paris office | Envelope in Faure's briefcase | Only the Faures were in Grenoble that morning |
| Rey's skis, broken binding | Saturday: *« Qui vole des skis cassés ? » — « Quelqu'un qui ne skie pas… »* and Faure's *« Je ne skie pas »* | Finale | The thief didn't check the skis; the "victim" planned to ski |
| *« Il a monté un grand sac »* (Félix, 7:00) | Saturday; Faure: *« Mes instruments »* | Sunday | The skis went up to the attic |
| Attic key missing from the board | Saturday tour: the board's labels (GRENIER, CAVE, SKIS) | Sunday | Someone uses the attic |
| Ham, empty tray, *« Atchoum ! »* | Toto coughs but never sneezes (*« Moi, je tousse. Je n'éternue pas ! »*) | Night and gathering | The "dead" man is alive, cold and in the building |
| The insurance policy | Delphine's questions at lunch | Delphine unmasked | Motive |
| *« Votre câble est trop fin »* | Lunch quarrel | Rey's calculations | Motive (fraud) |

**Two-step deductions:**
- He didn't fall + the cabin has no pylon to reach → he went up and stayed with the cabin.
- The machine room was empty + Félix didn't touch the lever + violet → Hélène.
- The skis were in the attic + the key is gone + the ham and the sneeze → Faure is in the attic.

## 8 · The story, act by act
**Act I · Friday evening: *La lettre***
- **S01 · The valley station.**
  - Faure meets Isidore and Toto off the train: *« Protégez-moi, inspecteur. »* The letter is engine-drawn; he keeps the envelope.
  - *« Je ne skie pas. Je suis ingénieur. »*
  - Delphine introduces herself as a journalist. Marcel and Josette are there with their skates.
- **S02 · The ride up** (the lower cabin, then the change at Planpraz, then the upper cabin with Joly). This is the rehearsal:
  - Joly counts *« huit »*.
  - *« Pas de pylône ! Mille trois cent vingt mètres de vide ! »*
  - The hatch, the bolt and the telephone. Toto wants to climb on the roof.
  - Isidore holds his umbrella in both hands.
- **S03 · The summit at dusk.**
  - Mollard: *« Vos valises ? Je les ai montées. »*
  - Hélène hugs Toto (violet).
  - The register (engine-drawn).

**Act II · Saturday morning: *Les skis de monsieur Rey*** (sun above a sea of fog)
- **S04 · The terrace.** Félix's telescope; the sled game, three times. Isidore: *« Est… ou a. »*
- **S05 · The machine room tour.** The wheel, the lever, the telephone and the key board. Mathurin's sack at the back door; Mollard hushes him.
- **S06 · The minor crime** (a small hub, the tutorial).
  - Rey: *« On a volé mes skis ! »*
  - The ski room: the empty slot on the board, grey hairs on the rack, melted snow.
  - Félix's *« grand sac »* line, and Faure's *« instruments »*.
  - *« Qui vole des skis cassés ? »*
  - Delphine was "looking for breakfast" near the ski room (her innocent lie).
  - The set closes: *« Mystère. »*

**Act III · Saturday noon: *Le déjeuner du maire*** (Chamonix)
- **S07 · Lunch, with Mont Blanc in the window.**
  - Rey vs Faure: *« Votre câble est trop fin ! Votre téléphérique va tomber… et vous avec ! »*
  - At the next table, Faure to Marcel: *« Dix mille francs, Pelletier. Lundi. »* The IOU goes into his coat's inside pocket, in view.
  - Delphine asks Faure: *« Vous avez peur, monsieur Faure ? »*
  - The waiter: *« Du tabac suisse ? Interdit ! Mais ici, tout le monde fume suisse. »*
  - Toto coughs.

**Act IV · Saturday 17:00: *Le passager du brouillard***
- **S08 · Planpraz.** A seating freeze-frame (engine-drawn plan). Joly: *« Huit. »* Mathurin walks off into the fog.
- **S09 · The cabin.** Fog, the stop, and *Le noir* (§9). The light comes back on an empty seat and an open window. *« Sept. »*
- **S10 · The summit platform.** Hélène: *« Edmond ! Edmond est tombé ! »* The storm rises.
- **S11 · The door.** Mathurin with the coat and hat, and *« une ombre sur le toit »*. Everyone: *« Vous avez bu, Mathurin ! »*

**Act V · Saturday night: *La tempête*** (the main hub, a closed circle)
- **S12 · The salon.** Witnesses and objects:
  - The coat: the inside pocket and the wallet pocket are both empty.
  - Faure's room: drawings, and the envelope with its postmark.
  - The cabin: window and seat.
  - The machine room. Mollard: *« Le courant a coupé tout seul. »*
  - The register.
  - Delphine dictates a telegram on the telephone: *« Colis tombé. Je reste. »*
- **S13 · The night.**
  - Toto sees the "ghost" with the ham and hears *« Atchoum ! »*
  - He also sees Delphine leave Faure's room with a torch.
  - Breakfast: Madame Mollard (offstage): *« Qui a mangé le jambon ?! »* Hélène's tray came back empty.

**Act VI · Sunday: *Le brigadier***
- **S14 · Gaillard arrives** with the mayor in the lull.
  - From the station gallery, Félix and Toto spot boot prints on the cabin roof.
  - Gaillard arrests Marcel. **Objection** (question steps): the coat, the steps on the roof, the open bolt.
  - Marcel confesses to the IOU and is released.
- **S15 · Second arrest: Mathurin, for robbery.** **Objection:** the sack (Swiss tobacco). Mathurin confesses to smuggling, and his shadow becomes believable. Gaillard decides not to see the tobacco.
- **S16 · Delphine unmasked.** Toto saw her in Faure's room, and her telegram is in code. She shows her card from La Prévoyante, and the policy: 500,000 F, signed on 3 January, doubled for an accident, Hélène the beneficiary.
- **S17 · The machine room.**
  - Mollard: *« Le courant a coupé tout seul. »* Félix: *« Papa… tu as monté la malle de Madame Faure ! »*
  - Mollard confesses: he left his post, found the lever down, and kept quiet for Félix's sake. *« Et la chambre de Madame ? Il n'y avait personne. »*
  - Toto: *« Ça sent la violette. »*
  - The attic hook on the key board is empty.
- **S18 · The letter.**
  - The postmark against the register, Rey's Thursday in Lyon and Delphine's in Paris: who was in Grenoble on Thursday at 8?
  - Rey's calculations: *« Son câble est trop fin. »*

**Act VII · Sunday 18:00: *La réunion*** (the salon, the storm, the mayor, Gaillard)
- The questions:
  1. Who stopped the cabin?
  2. Did Faure fall? (No: *il est monté*, onto the roof.)
  3. Why? (The insurance and the false cable.)
  4. Where is Faure now?
- From the ceiling: *« Atchoum ! »* Isidore: *« À vos souhaits, monsieur Faure. »*
- Hélène: *« Bravo, inspecteur. »*

**Finale: *Le grenier***
- Faure, in Rey's ski cap and on Rey's skis, bursts out of the attic's snow door. The broken binding gives way and he lands head first in a snowdrift (comic, unhurt).
- Mathurin and Gaillard pull him out. Isidore: *« Vous n'êtes pas tombé, monsieur Faure. Vous êtes monté. Et maintenant… vous descendez. Avec le brigadier. »*

**Epilogue: Monday, sun**
- The council chooses Rey's line.
- Marcel will repay his debt, to the court.
- Gaillard about the tobacco: *« Quel tabac ? Je ne vois rien. »*
- Delphine offers Isidore a job at La Prévoyante: *« Non merci. Je suis professeur. »*
- **The sled, the grammar loop closed:** Isidore finally rides it. *« L'inspecteur est descendu en luge ! — Et qui a monté la luge ? — … L'inspecteur ! »*
- **Last picture (Ménard eats):** a fondue at the Mollards' table, Isidore fighting a string of cheese a metre long.

## 9 · *Le noir*: the blackout, line by line
The screen is black, with only the lines; the sounds carry stage directions in French. The scene can be replayed from the notebook as a *souvenir*.
1. *(clac — la cabine s'arrête — la lumière s'éteint)*
2. **Josette:** Oh ! Marcel ! Il fait noir !
3. **Joly:** Ne bougez pas ! Restez assis. C'est le courant.
4. **Toto:** J'ai peur…
5. **Isidore:** Je suis là, Toto. Un, deux, trois… Respire.
6. *(une fenêtre s'ouvre — BANG — un vent froid)*
7. **Rey:** Qui a ouvert la fenêtre ?!
8. **Joly:** Fermez ! Fermez la fenêtre !
9. *(un frottement — « clic » en haut)*
10. **Toto:** Quelqu'un marche sur le toit !
11. **Joly:** Mais non. C'est le vent.
12. *(toc… toc… toc… sur le toit)*
13. *(un cri, en haut, dehors)* AAAAH !
14. **Josette:** Il tombe ! Quelqu'un tombe !
15. **Rey:** Faure ? Faure ! Répondez !
16. **Joly** *(au téléphone)*: Allô ! La station ? Ici Joly. Un passager est tombé !
17. **Mollard** *(au téléphone, loin)*: Quoi ?! … Attendez. Je remets le courant.
18. *(la lumière revient)*

Marcel, on Sunday: *« Dans le noir, j'ai touché le manteau. Il était sur le banc. Vide ! Et puis… il est monté. Tout seul ! »*

## 10 · Notebook, gathering, finale
Draft sets, with the tiles in brackets:
- **D1 · Les skis** (opens Saturday, completes Sunday): *Le grand sac, ce sont [des skis]. Monsieur Faure les a [montés] au [grenier].*
- **D2 · Le cri:** *Monsieur Faure n'est pas [tombé]. Il est [monté] sur le [toit].*
- **D3 · Le manteau:** *Monsieur Faure a [monté] son manteau. Puis il a [jeté] le manteau.*
- **D4 · Marcel:** *Marcel a pris [son papier]. Le manteau était [vide].*
- **D5 · Mathurin:** *Dans son sac, il y a du [tabac]. Il a vu une [ombre] sur le toit.*
- **D6 · La lettre:** *La lettre part de [Grenoble], le [jeudi]. Jeudi, à Grenoble, il y a [les Faure].*
- **D7 · Le levier:** *Monsieur Mollard a [monté] la malle. La salle des machines est [vide]. Le levier sent la [violette].*
- **D8 · Le fantôme** (`hideUntilReady`): *Le fantôme mange du [jambon]. Il [éternue]. La clé du [grenier] n'est pas au tableau.*
- **D9 · Pourquoi:** *Monsieur Faure a une [assurance]. Son câble est trop [fin].*

The tiles answer the meaning, never the grammar side by side: where the evidence is *a monté / est monté*, the tile is a picture choice (a man going up, or a man carrying something up).

**Gathering:** who stopped the cabin (portrait) → what Faure did (*il est monté sur le toit*) → why → where is he now (*au grenier*). It needs two culprits, so it uses `reunion.qMore` (built for case 4).

**Bonus:** *Qui est vraiment Delphine ?* (unlocked by her telegram and Toto's night sighting).

## 11 · Production notes
**Engine-drawn:**
- Every document: the letter and its envelope, the register, Rey's ticket, the IOU, the policy, the telegram.
- The seating plan, the head counts, the key board and the ski board.
- The lever's position, the cabin lamp (on or off), the open window and the hatch bolt.
- The boot prints on the cabin roof, and the clock.

**Engine needs:**
- A "dark" cabin state (a black picture with the lines).
- A roof-print overlay.
- Objections as question steps (`show` already exists).
- The closed notebook (fil rouge) from `puzzle-dynamics-brainstorm.md` would fit this case very well, but the case can also run on today's engine with `hideUntilReady`.

**Art** (about 75–90 images, ≈ $6–7):
- About 14 places: the valley station, Planpraz, the cabin (day, dusk, dark, after), the summit terrace (sun, storm), the salon (night, day), the ski room, the machine room (lever up and down), the attic stairs, the attic, the Chamonix restaurant, and the last picture.
- 12 new characters with 3–4 poses each.
- Props: the coat on a chair, the skis, the ham, the telescope view.

**Voices:** about 900–1,100 lines (≈ $0.50, plus about $0.25 for the transcription check).

**Music:** about 8 Lyria cues (≈ $0.35):
- *Au-dessus des nuages* (bright)
- *Le câble* (suspense)
- *Le noir* (near-silence)
- *La tempête*
- *Le grenier*
- *La luge* (comic)
- the lunch (accordion)
- the gathering

## 12 · Open questions for the owner
1. **Toto or a new child?** He's in the cabin for the steps on the roof and has the nose for violet and tobacco. Félix could do all of it alone.
2. **Two culprits** (husband and wife). The gathering asks for both.
3. **The real Brévent line, or a fictional name?** Its pylon-free span is the heart of the puzzle, and it's real.
4. **Marcel's ending:** pay the court, or a kinder gesture from Isidore?
5. **Delphine:** a one-off, or a recurring rival detective for the A2 season?

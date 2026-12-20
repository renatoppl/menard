# Affaire n° 4 : *Les Treize Desserts* (design notes)

**Level:** A1+ · **Place:** the Mas des Barbaroux, a farmhouse among olive trees near Aubagne, Provence · **Time:** 24–25 December 1934 · **New grammar:** the *futur proche* (*je vais mettre*): a plan versus what really happens.

> **This file contains the full solution.** The owner designs this case himself. These details belong in `script/` and never in docs the owner reads while playtesting (README, docs/review-*, roadmap).

Motto (`meta.motto`): **« Treize desserts… douze. Douze boules… treize. »**

**Read §0 first: it is the story as it is now (v0.2, 2026-12-16).** §1–§13 below are the first draft (v0.1, 2026-12-10): the motive there was a burnt will, and its IDs say `C3-` (the case became n° 4). They are kept for history; where they disagree with §0 or with `script/case4.json`, those win.

---

## 0 · v0.2: Clarisse's secret money (the owner's rework, 2026-12-16)

### What stayed
The mistral and the hat, Titin and the lamb, the tree for Toto, the 12 baubles, the thimble game, Toto's drawing, Mireille's secret santons, Gaston's hunger and the Marseille buyer, the programme (futur proche), the 13 desserts, the drops refused at 22 h, Pépé asleep in his armchair, the shawl, midnight mass, the lamb escaping, Mireille laying the baby Jesus, the mistral on the walk home, « Ma clé ! » at 1 h, the key in the tree as the 13th gold thing, Gaston's nougat (13 → 12), Clarisse's tense lie (« Toto met le petit Jésus »), Isidore's santon and the motto. Clarisse is still the one who opens the strongbox at midnight.

### The truth
- **Background.** Nine years ago Pépé broke with his younger daughter (Toto's mother) when she married a Belgian. She is poor. Clarisse has kept the house for thirty years without a franc of her own.
- **The box.** Pépé keeps the money from his santons (the Marseille santon fair every December) in the strongbox, and writes each sum and the new total in his **cahier** (account book), which is in the box too. He never counts the money: *« Moi, l'argent, je ne compte pas. J'écris dans le cahier ! »* The cahier is the only record of how much there should be.
- **The angel.** For about four years Clarisse has taken one 100-franc note a month and posted it to her sister in an envelope with no name, from Aubagne. She gives Pépé his five drops every evening; he sleeps in his bed; she slips the ribbon over his head, takes one note, puts the key back. Toto's mother calls the sender *« l'ange de Provence »*. Total so far: 5 000 F (the cahier says 8 000, the box holds 3 000 in three bundles of ten 100-F notes).
- **The trigger.** After the desserts Pépé announces: *« Demain… je vais ouvrir mon coffre. Je vais compter mon argent. Et je vais faire un cadeau. À tout le monde ! »* Counted against the cahier, the gap will show tomorrow.
- **Her logic.** She can't put five thousand francs back, but without the cahier nobody knows how much there should be, not even Pépé. So she must destroy the cahier tonight, and she must leave the money: a missing cahier is "Pépé forgets, he's eighty"; missing money is a theft. Midnight mass is the one time the house is empty and she has an alibi.

### Minute by minute
| Time | Clarisse | Gaston | Others |
|---|---|---|---|
| 16 h | Puts a **new** bottle of drops on the mantelpiece, « comme toujours ». Pépé: « Cinq gouttes le soir, et au lit. » | Arrives with Mireille: « je viens une fois par an » | |
| 17 h | | | The village bells ring five; heard at the mas (Toto counts) |
| ~21 h 45 | After the announcement she takes Pépé's glass to the kitchen (the bottle with her): five drops in his vin cuit. Toto sees the bottle in the kitchen by the vin cuit | « Un cadeau ? …Combien ? » | |
| 22 h | Offers the drops openly, as every evening. He refuses (the mass) | | Pépé falls asleep anyway, **in his armchair**; Mireille: « Pépé ne va pas au lit ? » |
| 23 h → 23 h 15 | Shawl on; candles out; everyone walks to church by the road (15 min). She sits on the back bench « près de la petite porte » | Leaves at once, by the road | |
| 23 h 30 – 23 h 40 | | At the mas, eats the black nougat; the key is on Pépé | |
| 23 h 40 – 23 h 55 | | Road back | |
| 23 h 45 | Leaves her shawl on the bench, goes out by the little door, takes the **olive path** (10 min) with her lantern | on the road: they never meet | |
| 23 h 50 | | | Freeze-frame: the shawl on the empty bench |
| 23 h 55 – 0 h 08 | At the mas. As the bells ring midnight she can't lift the ribbon over the head of a man slumped in an armchair: she cuts it. Opens the box, leaves the money, throws the cahier on the Yule log; a scorched page blows back onto the hearth (« … Total : 8 000 francs »). Relocks; can't re-tie the ribbon, so hides the key among the gold baubles: a child's game, nobody punished on Christmas morning | | Pépé half-wakes: the bells, a hand on his neck |
| 0 h 00 | | At the church door: the lamb runs into him | Mireille lays the baby Jesus (Toto is chasing the lamb); from now on Gaston and Titin hold the lamb at **la grande porte**, looking outside (that is how Titin sees the light, and why nobody sees her slip back in behind them) |
| 0 h 08 – 0 h 18 | Olive path back; **Titin sees a little light in the olive trees** | | |
| ~0 h 20 | Back in by the little door, onto her bench | | |
| 0 h 30 | Sings the last carol at the back | | Last carol |
| 0 h 30 – 1 h | The walk home in the mistral (nobody can talk: she never hears about the lamb) | | |
| 1 h | | | « Ma clé ! » → the hub |

Geography: the church is in Aubagne, next to the station (Titin points at it, `C4-S01-TIT-07`), so the station's walking times hold for church ↔ mas. The church picture (BG-eglise4) shows one big door, which is **la grande porte** (Gaston and Titin, `C4-HUB-TIT-OU2`); « la petite porte » by her bench is out of frame. A small side door drawn by the bench would make this visible (new art, not done: it costs credits).

### The clue chain
**A · Who opened the box tonight (main sets N1–N4, réunion)**
1. The tense lie: her programme says *va mettre*; at midnight Mireille laid the baby, but Clarisse says *« Toto met le petit Jésus »* (`CLA_MINUIT`, and again in `PROGRAMME:CLA`).
2. The window: Pépé hears the midnight bells and feels the hand (`PEPE_DORT`; bells heard at the mas planted at 17 h). Gaston's nougat confession puts the key on Pépé at 23 h 30 (`GAS_NOUGAT`); at midnight Gaston holds the lamb at the church door (`TIT_GASTON`).
3. The empty bench at 23 h 50 (freeze-frame), against her « Avec mon châle… Toujours ! » (`CLA_BANC`, `CLA_BANC:CLA`).
4. The olive path is 10 minutes (S01); Titin sees a light in the olive trees after midnight (`LUMIERE`); she comes back by the little door for the last carol.
5. The tree is her game: « Moi, je cherche. Tante Clarisse cache ! » (`TOT_JEU2`); 12 baubles in Toto's drawing (`DESSIN`), 13 gold things in the tree.
6. The ribbon was cut with scissors (`RUBAN`); she carries scissors at her belt (art; the confession lays them on the table and says why: « Minuit… les cloches. Pépé bouge ! J'ai peur. Vite, les ciseaux… Et la clé, dans le sapin. Comme mon dé. », `C4-S10-CLA-08`).

The notebook never names her before the player does: in N4 the blanks are the names (« le châle de ___ », « ___ dit : “Toto met le petit Jésus.” », « À minuit, ___ n'est pas à l'église »), and N8 (the why) stays hidden until N1–N5 are solved.

**B · What she wanted (N5) and why (bonus N8, hidden until N1–N5 are solved)**
1. The box: 3 000 F there, the cahier gone (`COFFRE_ARGENT`). The hearth: « Total : 8 000 francs » (`CAHIER_FEU`). *Le voleur ne prend pas l'argent. Il prend le cahier.* This also turns the player away from Gaston.
2. The envelopes, planted as happy chatter at Aubagne station (S01) and collected when Toto sees the money (`TOT_ANGE`).
3. Gaston comes « une fois par an » (S02) and lives in Marseille: monthly envelopes from Aubagne aren't his.
4. Whoever gives the drops every evening has the key at night (S05).

**C · Support (bonus N6)**: the new bottle (S02) is five drops down (`GOUTTES2`) though Pépé refused his drops (`PEPE_GOUTTES`); the bottle was in the kitchen by the vin cuit after the desserts (`TOT_BOUTEILLE2`).

### Red herrings
- **Gaston**: debts, the buyer, « ta clé… tu dors avec ? », « Un cadeau ? …Combien ? », leaves church at 23 h 15, alone with the sleeping Pépé at 23 h 30, guilty reactions to the money (« Trois mille ? C'est tout ? …Ce n'est pas moi ! »). Cleared by: the lamb at midnight, his own nougat confession (key still on Pépé at 23 h 30), the thief leaving the money, and « une fois par an ».
- **Toto** (Clarisse's cover: the key in the tree like a game): cleared by « Moi, je cherche. Tante Clarisse cache ! », by being in church from 23 h 15, and by the key on Pépé at 23 h 30.
- **Mireille**: up at night making santons (« La nuit. En secret. »), lightly; cleared by being Mary at the crib at midnight and by the envelopes (she lives in Marseille).

### Choices made where the brief said "proposed"
- The « ange de Provence » plant is at Aubagne station, sparked by the station sign (Toto knows the name from the envelopes); Isidore only jokes about it.
- « Une fois par an » is Gaston's own jolly line at the introductions (S02).
- The bottle is new at 16 h (S02) and stands « sur la cheminée, comme toujours », so « dans la cuisine, après les desserts » (Toto) means it was moved.
- The armchair, not the bed, is shown by Pépé's « Cinq gouttes le soir, et au lit » (S02) and Mireille's « Pépé ne va pas au lit ? » (S05).
- The light is seen by Titin, at the church door, after midnight (her way back); he answers it under « Quoi ? ».
- The shawl became a show item through Clarisse's « Où ? » answer (`CLA_BANC`).
- Toto's letter (B6) moved to the ending: on Christmas Day he gives Clarisse a letter from his mother, « Pour Noël », and she reads « Merci, Clarisse. Merci pour tout. » No plant in S02, so Clarisse is not stacked with clues early.
- Mireille's optional « je vois une bougie près du coffre » was left out (hub already full).
- S06 now starts at 23 h 15 (leave at 23 h, road 15 min); `TIME-23h10` is retired.
- Isidore's last word is eating: « Et maintenant… la pompe. Avec la main ! » (the knife joke from supper, done right).
- Kept as the brief asked, though the independent audit questioned them: the drugged vin cuit comes right after the announcement and before the 22 h drops (moving it after the refusal would point straight at her), « Près de la petite porte » is said in church (Fix C3), and `CLE_SAPIN:CLA` still deflects onto Toto (that is what the hidden key was meant to look like).

### Audit fixes (2026-12-16, independent blind solve)
- At 1 h the key was drawn twice (on the sleeping Pépé's ribbon and in the tree): S08 now opens on the awake `nokey` pose.
- The tree key is drawn in iron grey, like Pépé's key in his art (it was gold).
- Two notebook blanks had a second true answer (« rouge » ribbon, « étoile » in the tree): new items N2g, N2h.
- The bottle close-up has a drop scale (one mark = 5 drops), so « il manque cinq gouttes » can be seen.
- Clarisse's character emoji was a key; now a basket.

### Réunion
1. « À minuit, qui ouvre le coffre ? » → Clarisse · 2. « Et cette nuit, la clé du coffre… elle est où ? » → dans le sapin · 3. « Et à minuit, à l'église… qui met le petit Jésus dans la crèche ? » → Mireille (`reunion.qMore`, a small generic engine addition).

### Ending (S10–S11)
Isidore walks through the drops, the nougat, the bells, the lamb, the tree, the programme, the bench and the olive path, then the box: the thief left the money and burnt the cahier, *pourquoi ?* Eight thousand in the cahier, three thousand in the box. Gaston: « Je viens une fois par an ! » Isidore asks Toto about the envelopes; Toto connects: « Un ange de Provence… Tante Clarisse ? » Clarisse lays her scissors on the table and confesses in short present-tense lines (thirty years, not one franc; her sister; « Demain, Pépé va compter. Sans le cahier, personne ne sait. »; « Pardon, Pépé. »). Pépé: « Neuf ans… je ne fais rien pour ma fille. Et toi, Clarisse… tu fais tout. » Isidore: a family matter, and it's Christmas. At noon Pépé opens the box in front of everyone, starts to count, stops (« Non ! Je ne compte pas ! »), and gives: Clarisse her thirty years, Mireille the workshop (« Tu vas faire les santons avec moi »), Gaston the nougat, Toto his santon. The letter; « tu es l'ange de Maman ! »; « Toto… demain, je vais écrire à ta maman. » Then Isidore's santon in the crib, the motto, and the pompe. Owner notes (2026-12-17): Pépé changes to the `moved` pose (hat to his chest, no longer angry) as soon as Clarisse says why; after « Joyeux Noël ! » a last picture (place `fin4b`, KEY-FIN-4b): Christmas lunch, everyone at one table, Isidore eating the pompe; Gaston offers him nougat (« Vous aimez le nougat ? », as on the first day), « J'aime le nougat. Et la pompe. Et les figues… », Toto: « Vous mangez tous les desserts ! », Isidore: « Je compte les desserts, Toto. Un par un ! ». The baby Jesus in the manger and Toto's drawing are now art (the engine still draws the drawing's twelve baubles).

### Audio
Changed lines got new IDs (`meta.retiredAudio` lists the 91 retired ones); `audio/voices4-v0.2.csv` lists the 259 new takes (story lines with their slow takes, plus the short notebook, clue, word and expression clips), ready for the batch tool with `--input`.

---

## 1 · The story in one paragraph
Toto, now 7, meets his Provençal grandfather for the first time. His mother married a Belgian, and Pépé hasn't spoken to her in nine years. Isidore, the retired teacher, takes the boy down by train. To welcome the grandson from the North, the old tyrant has done something no Provençal does: he has cut a **huge Christmas tree** and stood it in the big room, next to the crèche and next to his strongbox. At supper Pépé announces *« Demain, je vais lire mon nouveau testament. »* During midnight mass, someone opens his strongbox and burns the new will in the Yule-log fire. When the family comes home through the mistral, Pépé wakes up in his armchair, feels his neck, and shouts *« Ma clé ! »* Isidore has the rest of the night to find out who it was, and the culprit's own *programme de la veillée* gives them away.

## 2 · Mood
- **Look:** a cold, bright Provençal winter with no snow. Hard mistral-blue skies, silver olive trees, ochre walls, black cypresses bent flat by the wind.
- **Inside:** everything glows orange. A huge stone fireplace with the Yule log. Three white tablecloths, three candles, three saucers of green sprouted wheat with red ribbon. The crèche of clay *santons* on the walnut dresser.
- **The tree:** it reaches the beams. Real wax candles, gold baubles on red ribbons, and a gold star that only Isidore can reach without a ladder.
- **Night:** a lantern walk to the village church under a huge sky of stars, the mistral roaring in the cypresses, church bells across the hills.
- **Music:** galoubet and tambourin (pipe and drum), and old public-domain Provençal carols (*Il est né le divin enfant*, *Les anges dans nos campagnes*). A music-box theme for the tree. The case-1 accordion theme for Isidore.
- **Ambience loops:** the mistral (outdoors and in the chimney), the crackling log, sheep bells, the church bells at midnight.

## 3 · Characters

| | Who | Look (for the art bible) | Voice / tics | Secret |
|---|---|---|---|---|
| **Isidore Ménard** | Toto's escort for the holidays | As locked. Never without his bowler hat, even in church (draw him from behind or out of frame there) | *« Il ne pleut pas ! Incroyable ! »* The mistral steals his hat in every outdoor scene. He counts everything | Pépé is secretly modelling a *santon* of him |
| **Toto**, 7 | Pépé's grandson, meeting him for the first time | As locked, plus a winter coat outdoors | The honest witness. Says exactly what he sees and draws everything | None. He is hurt by the solution |
| **Pépé Fortuné Barbaroux**, 80 | Santon-maker and household tyrant | Short, wiry and bent. Huge white handlebar moustache. **Wide-brimmed** flat black felt hat (never a bowler). Black waistcoat, white collarless shirt, wide **red flannel sash** at the waist, olive-wood cane, clay on his thumbs. The strongbox key hangs round his neck on a **red ribbon** | Gravelly and loud. *« Zou ! »* (= *allez !*). Taps his cane on the table | Has written a new will. Is ashamed of the nine-year quarrel with Toto's mother |
| **Tante Clarisse**, 52 | Eldest daughter. Has kept the house for 30 years | Tall and straight, black hair in a bun. Black dress, white lace shawl crossed over the chest, small ribboned headdress (Arles style). At her belt hang her **keys, scissors and a gold thimble** | Clipped and precise. Reads the *programme de la veillée* like a schoolmistress. Secretly tender with Toto | **The culprit.** The old will leaves her the mas |
| **Oncle Gaston**, 45 | The son, back from Marseille, in debt | Stout, slicked hair, thin moustache, striped suit, loud tie, **two-tone shoes**. Always eating | Jovial: *« Oh là là, j'ai faim ! »* Wants Pépé to sell the mas to a buyer in Marseille | **Red herring #1.** Slipped home during mass to eat the black nougat |
| **Mireille**, 17 | Gaston's daughter | Dark braid, simple blue dress, clay under her fingernails. At church: Mary, in a white veil and blue cloak | Shy, few words, lights up about clay | Makes *santons* in secret, better than Pépé's. The new will leaves her the mas, but she doesn't know it |
| **Titin**, about 60 | The shepherd from the next farm | Sheepskin cape, crook, battered felt hat, a **white lamb** under his arm. His sheepdog **Moustique** | *« Peuchère ! »* Brings the lamb to church for the *pastrage* (the shepherds' offering at the crèche) | None. A true witness |

Cast size is 7 plus the lamb and the dog. Case 2 had 8.

## 4 · The big room: where everything happens
This is one background with lighting variants (afternoon, evening, night), arranged like a stage:
- **Left:** the huge fireplace with the Yule log.
- **Centre:** the long table with three tablecloths and the 13 desserts.
- **Right:** the walnut dresser with the crèche, and, **beside it, the huge tree**.
- **At the foot of the tree:** Pépé's iron-bound **strongbox**. *« La seule place assez grande ! »* says Pépé.
- **By the fire:** Pépé's armchair.

The tree is drawn **bare** in the art. The engine draws every bauble, candle, ribbon, the star and the key, so the count can never be wrong.

## 5 · Timeline: what really happens

| Time | Event | Who knows |
|---|---|---|
| 24 Dec, 15 h | Aubagne station. The mistral blows off Isidore's bowler and Toto catches it. Titin collects them with his donkey cart, by **the road** (15 minutes). Toto points to a small path: *« Et ce petit chemin ? »* Titin: *« Le chemin des oliviers. Plus court : dix minutes. »* | Everyone (plants the two routes) |
| 16 h | At the mas. Pépé shows Toto the tree: *« Pour toi. Un sapin, comme dans le Nord. »* Introductions. Pépé taps the key on his chest: *« Ma clé. Le coffre. Toujours sur moi. »* | Everyone |
| 17 h | **Decorating the tree** with Toto and Isidore: **12 gold baubles**, 12 candles, 1 star. Clarisse plays *hide the thimble* in the tree with Toto. Toto draws the tree | Plants |
| 17 h 30 | The workshop. Toto finds a beautiful hidden santon. It is Mireille's. Pépé, moved: *« Tu es une santonnière ! »* Everyone claps, Clarisse too. Gaston pushes the Marseille buyer's offer and Pépé shouts *« Jamais ! »* Gaston, later, by the strongbox: *« Pépé, ta clé… tu dors avec ? »* | Motive, half-seen. Suspicion is steered onto Gaston |
| 18 h 30 | In the kitchen Clarisse moves Pépé's sleeping-drops bottle (*« 5 gouttes, le soir »*) from the mantelpiece to the kitchen and puts **10 drops** in the vin cuit | Nobody. Toto later remembers seeing the bottle in the kitchen |
| 19 h | The *cacho-fio*: Pépé and Toto carry the Yule log three times around the table. **Clarisse serves the vin cuit to everyone**, as she serves everything. Pépé pours some on the log three times, then drinks | Everyone. Routine, so nobody notices |
| 19 h 30 | The *gros souper* (the meatless Christmas Eve supper). Clarisse reads her **programme card**. Isidore cuts the *pompe* with a knife (unlucky). The **13 desserts** are counted. Pépé: *« Demain, je vais lire mon nouveau testament. »* Silence | Everyone |
| 22 h | As every evening, Clarisse offers Pépé his drops. He refuses: *« Pas ce soir ! C'est Noël. La messe ! »* Ten minutes later he falls asleep in his armchair anyway: *« Allez à la messe… moi… je dors. »* | Everyone. Plants that Clarisse knows the drops and the dose |
| 23 h | They leave by lantern, by the road. Clarisse blows out the tree candles and puts on her thick **white wool shawl**: *« Il fait froid. Mon châle ! »* The key is still round Pépé's neck | Everyone (plants the shawl) |
| 23 h 15 | **Gaston** slips out of church: *« J'ai faim ! »* He takes the road. Clarisse, at the back by the door, sees him go | Clarisse |
| 23 h 30 – 23 h 40 | Gaston, at the mas in the dark, eats the **black nougat** by hand. Pépé is snoring with the **red ribbon and key on his neck**. The kitchen clock says 23 h 30. He walks back by the road | Gaston |
| 23 h 45 | **Clarisse** leaves her white shawl on the back bench to keep her place and takes **the olive-grove path** (10 minutes). Gaston is on the road. They don't meet | Nobody. The 23 h 50 freeze-frame shows the white shawl on an empty bench |
| 23 h 55 – 0 h 10 | At the mas, **as the midnight bells ring across the hills**, Clarisse cuts the ribbon with her scissors. Pépé half-wakes in his drugged sleep: the bells, a hand at his neck. She opens the strongbox. She reads *« …le mas à Mireille… »* and throws the new will on the Yule log. One scorched corner blows back onto the hearth in the chimney draught. She relocks the box. She can't re-tie the cut ribbon, so she hides the key **in the tree, among the gold baubles**: her own thimble game | Nobody |
| **Midnight** | Church: 12 strokes. The *pastrage* begins, **the lamb escapes**, Toto chases it, and the lamb runs out of the door straight into **Gaston**, who is coming back with nougat in his mouth. **Mireille, as Mary, puts the little Jesus in the crèche** instead of Toto | Everyone in the church |
| 0 h – 0 h 30 | Gaston and Titin hold the lamb at the church door until the end | Titin, Gaston |
| 0 h 20 | Clarisse slips back to her bench by the olive path, in time for the last carol | Nobody notices |
| 0 h 30 – 1 h | The walk home in a howling mistral. Nobody can talk, Isidore holds his hat with both hands, and Toto is asleep on his shoulder. **Clarisse hears nothing about the lamb** | That's the trap |
| 1 h | Home. There are **12 desserts**. Pépé wakes, feels his neck and shouts *« Ma clé ! »* The ribbon is cut and the box is locked. Isidore: *« Personne ne parle ! Un par un. »* The investigation starts at once | |

## 6 · The puzzle

### What the player must work out
1. **Who opened the strongbox?** Clarisse.
2. **Where was the key that night?** In the tree.
3. **The proof:** at midnight, Mireille put the little Jesus in the crèche, not Toto, and Clarisse doesn't know it.

### The four lines of evidence (all planted earlier)

| Line | Planted (harmless) | Pays off |
|---|---|---|
| **A · The lie (grammar)** | The programme card in *futur proche* (*« À minuit, Toto **va mettre** le petit Jésus dans la crèche. »*). Toto is thrilled: *« Je vais mettre le petit Jésus ! Moi ! »* A comprehension check teaches that *va mettre* = later. At church the plan goes wrong: the lamb escapes and Mireille places the baby | Clarisse's alibi: *« À minuit ? À l'église. Toto met le petit Jésus. C'est très beau. »* She tells **the plan** (*va mettre*) as if it happened (*met*). She wasn't there at midnight |
| **B · The time window** | Pépé taps his key: *« Toujours sur moi. »* The 12 bell strokes at midnight, counted in church. The 13 desserts counted at supper | **Pépé**, groggy: *« Je dors… mais j'entends les cloches. Minuit. Et une main, sur mon cou. »* So the ribbon was cut **at midnight**. At midnight everyone is seen at church (the lamb), Gaston included, at the door. Everyone except Clarisse. Gaston's nougat confession (the key was on Pépé at 23 h 30) agrees |
| **C · The tree** | 12 gold baubles counted while decorating. Toto's drawing shows 12. **Clarisse's thimble game**, played lightly and just for fun: *« Cherche, Toto ! Mon dé est dans le sapin ! »* | *Regardez bien* on the tree at 1 h: Isidore counts *« …onze, douze… **treize** ? »* The 13th gold thing is the **key** on its cut red ribbon. Shown the key, Toto says: *« C'est le jeu de Tante Clarisse ! »* |
| **D · The motive (reading)** | Pépé praises Mireille's santon in the workshop. Clarisse: *« Trente ans, je fais tout ici. »* | With the key, the box opens. The **old will** says *« Le mas à Clarisse. »* The new one is gone. A scorched corner in the hearth says *« …le mas à Mirei… »*. Only Clarisse loses by the new will |

Support clue: the **sleeping drops**. The label says *5 gouttes*; 10 are missing; Pépé refused his drops at 22 h, and everyone heard him. Toto saw the bottle *« dans la cuisine, avant la bûche »*, which is Clarisse's kitchen. Clarisse is the one who gives Pépé his drops every evening, and she served the vin cuit (everyone saw it, nobody thought about it).

### Red herrings (and how each is cleared)
- **Gaston** has debts, wanted to sell the mas, left the church and ate the nougat (13 → 12), and Clarisse truthfully says she saw him leave at 23 h 15. He is cleared by:
  - **the wills:** his own daughter inherits under the new will, so burning it hurts his family;
  - **midnight**, when Pépé felt the hand at his neck: the lamb ran into him at the church door, in front of everyone;
  - **after midnight:** Titin was with him until the end.
- **Mireille:** Clarisse accuses her (*« Mireille veut le mas ! C'est elle ! »*). She is cleared by reading the scorched corner: the burned will gave the mas **to her**. Shown it, she is stunned: *« Le mas… à moi ? »* She also has the most public alibi of all: she is Mary at the crèche.
- **Pépé himself** (did the old man change his mind and burn it?): the drops. He never sleeps before mass, someone gave him 10 drops, and he is furious.

### Why it's fair but not trivial
- **Fair:** every fact is shown on screen earlier, in a harmless moment, and can be replayed in *Souvenirs*. The white shawl is put on in front of the player at 23 h. The two routes and their walking times are planted on arrival. The church scene even asks *« Qui met le petit Jésus ? »* (answer: Mireille), so the player has *heard* the fact. The trap is connecting it later to a calm, confident line from a sympathetic woman.
- **Non-trivial:**
  - Gaston is the obvious suspect for most of the night: debts, the buyer, *« ta clé… tu dors avec ? »*, the empty chair in church, the nougat.
  - Clarisse is helpful, efficient, kind to Toto, and tells several true things, including that she saw Gaston leave. Everything that points to her is routine: she serves everyone, gives Pépé his drops every night, and plays with Toto.
  - Her lie is not an invented fact but a *tense*: she reports the plan as if it happened.
  - The 13 → 12 desserts and the 12 → 13 baubles look like one mystery but are two (the case's motto).

## 7 · The notebook (deduction sets)

Each set shows the 🔎 until its clues are found.

**T1 · Le programme** (needs `PROGRAMME`, `MIR_JESUS`)
- Le programme dit : à minuit, Toto **[va mettre]** le petit Jésus. *(va mettre / met / mange)*
- « Toto va mettre », c'est **[plus tard]**. *(plus tard / maintenant / hier)*
- Mais à minuit, Toto **[court]** après l'agneau. *(court / dort / mange)*
- À minuit, **[Mireille]** met le petit Jésus. *(Mireille / Toto / Clarisse)*

**T2 · La clé** (needs `RUBAN`, `CLE_SAPIN`, `TOT_JEU`)
- Hier soir, la clé est sur **[Pépé]**. *(Pépé / le sapin / la table)*
- Cette nuit, le ruban est **[coupé]**. *(coupé / rouge / long)*
- Dans le sapin : douze boules et une **[clé]**. *(clé / étoile / bougie)*
- Cacher dans le sapin, c'est le jeu de **[Tante Clarisse]**. *(Tante Clarisse / Gaston / Mireille)*

**T3 · Les cloches** (needs `PEPE_DORT`, `DESSERTS_12`, `GAS_NOUGAT`, `TIT_GASTON`)
- Pépé entend les cloches : la main sur son cou, c'est à **[minuit]**. *(minuit / onze heures / une heure)*
- À onze heures et demie, Gaston mange le **[nougat]**. La clé est encore sur Pépé. *(nougat / pain / poisson)*
- À minuit, Gaston est à la porte de l'église, avec l'**[agneau]**. *(agneau / âne / chien)*

**T4 · Minuit** (needs `MIR_JESUS`, `TOT_AGNEAU`, `CLA_MINUIT`; hint `SOUVENIR:C3-S06`)
- À minuit, Mireille est à la **[crèche]**. *(crèche / porte / maison)*
- À onze heures cinquante, sur le banc, derrière, il y a le **[châle]** de Clarisse. *(châle / chapeau / agneau)*
- Clarisse dit : « Toto met le petit Jésus. » C'est le **[programme]**. *(programme / souvenir / testament)*
- À minuit, Clarisse n'est pas à l'**[église]**. *(église / maison / crèche)*

**T5 · Les testaments** (needs `VIEUX_TEST`, `PAPIER_FEU`)
- Le vieux testament : le mas à **[Clarisse]**. *(Clarisse / Gaston / Mireille)*
- Le nouveau testament : le mas à **[Mireille]**. *(Mireille / Clarisse / Toto)*
- Le nouveau testament est dans le **[feu]**. *(feu / coffre / sapin)*

**T6 · Le vin cuit** (bonus; needs `GOUTTES`, `PEPE_GOUTTES`, `TOT_BOUTEILLE`)
- Pépé prend **[cinq]** gouttes. Il manque **[dix]** gouttes. *(cinq / dix / treize)*
- Les gouttes de Pépé, le soir, c'est **[Clarisse]**. *(Clarisse / Gaston / Toto)*

**T7 · Le santon secret** (bonus; needs `SANTON_DRAP`)
- Sous le drap, dans l'atelier, il y a un santon avec un **[chapeau melon]**. *(chapeau melon / agneau / sapin)*

**La réunion** (3 questions):
1. *« Qui ouvre le coffre ? »* → **Clarisse**
2. *« Cette nuit, la clé est où ? »* → **dans le sapin**
3. *« À minuit, qui met le petit Jésus ? »* → **Mireille**

## 8 · The investigation hub (1 h, the big room, the tree lit by the fire)
Isidore: *« Une heure du matin. La clé, le coffre, le testament… Posez des questions. Regardez bien. »*

**Questions: *À minuit, vous êtes où ? / Qu'est-ce que vous faites ? / Vous voyez qui ?***

| | 📍 Où ? | ✋ Quoi ? | 👀 Qui ? |
|---|---|---|---|
| **Clarisse** | *À l'église. Derrière, près de la porte.* | *Je regarde la crèche. Toto met le petit Jésus. C'est très beau.* 📌`CLA_MINUIT` | *Gaston ! Il part à onze heures et quart. Pour manger, bien sûr.* 📌`CLA_GASTON` (true) |
| **Gaston** | *À l'église ! … Bon. À la porte de l'église.* | *J'ai un agneau dans les bras ! Avec Titin.* | *Titin. Et l'agneau !* |
| **Mireille** | *À la crèche. Je suis Marie.* | *Je mets le petit Jésus. Toto court après l'agneau !* 📌`MIR_JESUS` | *Tout le monde… devant. Derrière, je ne regarde pas.* |
| **Titin** | *À la porte, avec Gaston. Après minuit, toujours avec Gaston.* | *Mon agneau court ! Peuchère ! Gaston prend l'agneau.* | *Gaston. Avec du nougat dans la bouche !* 📌`TIT_GASTON` |
| **Toto** | *Dans l'église ! Je cours !* | *Je cours après l'agneau… Je ne mets pas le petit Jésus.* (sad) 📌`TOT_AGNEAU` | *Tonton Gaston, à la porte ! Avec du nougat !* |
| **Pépé** | *Ici. Dans mon fauteuil.* | *Je dors… Mais j'entends les cloches. Minuit. Et une main… sur mon cou.* 📌`PEPE_DORT` | *Personne. Je dors, je vous dis ! Moi ! Avant la messe ! Jamais !* |

**Objects (close-ups)**
- **le sapin** → *Regardez bien* (the engine draws the baubles; the player taps them as Isidore counts): *« …onze, douze… treize ? Une clé ! »* 📌`CLE_SAPIN`
- **le ruban de Pépé** → *« Coupé. Avec des ciseaux. »* 📌`RUBAN`
- **le coffre** (locked until the key is found) → *« Le vieux testament : “Le mas à Clarisse.” Le nouveau ? Il n'est pas là. »* 📌`VIEUX_TEST`
- **la cheminée** → the scorched corner: *« …le mas à Mirei… »* 📌`PAPIER_FEU`
- **les desserts** → *« Un, deux… douze. Hier, treize. Il manque le nougat noir. »* 📌`DESSERTS_12`
- **le programme** → the card (engine text) 📌`PROGRAMME`
- **la bouteille** → *« “Cinq gouttes, le soir.” Hier, pleine. Il manque dix gouttes ! »* 📌`GOUTTES`
- **le dessin de Toto** → *« Le sapin de Toto. Douze boules. »*
- **l'atelier** (bonus) → a figure under a cloth; *Regardez bien*: a tall clay figure, bowler hat, umbrella 📌`SANTON_DRAP`

**Montrer (show)**
- `CLE_SAPIN:TOT` → *« Une clé dans le sapin ? Ha ! C'est le jeu de Tante Clarisse ! »* 📌`TOT_JEU`
- `CLE_SAPIN:CLA` → *« Dans le sapin ? Les enfants… Toto, peut-être ? »* (she deflects onto the child)
- `CLE_SAPIN:GAS` → *« Moi, je ne touche pas le sapin. Je touche le nougat ! »*
- `DESSERTS_12:GAS` → *« Bon… À onze heures et demie, je rentre. J'ai faim ! Je mange le nougat noir. Pépé dort. La clé ? Sur Pépé, avec le ruban rouge. »* 📌`GAS_NOUGAT`
- `DESSERTS_12:TOT` → *« Treize… douze ! Tonton Gaston ! »*
- `PROGRAMME:MIR` → *« “Toto va mettre le petit Jésus” ? Non ! C'est moi ! L'agneau court ! »*
- `PROGRAMME:TOT` → *« Je vais mettre le petit Jésus… et je cours après l'agneau ! »*
- `PROGRAMME:CLA` → *« Mon programme. Tout est parfait, comme toujours. À minuit, Toto met le petit Jésus. Parfait. »* (she repeats the lie, so a player who missed it hears it twice)
- `PAPIER_FEU:MIR` → *« Le mas… à Mireille ? À moi ? »* 📌`MIR_SURPRISE`
- `PAPIER_FEU:PEP` → *« Mon nouveau testament ! Le mas à Mireille. Elle fait des santons. Comme moi ! »*
- `PAPIER_FEU:CLA` → *« Mireille veut le mas ! C'est elle ! »* (red herring)
- `PAPIER_FEU:GAS` → *« À Mireille ? Ma fille ? Ha ! … Et moi ? »*
- `GOUTTES:PEP` → *« Cinq gouttes ! Pas dix ! Et hier soir, je ne prends pas mes gouttes. Clarisse, tu es témoin ! »* 📌`PEPE_GOUTTES`
- `GOUTTES:TOT` → *« La petite bouteille ? Elle est dans la cuisine. Avant la bûche. »* 📌`TOT_BOUTEILLE`
- `GOUTTES:CLA` → *« Ses gouttes ? Oui, tous les soirs. Cinq. Mais hier soir, non. Il dit non ! »* (true, and helpful: she knows the dose)
- `CHALE:CLA` (the shawl in the 23 h 50 freeze-frame, collected as a souvenir) → *« Mon châle ? Je suis sur le banc. Derrière. Toujours ! »*
- `CHALE:TOT` → *« Le châle blanc de Tante Clarisse ! Pour le froid ! »*
- `RUBAN:CLA` → *« Des ciseaux ? Tout le monde a des ciseaux ! »*
- `VIEUX_TEST:CLA` → *« Trente ans. Je fais tout, ici. Tout ! »*
- `default` → *« Hmm ? Je ne sais pas. »*

## 9 · Scene list

| Scene | Place · time | Beats | Check / freeze-frame |
|---|---|---|---|
| **C3-S01** | Aubagne station · 15 h | The mistral, the hat, Toto. *« Il ne pleut pas ! »* Titin and his donkey cart: *« Peuchère ! »* The road and the olive-grove path (*« Plus court : dix minutes »*) | ❓ *Il pleut ?* · ❓ *Le chemin des oliviers : dix minutes ou une heure ?* |
| **C3-S02** | The mas · 16 h | The tree: *« Pour toi. »* The family. The key on the red ribbon. The strongbox | ❓ *Le sapin est grand ou petit ?* |
| **C3-S03** | The big room · 17 h | **Decorating the tree** (counting), the star (Isidore has no need of a ladder), **the thimble game**, Toto's drawing | ❓ *Combien de boules dorées ?* (12) · 🔍 the tree |
| **C3-S04** | The workshop · 17 h 30 | Mireille's santon, Pépé moved, everyone claps. Gaston and the buyer's letter: *« Jamais ! »*; *« ta clé… tu dors avec ? »* Isidore: *« Un testament ? C'est un papier. Après Pépé, le mas est à… qui ? »* A figure under a cloth | 🔍 the workshop (the santon under the cloth) |
| **C3-S05** | The big room · 19 h – 23 h | **Programme card**, **cacho-fio** (Clarisse serves everyone), the knife and the *pompe*, **13 desserts**, *« Demain, je vais lire mon nouveau testament. »* 22 h: Pépé refuses his drops, then falls asleep. 23 h: candles out, *« Mon châle ! »*, lanterns | ❓ *Toto va mettre le petit Jésus : maintenant ou à minuit ?* · ❓ *Combien de desserts ?* (13) |
| **C3-S06** | The village church · 23 h 30 – 0 h 30 | The crèche, the shepherds, the 23 h 50 freeze-frame (the shawl on the empty back bench), **12 strokes**, **the lamb escapes**, Gaston at the door, Mireille places the baby | 🔍 the church · ❓ *Qui met le petit Jésus ?* (Mireille) |
| **C3-S07** | The olive-grove road · 0 h 45 | Lanterns, the mistral: nobody can speak, the hat, Toto asleep on Isidore's shoulder | (mood, music) |
| **C3-S08** | The big room · 1 h | 12 desserts. *« Ma clé ! »* The cut ribbon. *« Personne ne parle. Un par un. »* | → hub |
| **Hub** | The big room · 1 h | As above | |
| **Réunion** | The big room · 3 h | Isidore's three questions | |
| **C3-S10** | The big room · 3 h | The solution, Clarisse's confession | |
| **C3-S11** | The big room · Christmas, noon | Presents under the tree. Pépé writes a new will in front of everyone. The santon of Isidore goes into the crèche | Final picture (KEY-FIN-3) |

## 10 · Sample scenes

### C3-S03 · Le sapin (17 h)
> **Toto** — *Il est grand ! Très grand !*
> **Isidore** — *Les boules dorées. Comptons. Un, deux, trois…* [Toto hangs each one as Isidore counts]
> **Toto** — *…dix, onze, douze ! Douze boules !*
> **Isidore** — *Douze. Très bien. Et l'étoile…* [Everyone looks for the ladder. Isidore simply reaches up and puts the star on top.]
> **Toto** — *Inspecteur ! Vous êtes grand comme le sapin !*
> **Clarisse** — *Toto. Un jeu. Fermez les yeux.* [She hides her gold thimble among the baubles.] *Où est mon dé ? Cherche !*
> **Toto** — *…Là ! Dans le sapin ! Comme une boule !*
> **Clarisse** — *Bravo, Toto !* [Back to business.] *Les bougies : on les allume ce soir. Pas avant !*
> ❓ **Isidore** — *Toto. Combien de boules dorées ?* → **12**

*(Plants: the count, Clarisse's game, and her being in charge of the candles. On first viewing it's just a sweet aunt playing with a child, so keep it light: no knowing look.)*

### C3-S05 · Le programme (19 h)
> **Clarisse** — [Reads from her card, very precise.] *Le programme de la veillée. À dix-neuf heures, Pépé et Toto vont porter la bûche.*
> **Toto** — *Moi ?!*
> **Clarisse** — *À dix-neuf heures trente, nous allons manger le gros souper. À vingt-trois heures, nous allons partir à la messe. Et à minuit…* [She looks at Toto, warmly.] *…Toto va mettre le petit Jésus dans la crèche.*
> **Toto** — *Je vais mettre le petit Jésus ! Moi ! Moi !*
> ❓ **Isidore** — *Toto va mettre le petit Jésus. C'est maintenant ? Ou c'est à minuit ?* → **À minuit**
> **Isidore** — *Très bien. « Il va mettre » : pas maintenant. Plus tard.*
> […]
> [Isidore takes a knife to cut the round olive-oil bread. The whole family gasps.]
> **Gaston** — *Non ! Pas le couteau !*
> **Mireille** — *La pompe… avec la main !*
> **Clarisse** — *Avec un couteau, vous allez être pauvre. Toute l'année.*
> **Isidore** — [Looks at the knife. Puts it down very slowly.] *Je suis professeur. Je suis déjà pauvre.*
> […]
> **Pépé** — [Taps his cane on the table. Silence.] *Demain… je vais lire mon nouveau testament.*
> [Nobody speaks. Gaston stops chewing and looks at the strongbox. Mireille drops her spoon. Clarisse goes on serving. The fire cracks.]

### C3-S06 · La messe de minuit (midnight)
> [The bells: 12 strokes, drawn and counted by the engine. The shepherds come up the aisle with pipe and drum. Titin carries the lamb.]
> **Titin** — *Voilà mon agneau, pour le petit Jésus…* [The lamb wriggles free.] *Peuchère !*
> **Toto** — *L'agneau ! L'agneau court !* [He drops the baby Jesus into Mireille's hands and runs.]
> [The lamb runs out of the open door, straight into Gaston, who is coming in with his cheeks full.]
> **Gaston** — *Mmf ! Un agneau !*
> **Toto** — *Tonton Gaston ! Tu manges ?!*
> [At the crèche, Mireille, as Mary, gently puts the little Jesus in the manger. The congregation sighs.]
> ❓ **Isidore** — [Whispering.] *Qui met le petit Jésus dans la crèche ?* → **Mireille**

### Hub · Gaston confesses (`DESSERTS_12:GAS`)
> **Isidore** — *Treize desserts. Hier soir.* [He points at the empty plate.] *Aujourd'hui… douze.*
> **Gaston** — *…Bon. Bon ! À onze heures et demie, je rentre. J'ai faim ! Dans le noir, je mange le nougat noir.*
> **Isidore** — *Et Pépé ?*
> **Gaston** — *Il dort. Il ronfle ! Et la clé est sur Pépé. Avec le ruban rouge. Je la vois.*
> **Isidore** — [One eyebrow up.] *À onze heures et demie… la clé est sur Pépé.*

### Réunion (3 h): the turn
> **Isidore** — *Madame Clarisse. À minuit, vous êtes où ?*
> **Clarisse** — *À l'église. Je regarde la crèche. Toto met le petit Jésus. C'est très beau.*
> **Isidore** — *Toto. À minuit, tu mets le petit Jésus ?*
> **Toto** — [Very small voice.] *…Non. Je cours après l'agneau.*
> **Isidore** — *Madame. Votre programme dit : « Toto va mettre le petit Jésus. » Mais à minuit… Mireille met le petit Jésus. Vous, vous ne voyez pas l'agneau. Vous ne voyez pas Mireille. Vous voyez… votre programme.*
> **Isidore** — *Les mots ne mentent pas.*
> **Clarisse** — [Long silence. She unhooks the scissors from her belt and puts them on the table.] *Trente ans. Le pain, le linge, les poules, Pépé… Trente ans. Et le mas ? À Mireille. Elle a dix-sept ans.*

### C3-S11 · Noël (noon): the ending
Under the tree, Pépé writes a new will in front of everyone:
> **Pépé** — *La maison… à Clarisse. L'atelier… à Mireille.*
> **Gaston** — *Et moi ?*
> **Pépé** — *Toi ? Le nougat.*

Toto opens Pépé's present: a small santon of a boy in a blue cap. The last picture shows the crèche on the dresser with one new santon: very tall and thin, in a bowler hat, holding an umbrella.
> **Isidore** — *Moi ? Dans la crèche ? …Simple. Très simple.*

## 11 · Language budget (A1+)
- **New:** *futur proche* (*aller* + infinitive), shown as plans: *va mettre, vont porter, allons manger, allons partir, allez être pauvre*. Also *il manque*.
- **Recycled:** times (*onze heures et demie, minuit*), counting to 13, *dans / sur / sous*, *grand / petit*.
- **Nouns, all picturable:** *le sapin, la boule, la bougie, l'étoile, la crèche, le santon, la bûche, le coffre, la clé, le ruban, le testament, le feu, l'agneau, l'église, le nougat*, the 13 desserts.
- **Provençal garnish, always inside a French sentence:** *peuchère, zou, le mas, le santon, la santonnière, la pompe, le cacho-fio*. Each gets a gloss and a picture, and *le mas* is pointed at the first time (*« Le mas, c'est la maison. »*).
- **Borderline A2, kept simple:** *il manque* (taught by the desserts), *il dort* in place of *il ronfle*, *prend l'agneau* in place of *attrape*, *gouttes* (shown on the label).
- **To check when scripting:** *testament* is a cognate, but learners will think of the Bible. Isidore defines it in the workshop (*« C'est un papier. Après Pépé, le mas est à… qui ? »*). The New Testament pun stays as a bonus joke.

## 12 · Art and audio estimate
- **New characters (5):** Pépé, Clarisse, Gaston, Mireille, Titin, plus the lamb and the dog. About 5 model sheets, 15 poses, 5 portraits.
- **Backgrounds:**
  - the big room in 3 lighting variants, as edits of one image;
  - Aubagne station in the mistral;
  - the workshop;
  - the church crèche;
  - the olive-grove road at night.
- **Props:** strongbox (closed and open), the two wills, the scorched corner, the programme card (blank: the engine writes it), the drops bottle, the key on its ribbon, the desserts, the thimble, Toto's drawing, the santon of Isidore, the final picture.
- **Rough count:** about 45–55 images. With 2 variants each, about $6–7 on Nano Banana Pro or about $2.50–3 on Nano Banana 3 (batch).
- **Voices:** a similar size to case 2 (about 500 lines). **Music:** 6–7 cues, including the pipe-and-drum shepherds and a music box for the tree.

## 13 · Open questions for the owner
- **Mistral and the walk home:** is "nobody can talk in the mistral" a strong enough reason that Clarisse never hears about the lamb? The fallback is that Toto is asleep and the hub starts the moment they open the door.
- **Clarisse's ending:** forgiven within the family (as written) or handed to the gendarmes? The family ending fits Christmas and the A1 tone.
- **Who is Toto's mother here?** Offstage (as written: she put Toto on the train) or present at the mas? Offstage keeps the cast small.

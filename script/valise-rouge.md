# Les Enquêtes de l'inspecteur Ménard — Affaire n° 1 : La Valise rouge

*Train Ostende → Bruxelles, 1934. Il pleut.* · Niveau A1 · generated from `script/case1.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## S01 · Le quai d'Ostende — 9h50

> Setting: `quai_ostende` · present: Isidore Ménard, Le porteur, Henri Bastin, Odette Lavigne

- `S01-ISI-01` **Isidore Ménard** — **Bonjour !**  
  *Hello!*  [Tips his bowler hat to the player.]
- `S01-ISI-02` **Isidore Ménard** — **Je suis l'inspecteur Ménard. Isidore Ménard.**  
  *I'm Inspector Ménard. Isidore Ménard.*  [Hand on chest.]
- `S01-ISI-03` **Isidore Ménard** — **Je suis de Paris.**  
  *I'm from Paris.*  [Points to a little Eiffel Tower sketch in his notebook.]  
  ↳ *Pardon ?* → **Moi… Paris. Je suis de Paris.**
- ❓ `S01-Q01` **Isidore Ménard** — **Et vous ? Vous êtes {anglais} ?**  
  *And you? Are you English?*  
  options: 👍 Oui · 👎 Non
  - reply: `S01-ISI-04a` **Isidore Ménard** — **Très bien ! Moi, je suis français.**  
  *Very good! Me, I'm French.*
  - reply: `S01-ISI-04b` **Isidore Ménard** — **Non ? Hmm… Bon. Moi, je suis français.**  
  *No? Hmm… OK. Me, I'm French.*
- ⚙️ *scene change: {"umbrella": true}*
- `S01-ISI-05` **Isidore Ménard** — **Il pleut.**  
  *It's raining.*  [Opens his umbrella, looks up at the rain.]
- `S01-ISI-06` **Isidore Ménard** — **Il pleut. Toujours. Ah, la Belgique !**  
  *It's raining. Always. Ah, Belgium!*  [Sighs theatrically.]
- ⚙️ *scene change: {"porterLift": "BAS"}*
- `S01-POR-01` **Le porteur** — **Oh là là ! Elle est lourde !**  
  *Oof! It's heavy!*  [Struggles to lift the first red suitcase.]
- `S01-BAS-01` **Henri Bastin** — **Attention ! C'est ma valise !**  
  *Careful! That's my suitcase!*
- `S01-BAS-02` **Henri Bastin** — **Elle est très importante.**  
  *It's very important.*
- ⚙️ *scene change: {"porterLift": "ODE"}*
- `S01-POR-02` **Le porteur** — **Et elle… elle est légère.**  
  *And this one… it's light.*  [Lifts the second red suitcase with one finger.]
- `S01-ODE-01` **Odette Lavigne** — **Ha ha ! Deux valises rouges !**  
  *Ha ha! Two red suitcases!*
- ⚙️ *scene change: {"porterLift": null}*
- ❓ `S01-Q02` **Isidore Ménard** — **Regardez. Combien de valises rouges ?**  
  *Look. How many red suitcases?*  
  options: 1 une · ✅ 2 deux · 3 trois
  - if wrong: `S01-ISI-W02` **Isidore Ménard** — **Non… Regardez bien. Une… deux…**  
  *No… Look carefully. One… two…*
- `S01-BAS-03` **Henri Bastin** — **Vous êtes parisien ? Pourquoi Bruxelles ?**  
  *You're Parisian? Why Brussels?*
- `S01-ISI-07` **Isidore Ménard** — **Pour les frites !**  
  *For the fries!*  [Delighted, eyebrows up.]
- `S01-BAS-04` **Henri Bastin** — **Moi aussi, je vais à Bruxelles. Mon assistant, Jules, est à la gare.**  
  *I'm going to Brussels too. My assistant, Jules, is at the station.*  🌱 Jules  
  ↳ *Pardon ?* → **Moi… Bruxelles. Jules, mon assistant, est à Bruxelles. À la gare.**
- `S01-CON-01` **Le contrôleur** — **En voiture ! En voiture !**  
  *All aboard!*  [Blows his whistle.]

## S02 · Compartiment 7 — 10h00

> Setting: `compartiment` · present: Toto, Madame Germaine, Henri Bastin, Odette Lavigne, Docteur Moreau, Isidore Ménard

- `S02-ISI-01` **Isidore Ménard** — **Compartiment sept. Voilà !**  
  *Compartment seven. Here we are!*
- `S02-ISI-02` **Isidore Ménard** — **Une valise rouge… deux valises rouges. Une valise noire. Une valise marron. Quatre valises.**  
  *One red suitcase… two red suitcases. A black suitcase. A brown suitcase. Four suitcases.*  [Counts the luggage rack with his pencil.]  🌱 4 valises
- `S02-MOR-01` **Docteur Moreau** — **Bonjour. Je suis docteur. Docteur Moreau.**  
  *Hello. I'm a doctor. Doctor Moreau.*
- `S02-ODE-01` **Odette Lavigne** — **Et moi, je suis chanteuse ! Odette Lavigne. La la laaa !**  
  *And I'm a singer! Odette Lavigne. La la laaa!*
- `S02-BAS-01` **Henri Bastin** — **Henri Bastin. Je suis bijoutier.**  
  *Henri Bastin. I'm a jeweler.*
- `S02-GER-01` **Madame Germaine** — **Bonjour. Je suis Madame Germaine.**  
  *Hello. I'm Madame Germaine.*
- `S02-GER-02` **Madame Germaine** — **Et voilà Toto. C'est mon petit-fils.**  
  *And this is Toto. He's my grandson.*
- `S02-TOT-01` **Toto** — **Bonjour !**  
  *Hello!*
- ❓ `S02-Q01` **Isidore Ménard** — **Qui est docteur ?**  
  *Who is a doctor?*  
  options: Henri Bastin · ✅ Docteur Moreau · Odette Lavigne
  - if wrong: `S02-ISI-W01` **Isidore Ménard** — **Non. Écoutez : « Je suis docteur. »… Qui ?**  
  *No. Listen: 'I'm a doctor.'… Who?*
- `S02-ISI-06` **Isidore Ménard** — **Un homme, deux hommes, trois hommes.**  
  *One man, two men, three men.*  [Counts the passengers with his pencil, exactly as he counted the suitcases.]  🌱 homme
- `S02-ISI-07` **Isidore Ménard** — **Une femme, deux femmes.**  
  *One woman, two women.*  🌱 femme
- `S02-ISI-08` **Isidore Ménard** — **Et un enfant.**  
  *And one child.*  🌱 enfant
- ❓ `S02-Q03` **Isidore Ménard** — **Combien de femmes ?**  
  *How many women?*  
  options: 1 une · ✅ 2 deux · 3 trois
  - if wrong: `S02-ISI-W03` **Isidore Ménard** — **Non… Regardez : une femme… deux femmes.**  
  *No… Look: one woman… two women.*
- `S02-ISI-03` **Isidore Ménard** — **Oh ! Vous tricotez ?**  
  *Oh! You're knitting?*
- `S02-GER-03` **Madame Germaine** — **Oui. C'est une écharpe. Pour Toto.**  
  *Yes. It's a scarf. For Toto.*
- `S02-ISI-04` **Isidore Ménard** — **Une pelote bleue, une pelote blanche, une pelote jaune. Trois pelotes.**  
  *A blue ball of wool, a white one, a yellow one. Three balls of wool.*  [Counts the wool in Germaine's basket. Does not comment.]  🌱 3 pelotes
- 👁 `S02-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `S02-TOT-02` **Toto** — **Madame Germaine, j'ai faim !**  
  *Madame Germaine, I'm hungry!*  🌱 Toto never says 'grand-mère'
- `S02-GER-04` **Madame Germaine** — **Chut, Toto !**  
  *Shh, Toto!*
- `S02-TOT-03` **Toto** — **Monsieur, qu'est-ce qu'il y a dans la valise ?**  
  *Sir, what's in the suitcase?*
- `S02-BAS-02` **Henri Bastin** — **Des livres, mon petit. Des livres.**  
  *Books, little one. Books.*
- ⚙️ *scene change: {"who": ["TOT", "GER", "BAS", "ODE", "MOR", "ISI", "CON"]}*
- `S02-CON-01` **Le contrôleur** — **Bonjour ! Les billets, s'il vous plaît ! Vous êtes prêts ?**  
  *Hello! Tickets, please! Are you ready?*
- `S02-MOR-02` **Docteur Moreau** — **Oui, je suis prêt. Voilà.**  
  *Yes, I'm ready. Here.*  🌱 prêt (m)
- `S02-ODE-02` **Odette Lavigne** — **Un moment… Voilà ! Je suis prête !**  
  *One moment… There! I'm ready!*  🌱 prête (f)
- `S02-GER-05` **Madame Germaine** — **Voilà. Je suis prête.**  
  *Here. I'm ready.*  🌱 prête (f)
- `S02-ISI-05` **Isidore Ménard** — **Et vous ? Vous êtes {prêt} ?**  
  *And you? Are you ready?*
- ❓ `S02-Q02` **Le contrôleur** — **Votre billet, s'il vous plaît !**  
  *Your ticket, please!*  
  options: ☂️ le parapluie · ✅ 🎫 le billet · 🧳 la valise
  - if wrong: `S02-CON-W02` **Le contrôleur** — **Non, non ! Le billet ! Le billet !**  
  *No, no! The ticket!*
- `S02-CON-02` **Le contrôleur** — **Merci. Bon voyage !**  
  *Thank you. Have a good trip!*
- ⚙️ *scene change: {"who": ["TOT", "GER", "BAS", "ODE", "MOR", "ISI"]}*

## S03 · Bruges — 10h30

> Setting: `compartiment` · present: Toto, Madame Germaine, Henri Bastin, Odette Lavigne, Docteur Moreau, Isidore Ménard

- `S03-CON-01` **Le contrôleur** — **Bruges ! Bruges ! Dix minutes !**  
  *Bruges! Ten minutes!*  [Voice from the corridor.]
- `S03-ODE-01` **Odette Lavigne** — **Bruges ! Le chocolat !**  
  *Bruges! Chocolate!*  [Jumps up and leaves.]
- `S03-MOR-01` **Docteur Moreau** — **Moi, j'achète un journal.**  
  *I'm buying a newspaper.*  [Leaves too.]
- ⚙️ *scene change: {"who": ["TOT", "GER", "BAS", "ISI"]}*
- `S03-GER-01` **Madame Germaine** — **Ma pelote… où est ma pelote ? Ah, voilà !**  
  *My wool… where's my wool? Ah, there!*  [Rummages in her bag. A small folded paper falls to the floor. NOT mentioned.]
- ⚙️ *scene change: {"paper": "floor"}*
- 👁 `S03-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 paper falls from Germaine's bag
- `S03-TOT-01` **Toto** — **Oh ! Un papier !**  
  *Oh! A piece of paper!*  [Picks it up from the floor.]
- ⚙️ *scene change: {"paper": "toto"}*
- `S03-TOT-02` **Toto** — **Je dessine !**  
  *I'm drawing!*  [Draws a train on the blank side.]
- ⚙️ *scene change: {"who": ["TOT", "GER", "BAS", "ODE", "MOR", "ISI"], "chocolates": true}*
- `S03-ODE-02` **Odette Lavigne** — **Voilà ! Du chocolat de Bruges ! Un chocolat ?**  
  *Here! Bruges chocolate! A chocolate?*
- `S03-BAS-01` **Henri Bastin** — **Oh, merci !**  
  *Oh, thanks!*
- `S03-TOT-03` **Toto** — **Oui ! Merci, madame !**  
  *Yes! Thank you, madam!*
- `S03-MOR-02` **Docteur Moreau** — **Voilà mon journal.**  
  *Here's my newspaper.*
- ❓ `S03-Q01` **Isidore Ménard** — **Toto dessine. Il dessine sur… ?**  
  *Toto is drawing. He's drawing on…?*  
  options: ✅ 📄 un papier · 🧳 une valise · 📰 un journal
  - if wrong: `S03-ISI-W01` **Isidore Ménard** — **Non… Regardez Toto.**  
  *No… Look at Toto.*

## S04 · Le comprimé — 10h45

> Setting: `compartiment` · present: Toto, Madame Germaine, Henri Bastin, Odette Lavigne, Docteur Moreau, Isidore Ménard

- `S04-BAS-01` **Henri Bastin** — **Oh… J'ai mal à la tête.**  
  *Oh… I have a headache.*  [Hand on forehead.]  
  ↳ *Pardon ?* → **Aïe… la tête… J'ai mal !**
- `S04-MOR-01` **Docteur Moreau** — **Je suis docteur. Voilà : un comprimé.**  
  *I'm a doctor. Here: a pill.*  [Takes a pill from his black bag.]
- `S04-BAS-02` **Henri Bastin** — **Merci, docteur.**  
  *Thank you, doctor.*
- `S04-BAS-03` **Henri Bastin** — **Je suis fatigué…**  
  *I'm tired…*
- ⚙️ *scene change: {"asleep": ["BAS"]}*
- `S04-BAS-04` **Henri Bastin** — **Zzzz… Zzzz…**  
  *(snores)*
- ❓ `S04-Q01` **Isidore Ménard** — **Monsieur Bastin… il dort ?**  
  *Mr Bastin… is he sleeping?*  
  options: ✅ 😴 Oui, il dort. · 🎵 Non, il chante.
  - if wrong: `S04-ISI-W01` **Isidore Ménard** — **Non… Écoutez : « Zzzz… »**  
  *No… Listen: 'Zzzz…'*
- `S04-ISI-01` **Isidore Ménard** — **Un café ?**  
  *A coffee?*
- `S04-ODE-01` **Odette Lavigne** — **Oh oui ! Moi aussi !**  
  *Oh yes! Me too!*
- `S04-MOR-02` **Docteur Moreau** — **Non, merci. Je fume. Dans le couloir.**  
  *No thanks. I'm going to smoke. In the corridor.*
- `S04-GER-01` **Madame Germaine** — **Moi, je reste ici. Je tricote.**  
  *I'm staying here. I'm knitting.*
- `S04-TOT-01` **Toto** — **Et moi, je dessine !**  
  *And I'm drawing!*
- `S04-ISI-02` **Isidore Ménard** — **Venez ! Le wagon-restaurant !**  
  *Come! The dining car!*  [Waves the player along.]

## S05 · Le wagon-restaurant — 10h50

> Setting: `restaurant` · present: Isidore Ménard, Odette Lavigne

- `S05-ISI-01` **Isidore Ménard** — **Il est dix heures cinquante.**  
  *It's ten fifty.*  [Checks his pocket watch.]
- `S05-ODE-01` **Odette Lavigne** — **Un café, s'il vous plaît ! Avec du sucre !**  
  *A coffee, please! With sugar!*
- ❓ `S05-Q01` **Isidore Ménard** — **Un café pour moi aussi. Et vous ?**  
  *A coffee for me too. And you?*  
  options: ☕ un café · 🫖 un thé · 🍫 un chocolat chaud
  - reply: `S05-ISI-02a` **Isidore Ménard** — **Trois cafés ! Très bien.**  
  *Three coffees! Very good.*
  - reply: `S05-ISI-02b` **Isidore Ménard** — **Un thé ? Ah… « Tea » ! Yes !**  
  *A tea? Ah… 'Tea'! Yes!*  [Proudly uses one of his two English words.]
  - reply: `S05-ISI-02c` **Isidore Ménard** — **Un chocolat chaud ! Très bien.**  
  *A hot chocolate! Very good.*
- `S05-ODE-02` **Odette Lavigne** — **J'aime le chocolat. J'aime le café. Et j'aime Paris !**  
  *I love chocolate. I love coffee. And I love Paris!*
- `S05-ODE-03` **Odette Lavigne** — **Vous êtes de Paris, inspecteur ?**  
  *Are you from Paris, inspector?*
- `S05-ISI-03` **Isidore Ménard** — **Oui. Paris, c'est très beau. Mais la Belgique… les frites !**  
  *Yes. Paris is very beautiful. But Belgium… the fries!*
- ⚙️ *scene change: {"time": "11h00"}*
- `S05-CON-01` **Le contrôleur** — **Gand ! Gand !**  
  *Ghent! Ghent!*  [Voice from the corridor.]
- `S05-ISI-04` **Isidore Ménard** — **Il est onze heures.**  
  *It's eleven o'clock.*
- `S05-ODE-04` **Odette Lavigne** — **La la la, la la laaa…**  
  *(sings)*
- ⚙️ *scene change: {"time": "11h10"}*
- `S05-ISI-05` **Isidore Ménard** — **Onze heures dix.**  
  *Ten past eleven.*
- ⚙️ *scene change: {"time": "11h20"}*
- `S05-ISI-06` **Isidore Ménard** — **Onze heures vingt ! On rentre.**  
  *Eleven twenty! Let's go back.*
- ❓ `S05-Q02` **Isidore Ménard** — **Qui est ici, avec nous ?**  
  *Who is here, with us?*  🌱 Odette's alibi = the player  
  options: Docteur Moreau · ✅ Odette Lavigne · Madame Germaine  🌱 Odette's alibi = the player
  - if wrong: `S05-ISI-W02` **Isidore Ménard** — **Non… Regardez bien. Qui est ici ?**  
  *No… Look carefully. Who is here?*

## S06 · Le rideau — 11h20

> Setting: `compartiment` · present: Toto, Madame Germaine, Henri Bastin, Odette Lavigne, Docteur Moreau, Isidore Ménard

- `S06-ISI-01` **Isidore Ménard** — **Oh ? Le rideau est fermé.**  
  *Oh? The curtain is closed.*  🌱 curtain closed
- `S06-GER-01` **Madame Germaine** — **Chut ! Toto dort. Monsieur Bastin dort.**  
  *Shh! Toto is asleep. Mr Bastin is asleep.*
- `S06-ISI-02` **Isidore Ménard** — **Un, deux, trois, quatre valises. Bon.**  
  *One, two, three, four suitcases. Good.*
- `S06-ISI-03` **Isidore Ménard** — **Et… une, deux, trois, quatre pelotes. Hmm.**  
  *And… one, two, three, four balls of wool. Hmm.*  [One eyebrow up. Says nothing else.]  🌱 4 pelotes
- 👁 `S06-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `S06-GER-02` **Madame Germaine** — **Je tricote, je tricote…**  
  *I knit, I knit…*  [Sweet smile.]

## S07 · Bruxelles ! — 11h30

> Setting: `compartiment` · present: Toto, Madame Germaine, Henri Bastin, Odette Lavigne, Docteur Moreau, Isidore Ménard

- `S07-CON-01` **Le contrôleur** — **Bruxelles ! Bruxelles ! Terminus !**  
  *Brussels! Last stop!*
- ⚙️ *scene change: {"asleep": []}*
- `S07-BAS-01` **Henri Bastin** — **Hein ? Bruxelles ?**  
  *Huh? Brussels?*  [Wakes up.]
- `S07-BAS-02` **Henri Bastin** — **Ma valise… Hein ? Elle est légère !**  
  *My suitcase… Huh? It's light!*  [Lifts 'his' red suitcase. Surprised.]
- ⚙️ *scene change: {"cases": "open1"}*
- `S07-BAS-03` **Henri Bastin** — **Une robe rose ? Un chapeau ?**  
  *A pink dress? A hat?*
- `S07-BAS-04` **Henri Bastin** — **Ce n'est pas ma valise !**  
  *This isn't my suitcase!*
- ⚙️ *scene change: {"cases": "open2"}*
- `S07-ODE-01` **Odette Lavigne** — **Une pipe ? Des livres ? Ce n'est pas ma valise !**  
  *A pipe? Books? This isn't my suitcase!*
- `S07-BAS-05` **Henri Bastin** — **Le livre… Mon diamant ! Le diamant bleu !**  
  *The book… My diamond! The blue diamond!*  [Opens a hollow book. Empty.]
- `S07-BAS-06` **Henri Bastin** — **Il n'est pas là !**  
  *It's not here!*
- ❓ `S07-Q01` **Isidore Ménard** — **Le diamant est bleu ou rouge ?**  
  *Is the diamond blue or red?*  
  options: ✅ 🔵 bleu · 🔴 rouge
  - if wrong: `S07-ISI-W01` **Isidore Ménard** — **Non. Écoutez : « Le diamant bleu ! »**  
  *No. Listen: 'The blue diamond!'*
- `S07-BAS-07` **Henri Bastin** — **C'est elle ! Mademoiselle ! C'est elle !**  
  *It's her! Mademoiselle! It's her!*  [Points furiously at Odette.]
- `S07-ODE-02` **Odette Lavigne** — **Moi ? Non ! Non, non, non !**  
  *Me? No! No, no, no!*
- `S07-ISI-01` **Isidore Ménard** — **Stop ! Restez ici. Tout le monde !**  
  *Stop! Stay here. Everyone!*  [Raises his umbrella like a baton.]
- ⚙️ *scene change: {"who": ["TOT", "GER", "BAS", "ODE", "MOR", "ISI", "CON"]}*
- `S07-ISI-02` **Isidore Ménard** — **Une valise rouge. Un diamant bleu. Qui ?**  
  *A red suitcase. A blue diamond. Who?*  [Turns to the player.]
- `S07-ISI-03` **Isidore Ménard** — **À vous ! Regardez. Écoutez. Pensez.**  
  *Your turn! Look. Listen. Think.*

---

## L'enquête (investigation hub)

`HUB-ISI-01` **Isidore Ménard** — **Posez des questions. Regardez les objets. Et le carnet… pensez !**  
  *Ask questions. Look at the objects. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 À onze heures, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 👀 Vous voyez qui ? |
|---|---|---|---|
| **Henri Bastin** | **Ici ! Je dors !**<br>*Here! I'm asleep!* | **Je dors ! J'ai mal à la tête. Le comprimé du docteur…**<br>*I'm sleeping! I have a headache. The doctor's pill…* | **Personne ! Je dors !**<br>*Nobody! I'm asleep!* |
| **Odette Lavigne** | **Au wagon-restaurant… avec vous !**<br>*In the dining car… with you!* 📌`ALIBI_ODE` | **Je bois un café. Je chante.**<br>*I'm drinking a coffee. I'm singing.* | **Vous ! Et l'inspecteur !**<br>*You! And the inspector!* |
| **Docteur Moreau** | **Dans le couloir.**<br>*In the corridor.* 📌`MOR_COULOIR` | **Je fume. Je lis le journal.**<br>*I'm smoking. I'm reading the paper.* | **Personne. Le rideau est fermé. Je ne vois pas.**<br>*Nobody. The curtain is closed. I can't see.* 📌`RIDEAU` |
| **Madame Germaine** | **Ici. Dans le compartiment.**<br>*Here. In the compartment.* 📌`GER_ICI` | **Je tricote. Je suis vieille, monsieur l'inspecteur…**<br>*I'm knitting. I'm old, inspector…* | **Monsieur Bastin dort. Toto dort. C'est tout.**<br>*Mr Bastin is asleep. Toto is asleep. That's all.* |
| **Toto** | **Ici !**<br>*Here!* | **Je dessine ! Après, je dors.**<br>*I'm drawing! Then I sleep.* | **Madame Germaine ferme le rideau. Elle dit : « Le soleil ! »**<br>*Madame Germaine closes the curtain. She says: 'The sun!'* 📌`SOLEIL` |
| **Le contrôleur** | **Dans le couloir. Je travaille.**<br>*In the corridor. I'm working.* | **Je regarde les billets.**<br>*I'm checking tickets.* | **Le docteur. Il fume. Vingt minutes.**<br>*The doctor. He's smoking. Twenty minutes.* 📌`CON_DOCTEUR` |

### Objects (close-ups)

- **le dessin** — `OBJ-DESSIN-1` **Isidore Ménard** — **Le dessin de Toto. C'est le train.**  
  *Toto's drawing. It's the train.*
  - ↻ back: `OBJ-DESSIN-2` **Isidore Ménard** — **Oh ! Un télégramme !**  
  *Oh! A telegram!* 📌`TELEGRAMME`
- **la fenêtre** — `OBJ-FENETRE` **Isidore Ménard** — **La fenêtre. Il pleut. Il pleut toujours.**  
  *The window. It's raining. Still raining.* 📌`PLUIE`
- **les pelotes** — `OBJ-PELOTES` **Isidore Ménard** — **Une, deux, trois, quatre pelotes. Deux pelotes bleues.**  
  *One, two, three, four balls of wool. Two blue ones.* 📌`PELOTES`
- **les valises** — `OBJ-VALISES` **Isidore Ménard** — **La valise de Monsieur Bastin : la robe rose. La valise d'Odette : les livres.**  
  *Mr Bastin's suitcase: the pink dress. Odette's suitcase: the books.* 📌`VALISES`
- **le livre** — `OBJ-LIVRE` **Isidore Ménard** — **Le livre. Il est vide.**  
  *The book. It's empty.* 📌`LIVRE`
- **le comprimé** — `OBJ-COMPRIME` **Isidore Ménard** — **Le comprimé du docteur : aspirine.**  
  *The doctor's pill: aspirin.* 📌`COMPRIME`
- **le billet** — `OBJ-BILLET` **Isidore Ménard** — **Le billet de Monsieur Bastin. Compartiment sept. Réservation : J. Grosjean.**  
  *Mr Bastin's ticket. Compartment seven. Booked by: J. Grosjean.* 📌`BILLET`
- **la valise marron** — `OBJ-ETIQUETTE` **Isidore Ménard** — **La valise marron de Madame Germaine. L'étiquette : G. Grosjean.**  
  *Madame Germaine's brown suitcase. The label: G. Grosjean.* 📌`ETIQUETTE`

### Montrer (show an object to someone)

- `TELEGRAMME:GER` → **Un télégramme ? Je… je ne sais pas…** — *A telegram? I… I don't know…*
- `TELEGRAMME:ODE` → **Un télégramme ? Ce n'est pas à moi !** — *A telegram? It's not mine!*
- `TELEGRAMME:TOT` → **C'est mon dessin ! Le papier ? Il est par terre. À Bruges.** — *It's my drawing! The paper? It was on the floor. At Bruges.*
- `TELEGRAMME:BAS` → **« Diamant bleu »… « compartiment sept »… C'est mon diamant !** — *'Blue diamond'… 'compartment seven'… That's my diamond!*
- `TELEGRAMME:MOR` → **« Tu es prête ? » Hmm. Ce n'est pas pour moi.** — *'Are you ready (f.)?' Hmm. It's not for me.*
- `PELOTES:TOT` → **Elle est lourde, la pelote bleue !** — *It's heavy, the blue ball!* 📌`LOURDE`
- `PELOTES:GER` → **C'est une pelote… pour l'écharpe.** — *It's a ball of wool… for the scarf.*
- `PLUIE:GER` → **Le soleil… euh… oui… non…** — *The sun… er… yes… no…*
- `PLUIE:TOT` → **Il pleut ! Pas de soleil !** — *It's raining! No sun!*
- `COMPRIME:MOR` → **C'est de l'aspirine. Pour la tête. C'est normal.** — *It's aspirin. For the head. It's normal.*
- `BILLET:BAS` → **C'est mon billet. Jules, mon assistant, fait la réservation.** — *That's my ticket. Jules, my assistant, makes the booking.*
- `ETIQUETTE:GER` → **Grosjean… c'est mon nom. Et alors ?** — *Grosjean… that's my name. So what?*
- `LIVRE:BAS` → **Le diamant est dans le livre. Toujours !** — *The diamond is in the book. Always!*
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `TELEGRAMME` 📨 **Le télégramme : « Diamant bleu. Valise rouge. Train 10 h. Compartiment 7. Tu es prête ? — J. »** — *The telegram: 'Blue diamond. Red suitcase. Train 10:00. Compartment 7. Are you ready (f.)? — J.'*
- `ALIBI_ODE` ☕ **Odette : « Au wagon-restaurant… avec vous ! »** — *Odette: 'In the dining car… with you!'*
- `MOR_COULOIR` 🚬 **Le docteur : « Dans le couloir. »** — *The doctor: 'In the corridor.'*
- `CON_DOCTEUR` 🎫 **Le contrôleur : « Le docteur. Il fume. Vingt minutes. »** — *The conductor: 'The doctor. Smoking. Twenty minutes.'*
- `RIDEAU` 🎭 **Le docteur : « Le rideau est fermé. Je ne vois pas. »** — *The doctor: 'The curtain is closed. I can't see.'*
- `GER_ICI` 🧶 **Madame Germaine : « Ici. Dans le compartiment. »** — *Madame Germaine: 'Here. In the compartment.'*
- `SOLEIL` ☀️ **Toto : « Madame Germaine ferme le rideau. Elle dit : « Le soleil ! » »** — *Toto: 'Madame Germaine closes the curtain. She says: "The sun!"'*
- `PLUIE` 🌧️ **La fenêtre : il pleut.** — *The window: it's raining.*
- `PELOTES` 🔵 **Quatre pelotes. Deux pelotes bleues.** — *Four balls of wool. Two blue ones.*
- `LOURDE` ⚖️ **Toto : « Elle est lourde, la pelote bleue ! »** — *Toto: 'It's heavy, the blue ball!'*
- `VALISES` 🧳 **Les deux valises rouges : changées.** — *The two red suitcases: swapped.*
- `LIVRE` 📕 **Le livre de Monsieur Bastin : vide.** — *Mr Bastin's book: empty.*
- `COMPRIME` 💊 **Le comprimé : aspirine.** — *The pill: aspirin.*
- `BILLET` 🎟️ **Billet de Monsieur Bastin : « Réservation : J. Grosjean »** — *Mr Bastin's ticket: 'Booked by: J. Grosjean'*
- `ETIQUETTE` 🏷️ **Valise de Madame Germaine : « G. Grosjean »** — *Madame Germaine's suitcase: 'G. Grosjean'*

### Deductions (notebook)

**D1 · Le télégramme** — unlocks with: TELEGRAMME
- Le télégramme dit : « Tu es **[prête]** ? »  — options: prêt / prête
- Donc, le télégramme est pour **[une femme]**.  — options: un homme / une femme / un enfant

**D2 · Onze heures** — unlocks with: ALIBI_ODE, MOR_COULOIR, GER_ICI
- À onze heures, Odette est dans le **[wagon-restaurant]**.  — options: wagon-restaurant / couloir / compartiment
- Le docteur est dans le **[couloir]**.  — options: wagon-restaurant / couloir / compartiment
- Madame Germaine est dans le **[compartiment]**.  — options: wagon-restaurant / couloir / compartiment

**D3 · Le soleil** — unlocks with: SOLEIL, PLUIE
- Madame Germaine dit : « Le **[soleil]** ! »  — options: soleil / chocolat / train
- Mais il **[pleut]**.  — options: pleut / dort / chante
- Le rideau est fermé. Le docteur ne **[voit]** pas.  — options: voit / fume / dort

**D4 · Les pelotes** — unlocks with: PELOTES
- À Ostende : **[trois]** pelotes.  — options: deux / trois / quatre
- À Bruxelles : **[quatre]** pelotes.  — options: deux / trois / quatre
- Le diamant est dans la **[pelote]**.  — options: pelote / valise / robe

**D5 · J. ?** (bonus) — unlocks with: BILLET, ETIQUETTE
- Le billet : « Réservation : J. **[Grosjean]** ».  — options: Grosjean / Lavigne / Moreau
- La valise de Madame Germaine : « G. **[Grosjean]** ».  — options: Grosjean / Lavigne / Moreau
- J., c'est **[Jules]**.  — options: Jules / Toto / le docteur

### La réunion

`REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien.**  
  *Ladies and gentlemen… Look carefully.*

`REU-Q01` **Isidore Ménard** — **Qui prend le diamant ?**  
  *Who takes the diamond?*  → answer: **Madame Germaine**

`REU-Q02` **Isidore Ménard** — **Et le diamant… il est où ?**  
  *And the diamond… where is it?*  → answer: **dans la pelote**

`REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## S09 · La solution — 11h45

> Setting: `compartiment` · present: Toto, Madame Germaine, Henri Bastin, Odette Lavigne, Docteur Moreau, Isidore Ménard, Le contrôleur

- `S09-ISI-01` **Isidore Ménard** — **Le télégramme dit : « Tu es prête ? » Prête, avec un E. C'est une femme.**  
  *The telegram says: 'Are you ready?' Prête, with an E. It's a woman.*  [Writes a big E in the air with his pencil.]
- `S09-ISI-02` **Isidore Ménard** — **Le docteur ? Non. C'est un homme.**  
  *The doctor? No. He's a man.*
- `S09-MOR-01` **Docteur Moreau** — **Merci, inspecteur.**  
  *Thank you, inspector.*
- `S09-ISI-03` **Isidore Ménard** — **Mademoiselle Lavigne ? Non. À onze heures, elle est avec nous. Au wagon-restaurant.**  
  *Miss Lavigne? No. At eleven, she's with us. In the dining car.*
- `S09-ODE-01` **Odette Lavigne** — **Merci, merci, inspecteur !**  
  *Thank you, thank you, inspector!*
- `S09-ISI-04` **Isidore Ménard** — **Madame Germaine ferme le rideau. Elle dit : « Le soleil ! »**  
  *Madame Germaine closes the curtain. She says: 'The sun!'*
- `S09-ISI-05` **Isidore Ménard** — **Mais regardez : il pleut. Toujours !**  
  *But look: it's raining. Always!*  [Points at the window with his umbrella.]
- `S09-ISI-06` **Isidore Ménard** — **À Ostende : une, deux, trois pelotes. À Bruxelles : une, deux, trois… quatre pelotes.**  
  *At Ostend: one, two, three balls of wool. At Brussels: one, two, three… four.*
- ⚙️ *scene change: {"diamond": true, "pelotes": 3}*
- `S09-ISI-07` **Isidore Ménard** — **Et dans la pelote… voilà !**  
  *And inside the ball of wool… there!*  [Unwinds the second blue ball. The blue diamond drops into his palm.]
- `S09-BAS-01` **Henri Bastin** — **Mon diamant !**  
  *My diamond!*
- `S09-ISI-08` **Isidore Ménard** — **Simple. Très simple.**  
  *Simple. Very simple.*
- ⚙️ *scene change: {"pose": {"GER": "cold"}}*
- `S09-GER-01` **Madame Germaine** — **Bravo, inspecteur. Bravo.**  
  *Bravo, inspector. Bravo.*  [The sweet-granny voice is gone: cold, steely.]
- `S09-ISI-09` **Isidore Ménard** — **Toto… Madame Germaine, c'est ta grand-mère ?**  
  *Toto… is Madame Germaine your grandmother?*
- `S09-TOT-01` **Toto** — **Non ! C'est la voisine !**  
  *No! She's the neighbour!*

## S10 · Le quai de Bruxelles — 11h50

> Setting: `quai_bruxelles` · present: Isidore Ménard, Henri Bastin, Madame Germaine, Jules

- `S10-JUL-01` **Jules** — **Monsieur Bastin ! Bonjour ! Bon voyage ?**  
  *Mr Bastin! Hello! Good trip?*  [Runs up, all smiles.]
- ⚙️ *scene change: {"pose": {"JUL": "shock"}}*
- `S10-JUL-02` **Jules** — **… Maman ?**  
  *… Mum?*  [Sees Germaine held by the conductor. Freezes.]
- `S10-ISI-01` **Isidore Ménard** — **J. … Jules.**  
  *J. … Jules.*
- `S10-BAS-01` **Henri Bastin** — **Jules ?! Mon assistant ?!**  
  *Jules?! My assistant?!*
- `S10-ISI-02` **Isidore Ménard** — **Prête. Un petit « e »… un grand secret.**  
  *Prête. A little 'e'… a big secret.*  [Turns to the player.]
- `S10-ISI-03` **Isidore Ménard** — **Les mots ne mentent pas.**  
  *Words don't lie.*
- ⚙️ *scene change: {"place": "fin", "who": ["ISI"], "umbrella": false, "pose": {}}*
- `S10-ISI-04` **Isidore Ménard** — **Et maintenant… les frites !**  
  *And now… the fries!*

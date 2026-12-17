# Les Enquêtes de l'inspecteur Ménard — Affaire n° 3 : Le Bruit dans la cave

*Paris, jeudi 1er novembre 1934. Il pleut.* · Niveau A1+ · generated from `script/case3.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C3-S01 · La gare Montparnasse — 16h30

> Setting: `gare` · present: Isidore Ménard, Toto

- `C3-S01-ISI-01` **Isidore Ménard** — **Paris ! Ma ville !**  
  *Paris! My city!*  [Breathes in the wet air, delighted.]
- `C3-S01-ISI-02` **Isidore Ménard** — **Il pleut. Comme en Belgique !**  
  *It's raining. Like in Belgium!*  [Looks at the sky, one eyebrow up.]
- `C3-S01-ISI-03` **Isidore Ménard** — **Jeudi, le premier novembre : la Toussaint.**  
  *Thursday, the first of November: All Saints' Day.*  [Reads the date on a newspaper stand.]
- `C3-S01-TOT-01` **Toto** — **Inspecteur ! Où est la tour Eiffel ?**  
  *Inspector! Where is the Eiffel Tower?*  [Jumps up and down in a puddle.]
- `C3-S01-ISI-04` **Isidore Ménard** — **Plus tard, Toto. D'abord, le télégramme.**  
  *Later, Toto. First, the telegram.*  [Takes a yellow paper from his pocket.]
- ⚙️ *scene change: {"telegram": true}*
- 👁 `C3-S01-LOOK1` **Isidore — Regardez : un télégramme de Madame de Kerbriand.** *(freeze-frame: the player explores the panel)*
- ❓ `C3-S01-Q01` **Isidore Ménard** — **Qu'est-ce qu'il y a dans la cave ?**  
  *What is there in the cellar?*  
  options: ✅ 🔊 Un bruit. · 🍷 Du vin.
  - if wrong: `C3-S01-ISI-W01` **Isidore Ménard** — **Non… Regardez bien le télégramme.**  
  *No… Look carefully at the telegram.*
- `C3-S01-TOT-02` **Toto** — **Un bruit ? C'est un fantôme !**  
  *A noise? It's a ghost!*  [Eyes wide.]
- `C3-S01-ISI-05` **Isidore Ménard** — **Un fantôme ? Non, Toto. Un fantôme, ça ne ment pas. Un menteur, ça ment : il dit non, et c'est oui.**  
  *A ghost? No, Toto. A ghost doesn't lie. A liar lies: he says no, and it's yes.*  [Wags a finger like a schoolteacher.]
- `C3-S01-TOT-03` **Toto** — **Ça ment ? Comme moi, avec les bonbons !**  
  *Lies? Like me, with the sweets!*  [Cheeky grin.]
- `C3-S01-ISI-06` **Isidore Ménard** — **Hmm. Un bruit… et peut-être un menteur.**  
  *Hmm. A noise… and maybe a liar.*  [One eyebrow rises very slowly.]
- ⚙️ *scene change: {"telegram": false, "who": ["ISI", "TOT", "LUL"]}*
- `C3-S01-LUL-01` **Lulu** — **Hep ! Monsieur ! Une fleur pour la Toussaint ?**  
  *Hey! Sir! A flower for All Saints'?*  [Pops up with a bucket of bronze flowers, cheeky.]
- `C3-S01-TOT-04` **Toto** — **Oh, elle est jolie, la fleur !**  
  *Oh, the flower is pretty!*
- `C3-S01-LUL-02` **Lulu** — **Je suis Lulu. J'habite rue Dareau. Je connais Paris : les rues, les escaliers… et les caves !**  
  *I'm Lulu. I live on rue Dareau. I know Paris: the streets, the stairs… and the cellars!*  [Proud, fists on hips.]
- `C3-S01-ISI-07` **Isidore Ménard** — **Les caves ? Hmm. Rue de la Tombe-Issoire, numéro douze : c'est loin ?**  
  *The cellars? Hmm. Rue de la Tombe-Issoire, number twelve: is it far?*
- `C3-S01-LUL-03` **Lulu** — **Non ! Tout droit, puis la deuxième rue à gauche. Suivez-moi ! Hep !**  
  *No! Straight on, then the second street on the left. Follow me! Hey!*  [Points and marches off.]
- ❓ `C3-S01-Q02` **Isidore Ménard** — **Tout droit… puis la deuxième rue à… ?**  
  *Straight on… then the second street on… ?*  
  options: ✅ ⬅️ à gauche · ➡️ à droite
  - if wrong: `C3-S01-ISI-W02` **Isidore Ménard** — **Non… Lulu dit : à gauche.**  
  *No… Lulu says: on the left.*
- `C3-S01-TOT-05` **Toto** — **Hep ! Hep ! Elle est rigolote !**  
  *Hey! Hey! She's funny!*  [Runs after her.]
- `C3-S01-ISI-08` **Isidore Ménard** — **Merci, Lulu. Allons-y !**  
  *Thank you, Lulu. Let's go!*  [Opens his umbrella, follows.]

## C3-S02 · La rue de la Tombe-Issoire — 17h30

> Setting: `rue` · present: Isidore Ménard, Toto, Lulu

- `C3-S02-ISI-01` **Isidore Ménard** — **Rue de la Tombe-Issoire. Numéro douze.**  
  *Rue de la Tombe-Issoire. Number twelve.*
- `C3-S02-TOT-01` **Toto** — **Toc, toc, toc, toc ! Quel bruit !**  
  *Knock, knock, knock, knock! What a noise!*  [Hands over his ears.]
- `C3-S02-LUL-01` **Lulu** — **C'est la presse de Monsieur Roussel. L'imprimerie, là.**  
  *It's Mr Roussel's press. The printing shop, there.*  [Points next door.]
- 👁 `C3-S02-LOOK1` **Isidore — Regardez l'affiche : « Ouvert jusqu'à vingt-deux heures. »** *(freeze-frame: the player explores the panel)*
- `C3-S02-ISI-02` **Isidore Ménard** — **Une imprimerie. On imprime des journaux, des livres.**  
  *A printing shop. They print newspapers, books.*
- `C3-S02-LUL-02` **Lulu** — **Moi, je passe par la ruelle, derrière. Il y a un vieux puits, avec des marches.**  
  *Me, I go through the lane, behind. There's an old well, with steps.*  [Points to the dark gap between the houses.]
- `C3-S02-TOT-02` **Toto** — **Des marches ? Pour quoi faire ?**  
  *Steps? What for?*  [Eyes wide.]
- `C3-S02-LUL-04` **Lulu** — **Pour descendre sous la rue ! Mais chut !**  
  *To go down under the street! But shh!*  [Finger on her lips, grinning.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LUL", "ROU"], "cart": true}*
- `C3-S02-ROU-01` **Monsieur Roussel** — **Pardon ! Pardon ! Ma charrette !**  
  *Sorry! Sorry! My cart!*  [Pulling a squeaking handcart piled with paper.]
- `C3-S02-TOT-03` **Toto** — **Cri, cri, cri ! Elle chante !**  
  *Squeak, squeak, squeak! It's singing!*  [Delighted.]
- `C3-S02-ROU-02` **Monsieur Roussel** — **Ha ! Elle chante toujours. Cri, cri, cri ! Je suis Roussel, l'imprimeur.**  
  *Ha! She always sings. Squeak, squeak, squeak! I'm Roussel, the printer.*  [Jovial, ink on his fingers.]
- `C3-S02-ROU-03` **Monsieur Roussel** — **Mon atelier ouvre à sept heures. Il ferme à vingt-deux heures. Après : silence !**  
  *My workshop opens at seven. It closes at ten p.m. After that: silence!*  [Raises a finger.]
- `C3-S02-ROU-05` **Monsieur Roussel** — **Le soir, je joue aux cartes au Café du Lion, au coin de la rue. Avec les amis !**  
  *In the evening I play cards at the Café du Lion, at the corner of the street. With my friends!*  [Mimes dealing cards, winks.]
- `C3-S02-ROU-04` **Monsieur Roussel** — **Ma charrette ? Je la prête à tout le monde. Aux voisins, aux amis…**  
  *My cart? I lend it to everyone. To neighbours, to friends…*  [Pats the handle fondly.]
- `C3-S02-ISI-03` **Isidore Ménard** — **À tout le monde. Hmm.**  
  *To everyone. Hmm.*  [Notes it in his little notebook.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LUL", "ROU", "LAG"], "cart": false}*
- `C3-S02-LAG-01` **Madame Lagarde** — **Bonjour, bonjour ! Vous êtes l'inspecteur ? Je suis Madame Lagarde, la concierge.**  
  *Hello, hello! You're the inspector? I'm Madame Lagarde, the concierge.*  [Leans out of her lodge window, beaming.]
- `C3-S02-LAG-02` **Madame Lagarde** — **Je vois tout. J'entends tout. Cette porte : personne n'entre, personne ne sort. Je vois !**  
  *I see everything. I hear everything. This door: nobody comes in, nobody goes out. I see!*  [Taps her ear, then her eye.]
- `C3-S02-LAG-05` **Madame Lagarde** — **Et j'écris tout, dans mon carnet ! Avec mon crayon jaune… Mon crayon ? Où est mon crayon ?**  
  *And I write everything down, in my notebook! With my yellow pencil… My pencil? Where's my pencil?*  [Pulls out a little notebook, pats her grey bun for the pencil that always sits there: nothing.]
- `C3-S02-TOT-04` **Toto** — **Il n'est pas dans vos cheveux !**  
  *It isn't in your hair!*  [On tiptoe, peering at her bun.]
- `C3-S02-LAG-06` **Madame Lagarde** — **Mon crayon est toujours dans mes cheveux. Toujours ! Et aujourd'hui… rien. Bizarre !**  
  *My pencil is always in my hair. Always! And today… nothing. Strange!*  [Puzzled, then waves it away with a laugh.]
- `C3-S02-LAG-07` **Madame Lagarde** — **J'ai les clés de la maison, des grandes et des petites : la porte, le grenier, les chambres… mais pas la cave !**  
  *I have the keys to the house, big ones and little ones: the door, the attic, the bedrooms… but not the cellar!*  [Jingles her big ring of keys.]
- `C3-S02-ISI-04` **Isidore Ménard** — **Très bien, madame. Et Madame de Kerbriand ?**  
  *Very good, madame. And Madame de Kerbriand?*
- `C3-S02-LAG-04` **Madame Lagarde** — **Au premier étage. L'escalier est à droite. Le salon est tout droit.**  
  *On the first floor. The stairs are on the right. The living room is straight ahead.*
- ❓ `C3-S02-Q01` **Isidore Ménard** — **L'escalier : à gauche ou à droite ?**  
  *The stairs: left or right?*  
  options: ⬅️ à gauche · ✅ ➡️ à droite
  - if wrong: `C3-S02-ISI-W01` **Isidore Ménard** — **Non… Madame Lagarde dit : à droite.**  
  *No… Madame Lagarde says: on the right.*
- `C3-S02-ISI-05` **Isidore Ménard** — **Merci, madame. Montons ! En haut !**  
  *Thank you, madame. Let's go up! Upstairs!*  [Closes his umbrella.]

## C3-S03 · Le salon de Madame — 18h30

> Setting: `salon` · present: Madame de Kerbriand, Isidore Ménard, Toto

- `C3-S03-KER-01` **Madame de Kerbriand** — **Inspecteur ! Enfin ! Entrez, entrez.**  
  *Inspector! At last! Come in, come in.*  [Brisk, bossy, relieved.]
- `C3-S03-ISI-01` **Isidore Ménard** — **Madame de Kerbriand ! Quel plaisir !**  
  *Madame de Kerbriand! What a pleasure!*  [A little bow.]
- `C3-S03-KER-02` **Madame de Kerbriand** — **Voici ma maison de Paris. Elle a un problème : la cave.**  
  *This is my Paris house. It has a problem: the cellar.*
- `C3-S03-KER-03` **Madame de Kerbriand** — **Je suis à Paris depuis mardi. Chaque soir, à vingt-trois heures : toc, toc, toc… et toc, toc.**  
  *I've been in Paris since Tuesday. Every evening at eleven p.m.: knock, knock, knock… and knock, knock.*  [Raps her cane on the floor: three, a pause, two.]
- `C3-S03-KER-04` **Madame de Kerbriand** — **Le bruit vient d'en bas, de la cave.**  
  *The noise comes from below, from the cellar.*  [Points her cane at the floor.]
- `C3-S03-KER-11` **Madame de Kerbriand** — **Sous Paris, il y a les catacombes. Ma cave touche les catacombes. Mais le vieux passage est fermé : il y a un mur. C'est le mur de mon mari.**  
  *Under Paris there are the catacombs. My cellar touches the catacombs. But the old passage is closed: there's a wall. It's my husband's wall.*  [Draws a wall in the air with her cane.]
- `C3-S03-KER-12` **Madame de Kerbriand** — **Moi, je ne descends pas. Il y a des rats. Je déteste les rats !**  
  *Me, I don't go down. There are rats. I hate rats!*  [A shudder, then annoyed with herself.]
- `C3-S03-ISI-02` **Isidore Ménard** — **Trois coups… et deux coups. Hmm.**  
  *Three knocks… and two knocks. Hmm.*  [Counts on his fingers.]
- ❓ `C3-S03-Q01` **Isidore Ménard** — **Trois et deux : ça fait ?**  
  *Three and two: that makes?*  
  options: ✅ 5️⃣ cinq · 4️⃣ quatre
  - if wrong: `C3-S03-ISI-W01` **Isidore Ménard** — **Non, c'est faux. Trois, et deux : un, deux, trois, quatre, cinq.**  
  *No, that's false. Three, and two: one, two, three, four, five.*
- `C3-S03-ISI-03` **Isidore Ménard** — **Cinq coups. Toujours cinq.**  
  *Five knocks. Always five.*  [Eyebrows up.]
- ⚙️ *scene change: {"who": ["KER", "ISI", "TOT", "MAI"]}*
- `C3-S03-MAI-05` **Maïwenn** — **Les catacombes ? Les morts… sous la maison ?!**  
  *The catacombs? The dead… under the house?!*  [Crosses herself, as white as her lace coiffe.]
- `C3-S03-MAI-01` **Maïwenn** — **Madame, c'est l'Ankou ! Chez nous, en Bretagne, l'Ankou, c'est la mort.**  
  *Madame, it's the Ankou! At home in Brittany, the Ankou is Death.*  [Whispers, wide-eyed, hands clasped in her apron.]
- `C3-S03-MAI-02` **Maïwenn** — **Il a une charrette. Cri, cri, cri… la nuit, dans la ruelle !**  
  *He has a cart. Squeak, squeak, squeak… at night, in the lane!*
- `C3-S03-KER-05` **Madame de Kerbriand** — **Maïwenn ! L'Ankou n'existe pas !**  
  *Maïwenn! The Ankou doesn't exist!*  [Sharp.]
- `C3-S03-MAI-03` **Maïwenn** — **Je ne descends plus à la cave. Non et non !**  
  *I'm not going down to the cellar any more. No and no!*
- `C3-S03-ISI-04` **Isidore Ménard** — **Cri, cri, cri… Une charrette. Hmm.**  
  *Squeak, squeak, squeak… A cart. Hmm.*  [One eyebrow slowly rises.]
- `C3-S03-TOT-01` **Toto** — **Comme la charrette de Monsieur Roussel !**  
  *Like Mr Roussel's cart!*  [Pleased with himself.]
- `C3-S03-ISI-05` **Isidore Ménard** — **Peut-être, Toto. Peut-être.**  
  *Maybe, Toto. Maybe.*
- ⚙️ *scene change: {"who": ["KER", "ISI", "TOT", "MAI", "HUB"]}*
- `C3-S03-HUB-01` **Monsieur Hubert** — **Ma tante ! C'est la presse de Roussel ! Ou un fantôme ! Cette maison est folle ! Vendez la maison !**  
  *Auntie! It's Roussel's press! Or a ghost! This house is mad! Sell the house!*  [Bursts in, waving his hands, nervous.]
- `C3-S03-TOT-02` **Toto** — **C'est faux ! La presse fait toc, toc, toc, toc… Pas trois, et deux !**  
  *That's wrong! The press goes knock, knock, knock, knock… Not three, and two!*  [Very sure of himself.]
- `C3-S03-KER-13` **Madame de Kerbriand** — **Voici Hubert, mon neveu. Il habite ici. Il dort toute la journée !**  
  *This is Hubert, my nephew. He lives here. He sleeps all day long!*  [Dry as dust.]
- `C3-S03-HUB-02` **Monsieur Hubert** — **Moi, je pars demain matin. Bordeaux. Mon train est à huit heures.**  
  *Me, I'm leaving tomorrow morning. Bordeaux. My train is at eight.*  [Quickly, looking at the door.]
- `C3-S03-TOT-03` **Toto** — **Monsieur Hubert a deux clés ! Une grande… et une petite !**  
  *Mr Hubert has two keys! A big one… and a little one!*  [Points at the ring of keys jingling on Hubert's belt.]
- `C3-S03-HUB-04` **Monsieur Hubert** — **La grande, c'est la cave. La petite… ce n'est rien. Rien !**  
  *The big one is the cellar. The little one… it's nothing. Nothing!*  [Stuffs the keys into his pocket.]
- ⚙️ *scene change: {"cards": true}*
- `C3-S03-TOT-04` **Toto** — **Oh ! Des cartes ! Par terre !**  
  *Oh! Cards! On the floor!*  [Points at the playing cards fallen on the rug.]
- `C3-S03-HUB-05` **Monsieur Hubert** — **Ce n'est rien ! Des cartes… pour jouer. C'est tout !**  
  *It's nothing! Cards… for playing. That's all!*  [Red in the face, one eye on his aunt.]
- `C3-S03-ISI-08` **Isidore Ménard** — **Pour jouer. Hmm.**  
  *For playing. Hmm.*  [Picks up the cards and a little paper, slips them into his notebook.]
- ⚙️ *scene change: {"cards": false}*
- `C3-S03-KER-07` **Madame de Kerbriand** — **Hubert est toujours pressé.**  
  *Hubert is always in a hurry.*
- `C3-S03-KER-14` **Madame de Kerbriand** — **Et samedi, Monsieur Fabre, le clerc du notaire, vient compter le vin. Pour mon testament.**  
  *And on Saturday Mr Fabre, the notary's clerk, comes to count the wine. For my will.*  [Rapping her cane.]
- `C3-S03-ISI-09` **Isidore Ménard** — **Jeudi… vendredi… samedi. Hmm.**  
  *Thursday… Friday… Saturday. Hmm.*  [Counts the days on his fingers.]
- `C3-S03-MAI-06` **Maïwenn** — **Et ce matin, je descends chercher du vin. Je vois un trou dans le mur… et des briques par terre ! J'ai peur. Je remonte vite !**  
  *And this morning I go down to fetch some wine. I see a hole in the wall… and bricks on the floor! I'm scared. I come back up fast!*  [Shivering.]
- `C3-S03-ISI-10` **Isidore Ménard** — **Un trou dans le mur. Madame, la cave, s'il vous plaît.**  
  *A hole in the wall. Madame, the cellar, please.*  [Tips his own bowler.]

## C3-S04 · La cuisine de Maïwenn — 19h00

> Setting: `cuisine` · present: Maïwenn, Toto, Isidore Ménard

- `C3-S04-TOT-01` **Toto** — **Maïwenn, pourquoi tu as des bougies ? Trois bougies neuves !**  
  *Maïwenn, why have you got candles? Three new candles!*  [Climbs on a stool.]
- `C3-S04-MAI-01` **Maïwenn** — **Madame donne une bougie à chacun, chaque soir. Chacun a sa couleur.**  
  *Madame gives everyone a candle every evening. Everyone has their own colour.*  [Wiping a plate.]
- `C3-S04-MAI-02` **Maïwenn** — **La blanche, c'est Madame. La bleue, c'est moi. Et la verte… c'est Monsieur Hubert.**  
  *The white one is Madame's. The blue one is mine. And the green one… is Mr Hubert's.*  [Points to each in turn.]
- ❓ `C3-S04-Q01` **Isidore Ménard** — **La bougie verte, c'est la bougie de qui ?**  
  *Whose candle is the green one?*  
  options: 👒 Madame · 🥞 Maïwenn · ✅ 🧳 Monsieur Hubert
  - if wrong: `C3-S04-ISI-W01` **Isidore Ménard** — **Non… Maïwenn dit : la verte, c'est Monsieur Hubert.**  
  *No… Maïwenn says: the green one is Mr Hubert's.*
- `C3-S04-MAI-03` **Maïwenn** — **Madame donne la bougie à vingt-deux heures. À vingt-trois heures, on éteint. Toujours ! À cause du feu.**  
  *Madame gives out the candle at ten p.m. At eleven we blow them out. Always! Because of fire.*  [Firm.]
- `C3-S04-TOT-02` **Toto** — **Et là, sur la fenêtre ? Trois petites bougies.**  
  *And there, on the windowsill? Three little candles.*  [Points.]
- `C3-S04-MAI-04` **Maïwenn** — **Ce sont les bougies d'hier soir. Je garde tout !**  
  *Those are last night's candles. I keep everything!*  [Proud of her thrift.]
- `C3-S04-ISI-01` **Isidore Ménard** — **Une bougie neuve : dix centimètres. Une heure, un centimètre.**  
  *A new candle: ten centimetres. One hour, one centimetre.*  [The schoolteacher measures with a little ruler.]
- `C3-S04-TOT-03` **Toto** — **Un centimètre, une heure ! Comme une horloge ! C'est vrai ?**  
  *One centimetre, one hour! Like a clock! Is it true?*
- `C3-S04-ISI-02` **Isidore Ménard** — **C'est vrai, Toto. C'est une bonne règle.**  
  *It's true, Toto. It's a good rule.*  [Taps the ruler.]
- ❓ `C3-S04-Q02` **Isidore Ménard** — **Trois heures : combien de centimètres ?**  
  *Three hours: how many centimetres?*  
  options: ✅ 3️⃣ trois · 🔟 dix
  - if wrong: `C3-S04-ISI-W02` **Isidore Ménard** — **Non, c'est faux. Une heure, un centimètre. Trois heures ?**  
  *No, that's false. One hour, one centimetre. Three hours?*
- `C3-S04-MAI-05` **Maïwenn** — **Chaque matin, à quatre heures, je me lève pour le pain. J'allume ma bougie bleue.**  
  *Every morning at four I get up for the bread. I light my blue candle.*  [Kneading dough.]
- `C3-S04-TOT-04` **Toto** — **Moi, je mange le pain !**  
  *Me, I eat the bread!*  [Grabs a roll.]
- `C3-S04-TOT-06` **Toto** — **Oh, un tuyau de fer ! Toc, toc, toc ! Ça résonne dans toute la maison ! C'est mon signal secret !**  
  *Oh, an iron pipe! Knock, knock, knock! It echoes through the whole house! It's my secret signal!*  [Taps the pipe with a spoon.]
- `C3-S04-MAI-06` **Maïwenn** — **Chut, Toto ! Pas ça ! Le tuyau descend à la cave !**  
  *Shh, Toto! Not that! The pipe goes down to the cellar!*  [Snatches the spoon away.]
- `C3-S04-KER-01` **Madame de Kerbriand** — **Inspecteur ! La cave ! Venez !**  
  *Inspector! The cellar! Come!*  [Calls from the top of the stairs.]

## C3-S05 · La cave — 20h00

> Setting: `cave` · present: Madame de Kerbriand, Isidore Ménard, Toto, Maïwenn

- `C3-S05-KER-01` **Madame de Kerbriand** — **Voici ma cave. Là, le vin de mon mari. Et voici son livre.**  
  *Here's my cellar. There, my husband's wine. And here's his book.*  [Cane tapping the stone.]
- `C3-S05-KER-02` **Madame de Kerbriand** — **« Quatre étagères. Vingt-quatre grands vins. »**  
  *'Four shelves. Twenty-four great wines.'*  [Reads the old ledger.]
- 👁 `C3-S05-LOOK1` **Isidore — Regardez bien les étagères.** *(freeze-frame: the player explores the panel)*
- ❓ `C3-S05-Q01` **Isidore Ménard** — **Il y a combien d'étagères pleines ?**  
  *How many shelves are full?*  
  options: ✅ 2️⃣ deux · 4️⃣ quatre
  - if wrong: `C3-S05-ISI-W01` **Isidore Ménard** — **Non… Comptez : une, deux…**  
  *No… Count: one, two…*
- `C3-S05-ISI-01` **Isidore Ménard** — **Quatre dans le livre… Deux ici. Hmm.**  
  *Four in the book… Two here. Hmm.*  [Both eyebrows climb.]
- `C3-S05-KER-03` **Madame de Kerbriand** — **Deux étagères vides ?! Mon vin ! Où est mon vin ?**  
  *Two empty shelves?! My wine! Where is my wine?*  [Outraged.]
- `C3-S05-KER-07` **Madame de Kerbriand** — **La cave a deux clés : j'ai une clé, et Hubert a l'autre clé.**  
  *The cellar has two keys: I have one, and Hubert has the other.*  [Holds up the heavy key ring.]
- `C3-S05-ISI-03` **Isidore Ménard** — **Et là, le mur : un trou. Derrière le trou… un escalier.**  
  *And there, the wall: a hole. Behind the hole… a staircase.*  [Holds the lantern to the black opening.]
- `C3-S05-KER-08` **Madame de Kerbriand** — **Le vieux passage ! Le mur de mon mari !**  
  *The old passage! My husband's wall!*  [Raps her cane, outraged.]
- `C3-S05-ISI-07` **Isidore Ménard** — **Regardez les briques du mur. Elles sont ici, dans la cave.**  
  *Look at the bricks of the wall. They are here, in the cellar.*  [Turns a fallen brick over with the tip of his umbrella.]
- ❓ `C3-S05-Q02` **Isidore Ménard** — **Quelqu'un casse le mur. Il vient d'en haut… ou d'en bas ?**  
  *Someone breaks the wall. Do they come from above… or from below?*  
  options: ⬆️ d'en haut · ✅ ⬇️ d'en bas
  - if wrong: `C3-S05-ISI-W02` **Isidore Ménard** — **Non… Regardez bien : les briques tombent ici, dans la cave.**  
  *No… Look carefully: the bricks fall here, into the cellar.*
- `C3-S05-ISI-08` **Isidore Ménard** — **D'en bas. Hmm.**  
  *From below. Hmm.*  [Peers down into the dark hole, one eyebrow up.]
- `C3-S05-TOT-03` **Toto** — **Inspecteur ! Un crayon ! Là, dans les briques !**  
  *Inspector! A pencil! There, in the bricks!*  [Squeezed in behind Isidore, pointing.]
- `C3-S05-ISI-09` **Isidore Ménard** — **Un petit crayon. Hmm.**  
  *A little pencil. Hmm.*  [Picks it up delicately, slips it into his notebook.]
- ⚙️ *scene change: {"pencil": false}*
- `C3-S05-ISI-04` **Isidore Ménard** — **Regardez : un vieux tuyau de fer. Il descend avec l'escalier.**  
  *Look: an old iron pipe. It goes down with the staircase.*  [Runs his hand along it.]
- `C3-S05-MAI-01` **Maïwenn** — **Moi, je ne descends pas ! Non et non !**  
  *Me, I'm not going down! No and no!*  [Hovering at the top of the cellar steps.]
- `C3-S05-ISI-05` **Isidore Ménard** — **En bas… Il fait noir. Madame, votre lampe, s'il vous plaît.**  
  *Down there… It's dark. Madame, your lamp, please.*
- `C3-S05-ISI-06` **Isidore Ménard** — **Toto, tu restes ici, avec Maïwenn.**  
  *Toto, you stay here. With Maïwenn.*  [Firm, finger up.]
- `C3-S05-TOT-02` **Toto** — **Oh non… Oui, inspecteur.**  
  *Oh no… Yes, inspector.*  [Arms crossed, very sulky.]

## C3-S06 · L'escalier de pierre — 20h30

> Setting: `galerie` · present: Isidore Ménard, Madame de Kerbriand

- `C3-S06-ISI-01` **Isidore Ménard** — **Un, deux, trois… Je compte les marches.**  
  *One, two, three… I'm counting the steps.*  [Lantern up, voice echoing.]
- `C3-S06-KER-01` **Madame de Kerbriand** — **Dix. Vingt. Trente.**  
  *Ten. Twenty. Thirty.*  [Tapping with her cane, step after step.]
- `C3-S06-ISI-02` **Isidore Ménard** — **Quarante. Cinquante… cinquante-trois !**  
  *Forty. Fifty… fifty-three!*
- `C3-S06-ISI-03` **Isidore Ménard** — **Cinquante-trois marches. Nous sommes sous la rue.**  
  *Fifty-three steps. We're under the street.*
- 👁 `C3-S06-LOOK1` **Isidore — Regardez : une plaque sur le mur.** *(freeze-frame: the player explores the panel)*
- `C3-S06-ISI-04` **Isidore Ménard** — **« Rue de la Tombe-Issoire ». Sous la rue, le même nom.**  
  *'Rue de la Tombe-Issoire'. Under the street, the same name.*  [Eyebrow up, amused.]
- `C3-S06-KER-02` **Madame de Kerbriand** — **Il fait froid, ici.**  
  *It's cold here.*  [Pulls her coat closed.]
- `C3-S06-ISI-05` **Isidore Ménard** — **Tout droit. Quarante pas.**  
  *Straight on. Forty paces.*  [Walking, lantern swinging.]
- `C3-S06-ISI-06` **Isidore Ménard** — **Et là : des gouttes de cire. De la cire verte.**  
  *And there: drops of wax. Green wax.*  [Touches a drop with one finger, eyebrow high.]
- `C3-S06-ISI-07` **Isidore Ménard** — **Le tuyau de fer monte vers votre cave, madame.**  
  *The iron pipe goes up towards your cellar, madame.*  [Taps it gently.]
- ⚙️ *scene change: {"grille": true}*
- `C3-S06-KER-03` **Madame de Kerbriand** — **Une grille ! Fermée ! Avec un cadenas !**  
  *A gate! Locked! With a padlock!*  [Shakes it. Clank.]
- `C3-S06-ISI-13` **Isidore Ménard** — **Une grille de fer, très solide. Et un petit cadenas : il faut une petite clé.**  
  *An iron gate, very solid. And a little padlock: it needs a little key.*  [Weighs the padlock in his hand.]
- `C3-S06-ISI-14` **Isidore Ménard** — **Je frappe sur le tuyau : toc, toc, toc… et toc, toc.**  
  *I knock on the pipe: knock, knock, knock… and knock, knock.*  [Taps the pipe with his umbrella handle.]
- `C3-S06-ISI-09` **Isidore Ménard** — **Silence. Seulement l'eau : plic… plic… plic…**  
  *Silence. Only the water: drip… drip… drip…*  [Listening hard.]
- `C3-S06-ISI-16` **Isidore Ménard** — **Personne ne répond. Hmm.**  
  *Nobody answers. Hmm.*  [One eyebrow very high.]
- `C3-S06-ISI-17` **Isidore Ménard** — **Regardez : la galerie continue derrière la grille, sous la rue… Vers où ?**  
  *Look: the gallery goes on behind the gate, under the street… Towards where?*  [Holds the lantern to the bars.]
- `C3-S06-KER-04` **Madame de Kerbriand** — **Pas de clé ! Une grille dans ma maison ! Qui a la clé du cadenas ?**  
  *No key! A gate in my house! Who has the padlock key?*  [Furious.]
- `C3-S06-KER-05` **Madame de Kerbriand** — **Hubert a la clé de la cave… mais le cadenas ?**  
  *Hubert has the cellar key… but the padlock?*  [Frowning.]
- `C3-S06-ISI-11` **Isidore Ménard** — **Bonne question, madame. La police ?**  
  *Good question, madame. The police?*  [One eyebrow rises.]
- `C3-S06-KER-06` **Madame de Kerbriand** — **Oui ! La police ! Tout de suite !**  
  *Yes! The police! Right now!*  [Already turning back to the stairs.]
- `C3-S06-ISI-12` **Isidore Ménard** — **Montons. Je téléphone au commissariat.**  
  *Let's go up. I'm phoning the police station.*

---

## L'enquête (investigation hub)

`C3-HUB-ISI-02` **Isidore Ménard** — **Le commissariat dit : « C'est la Toussaint. Demain, à six heures. » Demain ? Non ! Ce soir, je cherche le voleur. Posez des questions. Montrez les indices. Regardez les objets. Et le carnet… pensez !**  
  *The police station says: 'It's All Saints' Day. Tomorrow, at six.' Tomorrow? No! Tonight I'm looking for the thief. Ask questions. Show the clues. Look at the objects. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Hier soir, à vingt-trois heures, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 🌙 Et la nuit, vous voyez qui ? |
|---|---|---|---|
| **Madame de Kerbriand** | **Dans ma chambre, au premier étage.**<br>*In my room, on the first floor.* | **Je lis. À vingt-trois heures, j'éteins ma bougie. Toujours !**<br>*I'm reading. At eleven I blow out my candle. Always!* | **La nuit ? Je dors, moi. Mais samedi, Monsieur Fabre compte le vin. Mardi, je dis ça à tout le monde : à Hubert, à Maïwenn, à Madame Lagarde.**<br>*At night? I sleep. But on Saturday Mr Fabre counts the wine. On Tuesday I tell everyone: Hubert, Maïwenn, Madame Lagarde.* 📌`KER_SAMEDI` |
| **Maïwenn** | **Dans ma chambre. J'ai peur.**<br>*In my room. I'm scared.* | **J'entends : toc, toc, toc… et toc, toc. Et à quatre heures, je me lève pour le pain.**<br>*I hear: knock, knock, knock… and knock, knock. And at four I get up for the bread.* 📌`MAI_PAIN` | **À quatre heures, je me lève pour le pain. Et je vois Monsieur Hubert : il rentre ! Chaque nuit ! Chut…**<br>*At four I get up for the bread. And I see Mr Hubert: he comes home! Every night! Shh…* 📌`MAI_HUBERT` |
| **Monsieur Hubert** | **Dans mon lit, bien sûr !**<br>*In my bed, of course!* | **Je dors. Moi, je n'entends rien.**<br>*I'm sleeping. Me, I hear nothing.* 📌`HUB_DORT` | **Personne ! Je dors, je vous dis ! Et demain, à huit heures, je pars !**<br>*Nobody! I'm asleep, I tell you! And tomorrow at eight, I'm leaving!* |
| **Madame Lagarde** | **Dans ma loge, en bas. Je ne dors pas, moi !**<br>*In my lodge, downstairs. I don't sleep, me!* | **J'écoute. À vingt-trois heures : toc, toc, toc… et toc, toc.**<br>*I'm listening. At eleven: knock, knock, knock… and knock, knock.* 📌`LAG_COUPS` | **Monsieur Hubert ? Il ne sort jamais la nuit. Jamais ! Je vois tout !**<br>*Mr Hubert? He never goes out at night. Never! I see everything!* 📌`LAG_HUBERT` |
| **Monsieur Roussel** | **Au Café du Lion, au coin de la rue. Avec les amis.**<br>*At the Café du Lion, at the corner of the street. With my friends.* | **Ma presse s'arrête à vingt-deux heures. Après, je joue aux cartes !**<br>*My press stops at ten p.m. After that, I play cards!* 📌`ROU_PRESSE` | **Les amis ? Chut ! Un ami, c'est un ami. Mais ma charrette… Le matin, elle n'est pas à sa place !**<br>*My friends? Shh! A friend is a friend. But my cart… In the morning, it isn't where it belongs!* 📌`ROU_PLACE` |

### Objects (close-ups)

- **le livre** — `C3-HUB-OBJ-LIVRE` **Isidore Ménard** — **Le livre de la cave : quatre étagères, vingt-quatre grands vins.**  
  *The cellar book: four shelves, twenty-four great wines.* 📌`LIVRE_CAVE`
- **les bougies** — `C3-HUB-OBJ-BOUGIES2` **Isidore Ménard** — **Les bougies d'hier soir. La blanche : neuf centimètres. La bleue : sept. La verte : six.**  
  *Last night's candles. The white: nine centimetres. The blue: seven. The green: six.* 📌`BOUGIES2`
- **la carte** — `C3-HUB-OBJ-CARTE` **Isidore Ménard** — **La carte de Monsieur Roussel : « Ouvert de sept heures à vingt-deux heures. »**  
  *Mr Roussel's card: 'Open from seven to ten p.m.'* 📌`CARTE`
- **les cartes à jouer** — `C3-HUB-OBJ-CARTES` **Isidore Ménard** — **Les cartes de Monsieur Hubert. Et un papier du Café du Lion : « Monsieur Hubert : moins trois cents francs. »**  
  *Mr Hubert's cards. And a paper from the Café du Lion: 'Mr Hubert: minus three hundred francs.'* 📌`CARTES`
- **le crayon** — `C3-HUB-OBJ-CRAYON` **Isidore Ménard** — **Un petit crayon jaune. Il est dans la cave, dans les briques.**  
  *A little yellow pencil. It was in the cellar, in the bricks.* 📌`CRAYON`

### Montrer (show an object to someone)

- `default` → **Hmm… Je ne sais pas.** — *Hmm… I don't know.*
- `CARTES:HUB` → **Chut ! Pas devant ma tante ! Oui… je joue aux cartes. Et je perds beaucoup d'argent.** — *Shh! Not in front of my aunt! Yes… I play cards. And I lose a lot of money.*
- `CARTES:KER` → **Des cartes ? Hubert joue aux cartes ?! Je ne sais rien, moi !** — *Cards? Hubert plays cards?! I know nothing about it!*
- `CARTES:ROU` → **Le papier du Café du Lion ! Bon… oui. Monsieur Hubert joue avec nous. Chaque nuit, de vingt-deux heures à quatre heures. Et il perd toujours !** — *The Café du Lion paper! Well… yes. Mr Hubert plays with us. Every night, from ten p.m. to four a.m. And he always loses!* 📌`ROU_CAFE`
- `ROU_CAFE:HUB` → **Chut ! Oui, c'est vrai. Je joue chaque nuit. Mais ma tante ne sait pas !** — *Shh! Yes, it's true. I play every night. But my aunt doesn't know!*
- `ROU_CAFE:LAG` → **Au café ? Monsieur Hubert ? Non, non, non ! Il ne sort jamais. Je vois tout, moi !** — *At the café? Mr Hubert? No, no, no! He never goes out. I see everything, me!*
- `LAG_HUBERT:HUB` → **Voilà ! Madame Lagarde a raison. Je ne sors jamais. Je dors !** — *There you are! Madame Lagarde is right. I never go out. I sleep!*
- `LAG_HUBERT:ROU` → **Madame Lagarde dit ça ? Hmm… Un ami, c'est un ami. Je ne dis rien.** — *Madame Lagarde says that? Hmm… A friend is a friend. I'm not saying anything.*
- `HUB_DORT:ROU` → **Il dort ? Ha, ha, ha ! … Pardon. Je ne dis rien.** — *He's sleeping? Ha, ha, ha! … Sorry. I'm not saying anything.*
- `BOUGIES2:HUB` → **Ma bougie verte ? Je ne l'allume pas. Elle reste dans ma chambre. Toujours !** — *My green candle? I don't light it. It stays in my room. Always!* 📌`HUB_BOUGIE`
- `BOUGIES2:KER` → **Ma bougie blanche : neuf centimètres. Je l'éteins à vingt-trois heures. Toujours !** — *My white candle: nine centimetres. I put it out at eleven. Always!*
- `BOUGIES2:MAI` → **Ma bougie bleue ? À quatre heures, je fais le pain. C'est normal !** — *My blue candle? At four I make the bread. That's normal!*
- `BOUGIES2:LAG` → **Les bougies ? Moi, j'ai ma lampe. Les bougies, c'est pour Madame !** — *The candles? Me, I have my lamp. The candles are for Madame's people!*
- `CARTE:ROU` → **Oui ! Vingt-deux heures. Ensuite, ma presse dort.** — *Yes! Ten p.m. After that, my press sleeps.*
- `CRAYON:LAG` → **Mon crayon ! … Euh… non. Ce n'est pas mon crayon. Non, non !** — *My pencil! … Er… no. That's not my pencil. No, no!* 📌`LAG_CRAYON`
- `CRAYON:HUB` → **Un crayon ? Moi, je n'écris pas. Je joue… euh… je dors !** — *A pencil? Me, I don't write. I play… er… I sleep!*
- `LIVRE_CAVE:KER` → **Le livre de mon mari ! Quatre étagères… et deux vides !** — *My husband's book! Four shelves… and two empty!*
- `LIVRE_CAVE:HUB` → **Un livre ? Je ne lis pas ça. Je ne sais rien.** — *A book? I don't read that. I know nothing.*

### Clues

- `LIVRE_CAVE` 📒 **Le livre de la cave : quatre étagères, vingt-quatre grands vins.** — *The cellar book: four shelves, twenty-four great wines.*
- `BOUGIES2` 🕯️ **Les bougies d'hier soir : la blanche, neuf centimètres. La bleue, sept. La verte, six.** — *Last night's candles: the white, nine centimetres. The blue, seven. The green, six.*
- `CARTE` 🗒️ **La carte de Monsieur Roussel : ouvert jusqu'à vingt-deux heures.** — *Mr Roussel's card: open until ten p.m.*
- `CARTES` 🃏 **Les cartes de Monsieur Hubert. Café du Lion : « moins trois cents francs ».** — *Mr Hubert's cards. Café du Lion: 'minus three hundred francs'.*
- `CRAYON` ✏️ **Un petit crayon jaune, dans la cave, dans les briques.** — *A little yellow pencil, in the cellar, in the bricks.*
- `MAI_PAIN` 🍞 **Maïwenn : « À quatre heures, je me lève pour le pain. »** — *Maïwenn: 'At four I get up for the bread.'*
- `MAI_HUBERT` 🍞 **Maïwenn : « À quatre heures, je vois Monsieur Hubert : il rentre. »** — *Maïwenn: 'At four I see Mr Hubert: he comes home.'*
- `HUB_DORT` 🧳 **Monsieur Hubert : « Je dors. Je n'entends rien. »** — *Mr Hubert: 'I'm sleeping. I hear nothing.'*
- `HUB_BOUGIE` 🧳 **Monsieur Hubert : « Ma bougie verte ? Je ne l'allume pas. Elle reste dans ma chambre. »** — *Mr Hubert: 'My green candle? I don't light it. It stays in my room.'*
- `LAG_COUPS` 👂 **Madame Lagarde : « À vingt-trois heures : toc, toc, toc… et toc, toc. »** — *Madame Lagarde: 'At eleven: knock, knock, knock… and knock, knock.'*
- `LAG_HUBERT` 👁️ **Madame Lagarde : « Monsieur Hubert ne sort jamais la nuit. »** — *Madame Lagarde: 'Mr Hubert never goes out at night.'*
- `LAG_CRAYON` ✏️ **Madame Lagarde : « Ce n'est pas mon crayon ! »** — *Madame Lagarde: 'That's not my pencil!'*
- `ROU_PRESSE` 🖨️ **Monsieur Roussel : « Ma presse s'arrête à vingt-deux heures. »** — *Mr Roussel: 'My press stops at ten p.m.'*
- `ROU_PLACE` 🛒 **Monsieur Roussel : « Le matin, ma charrette n'est pas à sa place. »** — *Mr Roussel: 'In the morning my cart isn't where it belongs.'*
- `ROU_CAFE` ☕ **Monsieur Roussel : « Chaque nuit, de vingt-deux heures à quatre heures, Monsieur Hubert joue aux cartes au café. »** — *Mr Roussel: 'Every night from ten p.m. to four a.m., Mr Hubert plays cards at the café.'*
- `KER_SAMEDI` 📜 **Madame : « Samedi, Monsieur Fabre compte le vin. Mardi, je dis ça à tout le monde. »** — *Madame: 'On Saturday Mr Fabre counts the wine. On Tuesday I tell everyone.'*

### Deductions (notebook)

**B1 · Les coups** — unlocks with: LAG_COUPS, CARTE, ROU_PRESSE
- Les coups : à **[vingt-trois]** heures.  — options: vingt-trois / vingt-deux / vingt et une
- L'imprimerie ferme à **[vingt-deux]** heures.  — options: vingt-deux / vingt-trois / sept
- À vingt-trois heures, la presse est **[fermée]**.  — options: fermée / ouverte
- Le bruit passe par le **[tuyau]** de fer, de la cave à la cuisine.  — options: tuyau / mur / toit
- Toujours trois coups… et deux coups. C'est un **[signal]**.  — options: signal / fantôme / rat

**B2 · La cave** — unlocks with: LIVRE_CAVE
- Dans le livre, il y a **[quatre]** étagères.  — options: quatre / deux / six
- Dans la cave, il y a **[deux]** étagères pleines.  — options: deux / quatre / six
- Madame a une clé de la cave. L'autre clé : c'est la clé de **[Monsieur Hubert]**.  — options: Monsieur Hubert / Monsieur Roussel / Madame Lagarde
- Les briques du mur tombent dans la cave. Le voleur vient d'en **[bas]**.  — options: bas / haut
- Le voleur ne passe pas par la porte de la cave. Il passe par le **[trou]**.  — options: trou / toit / grenier

**B3 · Le puits** — unlocks with: ROU_PLACE
- La nuit, dans la ruelle : cri, cri, cri. C'est une **[charrette]**.  — options: charrette / voiture / porte
- La charrette qui fait cri, cri, cri : c'est la charrette de Monsieur **[Roussel]**.  — options: Roussel / Fabre / Hubert
- La nuit, Monsieur Roussel est au café. Mais le matin, sa charrette n'est pas à sa place. Alors, la nuit, **[quelqu'un]** prend la charrette.  — options: quelqu'un / personne / Monsieur Roussel
- Dans la ruelle, il y a un vieux puits, avec des **[marches]** pour descendre.  — options: marches / fleurs / bouteilles
- Le puits de Lulu descend sous la rue. Et la galerie, sous la rue, va vers le **[puits]**.  — options: puits / café / train

**B4 · Les cartes** — unlocks with: CARTES, ROU_CAFE, MAI_HUBERT, HUB_DORT
- Monsieur Hubert joue aux **[cartes]**.  — options: cartes / bougies / bouteilles
- Au café, Monsieur Hubert perd son **[argent]**.  — options: argent / pain / train
- Chaque nuit, de vingt-deux heures à quatre heures, Monsieur Hubert est au **[café]**.  — options: café / lit / puits
- À quatre heures, Maïwenn voit Monsieur Hubert. Il **[rentre]**.  — options: rentre / sort / dort
- Monsieur Hubert dit : « Je dors. » C'est **[faux]**.  — options: faux / vrai

**B5 · Les bougies** — unlocks with: BOUGIES2, HUB_BOUGIE
- La bougie verte, c'est la bougie de **[Hubert]**.  — options: Hubert / Maïwenn / Madame
- Une bougie neuve : dix centimètres. La bougie verte : **[six]** centimètres.  — options: six / neuf / sept
- Une heure, un centimètre. La bougie verte brûle **[quatre]** heures.  — options: quatre / une / huit
- Dans la galerie, il y a de la cire **[verte]**.  — options: verte / blanche / bleue
- La nuit, Monsieur Hubert est au café. Il n'allume pas sa bougie. Mais elle brûle quatre heures ! Alors, **[quelqu'un]** prend la bougie verte.  — options: quelqu'un / Monsieur Hubert / Madame

**B6 · Le crayon** — unlocks with: CRAYON, LAG_HUBERT
- Dans la cave, dans les briques, Toto trouve un crayon **[jaune]**.  — options: jaune / vert / bleu
- Le crayon jaune, c'est le crayon de **[Madame Lagarde]**.  — options: Madame Lagarde / Monsieur Hubert / Maïwenn
- Madame Lagarde a les clés de la porte, du grenier et des **[chambres]**… mais pas la clé de la cave.  — options: chambres / caves / cafés
- Madame Lagarde dit : « Monsieur Hubert ne sort jamais. » Monsieur Roussel et Maïwenn disent : « Il sort. » Alors, « il ne sort jamais », c'est **[faux]**.  — options: faux / vrai

**B7 · Pourquoi ?** (bonus) — unlocks with: KER_SAMEDI
- Samedi, Monsieur Fabre vient compter le **[vin]**.  — options: vin / pain / argent
- Samedi, Monsieur Fabre compte le vin. Deux étagères sont vides ! Alors, Madame Lagarde a **[peur]**.  — options: peur / faim / chaud
- Madame Lagarde prend la bougie de Monsieur Hubert : la bougie **[verte]**.  — options: verte / blanche / bleue
- Samedi, tout le monde dit : « Le voleur, c'est Monsieur **[Hubert]** ! »  — options: Hubert / Roussel / Fabre

### La réunion

`C3-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien. Et écoutez.**  
  *Ladies and gentlemen… Look carefully. And listen.*

`C3-REU-Q03` **Isidore Ménard** — **Qui prend le vin ?**  
  *Who is taking the wine?*  → answer: **Madame Lagarde**

`C3-REU-Q04` **Isidore Ménard** — **Et le vin : il part par où ?**  
  *And the wine: which way does it leave?*  → answer: **par le puits**

`C3-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C3-S10 · La réunion — 22h30

> Setting: `salon` · present: Madame de Kerbriand, Maïwenn, Monsieur Hubert, Madame Lagarde, Monsieur Roussel, Toto, Isidore Ménard

- `C3-S10-ISI-01` **Isidore Ménard** — **Les coups, c'est à vingt-trois heures. Ce n'est pas la presse : l'imprimerie ferme à vingt-deux heures.**  
  *The knocks are at eleven. It isn't the press: the printing shop closes at ten.*
- `C3-S10-ROU-01` **Monsieur Roussel** — **Exact ! Après vingt-deux heures, ma presse dort.**  
  *Exactly! After ten, my press sleeps.*  [Relieved.]
- `C3-S10-ISI-10` **Isidore Ménard** — **Toc, toc, toc… et toc, toc. Ce n'est pas un fantôme. C'est un signal. Quelqu'un frappe sur le tuyau, en bas, dans la galerie.**  
  *Knock, knock, knock… and knock, knock. It isn't a ghost. It's a signal. Somebody knocks on the pipe, down below, in the gallery.*
- `C3-S10-ISI-11` **Isidore Ménard** — **Monsieur Hubert. Vous avez la clé de la cave. Vous jouez aux cartes, et vous perdez. Et demain, vous partez à Bordeaux.**  
  *Mr Hubert. You have the cellar key. You play cards, and you lose. And tomorrow you leave for Bordeaux.*  [Slowly, one finger up for each point.]
- `C3-S10-KER-03` **Madame de Kerbriand** — **Hubert ! Tu vends mon vin ?!**  
  *Hubert! You're selling my wine?!*  [Cane raised.]
- `C3-S10-HUB-04` **Monsieur Hubert** — **Non ! Je joue aux cartes, oui… Mais le vin, non ! Ce n'est pas moi !**  
  *No! I play cards, yes… But the wine, no! It isn't me!*  [Sweating.]
- `C3-S10-ISI-12` **Isidore Ménard** — **Et votre bougie verte : six centimètres. Quatre heures. Et de la cire verte dans la galerie.**  
  *And your green candle: six centimetres. Four hours. And green wax in the gallery.*
- `C3-S10-TOT-01` **Toto** — **Alors, c'est Monsieur Hubert !**  
  *So it's Mr Hubert!*  [Triumphant, pointing.]
- `C3-S10-ISI-13` **Isidore Ménard** — **Non, Toto. Regardez bien.**  
  *No, Toto. Look carefully.*  [Raises one eyebrow, then the other.]
- `C3-S10-ISI-14` **Isidore Ménard** — **Chaque nuit, de vingt-deux heures à quatre heures, Monsieur Hubert est au Café du Lion. Avec Monsieur Roussel.**  
  *Every night from ten p.m. to four a.m., Mr Hubert is at the Café du Lion. With Mr Roussel.*
- `C3-S10-ROU-03` **Monsieur Roussel** — **C'est vrai. Il joue aux cartes avec nous. Et il perd toujours !**  
  *It's true. He plays cards with us. And he always loses!*  [An apologetic shrug at Hubert.]
- `C3-S10-MAI-02` **Maïwenn** — **Et à quatre heures, je le vois. Il rentre.**  
  *And at four I see him. He comes home.*  [Quietly.]
- `C3-S10-ISI-15` **Isidore Ménard** — **Alors, la nuit, la bougie verte brûle… mais Monsieur Hubert est au café. Quelqu'un prend sa bougie, dans sa chambre.**  
  *So at night the green candle burns… but Mr Hubert is at the café. Somebody takes his candle, from his room.*
- `C3-S10-ISI-16` **Isidore Ménard** — **Et les briques du mur sont dans la cave. Le voleur vient d'en bas, par le puits. Il n'a pas besoin de la clé de la cave.**  
  *And the bricks of the wall are in the cellar. The thief comes from below, through the well. He doesn't need the cellar key.*
- `C3-S10-ISI-17` **Isidore Ménard** — **Madame Lagarde. Vous avez les clés des chambres. Et vous dites : « Monsieur Hubert ne sort jamais. » Vous voyez tout… et vous mentez.**  
  *Madame Lagarde. You have the keys to the bedrooms. And you say: 'Mr Hubert never goes out.' You see everything… and you lie.*  [Turns slowly to the concierge.]
- `C3-S10-LAG-04` **Madame Lagarde** — **Moi ?! Non, non, non ! Je vois tout, moi !**  
  *Me?! No, no, no! I see everything, me!*  [Laughs too loudly.]
- `C3-S10-ISI-18` **Isidore Ménard** — **Et votre crayon jaune, madame ? Il est dans la cave. Dans les briques.**  
  *And your yellow pencil, madame? It's in the cellar. In the bricks.*  [Lays the little yellow pencil on the table.]
- `C3-S10-LAG-05` **Madame Lagarde** — **Mon crayon…**  
  *My pencil…*  [Her hand flies to her empty bun. Silence.]
- `C3-S10-HUB-05` **Monsieur Hubert** — **Et ma petite clé, ma tante… c'est la clé de ma boîte. Ma boîte de cartes. Pardon.**  
  *And my little key, auntie… it's the key to my box. My box of cards. Sorry.*  [Miserable, holds out the little key.]
- `C3-S10-KER-04` **Madame de Kerbriand** — **Hubert ! Des cartes ! Chez moi !**  
  *Hubert! Cards! In my house!*  [Scandalised.]
- `C3-S10-KER-05` **Madame de Kerbriand** — **Madame Lagarde ! La police, tout de suite !**  
  *Madame Lagarde! The police, right now!*  [Cane pointed at the concierge.]
- `C3-S10-LAG-06` **Madame Lagarde** — **La police ? Ah non ! Bonsoir !**  
  *The police? Oh no! Good evening!*  [Snatches the lit green candle out of Hubert's hand and runs for the stairs.]
- ⚙️ *scene change: {"who": ["KER", "MAI", "HUB", "ROU", "TOT", "ISI"], "pose": {}}*
- `C3-S10-HUB-06` **Monsieur Hubert** — **Ma bougie verte ! Elle prend ma bougie !**  
  *My green candle! She's taking my candle!*  [Points at the door.]
- `C3-S10-ISI-19` **Isidore Ménard** — **Elle va au puits ! Monsieur Roussel, le puits, dans la ruelle : fermez-le ! Maïwenn, téléphonez au commissariat !**  
  *She's going to the well! Mr Roussel, the well, in the lane: shut it! Maïwenn, phone the police station!*  [Snatches his bowler, shouting orders.]
- `C3-S10-MAI-03` **Maïwenn** — **Compris ! Le commissariat !**  
  *Understood! The police station!*  [Runs for the telephone in the hall.]
- `C3-S10-ROU-02` **Monsieur Roussel** — **J'arrive !**  
  *I'm coming!*  [Runs off, apron flapping.]
- `C3-S10-ISI-20` **Isidore Ménard** — **Le puits fermé… elle est en bas, sous la rue ! La cave, madame ! Vite !**  
  *With the well shut… she's down below, under the street! The cellar, madame! Quick!*
- `C3-S10-ISI-09` **Isidore Ménard** — **Madame, restez ici !**  
  *Madame, stay here!*
- `C3-S10-KER-02` **Madame de Kerbriand** — **Non ! C'est ma cave ! J'arrive !**  
  *No! It's my cellar! I'm coming!*  [Snatches her lamp and her cane.]
- ⚙️ *scene change: {"who": ["MAI", "HUB"]}*
- `C3-S10-MAI-04` **Maïwenn** — **Où est Toto ? Oh non ! Il part avec eux ! Il est rapide, ce petit !**  
  *Where's Toto? Oh no! He's going with them! He's quick, that little one!*  [Back from the telephone, hands on her cheeks.]
- `C3-S10-HUB-07` **Monsieur Hubert** — **Il est courageux, Toto. Pas moi.**  
  *He's brave, Toto. Not me.*  [Sinks into an armchair.]

## C3-S11 · En bas — 22h50

> Setting: `galerie` · present: Isidore Ménard, Madame de Kerbriand

- `C3-S11-ISI-01` **Isidore Ménard** — **Cinquante-trois marches. Vite, vite !**  
  *Fifty-three steps. Quick, quick!*  [Out of breath.]
- `C3-S11-KER-03` **Madame de Kerbriand** — **La grille ! Fermée ! Le cadenas !**  
  *The gate! Locked! The padlock!*  [Shakes the padlock.]
- `C3-S11-ISI-06` **Isidore Ménard** — **Le cadenas de Madame Lagarde. Elle a la petite clé… et nous, nous n'avons pas de clé.**  
  *Madame Lagarde's padlock. She has the little key… and we have no key.*  [Eyebrows down, thinking.]
- `C3-S11-ISI-04` **Isidore Ménard** — **Madame… votre lampe. La flamme est toute petite.**  
  *Madame… your lamp. The flame is tiny.*  [Looks at the flame shrinking.]
- `C3-S11-KER-02` **Madame de Kerbriand** — **Plus d'huile ! Oh !**  
  *No more oil! Oh!*
- `C3-S11-ISI-05` **Isidore Ménard** — **Elle s'éteint.**  
  *It's going out.*  [Whispers.]

## C3-S12 · Dans le noir — 22h55

> Setting: `noir` · present: Isidore Ménard, Madame de Kerbriand, Toto

- `C3-S12-ISI-01` **Isidore Ménard** — **Madame ? Madame !**  
  *Madame? Madame!*  [Voice only, in the dark.]
- `C3-S12-KER-01` **Madame de Kerbriand** — **Je suis là, inspecteur. Je ne vois rien !**  
  *I'm here, inspector. I can't see anything!*
- `C3-S12-ISI-02` **Isidore Ménard** — **Restons ensemble. Comptons : un.**  
  *Let's stay together. Let's count: one.*
- `C3-S12-KER-02` **Madame de Kerbriand** — **Deux.**  
  *Two.*
- `C3-S12-TOT-01` **Toto** — **Trois…**  
  *Three…*  [A very small voice.]
- `C3-S12-ISI-03` **Isidore Ménard** — **Trois ? Toto ?! Tu es ici ?!**  
  *Three? Toto?! You're here?!*
- `C3-S12-TOT-02` **Toto** — **Oui… j'ai peur… mais je suis là.**  
  *Yes… I'm scared… but I'm here.*
- `C3-S12-LUL-01` **Lulu** — **Quatre !**  
  *Four!*  [A whisper, from somewhere in the dark.]
- `C3-S12-ISI-04` **Isidore Ménard** — **Quatre ?! Nous sommes trois… Qui est là ?**  
  *Four?! We are three… Who's there?*  [Both eyebrows up, even if nobody can see them.]
- `C3-S12-LUL-02` **Lulu** — **Hep ! C'est moi, Lulu ! J'entends des voix dans le puits. Je descends vite… et Monsieur Roussel ferme le puits derrière moi !**  
  *Hey! It's me, Lulu! I hear voices in the well. I come down quickly… and Mr Roussel shuts the well behind me!*
- `C3-S12-LUL-09` **Lulu** — **Après, je passe par un petit passage secret. Et voilà : je suis ici !**  
  *Then I go through a little secret passage. And here I am!*
- `C3-S12-TOT-03` **Toto** — **Lulu ! Hep ! Hep !**  
  *Lulu! Hey! Hey!*  [Relieved, almost crying with joy.]
- `C3-S12-ISI-08` **Isidore Ménard** — **Lulu, Madame Lagarde est de l'autre côté de la grille. Tu connais un chemin ?**  
  *Lulu, Madame Lagarde is on the other side of the gate. Do you know a way?*
- `C3-S12-LUL-08` **Lulu** — **Oui ! Je connais ces galeries. Il y a une vieille porte de fer, avec un verrou. Depuis un mois, elle est fermée. Bizarre ! Suivez-moi !**  
  *Yes! I know these galleries. There's an old iron door, with a bolt. For a month now, it's been shut. Strange! Follow me!*
- `C3-S12-LUL-10` **Lulu** — **Moi, je n'ouvre pas les portes des autres !**  
  *Me, I don't open other people's doors!*  [Proud, chin up.]
- `C3-S12-ISI-05` **Isidore Ménard** — **Nous écoutons, Lulu.**  
  *We're listening, Lulu.*
- `C3-S12-LUL-04` **Lulu** — **Pas par la grille ! Il y a un petit passage secret. Baissez la tête ! D'abord, dix pas derrière vous. Puis, à gauche.**  
  *Not through the gate! There's a little secret passage. Heads down! First, ten paces behind you. Then, left.*
- `C3-S12-ISI-06` **Isidore Ménard** — **Un, deux, trois… dix. Un mur !**  
  *One, two, three… ten. A wall!*  [Hands out in front of him, feeling the stone.]
- ❓ `C3-S12-Q01` **Isidore Ménard** — **Dix pas derrière nous… Puis, où ?**  
  *Ten paces behind us… Then, where?*  
  options: ✅ ⬅️ à gauche · ➡️ à droite
  - if wrong: `C3-S12-ISI-W01` **Isidore Ménard** — **Un mur ! Non… Lulu dit : à gauche.**  
  *A wall! No… Lulu says: to the left.*
- `C3-S12-LUL-05` **Lulu** — **Bravo ! Maintenant, il y a trois portes. Prenez la deuxième.**  
  *Well done! Now there are three doors. Take the second.*
- `C3-S12-ISI-07` **Isidore Ménard** — **Une porte… deux portes… trois portes.**  
  *One door… two doors… three doors.*  [Feeling along the wall.]
- ❓ `C3-S12-Q02` **Isidore Ménard** — **Trois portes. Laquelle ?**  
  *Three doors. Which one?*  
  options: 1️⃣ la première · ✅ 2️⃣ la deuxième · 3️⃣ la troisième
  - if wrong: `C3-S12-ISI-W02` **Isidore Ménard** — **Cette porte est fermée. Lulu dit : la deuxième.**  
  *This door is locked. Lulu says: the second.*
- `C3-S12-LUL-06` **Lulu** — **Oui ! Entrez. Ne touchez pas les murs !**  
  *Yes! Go in. Don't touch the walls!*
- `C3-S12-TOT-04` **Toto** — **C'est froid… et dur…**  
  *It's cold… and hard…*  [Fingers on the wall.]
- `C3-S12-LUL-07` **Lulu** — **Une allumette !**  
  *A match!*

## C3-S13 · Les os — 22h58

> Setting: `ossuaire` · present: Isidore Ménard, Madame de Kerbriand, Toto, Lulu

- `C3-S13-TOT-01` **Toto** — **Aaah ! Des os ! Des milliers d'os !**  
  *Aaah! Bones! Thousands of bones!*  [Jumps into Isidore's coat.]
- `C3-S13-KER-01` **Madame de Kerbriand** — **Les anciens Parisiens. Ils dorment ici.**  
  *The old Parisians. They sleep here.*  [Perfectly calm, cane tapping.]
- `C3-S13-TOT-02` **Toto** — **Ils ne parlent pas ?**  
  *They don't talk?*  [Tiny voice.]
- `C3-S13-ISI-01` **Isidore Ménard** — **Les os ne parlent pas, Toto. Seulement les vivants. Et les menteurs.**  
  *Bones don't talk, Toto. Only the living. And the liars.*  [Calm, eyebrow up.]
- `C3-S13-ISI-02` **Isidore Ménard** — **Un crâne, deux crânes, trois crânes…**  
  *One skull, two skulls, three skulls…*  [Counting out of habit.]
- `C3-S13-TOT-03` **Toto** — **Arrêtez ! Arrêtez de compter !**  
  *Stop! Stop counting!*
- `C3-S13-LUL-01` **Lulu** — **Vite, l'allumette brûle ! Après les croix, en haut. Dix marches.**  
  *Quick, the match is burning! After the crosses, go up. Ten steps.*
- ❓ `C3-S13-Q01` **Isidore Ménard** — **En haut… ou en bas ?**  
  *Up… or down?*  
  options: ✅ ⬆️ en haut · ⬇️ en bas
  - if wrong: `C3-S13-ISI-W01` **Isidore Ménard** — **Non… Lulu dit : en haut.**  
  *No… Lulu says: up.*
- `C3-S13-LUL-02` **Lulu** — **Et la dernière porte, à gauche ou à droite ? À droite !**  
  *And the last door, left or right? Right!*  [The match goes out. Darkness again.]

## C3-S14 · La porte de fer — 23h00

> Setting: `niche` · present: Isidore Ménard, Madame de Kerbriand, Toto, Lulu

- `C3-S14-ISI-05` **Isidore Ménard** — **Vingt-trois heures. Écoutez…**  
  *Eleven o'clock. Listen…*  [Whispers, one finger up.]
- `C3-S14-ISI-06` **Isidore Ménard** — **Rien. Ce soir, pas de toc, toc, toc.**  
  *Nothing. Tonight, no knock, knock, knock.*  [Listens for a long moment.]
- `C3-S14-TOT-03` **Toto** — **Le fantôme dort ?**  
  *Is the ghost asleep?*  [Tiny voice.]
- `C3-S14-ISI-07` **Isidore Ménard** — **Il n'y a pas de fantôme, Toto. Ce soir, le puits est fermé. Personne ne descend. Personne ne frappe.**  
  *There's no ghost, Toto. Tonight the well is shut. Nobody comes down. Nobody knocks.*
- `C3-S14-LUL-01` **Lulu** — **La porte de fer, c'est ici. Avec le verrou !**  
  *The iron door is here. With the bolt!*  [Points at the iron-banded door.]
- `C3-S14-ISI-08` **Isidore Ménard** — **Un verrou… voilà.**  
  *A bolt… there.*  [Slides the bolt.]
- ⚙️ *scene change: {"door": "open"}*
- `C3-S14-TOT-04` **Toto** — **Oh ! Des bouteilles !**  
  *Oh! Bottles!*
- `C3-S14-KER-02` **Madame de Kerbriand** — **Mon vin ! Le vin de mon mari !**  
  *My wine! My husband's wine!*  [Her cane drops.]
- `C3-S14-ISI-09` **Isidore Ménard** — **Le vin de votre cave, madame. Il attend ici. Mais il attend qui ?**  
  *The wine from your cellar, madame. It waits here. But who is it waiting for?*  [Closes his notebook with a little snap.]
- `C3-S14-ISI-10` **Isidore Ménard** — **Et là, une lampe ! Madame, prenez la lampe.**  
  *And there, a lamp! Madame, take the lamp.*  [Points at the lamp burning on a crate. Someone was here a moment ago.]

## C3-S15 · Une petite flamme verte — 23h20

> Setting: `galerie` · present: Isidore Ménard, Madame de Kerbriand, Toto, Lulu

- `C3-S15-LUL-01` **Lulu** — **Hep ! Là-bas ! Une petite flamme !**  
  *Hey! Over there! A little flame!*  [Points down the gallery.]
- `C3-S15-ISI-01` **Isidore Ménard** — **Verte.**  
  *Green.*  [Eyebrow up.]
- `C3-S15-TOT-02` **Toto** — **Verte ? C'est Monsieur Hubert !**  
  *Green? It's Mr Hubert!*  [Hides behind Madame.]
- `C3-S15-ISI-04` **Isidore Ménard** — **Non, Toto. Monsieur Hubert est en haut, avec Maïwenn.**  
  *No, Toto. Mr Hubert is upstairs, with Maïwenn.*  [Calm, one eyebrow up.]
- ⚙️ *scene change: {"who": ["ISI", "KER", "TOT", "LUL", "LAG"]}*
- `C3-S15-LAG-01` **Madame Lagarde** — **Le puits est fermé ! La police est dans la ruelle ! Et les galeries… je ne trouve pas la sortie ! Vite, la grille… Oh !**  
  *The well is shut! The police are in the lane! And the galleries… I can't find the way out! Quick, the gate… Oh!*  [Stumbles into the light with Hubert's green candle, out of breath; stops dead.]
- `C3-S15-KER-04` **Madame de Kerbriand** — **Madame Lagarde.**  
  *Madame Lagarde.*  [Cold. Her cane thumps the floor.]
- `C3-S15-LAG-02` **Madame Lagarde** — **Madame…**  
  *Madame…*  [A small voice.]
- `C3-S15-KER-05` **Madame de Kerbriand** — **Madame Lagarde. Là. Assise.**  
  *Madame Lagarde. There. Sit.*
- `C3-S15-LAG-03` **Madame Lagarde** — **Oui… c'est moi. Je descends par le puits. Je casse le vieux mur. Je prends le vin, et je vends le vin.**  
  *Yes… it's me. I go down through the well. I break the old wall. I take the wine, and I sell the wine.*  [Sits on a crate, the green candle shaking in her hand.]
- `C3-S15-LAG-04` **Madame Lagarde** — **À vingt-trois heures, le marchand de vin frappe sur le tuyau : toc, toc, toc… et toc, toc. C'est notre signal.**  
  *At eleven the wine merchant knocks on the pipe: knock, knock, knock… and knock, knock. It's our signal.*
- `C3-S15-LAG-05` **Madame Lagarde** — **Et je prends la charrette de Monsieur Roussel. Cri, cri, cri… et le vin part.**  
  *And I take Mr Roussel's cart. Squeak, squeak, squeak… and the wine goes away.*
- `C3-S15-LAG-06` **Madame Lagarde** — **Mais mardi, Madame dit : « Samedi, Monsieur Fabre compte le vin. » Deux étagères vides ! J'ai peur !**  
  *But on Tuesday Madame says: 'On Saturday Mr Fabre counts the wine.' Two empty shelves! I'm scared!*
- `C3-S15-LAG-07` **Madame Lagarde** — **Monsieur Hubert sort chaque nuit. Alors, je prends sa bougie verte. Samedi, tout le monde dit : « C'est Hubert ! »**  
  *Mr Hubert goes out every night. So I take his green candle. On Saturday everyone says: 'It's Hubert!'*  [Miserable.]
- `C3-S15-ISI-05` **Isidore Ménard** — **Un menteur, ça ment. Mais une bougie, ça ne ment pas.**  
  *A liar lies. But a candle doesn't lie.*  [Eyebrow up.]
- `C3-S15-KER-06` **Madame de Kerbriand** — **Madame Lagarde ! Mon vin… et mon neveu ! Vous êtes une menteuse !**  
  *Madame Lagarde! My wine… and my nephew! You are a liar!*  [Dry as a bone.]
- `C3-S15-ISI-06` **Isidore Ménard** — **Votre petite clé, madame. Pour le cadenas. Montons : la police attend.**  
  *Your little key, madame. For the padlock. Let's go up: the police are waiting.*  [Holds out his hand; she drops the little padlock key into it.]
- `C3-S15-TOT-01` **Toto** — **Hep ! Hep ! Allons voir la tour Eiffel !**  
  *Hey! Hey! Let's go and see the Eiffel Tower!*

## C3-S16 · Le matin à Paris — 7h30

> Setting: `rue` · present: Isidore Ménard, Toto, Lulu, Madame de Kerbriand, Maïwenn, Monsieur Hubert, Monsieur Roussel

- `C3-S16-MAI-02` **Maïwenn** — **Pas d'Ankou ! Pas de mort ! Une charrette… et une concierge. Merci, inspecteur !**  
  *No Ankou! No Death! A cart… and a concierge. Thank you, inspector!*  [Laughing and crying.]
- `C3-S16-ISI-03` **Isidore Ménard** — **Madame Lagarde voit tout… et elle prend tout.**  
  *Madame Lagarde sees everything… and takes everything.*  [Dry, one eyebrow up.]
- `C3-S16-HUB-01` **Monsieur Hubert** — **La police prend Madame Lagarde. Et moi… je ne pars pas à Bordeaux.**  
  *The police are taking Madame Lagarde. And me… I'm not going to Bordeaux.*  [Sheepish.]
- `C3-S16-KER-03` **Madame de Kerbriand** — **Non, Hubert. Plus de cartes ! Tu travailles. Chez Monsieur Roussel !**  
  *No, Hubert. No more cards! You're going to work. At Mr Roussel's!*  [Stern, then a glint of mischief.]
- `C3-S16-ROU-02` **Monsieur Roussel** — **Avec plaisir ! Ma presse a besoin d'un homme !**  
  *With pleasure! My press needs a man!*  [Booming laugh.]
- `C3-S16-ROU-01` **Monsieur Roussel** — **Et ma charrette ? Elle chante toujours : cri, cri, cri !**  
  *And my cart? She's still singing: squeak, squeak, squeak!*  [Pats it.]
- `C3-S16-KER-01` **Madame de Kerbriand** — **Lulu, je te donne un franc. Et du chocolat chaud !**  
  *Lulu, I'm giving you a franc. And hot chocolate!*  [Brisk and kind.]
- `C3-S16-LUL-01` **Lulu** — **Hep ! Merci, madame !**  
  *Hey! Thank you, madame!*  [Salutes with a bunch of flowers.]
- `C3-S16-TOT-01` **Toto** — **Et maintenant, inspecteur ? La tour Eiffel ?**  
  *And now, inspector? The Eiffel Tower?*  [Pulls his sleeve.]
- `C3-S16-ISI-01` **Isidore Ménard** — **Oui, Toto. La tour Eiffel. Mais d'abord…**  
  *Yes, Toto. The Eiffel Tower. But first…*  [Looks down at the old drain grating in the street.]
- `C3-S16-ISI-02` **Isidore Ménard** — **Un bruit, c'est toujours quelqu'un.**  
  *A noise is always somebody.*  [Opens his umbrella. It is raining. Of course.]
- `C3-S16-KER-04` **Madame de Kerbriand** — **Et ce soir, à vingt heures, grand dîner chez moi ! Vous êtes tous invités !**  
  *And tonight at eight, a grand dinner at my house! You are all invited!*  [Raps her cane on the cobbles, delighted.]
- `C3-S16-TOT-02` **Toto** — **Et la tour Eiffel ?!**  
  *And the Eiffel Tower?!*  [Outraged.]
- `C3-S16-ISI-04` **Isidore Ménard** — **Demain, Toto. Ce soir… on mange !**  
  *Tomorrow, Toto. Tonight… we eat!*  [Rubs his hands, eyebrows dancing.]

## C3-S17 · Le grand dîner — 20h00

> Setting: `fin3` · present: 

- `C3-S17-MAI-01` **Maïwenn** — **À table ! Ce soir, un vrai dîner de Paris !**  
  *Dinner's ready! Tonight, a real Paris dinner!*  [Carries in a steaming tureen.]
- `C3-S17-MAI-02` **Maïwenn** — **Une soupe à l'oignon, un coq au vin, du fromage… et une tarte aux pommes !**  
  *An onion soup, a coq au vin, some cheese… and an apple tart!*  [Proud, ticking the dishes off on her fingers.]
- `C3-S17-TOT-01` **Toto** — **Pas de crêpes ?**  
  *No crêpes?*  [Disappointed.]
- `C3-S17-MAI-03` **Maïwenn** — **Ce soir, non. Ce soir, c'est Paris !**  
  *Not tonight. Tonight, it's Paris!*  [Laughing.]
- `C3-S17-ROU-01` **Monsieur Roussel** — **Et voilà le pain ! Une baguette, toute chaude !**  
  *And here's the bread! A baguette, nice and hot!*  [Booming, waving a long loaf.]
- `C3-S17-ISI-01` **Isidore Ménard** — **Une soupe, un coq au vin, une baguette… Madame, c'est magnifique !**  
  *A soup, a coq au vin, a baguette… Madame, it's magnificent!*  [Tucks his napkin into his collar.]
- `C3-S17-KER-01` **Madame de Kerbriand** — **Et maintenant… le vin de mon mari.**  
  *And now… my husband's wine.*  [Holds up an old, dusty bottle.]
- `C3-S17-KER-02` **Madame de Kerbriand** — **On ouvre une bouteille… avant le prochain voleur !**  
  *Let's open a bottle… before the next thief comes!*  [A wicked little smile, corkscrew already in hand.]
- `C3-S17-TOT-02` **Toto** — **Aaah ! Un bruit !**  
  *Aaah! A noise!*  [Jumps on his chair.]
- `C3-S17-ISI-02` **Isidore Ménard** — **Un bruit, c'est toujours quelqu'un, Toto. Ce soir… c'est un bouchon !**  
  *A noise is always somebody, Toto. Tonight… it's a cork!*  [Eyebrow up, very pleased with himself.]
- `C3-S17-HUB-01` **Monsieur Hubert** — **Pour moi, de l'eau, ma tante. Et plus de cartes !**  
  *Water for me, auntie. And no more cards!*  [Sheepish, hand on heart.]
- `C3-S17-LUL-01` **Lulu** — **Pour moi aussi, de l'eau… et beaucoup de tarte !**  
  *Water for me too… and lots of tart!*  [Already eyeing the apple tart.]
- `C3-S17-ROU-02` **Monsieur Roussel** — **Santé, madame ! Santé, inspecteur !**  
  *Cheers, madame! Cheers, inspector!*  [Raises his glass high.]
- `C3-S17-KER-03` **Madame de Kerbriand** — **Santé ! Et merci, inspecteur.**  
  *Cheers! And thank you, inspector.*  [Warm, for once.]
- `C3-S17-ISI-03` **Isidore Ménard** — **Hmm… Un grand vin. Un très, très grand vin.**  
  *Mmm… A great wine. A very, very great wine.*  [Tastes, eyes closed in bliss.]
- `C3-S17-TOT-03` **Toto** — **Inspecteur ! Il pleut !**  
  *Inspector! It's raining!*  [Nose against the window.]
- `C3-S17-ISI-04` **Isidore Ménard** — **Il pleut ? Très bien. Encore un peu de vin, madame, s'il vous plaît !**  
  *It's raining? Very good. A little more wine, madame, please!*  [Holds out his glass, perfectly happy.]

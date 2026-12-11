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
- `C3-S02-LUL-03` **Lulu** — **Pour descendre ! Mais chut !**  
  *To go down! But shh!*  [Finger on her lips, grinning.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LUL", "ROU"], "cart": true}*
- `C3-S02-ROU-01` **Monsieur Roussel** — **Pardon ! Pardon ! Ma charrette !**  
  *Sorry! Sorry! My cart!*  [Pulling a squeaking handcart piled with paper.]
- `C3-S02-TOT-03` **Toto** — **Cri, cri, cri ! Elle chante !**  
  *Squeak, squeak, squeak! It's singing!*  [Delighted.]
- `C3-S02-ROU-02` **Monsieur Roussel** — **Ha ! Elle chante toujours. Cri, cri, cri ! Je suis Roussel, l'imprimeur.**  
  *Ha! She always sings. Squeak, squeak, squeak! I'm Roussel, the printer.*  [Jovial, ink on his fingers.]
- `C3-S02-ROU-03` **Monsieur Roussel** — **Mon atelier ouvre à sept heures. Il ferme à vingt-deux heures. Après : silence !**  
  *My workshop opens at seven. It closes at ten p.m. After that: silence!*  [Raises a finger.]
- `C3-S02-ROU-04` **Monsieur Roussel** — **Ma charrette ? Je la prête à tout le monde. Aux voisins, aux amis…**  
  *My cart? I lend it to everyone. To neighbours, to friends…*  [Pats the handle fondly.]
- `C3-S02-ISI-03` **Isidore Ménard** — **À tout le monde. Hmm.**  
  *To everyone. Hmm.*  [Notes it in his little notebook.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LUL", "ROU", "LAG"], "cart": false}*
- `C3-S02-LAG-01` **Madame Lagarde** — **Bonjour, bonjour ! Vous êtes l'inspecteur ? Je suis Madame Lagarde, la concierge.**  
  *Hello, hello! You're the inspector? I'm Madame Lagarde, the concierge.*  [Leans out of her lodge window, beaming.]
- `C3-S02-LAG-02` **Madame Lagarde** — **Je vois tout. J'entends tout. Cette porte : personne n'entre, personne ne sort. Je vois !**  
  *I see everything. I hear everything. This door: nobody comes in, nobody goes out. I see!*  [Taps her ear, then her eye.]
- `C3-S02-LAG-03` **Madame Lagarde** — **J'ai les clés de la maison : la porte, le grenier… mais pas la cave !**  
  *I have the keys to the house: the door, the attic… but not the cellar!*  [Jingles her big ring of keys.]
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
- `C3-S03-KER-10` **Madame de Kerbriand** — **Mardi soir, je veux descendre. Mais Hubert dit : « Non, ma tante ! Les rats ! » Je déteste les rats.**  
  *Tuesday evening I want to go down. But Hubert says: 'No, auntie! The rats!' I hate rats.*  [A shudder, then annoyed with herself.]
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
- `C3-S03-KER-06` **Madame de Kerbriand** — **Voici Hubert, mon neveu. Il ne travaille pas. Il n'a pas d'argent. Il habite chez moi.**  
  *This is Hubert, my nephew. He doesn't work. He has no money. He lives with me.*  [Dry as dust.]
- `C3-S03-HUB-02` **Monsieur Hubert** — **Moi, je pars demain matin. Bordeaux. Mon train est à huit heures.**  
  *Me, I'm leaving tomorrow morning. Bordeaux. My train is at eight.*  [Quickly, looking at the door.]
- `C3-S03-TOT-03` **Toto** — **Monsieur Hubert a deux clés ! Une grande… et une petite !**  
  *Mr Hubert has two keys! A big one… and a little one!*  [Points at the ring of keys jingling on Hubert's belt.]
- `C3-S03-HUB-04` **Monsieur Hubert** — **La grande, c'est la cave. La petite… ce n'est rien. Rien !**  
  *The big one is the cellar. The little one… it's nothing. Nothing!*  [Stuffs the keys into his pocket.]
- `C3-S03-KER-07` **Madame de Kerbriand** — **Hubert est toujours pressé.**  
  *Hubert is always in a hurry.*
- `C3-S03-KER-08` **Madame de Kerbriand** — **Et il y a un autre problème. Monsieur Fabre, le clerc du notaire. Lundi, il vient compter le vin dans la cave. Pour mon testament.**  
  *And there's another problem. Mr Fabre, the notary's clerk. On Monday he comes to count the wine in the cellar. For my will.*
- `C3-S03-KER-09` **Madame de Kerbriand** — **Après lundi : plus de Monsieur Fabre ! Le notaire téléphone chaque jour : « Où est mon clerc ? »**  
  *After Monday: no Mr Fabre! The notary phones every day: 'Where is my clerk?'*  [Rapping her cane.]
- `C3-S03-ISI-06` **Isidore Ménard** — **Lundi… mardi… mercredi… jeudi. Quatre jours sans Monsieur Fabre !**  
  *Monday… Tuesday… Wednesday… Thursday. Four days without Mr Fabre!*  [Counts the days on his fingers.]
- `C3-S03-HUB-03` **Monsieur Hubert** — **Ma tante, Monsieur Fabre part à seize heures. Il part, c'est tout.**  
  *Auntie, Mr Fabre leaves at four. He just leaves.*  [Too smooth.]
- `C3-S03-MAI-04` **Maïwenn** — **Et son chapeau est dans la cave ! Ce matin, je descends chercher du vin. Je vois un trou dans le mur… et un chapeau !**  
  *And his hat is in the cellar! This morning I go down to fetch some wine. I see a hole in the wall… and a hat!*  [Shivering.]
- `C3-S03-ISI-07` **Isidore Ménard** — **Un chapeau… sans monsieur. Madame, la cave, s'il vous plaît.**  
  *A hat… without a gentleman. Madame, the cellar, please.*  [Tips his own bowler.]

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
- `C3-S04-TOT-05` **Toto** — **Oh, un tuyau de fer ! Toc, toc, toc ! Ça résonne dans toute la maison !**  
  *Oh, an iron pipe! Knock, knock, knock! It echoes through the whole house!*  [Taps the pipe with a spoon.]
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
- `C3-S05-KER-04` **Madame de Kerbriand** — **La cave a deux clés : j'ai une clé, et Hubert a l'autre clé. Lundi, je suis à Saint-Malo !**  
  *The cellar has two keys: I have one, and Hubert has the other. On Monday I'm in Saint-Malo!*  [Holds up the heavy key ring, then lets it fall.]
- `C3-S05-TOT-01` **Toto** — **Inspecteur ! Un chapeau !**  
  *Inspector! A hat!*  [Squeezed in behind Isidore.]
- `C3-S05-ISI-02` **Isidore Ménard** — **Un chapeau noir. Dedans : « J. Fabre ».**  
  *A black hat. Inside: 'J. Fabre'.*  [Turns it over carefully.]
- `C3-S05-KER-05` **Madame de Kerbriand** — **Le chapeau de Monsieur Fabre ! Ici, dans ma cave !**  
  *Mr Fabre's hat! Here, in my cellar!*
- `C3-S05-ISI-03` **Isidore Ménard** — **Et là, le mur : un trou. Derrière le trou… un escalier.**  
  *And there, the wall: a hole. Behind the hole… a staircase.*  [Holds the lantern to the black opening.]
- `C3-S05-KER-06` **Madame de Kerbriand** — **Un escalier ?! Sous ma maison ?!**  
  *A staircase?! Under my house?!*  [Raps her cane.]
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
- `C3-S06-ISI-08` **Isidore Ménard** — **Monsieur Fabre ? Monsieur Fabre !**  
  *Mr Fabre? Mr Fabre!*  [Calling into the dark.]
- `C3-S06-ISI-09` **Isidore Ménard** — **Silence. Seulement l'eau : plic… plic… plic…**  
  *Silence. Only the water: drip… drip… drip…*  [Listening hard.]
- `C3-S06-ISI-14` **Isidore Ménard** — **Je frappe sur le tuyau : toc, toc, toc… et toc, toc.**  
  *I knock on the pipe: knock, knock, knock… and knock, knock.*  [Taps the pipe with his umbrella handle.]
- `C3-S06-ISI-15` **Isidore Ménard** — **… Toc. Très loin. Un écho ? Ou quelqu'un ?**  
  *… Knock. Very far away. An echo? Or somebody?*  [Holds his breath, one eyebrow very high.]
- `C3-S06-ISI-10` **Isidore Ménard** — **Regardez : la galerie continue derrière la grille… vers la ruelle ? Peut-être vers le puits de Lulu ?**  
  *Look: the gallery goes on behind the gate… towards the lane? Maybe towards Lulu's well?*  [Holds the lantern to the bars.]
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

`C3-HUB-ISI-01` **Isidore Ménard** — **Le commissariat dit : « C'est la Toussaint. Demain, à six heures. » Demain ? Non ! Ce soir, je cherche la clé du cadenas. Posez des questions. Montrez les indices. Regardez les objets. Et le carnet… pensez !**  
  *The police station says: 'It's All Saints' Day. Tomorrow, at six.' Tomorrow? No! Tonight I'm looking for the padlock key. Ask questions. Show the clues. Look at the objects. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Hier soir, à vingt-trois heures, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 📅 Cette semaine, vous voyez quoi ? Vous voyez qui ? |
|---|---|---|---|
| **Madame de Kerbriand** | **Dans ma chambre, au premier étage.**<br>*In my room, on the first floor.* | **Je lis. À vingt-trois heures, j'éteins ma bougie. Toujours !**<br>*I'm reading. At eleven I blow out my candle. Always!* | **Moi ? Rien. J'arrive à Paris mardi. Mais Hubert est pressé… très pressé !**<br>*Me? Nothing. I arrive in Paris on Tuesday. But Hubert is in a hurry… a big hurry!* |
| **Maïwenn** | **Dans ma chambre. J'ai peur.**<br>*In my room. I'm scared.* | **J'entends : toc, toc, toc… et toc, toc. Et à quatre heures, je me lève pour le pain.**<br>*I hear: knock, knock, knock… and knock, knock. And at four I get up for the bread.* 📌`MAI_PAIN` | **Lundi, à quinze heures, je suis dans la cuisine. Monsieur Fabre descend à la cave avec Monsieur Hubert.**<br>*On Monday at three I'm in the kitchen. Mr Fabre goes down to the cellar with Mr Hubert.* 📌`MAI_LUNDI` |
| **Monsieur Hubert** | **Dans mon lit, bien sûr !**<br>*In my bed, of course!* | **Je dors. Moi, je n'entends rien.**<br>*I'm sleeping. Me, I hear nothing.* 📌`HUB_DORT` | **Monsieur Fabre ? Lundi, à seize heures, il part. C'est tout.**<br>*Mr Fabre? On Monday at four he leaves. That's all.* 📌`HUB_SEIZE` |
| **Madame Lagarde** | **Dans ma loge, en bas. Je ne dors pas, moi !**<br>*In my lodge, downstairs. I don't sleep, me!* | **J'écoute. À vingt-trois heures : toc, toc, toc… et toc, toc.**<br>*I'm listening. At eleven: knock, knock, knock… and knock, knock.* 📌`LAG_COUPS` | **Lundi, à quinze heures, Monsieur Fabre entre. Il ne sort pas ! Je vois tout. À dix-sept heures, Monsieur Hubert sort. Seul.**<br>*On Monday at three Mr Fabre goes in. He doesn't come out! I see everything. At five, Mr Hubert goes out. Alone.* 📌`LAG_FABRE` |
| **Monsieur Roussel** | **Chez moi, à côté. Au lit.**<br>*At home, next door. In bed.* | **Ma presse ? Elle s'arrête à vingt-deux heures. Après, je dors.**<br>*My press? It stops at ten p.m. After that, I sleep.* 📌`ROU_PRESSE` | **Chaque soir, à dix-huit heures, Monsieur Hubert prend ma charrette. Le matin, il la rend.**<br>*Every evening at six, Mr Hubert takes my cart. In the morning he brings it back.* 📌`ROU_CHARRETTE` |

### Objects (close-ups)

- **le chapeau** — `C3-HUB-OBJ-CHAPEAU` **Isidore Ménard** — **Le chapeau de Monsieur Fabre. Dedans : « J. Fabre ».**  
  *Mr Fabre's hat. Inside: 'J. Fabre'.* 📌`CHAPEAU`
- **le livre** — `C3-HUB-OBJ-LIVRE` **Isidore Ménard** — **Le livre de la cave : quatre étagères, vingt-quatre grands vins.**  
  *The cellar book: four shelves, twenty-four great wines.* 📌`LIVRE_CAVE`
- **les bougies** — `C3-HUB-OBJ-BOUGIES` **Isidore Ménard** — **Les bougies d'hier soir. La blanche : neuf centimètres. La bleue : sept. La verte : deux.**  
  *Last night's candles. The white: nine centimetres. The blue: seven. The green: two.* 📌`BOUGIES`
- **la carte** — `C3-HUB-OBJ-CARTE` **Isidore Ménard** — **La carte de Monsieur Roussel : « Ouvert de sept heures à vingt-deux heures. »**  
  *Mr Roussel's card: 'Open from seven to ten p.m.'* 📌`CARTE`

### Montrer (show an object to someone)

- `default` → **Hmm… Je ne sais pas.** — *Hmm… I don't know.*
- `ROU_CHARRETTE:HUB` → **Une charrette ? Non, non, non ! Je ne prends jamais de charrette !** — *A cart? No, no, no! I never take a cart!* 📌`HUB_NON`
- `BOUGIES:HUB` → **Ma bougie ? Euh… C'est une bougie. Voilà.** — *My candle? Er… It's a candle. There.*
- `BOUGIES:KER` → **Ma bougie blanche : neuf centimètres. Je l'éteins à vingt-trois heures. Toujours !** — *My white candle: nine centimetres. I put it out at eleven. Always!*
- `BOUGIES:MAI` → **Ma bougie bleue ? À quatre heures, je fais le pain. C'est normal !** — *My blue candle? At four I make the bread. That's normal!*
- `CARTE:ROU` → **Oui ! Vingt-deux heures. Ensuite, ma presse dort.** — *Yes! Ten p.m. After that, my press sleeps.*
- `CHAPEAU:LAG` → **Le chapeau de Monsieur Fabre ! Il entre avec ce chapeau, lundi, à quinze heures ! Et il ne sort pas ! Mais personne ne demande à la concierge !** — *Mr Fabre's hat! He comes in with that hat on Monday at three! And he doesn't come out! But nobody asks the concierge!*
- `CHAPEAU:MAI` → **Le chapeau ! Je ne touche pas ça. Non et non !** — *The hat! I'm not touching that. No and no!*
- `LIVRE_CAVE:KER` → **Le livre de mon mari ! Quatre étagères… et deux vides !** — *My husband's book! Four shelves… and two empty!*
- `LIVRE_CAVE:HUB` → **Un livre ? Je ne lis pas ça. Je ne sais rien.** — *A book? I don't read that. I know nothing.*

### Clues

- `CHAPEAU` 🎩 **Le chapeau de Monsieur Fabre. Il est dans la cave.** — *Mr Fabre's hat. It's in the cellar.*
- `LIVRE_CAVE` 📒 **Le livre de la cave : quatre étagères, vingt-quatre grands vins.** — *The cellar book: four shelves, twenty-four great wines.*
- `BOUGIES` 🕯️ **Les bougies d'hier soir : la blanche, neuf centimètres. La bleue, sept. La verte, deux.** — *Last night's candles: the white, nine centimetres. The blue, seven. The green, two.*
- `CARTE` 🗒️ **La carte de Monsieur Roussel : ouvert jusqu'à vingt-deux heures.** — *Mr Roussel's card: open until ten p.m.*
- `MAI_PAIN` 🍞 **Maïwenn : « À quatre heures, je me lève pour le pain. »** — *Maïwenn: 'At four I get up for the bread.'*
- `MAI_LUNDI` 🥞 **Maïwenn : « Lundi, Monsieur Fabre descend à la cave avec Monsieur Hubert. »** — *Maïwenn: 'On Monday Mr Fabre goes down to the cellar with Mr Hubert.'*
- `HUB_DORT` 🧳 **Monsieur Hubert : « Je dors. Je n'entends rien. »** — *Mr Hubert: 'I'm sleeping. I hear nothing.'*
- `HUB_SEIZE` 🧳 **Monsieur Hubert : « Monsieur Fabre part à seize heures. »** — *Mr Hubert: 'Mr Fabre leaves at four.'*
- `HUB_NON` 🧳 **Monsieur Hubert : « Je ne prends jamais de charrette ! »** — *Mr Hubert: 'I never take a cart!'*
- `LAG_COUPS` 👂 **Madame Lagarde : « À vingt-trois heures : toc, toc, toc… et toc, toc. »** — *Madame Lagarde: 'At eleven: knock, knock, knock… and knock, knock.'*
- `LAG_FABRE` 🚪 **Madame Lagarde : « Monsieur Fabre entre à quinze heures. Il ne sort pas. À dix-sept heures, Monsieur Hubert sort, seul. »** — *Madame Lagarde: 'Mr Fabre goes in at three. He doesn't come out. At five, Mr Hubert goes out, alone.'*
- `ROU_PRESSE` 🖨️ **Monsieur Roussel : « Ma presse s'arrête à vingt-deux heures. »** — *Mr Roussel: 'My press stops at ten p.m.'*
- `ROU_CHARRETTE` 🛒 **Monsieur Roussel : « Chaque soir, à dix-huit heures, Monsieur Hubert prend ma charrette. »** — *Mr Roussel: 'Every evening at six, Mr Hubert takes my cart.'*

### Deductions (notebook)

**B1 · Les coups** — unlocks with: LAG_COUPS, CARTE, ROU_PRESSE
- Les coups : à **[vingt-trois]** heures.  — options: vingt-trois / vingt-deux / vingt et une
- L'imprimerie ferme à **[vingt-deux]** heures.  — options: vingt-deux / vingt-trois / sept
- À vingt-trois heures, la presse est **[fermée]**.  — options: fermée / ouverte
- Le bruit passe par le **[tuyau]** de fer, de la cave à la cuisine.  — options: tuyau / mur / toit

**B2 · La cave** — unlocks with: LIVRE_CAVE, CHAPEAU
- Dans le livre, il y a **[quatre]** étagères.  — options: quatre / deux / six
- Dans la cave, il y a **[deux]** étagères pleines.  — options: deux / quatre / six
- Madame a une clé de la cave. L'autre clé : c'est la clé de **[Monsieur Hubert]**.  — options: Monsieur Hubert / Monsieur Roussel / Madame Lagarde
- Le cadenas de la grille : il faut une **[petite]** clé.  — options: petite / grande / verte
- Monsieur Hubert a une grande clé et une **[petite]** clé.  — options: petite / grande / verte

**B3 · La charrette** — unlocks with: ROU_CHARRETTE, HUB_NON
- La nuit, dans la ruelle : cri, cri, cri. C'est une **[charrette]**.  — options: charrette / voiture / porte
- La charrette qui fait cri, cri, cri : c'est la charrette de Monsieur **[Roussel]**.  — options: Roussel / Fabre / Hubert
- Chaque soir, à dix-huit heures, Monsieur **[Hubert]** prend la charrette.  — options: Hubert / Roussel / Fabre
- Monsieur Roussel dit : « Il prend ma charrette. » Monsieur Hubert dit : « Je ne prends jamais de charrette. » Monsieur Hubert **[ment]**.  — options: ment / dort / chante

**B4 · Monsieur Fabre** — unlocks with: LAG_FABRE, MAI_LUNDI, HUB_SEIZE, CHAPEAU
- Lundi, Monsieur Fabre entre à **[quinze]** heures.  — options: quinze / seize / dix-sept
- Monsieur Hubert dit : « Il part à seize heures. » Madame Lagarde dit : « Il ne sort pas. » Monsieur Fabre est encore **[ici]**.  — options: ici / à Bordeaux / chez le notaire
- Lundi, Monsieur Fabre descend à la cave avec **[Monsieur Hubert]**.  — options: Monsieur Hubert / Madame / Lulu
- Le chapeau de Monsieur Fabre est dans la **[cave]**.  — options: cave / cuisine / rue
- À dix-sept heures, Monsieur Hubert sort **[seul]**.  — options: seul / avec Monsieur Fabre

**B5 · Les bougies** — unlocks with: BOUGIES, HUB_DORT, MAI_PAIN
- La bougie verte, c'est la bougie de **[Hubert]**.  — options: Hubert / Maïwenn / Madame
- Une bougie neuve : dix centimètres. La bougie verte : **[deux]** centimètres.  — options: deux / neuf / sept
- Une heure, un centimètre. La bougie verte brûle **[huit]** heures.  — options: huit / une / deux
- Dans la galerie, il y a de la cire **[verte]**.  — options: verte / blanche / bleue
- À vingt-trois heures, on éteint. Monsieur Hubert dit : « Je dors. » C'est **[faux]**.  — options: faux / vrai

**B6 · Pourquoi ?** (bonus) — unlocks with: LIVRE_CAVE
- Monsieur Hubert ne travaille pas. Il n'a pas d'argent. Il vend le **[vin]** de Madame.  — options: vin / pain / livre
- Lundi, Monsieur Fabre compte le vin. Monsieur Hubert a **[peur]**.  — options: peur / faim / chaud

### La réunion

`C3-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien. Et écoutez.**  
  *Ladies and gentlemen… Look carefully. And listen.*

`C3-REU-Q01` **Isidore Ménard** — **Qui ferme la grille ?**  
  *Who locks the gate?*  → answer: **Monsieur Hubert**

`C3-REU-Q02` **Isidore Ménard** — **Et Monsieur Fabre : il est où ?**  
  *And Mr Fabre: where is he?*  → answer: **sous la cave**

`C3-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C3-S10 · La réunion — 22h30

> Setting: `salon` · present: Madame de Kerbriand, Maïwenn, Monsieur Hubert, Madame Lagarde, Monsieur Roussel, Toto, Isidore Ménard

- `C3-S10-ISI-01` **Isidore Ménard** — **Les coups, c'est à vingt-trois heures. Ce n'est pas la presse : l'imprimerie ferme à vingt-deux heures.**  
  *The knocks are at eleven. It isn't the press: the printing shop closes at ten.*
- `C3-S10-ROU-01` **Monsieur Roussel** — **Exact ! Après vingt-deux heures, ma presse dort.**  
  *Exactly! After ten, my press sleeps.*  [Relieved.]
- `C3-S10-ISI-02` **Isidore Ménard** — **Cri, cri, cri : c'est la charrette de Monsieur Roussel. Chaque soir, Monsieur Hubert la prend.**  
  *Squeak, squeak, squeak: it's Mr Roussel's cart. Every evening Mr Hubert takes it.*
- `C3-S10-HUB-01` **Monsieur Hubert** — **Non ! Je ne prends jamais de charrette !**  
  *No! I never take a cart!*  [Sweating.]
- `C3-S10-ISI-03` **Isidore Ménard** — **Dans le livre : quatre étagères. Dans la cave : deux étagères vides. Et la clé, c'est vous, Hubert.**  
  *In the book: four shelves. In the cellar: two empty shelves. And the key is you, Hubert.*
- `C3-S10-ISI-04` **Isidore Ménard** — **Monsieur Fabre entre à quinze heures. Il ne sort pas. Vous dites : « Il part à seize heures. »**  
  *Mr Fabre goes in at three. He doesn't come out. You say: 'He leaves at four.'*
- `C3-S10-LAG-01` **Madame Lagarde** — **Je vois tout, moi !**  
  *I see everything, me!*  [Triumphant.]
- `C3-S10-ISI-05` **Isidore Ménard** — **Et votre bougie verte, Hubert : deux centimètres. Huit heures. Hier soir, vous ne dormez pas.**  
  *And your green candle, Hubert: two centimetres. Eight hours. Last night you aren't sleeping.*  [Quietly, eyebrow high.]
- `C3-S10-HUB-02` **Monsieur Hubert** — **Je… je… Ce n'est pas moi !**  
  *I… I… It wasn't me!*  [Backs away.]
- `C3-S10-MAI-01` **Maïwenn** — **Monsieur Hubert ! Et l'Ankou ?**  
  *Mr Hubert! And the Ankou?*  [Hands on hips.]
- `C3-S10-ISI-06` **Isidore Ménard** — **Il n'y a pas d'Ankou, Maïwenn. Il y a une charrette… et un neveu.**  
  *There's no Ankou, Maïwenn. There's a cart… and a nephew.*
- `C3-S10-KER-01` **Madame de Kerbriand** — **Hubert ! Où est Monsieur Fabre ?**  
  *Hubert! Where is Mr Fabre?*  [Cane raised.]
- ⚙️ *scene change: {"who": ["KER", "MAI", "LAG", "ROU", "TOT", "ISI"]}*
- `C3-S10-HUB-03` **Monsieur Hubert** — **Je ne sais pas ! Je pars !**  
  *I don't know! I'm leaving!*  [Grabs his green candle and bolts for the stairs.]
- `C3-S10-ISI-07` **Isidore Ménard** — **Madame Lagarde, téléphonez au commissariat : un homme part ! Monsieur Roussel, le puits, dans la ruelle : fermez-le !**  
  *Madame Lagarde, phone the police station: a man is running away! Mr Roussel, the well, in the lane: shut it!*  [Snatches his bowler, shouting orders.]
- `C3-S10-ISI-08` **Isidore Ménard** — **La cave, madame ! Vite !**  
  *The cellar, madame! Quick!*
- `C3-S10-ISI-09` **Isidore Ménard** — **Madame, restez ici !**  
  *Madame, stay here!*
- `C3-S10-KER-02` **Madame de Kerbriand** — **Non ! C'est ma cave ! J'arrive !**  
  *No! It's my cellar! I'm coming!*  [Snatches her lamp and her cane.]
- ⚙️ *scene change: {"who": ["KER", "MAI", "LAG", "ROU", "ISI"]}*
- `C3-S10-LAG-02` **Madame Lagarde** — **Où est Toto ? Ah ! Il est parti avec eux ! Il est rapide, ce petit !**  
  *Where's Toto? Ah! He's gone with them! He's quick, that little one!*  [Hands on cheeks.]
- `C3-S10-LAG-03` **Madame Lagarde** — **Compris ! Monsieur Roussel, vite !**  
  *Understood! Mr Roussel, quick!*  [Waving her arms.]
- `C3-S10-ROU-02` **Monsieur Roussel** — **J'arrive !**  
  *I'm coming!*  [Runs off, apron flapping.]

## C3-S11 · En bas — 22h50

> Setting: `galerie` · present: Isidore Ménard, Madame de Kerbriand

- `C3-S11-ISI-01` **Isidore Ménard** — **Cinquante-trois marches. Vite, vite !**  
  *Fifty-three steps. Quick, quick!*  [Out of breath.]
- `C3-S11-KER-01` **Madame de Kerbriand** — **La grille ! Fermée ! Hubert est de l'autre côté !**  
  *The gate! Locked! Hubert is on the other side!*  [Shakes the padlock.]
- `C3-S11-ISI-02` **Isidore Ménard** — **Hubert a la clé. Et nous… nous n'avons pas de clé.**  
  *Hubert has the key. And us… we have no key.*  [Eyebrows down, thinking.]
- `C3-S11-ISI-03` **Isidore Ménard** — **Si Monsieur Fabre est là, il est seul dans le noir. Vite !**  
  *If Mr Fabre is here, he's alone in the dark. Quick!*  [Urgent.]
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
- `C3-S12-TOT-03` **Toto** — **Lulu ! Hep ! Hep !**  
  *Lulu! Hey! Hey!*  [Relieved, almost crying with joy.]
- `C3-S12-LUL-03` **Lulu** — **Je connais ces galeries. Il y a une porte de fer, avec un verrou. Personne ne l'ouvre. Jamais. Suivez-moi !**  
  *I know these galleries. There's an iron door, with a bolt. Nobody opens it. Never. Follow me!*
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

- `C3-S14-ISI-01` **Isidore Ménard** — **Écoutez… Trois coups… et deux coups. Là, derrière la porte !**  
  *Listen… Three knocks… and two knocks. There, behind the door!*  [Whispers.]
- `C3-S14-TOT-01` **Toto** — **Le fantôme ! Je veux rentrer chez moi !**  
  *The ghost! I want to go home!*
- `C3-S14-ISI-02` **Isidore Ménard** — **Un fantôme ? Non, Toto. Un fantôme ne frappe pas à vingt-trois heures. Un verrou… voilà.**  
  *A ghost? No, Toto. A ghost doesn't knock at eleven. A bolt… there.*  [Slides the bolt.]
- ⚙️ *scene change: {"door": "open", "who": ["ISI", "KER", "TOT", "LUL", "FAB"]}*
- `C3-S14-FAB-01` **Monsieur Fabre** — **Merci ! Merci ! Je suis Fabre ! Monsieur Fabre, le clerc !**  
  *Thank you! Thank you! I'm Fabre! Mr Fabre, the clerk!*  [Thin, pale, four days of beard, hugging an empty wine bottle.]
- `C3-S14-KER-01` **Madame de Kerbriand** — **Monsieur Fabre ! Vivant !**  
  *Mr Fabre! Alive!*  [Her cane drops.]
- `C3-S14-FAB-02` **Monsieur Fabre** — **Quatre jours ici. J'appelle : personne n'entend. Alors, chaque soir, j'entends l'horloge de l'église : onze coups. Et je frappe sur le tuyau, avec une bouteille : trois… et deux.**  
  *Four days here. I call out: nobody hears. So every evening I hear the church clock: eleven strikes. And I knock on the pipe, with a bottle: three… and two.*  [Shows his knocking bottle.]
- `C3-S14-TOT-02` **Toto** — **C'est vous, le fantôme !**  
  *You're the ghost!*
- `C3-S14-FAB-03` **Monsieur Fabre** — **Pardon ? Du pain, s'il vous plaît…**  
  *Pardon? Bread, please…*  [Faint, very polite.]
- `C3-S14-ISI-03` **Isidore Ménard** — **Monsieur Fabre, qui ferme la porte ?**  
  *Mr Fabre, who shuts the door?*
- `C3-S14-FAB-04` **Monsieur Fabre** — **Monsieur Hubert ! Lundi, il me montre la galerie… et clac ! La porte. Chaque soir, il apporte du pain, de l'eau… et sa bougie verte.**  
  *Mr Hubert! On Monday he shows me the gallery… and clack! The door. Every evening he brings bread, water… and his green candle.*  [Still shocked.]
- `C3-S14-ISI-04` **Isidore Ménard** — **Verte. Hmm.**  
  *Green. Hmm.*  [Closes his notebook with a little snap.]

## C3-S15 · Une petite flamme verte — 23h20

> Setting: `galerie` · present: Isidore Ménard, Madame de Kerbriand, Toto, Lulu, Monsieur Fabre

- `C3-S15-LUL-01` **Lulu** — **Hep ! Là-bas ! Une petite flamme !**  
  *Hey! Over there! A little flame!*  [Points down the gallery.]
- `C3-S15-ISI-01` **Isidore Ménard** — **Verte.**  
  *Green.*  [Eyebrow up.]
- ⚙️ *scene change: {"who": ["ISI", "KER", "TOT", "LUL", "FAB", "HUB"]}*
- `C3-S15-HUB-01` **Monsieur Hubert** — **Le puits est fermé ! Il y a la police dans la ruelle ! Madame Lagarde… elle voit tout ! Je retourne à la grille !**  
  *The well is shut! The police are in the lane! Madame Lagarde… she sees everything! I'm going back to the gate!*  [Stumbles into the light, green candle in hand, out of breath.]
- `C3-S15-KER-01` **Madame de Kerbriand** — **Hubert.**  
  *Hubert.*  [Cold. Her cane thumps the floor.]
- `C3-S15-HUB-02` **Monsieur Hubert** — **Ma tante…**  
  *Auntie…*  [Small voice.]
- `C3-S15-KER-02` **Madame de Kerbriand** — **Hubert. Là. Assis.**  
  *Hubert. There. Sit.*
- `C3-S15-HUB-03` **Monsieur Hubert** — **Je n'ai pas d'argent. Alors, je vends le vin de mon oncle. Lundi, Monsieur Fabre compte le vin… et il voit le trou. J'ai peur.**  
  *I have no money. So I sell my uncle's wine. On Monday Mr Fabre counts the wine… and he sees the hole. I'm scared.*  [Sits on a crate, head in hands.]
- `C3-S15-HUB-04` **Monsieur Hubert** — **Un jour, deux jours… Demain, je pars à Bordeaux. Et je dis à Madame Lagarde : « Il y a un homme dans la cave. »**  
  *One day, two days… Tomorrow I leave for Bordeaux. And I tell Madame Lagarde: 'There's a man in the cellar.'*  [Miserable.]
- `C3-S15-ISI-02` **Isidore Ménard** — **Quatre jours, Monsieur Hubert. Quatre.**  
  *Four days, Mr Hubert. Four.*  [Holds up four fingers.]
- `C3-S15-KER-03` **Madame de Kerbriand** — **Tu es très bête, Hubert. Mon vin, mon clerc… ma cave est vide !**  
  *You are very stupid, Hubert. My wine, my clerk… my cellar is empty!*  [Dry as a bone.]
- `C3-S15-FAB-01` **Monsieur Fabre** — **Merci, madame. Mais du pain, s'il vous plaît !**  
  *Thank you, madame. But bread, please!*  [Hugging his bottle.]
- `C3-S15-ISI-03` **Isidore Ménard** — **La police attend au puits, Hubert. Montons.**  
  *The police are waiting at the well, Hubert. Let's go up.*  [Opens his notebook, closes it with a snap.]
- `C3-S15-TOT-01` **Toto** — **Hep ! Hep ! Allons voir la tour Eiffel !**  
  *Hey! Hey! Let's go and see the Eiffel Tower!*

## C3-S16 · Le matin à Paris — 7h30

> Setting: `rue` · present: Isidore Ménard, Toto, Lulu, Madame de Kerbriand, Maïwenn, Madame Lagarde, Monsieur Roussel

- `C3-S16-MAI-01` **Maïwenn** — **Pas d'Ankou ! Pas de mort ! Une charrette… et un neveu. Merci, inspecteur !**  
  *No Ankou! No Death! A cart… and a nephew. Thank you, inspector!*  [Laughing and crying.]
- `C3-S16-LAG-01` **Madame Lagarde** — **Je vois tout, moi. Les agents, les caves, les neveux !**  
  *I see everything, me. The policemen, the cellars, the nephews!*  [Proud.]
- `C3-S16-LAG-02` **Madame Lagarde** — **La police prend Monsieur Hubert. Son train de huit heures part sans lui !**  
  *The police are taking Mr Hubert. His eight o'clock train leaves without him!*  [Delighted.]
- `C3-S16-KER-02` **Madame de Kerbriand** — **Hubert, en prison. Et après, il travaille ! Chez Monsieur Roussel !**  
  *Hubert, to prison. And afterwards, he works! At Mr Roussel's!*  [Stern, then a glint of mischief.]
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

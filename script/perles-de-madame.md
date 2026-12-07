# Les Enquêtes de l'inspecteur Ménard — Affaire n° 2 : Les Perles de Madame

*Saint-Malo, août 1934. Il fait chaud.* · Niveau A1 · generated from `script/case2.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C2-S01 · La plage du Sillon — 15h00

> Setting: `plage` · present: Isidore Ménard

- `C2-S01-ISI-01` **Isidore Ménard** — **Bonjour ! C'est moi, l'inspecteur Ménard.**  
  *Hello! It's me, Inspector Ménard.*  [Tips his bowler hat. Still in his long grey coat, on a blazing beach.]
- `C2-S01-ISI-02` **Isidore Ménard** — **Je suis à Saint-Malo. En Bretagne. En vacances !**  
  *I'm in Saint-Malo. In Brittany. On holiday!*  [Arms wide, delighted.]  
  ↳ *Pardon ?* → **Saint-Malo… la Bretagne… les vacances !**
- `C2-S01-ISI-03` **Isidore Ménard** — **Oh là là… Il fait chaud !**  
  *Oh my… It's hot!*  [Mops his brow. Does not take off the coat.]
- ❓ `C2-S01-Q01` **Isidore Ménard** — **Il fait chaud ou il fait froid ?**  
  *Is it hot or cold?*  
  options: ✅ ☀️ Il fait chaud. · ❄️ Il fait froid.
  - if wrong: `C2-S01-ISI-W01` **Isidore Ménard** — **Non… Regardez : le soleil !**  
  *No… Look: the sun!*
- ⚙️ *scene change: {"umbrella": true}*
- `C2-S01-ISI-04` **Isidore Ménard** — **Mon parapluie ? Pour le soleil, bien sûr !**  
  *My umbrella? For the sun, of course!*  [Opens his black umbrella as a parasol, very pleased with himself.]
- ⚙️ *scene change: {"who": ["ISI", "TOT"], "castle": true}*
- `C2-S01-TOT-01` **Toto** — **Inspecteur ! Inspecteur Ménard !**  
  *Inspector! Inspector Ménard!*  [Runs up, delighted.]
- `C2-S01-ISI-05` **Isidore Ménard** — **Toto ?! Toto, à Saint-Malo !**  
  *Toto?! Toto, in Saint-Malo!*  [Astonished, then a big smile.]
- `C2-S01-TOT-02` **Toto** — **Oui ! Je suis en vacances. Avec maman.**  
  *Yes! I'm on holiday. With mum.*
- `C2-S01-TOT-03` **Toto** — **Regardez ! La mer est loin. Très loin !**  
  *Look! The sea is far away. Very far!*  [Points out at the wide wet sand.]
- `C2-S01-ISI-06` **Isidore Ménard** — **C'est la marée basse, Toto.**  
  *It's low tide, Toto.*
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LOI"]}*
- `C2-S01-LOI-01` **Loïc** — **Bonjour ! Je suis Loïc. Je suis maître-nageur.**  
  *Hello! I'm Loïc. I'm the lifeguard.*  [Friendly, sporty.]
- `C2-S01-LOI-02` **Loïc** — **Ici, la mer monte. Et la mer descend. Deux fois par jour !**  
  *Here the sea comes in. And the sea goes out. Twice a day!*
- ⚙️ *scene change: {"boardZoom": true}*
- `C2-S01-LOI-03` **Loïc** — **Regardez le tableau : marée haute à vingt et une heures.**  
  *Look at the board: high tide at nine p.m.*  [Points at his board.]
- `C2-S01-LOI-08` **Loïc** — **Et marée basse à quatorze heures quarante-cinq. Maintenant !**  
  *And low tide at two forty-five. Right now!*  [Points at the second line of the board, then out at the far-away sea.]
- ❓ `C2-S01-Q02` **Isidore Ménard** — **Marée haute… à quelle heure ?**  
  *High tide… at what time?*  
  options: ✅ 🕘 vingt et une heures · 🕒 quinze heures
  - if wrong: `C2-S01-ISI-W02` **Isidore Ménard** — **Non… Regardez le tableau de Loïc.**  
  *No… Look at Loïc's board.*
- ⚙️ *scene change: {"boardZoom": false}*
- `C2-S01-LOI-04` **Loïc** — **Maintenant, on marche au fort. Sur le sable !**  
  *Right now you can walk to the fort. On the sand!*
- `C2-S01-LOI-05` **Loïc** — **Mais ce soir, de dix-neuf heures à vingt-trois heures, le fort est une île.**  
  *But tonight, from seven to eleven p.m., the fort is an island.*
- `C2-S01-ISI-07` **Isidore Ménard** — **Une île ? Ha ! La mer est une horloge.**  
  *An island? Ha! The sea is a clock.*  [Delighted with the idea.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LUC", "LOI"], "pose": {"LUC": "paint"}}*
- `C2-S01-TOT-04` **Toto** — **Et lui ? Il peint !**  
  *And him? He's painting!*  [Points at the painter at his easel.]
- `C2-S01-LUC-01` **Lucien** — **Bonjour, bonjour ! Je suis Lucien. Je suis peintre. De Paris !**  
  *Hello, hello! I'm Lucien. I'm a painter. From Paris!*  [Theatrical, a little bow with his brush.]
- `C2-S01-LUC-02` **Lucien** — **Je peins le fort. Magnifique, non ?**  
  *I'm painting the fort. Magnificent, isn't it?*  [Fingers pinched at his lips, eyes half closed.]
- ⚙️ *scene change: {"painting": "jour"}*
- 👁 `C2-S01-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C2-S01-TOT-05` **Toto** — **Il y a le fort… le sable… et le petit phare !**  
  *There's the fort… the sand… and the little lighthouse!*  [Pointing at each thing in the painting.]
- ❓ `C2-S01-Q03` **Isidore Ménard** — **Sur le tableau, il y a du sable ou il y a la mer ?**  
  *In the painting, is there sand or is there sea?*  
  options: ✅ 🏖️ Il y a du sable. · 🌊 Il y a la mer.
  - if wrong: `C2-S01-ISI-W03` **Isidore Ménard** — **Non… Regardez bien le tableau.**  
  *No… Look closely at the painting.*
- `C2-S01-LUC-03` **Lucien** — **Le sable, le soleil, le petit phare… Magnifique !**  
  *The sand, the sun, the little lighthouse… Magnificent!*  [Enraptured.]
- ⚙️ *scene change: {"painting": null}*
- `C2-S01-ISI-08` **Isidore Ménard** — **Vous vendez vos tableaux, monsieur ?**  
  *Do you sell your paintings, sir?*
- `C2-S01-LUC-04` **Lucien** — **Non. Personne n'achète. Je suis pauvre.**  
  *No. Nobody buys. I'm poor.*  [Suddenly sad.]
- `C2-S01-LUC-05` **Lucien** — **Et demain, je rentre à Paris. Le train de huit heures.**  
  *And tomorrow I go back to Paris. The eight o'clock train.*
- `C2-S01-LOI-06` **Loïc** — **Attention, monsieur ! Ce soir, à vingt et une heures, la mer est ici. Ici ! Sur la plage.**  
  *Careful, sir! Tonight at nine p.m. the sea is here. Here! On the beach.*  [Points at the sand under their feet.]
- `C2-S01-LUC-06` **Lucien** — **Ici ? Ha ha ! Je suis de Paris, moi. Je ne comprends pas la mer.**  
  *Here? Ha ha! I'm from Paris, me. I don't understand the sea.*  [Laughs it off, not believing a word.]
- ❓ `C2-S01-Q04` **Isidore Ménard** — **Ce soir, à vingt et une heures, sur la plage, il y a… ?**  
  *Tonight at nine p.m., on the beach, there is…?*  
  options: ✅ 🌊 la mer · 🏖️ du sable
  - if wrong: `C2-S01-ISI-W04` **Isidore Ménard** — **Non… Loïc dit : « la mer est ici ».**  
  *No… Loïc says: 'the sea is here'.*
- `C2-S01-TOT-06` **Toto** — **Et le petit phare ? Il s'allume quand ?**  
  *And the little lighthouse? When does it light up?*
- `C2-S01-LOI-07` **Loïc** — **Le soir. À vingt heures trente. Tous les soirs !**  
  *In the evening. At eight thirty. Every evening!*
- ⚙️ *scene change: {"who": ["ISI", "TOT"], "pose": {}}*
- `C2-S01-TOT-07` **Toto** — **Inspecteur ! Venez ! Il y a un perroquet ! Il parle !**  
  *Inspector! Come! There's a parrot! It talks!*  [Tugging at his coat.]
- `C2-S01-ISI-09` **Isidore Ménard** — **Un perroquet qui parle ? Allons-y !**  
  *A talking parrot? Let's go!*

## C2-S02 · La villa de Madame — 17h00

> Setting: `villa` · present: Surcouf, Toto, Isidore Ménard

- `C2-S02-PER-01` **Surcouf** — **Bonjour ! Bonjour !**  
  *Hello! Hello!*  [Squawking.]
- `C2-S02-TOT-01` **Toto** — **C'est Surcouf ! Il répète tout !**  
  *It's Surcouf! He repeats everything!*
- `C2-S02-ISI-01` **Isidore Ménard** — **Bonjour, Surcouf.**  
  *Hello, Surcouf.*  [Politely, to the parrot.]
- `C2-S02-PER-02` **Surcouf** — **Bonjour, Surcouf ! Bonjour, Surcouf !**  
  *Hello, Surcouf! Hello, Surcouf!*
- `C2-S02-ISI-02` **Isidore Ménard** — **Ha ! C'est vrai. Il répète tout.**  
  *Ha! It's true. He repeats everything.*
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "ISI"]}*
- `C2-S02-KER-01` **Madame de Kerbriand** — **Bonjour, monsieur ! Je suis Madame de Kerbriand. C'est ma villa.**  
  *Hello, sir! I'm Madame de Kerbriand. This is my villa.*  [Brisk, bossy, amused.]
- `C2-S02-ISI-03` **Isidore Ménard** — **Isidore Ménard. Inspecteur. En vacances.**  
  *Isidore Ménard. Inspector. On holiday.*  [A little bow.]
- `C2-S02-KER-02` **Madame de Kerbriand** — **Surcouf habite ici, dans le salon. Il écoute tout. Et il répète tout !**  
  *Surcouf lives here, in the salon. He listens to everything. And he repeats everything!*
- `C2-S02-TOT-02` **Toto** — **Oh ! Madame ! Votre collier !**  
  *Oh! Madame! Your necklace!*  [Wide-eyed.]
- `C2-S02-KER-03` **Madame de Kerbriand** — **Mes perles. Cinquante perles ! Le cadeau de mon mari.**  
  *My pearls. Fifty pearls! My husband's present.*  [Proud, touching the necklace.]
- `C2-S02-ISI-04` **Isidore Ménard** — **Elles sont très belles, madame.**  
  *They're very beautiful, madame.*
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "MAI", "ISI"]}*
- `C2-S02-KER-04` **Madame de Kerbriand** — **Et voici Maïwenn. Elle travaille ici. Trente ans !**  
  *And this is Maïwenn. She works here. Thirty years!*
- `C2-S02-MAI-01` **Maïwenn** — **Bonjour, monsieur. Une galette ? Une crêpe ?**  
  *Hello, sir. A galette? A crêpe?*  [Warm, holding out a plate.]
- `C2-S02-ISI-05` **Isidore Ménard** — **Une galette, c'est salé. Une crêpe, c'est sucré. C'est ça ?**  
  *A galette is savoury. A crêpe is sweet. Is that right?*
- `C2-S02-MAI-02` **Maïwenn** — **Oui ! C'est ça.**  
  *Yes! That's it.*
- ❓ `C2-S02-Q01` **Isidore Ménard** — **Une crêpe, c'est… ?**  
  *A crêpe is…?*  
  options: ✅ 🍯 C'est sucré. · 🧂 C'est salé.
  - if wrong: `C2-S02-ISI-W01` **Isidore Ménard** — **Non… Une galette, c'est salé.**  
  *No… A galette is savoury.*
- `C2-S02-PER-03` **Surcouf** — **Galette ! Galette !**  
  *Galette! Galette!*
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "MAI", "BRU", "ISI"]}*
- `C2-S02-BRU-01` **Monsieur Brunel** — **Bonjour, bonjour ! Monsieur Brunel. De Paris. Parfait, parfait !**  
  *Hello, hello! Mr Brunel. From Paris. Perfect, perfect!*  [Smooth salesman.]
- `C2-S02-BRU-02` **Monsieur Brunel** — **Madame, vos perles… J'achète ! Dix mille francs !**  
  *Madame, your pearls… I'll buy them! Ten thousand francs!*  [Rubbing his hands.]
- `C2-S02-KER-05` **Madame de Kerbriand** — **Non ! Non et non !**  
  *No! No and no!*  [Stamping her cane.]
- `C2-S02-PER-04` **Surcouf** — **Non et non ! Parfait ! Non et non !**  
  *No and no! Perfect! No and no!*
- `C2-S02-TOT-03` **Toto** — **Ha ha ! Il répète tout !**  
  *Ha ha! He repeats everything!*
- `C2-S02-BRU-03` **Monsieur Brunel** — **Hmm. Dommage.**  
  *Hmm. Pity.*  [The smile freezes for a second.]
- ❓ `C2-S02-Q02` **Isidore Ménard** — **Monsieur Brunel achète les perles ?**  
  *Does Mr Brunel buy the pearls?*  
  options: ✅ 🙅 Non. Madame dit non. · 💰 Oui.
  - if wrong: `C2-S02-ISI-W02` **Isidore Ménard** — **Non… Madame dit : « Non et non ! »**  
  *No… Madame says: 'No and no!'*
- `C2-S02-ISI-06` **Isidore Ménard** — **Et ça ? C'est un tableau ?**  
  *And that? Is it a board?*  [Points at the chalkboard on the wall.]
- `C2-S02-KER-06` **Madame de Kerbriand** — **C'est mon tableau des marées. Aujourd'hui : marée haute à vingt et une heures.**  
  *It's my tide board. Today: high tide at nine p.m.*
- `C2-S02-ISI-07` **Isidore Ménard** — **Vingt et une heures. Comme le tableau de Loïc !**  
  *Nine p.m. Like Loïc's board!*
- `C2-S02-KER-07` **Madame de Kerbriand** — **Ce soir, à vingt heures : dîner sur la terrasse ! Monsieur l'inspecteur, Toto, Monsieur Brunel…**  
  *Tonight at eight: dinner on the terrace! Inspector, Toto, Mr Brunel…*  [Delighted hostess.]
- `C2-S02-KER-08` **Madame de Kerbriand** — **…le brigadier Le Bihan, Loïc… et le peintre de la plage !**  
  *…Sergeant Le Bihan, Loïc… and the painter from the beach!*
- `C2-S02-TOT-04` **Toto** — **Lucien ! Il est gentil. Mais il est très pauvre.**  
  *Lucien! He's nice. But he's very poor.*
- `C2-S02-KER-09` **Madame de Kerbriand** — **Et à vingt heures trente, nous regardons le phare. Il s'allume. C'est très beau !**  
  *And at eight thirty we watch the lighthouse. It lights up. It's very beautiful!*
- ❓ `C2-S02-Q03` **Isidore Ménard** — **Le dîner, c'est à quelle heure ?**  
  *What time is dinner?*  
  options: ✅ 🕗 vingt heures · 🕙 vingt-deux heures
  - if wrong: `C2-S02-ISI-W03` **Isidore Ménard** — **Non… Madame dit : « à vingt heures ».**  
  *No… Madame says: 'at eight'.*
- `C2-S02-ISI-08` **Isidore Ménard** — **Un dîner ? Avec plaisir ! Je suis en vacances.**  
  *A dinner? With pleasure! I'm on holiday.*

## C2-S03 · Le dîner sur la terrasse — 20h00

> Setting: `terrasse` · present: Isidore Ménard, Toto, Madame de Kerbriand, Monsieur Brunel, Le brigadier, Lucien, Loïc, Maïwenn

- `C2-S03-ISI-01` **Isidore Ménard** — **Vingt heures. Le dîner ! La mer, les crêpes… les vacances !**  
  *Eight p.m. Dinner! The sea, the crêpes… holidays!*  [Blissful.]
- `C2-S03-LEB-01` **Le brigadier** — **Brigadier Le Bihan. Gendarmerie. Bonsoir !**  
  *Sergeant Le Bihan. Gendarmerie. Good evening!*  [Pompous salute.]
- `C2-S03-KER-01` **Madame de Kerbriand** — **Le brigadier est mon ami. Il joue aux cartes avec moi. Il perd toujours !**  
  *The sergeant is my friend. He plays cards with me. He always loses!*  [Teasing.]
- `C2-S03-LUC-01` **Lucien** — **Bonsoir ! Oh, la lune ! Ce soir, je peins la lune.**  
  *Good evening! Oh, the moon! Tonight I'm painting the moon.*  [Dreamy, looking up.]
- `C2-S03-MAI-01` **Maïwenn** — **Des galettes ! Et des crêpes !**  
  *Galettes! And crêpes!*  [Serving.]
- `C2-S03-ISI-02` **Isidore Ménard** — **Regardez le fort ! Il y a la mer partout. C'est une île !**  
  *Look at the fort! There's sea all around. It's an island!*
- ❓ `C2-S03-Q01` **Isidore Ménard** — **Le fort, maintenant, c'est… ?**  
  *The fort, now, is…?*  
  options: ✅ 🏝️ une île · 🏖️ la plage
  - if wrong: `C2-S03-ISI-W01` **Isidore Ménard** — **Non… Regardez : la mer, partout !**  
  *No… Look: sea everywhere!*
- ⚙️ *scene change: {"time": "20h30", "phare": true}*
- `C2-S03-TOT-01` **Toto** — **Oh ! Le phare ! Il s'allume !**  
  *Oh! The lighthouse! It's lighting up!*  [Jumps up, pointing.]
- `C2-S03-KER-02` **Madame de Kerbriand** — **Vingt heures trente. Tous les soirs. Le phare est allumé !**  
  *Eight thirty. Every evening. The lighthouse is lit!*
- `C2-S03-TOT-02` **Toto** — **Il clignote ! Un… deux… trois !**  
  *It's flashing! One… two… three!*  [Counting the flashes.]
- ❓ `C2-S03-Q02` **Isidore Ménard** — **Le phare est allumé ou le phare est noir ?**  
  *Is the lighthouse lit or is it dark?*  
  options: ✅ 💡 Il est allumé. · ⚫ Il est noir.
  - if wrong: `C2-S03-ISI-W02` **Isidore Ménard** — **Non… Regardez le phare !**  
  *No… Look at the lighthouse!*
- ⚙️ *scene change: {"time": "21h00"}*
- `C2-S03-ISI-03` **Isidore Ménard** — **Vingt et une heures. Marée haute.**  
  *Nine p.m. High tide.*
- `C2-S03-KER-03` **Madame de Kerbriand** — **Oh, mes perles sont lourdes !**  
  *Oh, my pearls are heavy!*  [Unclasping the necklace.]
- `C2-S03-KER-04` **Madame de Kerbriand** — **Voilà : les perles, dans la boîte. Dans le salon. Et moi… au lit ! Bonne nuit !**  
  *There: the pearls, in the box. In the salon. And me… to bed! Good night!*  [Loud and cheerful, for everyone to hear.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "BRU", "LEB", "LUC", "LOI", "MAI"]}*
- `C2-S03-LUC-02` **Lucien** — **Moi, je vais sur la plage. Je peins la lune !**  
  *Me, I'm going to the beach. I'm painting the moon!*  [Picks up his paint box, leaves quickly.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "BRU", "LEB", "LOI", "MAI"]}*
- `C2-S03-LOI-01` **Loïc** — **Moi, je rentre au poste. Je dors. Demain, je commence à six heures !**  
  *Me, I'm going back to the lifeguard post. I'm sleeping. Tomorrow I start at six!*  [Yawning.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "BRU", "LEB", "MAI"]}*
- `C2-S03-MAI-02` **Maïwenn** — **Toto, tu viens ? On fait des crêpes ! Dans la cuisine.**  
  *Toto, are you coming? We're making crêpes! In the kitchen.*
- `C2-S03-TOT-03` **Toto** — **Des crêpes ? Oui !**  
  *Crêpes? Yes!*  [Runs after her.]
- ⚙️ *scene change: {"who": ["ISI", "BRU", "LEB"]}*
- `C2-S03-BRU-01` **Monsieur Brunel** — **Brigadier… les cartes ?**  
  *Sergeant… cards?*  [Shuffling a deck.]
- `C2-S03-LEB-02` **Le brigadier** — **Les cartes ! D'accord !**  
  *Cards! All right!*
- ❓ `C2-S03-Q03` **Isidore Ménard** — **Lucien va où ?**  
  *Where is Lucien going?*  
  options: ✅ 🏖️ Sur la plage. · 🍳 Dans la cuisine. · 🛏️ Au lit.
  - if wrong: `C2-S03-ISI-W03` **Isidore Ménard** — **Non… Lucien dit : « sur la plage ».**  
  *No… Lucien says: 'to the beach'.*
- ⚙️ *scene change: {"place": "cartes"}*
- `C2-S03-ISI-04` **Isidore Ménard** — **Moi, je regarde la mer. Je suis en vacances… Mmm…**  
  *Me, I'm watching the sea. I'm on holiday… Mmm…*  [Sinks into a chair, eyes closing, falls asleep.]

## C2-S04 · Les perles ! — 22h00

> Setting: `villa` · present: Surcouf, Madame de Kerbriand

- `C2-S04-PER-01` **Surcouf** — **Magnifique ! Magnifique !**  
  *Magnificent! Magnificent!*  [Squawking, very excited.]
- `C2-S04-KER-01` **Madame de Kerbriand** — **Surcouf ? « Magnifique » ? Qu'est-ce que tu dis ?**  
  *Surcouf? 'Magnificent'? What are you saying?*  [Puzzled, in her dressing gown.]
- `C2-S04-KER-02` **Madame de Kerbriand** — **La boîte… Elle est vide ! Mes perles !**  
  *The box… It's empty! My pearls!*  [A cry of horror.]
- ⚙️ *scene change: {"who": ["PER", "KER", "BRU", "LEB", "ISI"]}*
- `C2-S04-ISI-01` **Isidore Ménard** — **Madame ! Qu'est-ce qu'il y a ?**  
  *Madame! What's the matter?*  [Just woken up, hat askew.]
- `C2-S04-KER-03` **Madame de Kerbriand** — **Mes perles ! Dans la boîte, à vingt et une heures. Et maintenant… rien !**  
  *My pearls! In the box, at nine p.m. And now… nothing!*
- ❓ `C2-S04-Q01` **Isidore Ménard** — **La boîte est vide ou pleine ?**  
  *Is the box empty or full?*  
  options: ✅ 📭 Elle est vide. · 📦 Elle est pleine.
  - if wrong: `C2-S04-ISI-W01` **Isidore Ménard** — **Non… Regardez la boîte !**  
  *No… Look at the box!*
- `C2-S04-LEB-01` **Le brigadier** — **Un voleur ! Ici ! Ce soir !**  
  *A thief! Here! Tonight!*  [Outraged, puffing.]
- `C2-S04-PER-02` **Surcouf** — **Magnifique ! Magnifique !**  
  *Magnificent! Magnificent!*
- `C2-S04-BRU-01` **Monsieur Brunel** — **« Magnifique » ? Pas moi ! Moi, je dis « parfait ».**  
  *'Magnificent'? Not me! I say 'perfect'.*  [Quick to defend himself.]
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "MAI", "BRU", "LEB", "ISI"]}*
- `C2-S04-MAI-01` **Maïwenn** — **Madame ! Ça va ?**  
  *Madame! Are you all right?*  [Rushing in from the kitchen, Toto behind her.]
- `C2-S04-KER-04` **Madame de Kerbriand** — **Non, ça ne va pas ! Brunel ! Vous voulez mes perles !**  
  *No, I'm not all right! Brunel! You want my pearls!*  [Pointing her cane at him.]
- `C2-S04-BRU-02` **Monsieur Brunel** — **Moi ? Madame, je joue aux cartes. Avec le brigadier !**  
  *Me? Madame, I'm playing cards. With the sergeant!*
- `C2-S04-LEB-02` **Le brigadier** — **Euh… c'est vrai.**  
  *Er… that's true.*  [Reluctantly.]
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "MAI", "LUC", "BRU", "LEB", "ISI"], "pose": {"KER": "night", "LUC": "canvas"}}*
- `C2-S04-LUC-01` **Lucien** — **Bonsoir ! Oh… un problème ?**  
  *Good evening! Oh… a problem?*  [Coming in, a canvas under his arm.]
- `C2-S04-LEB-03` **Le brigadier** — **Monsieur ! À vingt et une heures, vous êtes où ?**  
  *Sir! At nine p.m., where are you?*
- `C2-S04-LUC-02` **Lucien** — **Sur la plage ! Je peins la lune. Une heure. Regardez !**  
  *On the beach! I'm painting the moon. One hour. Look!*  [Turns the canvas round, proud.]
- ⚙️ *scene change: {"painting": "nuit"}*
- 👁 `C2-S04-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C2-S04-TOT-01` **Toto** — **Oh ! La lune… et le fort !**  
  *Oh! The moon… and the fort!*
- ❓ `C2-S04-Q02` **Isidore Ménard** — **Sur le tableau de Lucien, il y a… ?**  
  *In Lucien's painting, there is…?*  
  options: ✅ 🌙 la lune · ☀️ le soleil
  - if wrong: `C2-S04-ISI-W02` **Isidore Ménard** — **Non… Regardez le ciel du tableau.**  
  *No… Look at the sky in the painting.*
- ⚙️ *scene change: {"painting": null}*
- `C2-S04-LEB-04` **Le brigadier** — **Bon. Le voleur… c'est Loïc ! Il part à vingt et une heures.**  
  *Right. The thief… it's Loïc! He leaves at nine p.m.*  [Very sure of himself.]
- `C2-S04-LEB-05` **Le brigadier** — **Demain matin : Loïc, à la gendarmerie ! Simple. Très simple.**  
  *Tomorrow morning: Loïc, to the gendarmerie! Simple. Very simple.*
- `C2-S04-ISI-02` **Isidore Ménard** — **Hé ! C'est ma phrase !**  
  *Hey! That's my line!*  [Indignant.]
- `C2-S04-LUC-03` **Lucien** — **Et moi, demain, à huit heures… le train pour Paris.**  
  *And me, tomorrow at eight… the train to Paris.*
- `C2-S04-TOT-02` **Toto** — **Inspecteur ! Une enquête ! S'il vous plaît !**  
  *Inspector! An investigation! Please!*  [Pleading.]
- `C2-S04-ISI-03` **Isidore Ménard** — **Une enquête ? Mais… je suis en vacances !**  
  *An investigation? But… I'm on holiday!*
- `C2-S04-TOT-03` **Toto** — **S'il vous plaît, s'il vous plaît !**  
  *Please, please!*
- `C2-S04-ISI-04` **Isidore Ménard** — **Bon. D'accord. Demain, à sept heures. Ici !**  
  *Right. All right. Tomorrow at seven. Here!*  [Gives in, eyebrows up.]

## C2-S05 · Le matin — 6h45

> Setting: `plage` · present: Isidore Ménard, Toto, Loïc

- `C2-S05-ISI-01` **Isidore Ménard** — **Six heures quarante-cinq. Le train de Lucien part à huit heures. Vite !**  
  *Six forty-five. Lucien's train leaves at eight. Quick!*  [Hurrying, pocket watch in hand.]
- `C2-S05-TOT-01` **Toto** — **Regardez ! La mer monte !**  
  *Look! The tide is coming in!*
- `C2-S05-LOI-01` **Loïc** — **Bonjour, inspecteur ! Bonjour, Toto !**  
  *Good morning, inspector! Good morning, Toto!*  [Cheerful, on duty.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "LOI", "LEB"]}*
- `C2-S05-LEB-01` **Le brigadier** — **Loïc ! Les perles ! À la gendarmerie !**  
  *Loïc! The pearls! To the gendarmerie!*  [Out of breath, marching up.]
- `C2-S05-LOI-02` **Loïc** — **Les perles ? Quelles perles ?**  
  *The pearls? What pearls?*  [Genuinely baffled.]
- `C2-S05-LEB-02` **Le brigadier** — **Hier, à vingt et une heures trente, tu es où ?**  
  *Yesterday at nine thirty p.m., where are you?*
- `C2-S05-LOI-03` **Loïc** — **Au poste. Je dors !**  
  *At the post. I'm sleeping!*
- `C2-S05-LEB-03` **Le brigadier** — **Seul ? Ha ! Simple.**  
  *Alone? Ha! Simple.*
- `C2-S05-ISI-02` **Isidore Ménard** — **Brigadier… d'abord, l'enquête. À la villa. Tout le monde !**  
  *Sergeant… first, the investigation. To the villa. Everyone!*  [Calm authority.]
- ❓ `C2-S05-Q01` **Isidore Ménard** — **Le train de Lucien, c'est à quelle heure ?**  
  *What time is Lucien's train?*  
  options: ✅ 🕗 huit heures · 🕕 six heures
  - if wrong: `C2-S05-ISI-W01` **Isidore Ménard** — **Non… Lucien dit : « le train de huit heures ».**  
  *No… Lucien says: 'the eight o'clock train'.*
- `C2-S05-LOI-04` **Loïc** — **Bon. Allons-y.**  
  *All right. Let's go.*

---

## L'enquête (investigation hub)

`C2-HUB-ISI-01` **Isidore Ménard** — **Sept heures. Le train part à huit heures ! Posez des questions. Regardez les objets. Et le carnet… pensez !**  
  *Seven o'clock. The train leaves at eight! Ask questions. Look at the objects. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Hier soir, à vingt et une heures trente, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 👀 Vous voyez qui ? |
|---|---|---|---|
| **Madame de Kerbriand** | **Dans ma chambre. En haut.**<br>*In my room. Upstairs.* | **Je lis. Et à vingt-deux heures, je descends. Et la boîte… vide !**<br>*I'm reading. And at ten p.m. I come down. And the box… empty!* | **Personne. Mais j'entends Surcouf.**<br>*Nobody. But I hear Surcouf.* |
| **Monsieur Brunel** | **Sur la terrasse.**<br>*On the terrace.* | **Je joue aux cartes. Avec le brigadier.**<br>*I'm playing cards. With the sergeant.* 📌`BRU_CARTES` | **Le brigadier. Et l'inspecteur… il dort !**<br>*The sergeant. And the inspector… he's asleep!* |
| **Le brigadier** | **Sur la terrasse.**<br>*On the terrace.* | **Je joue aux cartes avec Monsieur Brunel. Il perd !**<br>*I'm playing cards with Mr Brunel. He's losing!* 📌`LEB_CARTES` | **Monsieur Brunel. Toute l'heure !**<br>*Mr Brunel. The whole hour!* |
| **Maïwenn** | **Dans la cuisine.**<br>*In the kitchen.* | **Je fais les crêpes. Pour le petit déjeuner.**<br>*I'm making crêpes. For breakfast.* | **Toto. Il mange les crêpes !**<br>*Toto. He eats the crêpes!* 📌`MAI_TOTO` |
| **Toto** | **Dans la cuisine, avec Maïwenn.**<br>*In the kitchen, with Maïwenn.* | **Je mange des crêpes ! Et je regarde par la fenêtre.**<br>*I'm eating crêpes! And I'm looking out of the window.* | **La plage ? Il n'y a pas de plage ! Il y a la mer. Et le phare clignote.**<br>*The beach? There's no beach! There's the sea. And the lighthouse is flashing.* 📌`TOT_FENETRE` |
| **Loïc** | **Au poste. Je dors.**<br>*At the lifeguard post. I'm sleeping.* | **Je dors ! Je commence à six heures.**<br>*I'm sleeping! I start at six.* | **Personne. Je suis seul.**<br>*Nobody. I'm alone.* 📌`LOI_SEUL` |
| **Lucien** | **Sur la plage.**<br>*On the beach.* 📌`LUC_PLAGE` | **Je peins la lune. Une heure.**<br>*I'm painting the moon. One hour.* | **Personne. La plage est calme… très calme.**<br>*Nobody. The beach is calm… very calm.* |
| **Surcouf** | **Bonjour ! Bonjour !**<br>*Hello! Hello!* | **Parfait ! Non et non !**<br>*Perfect! No and no!* | **Magnifique ! Magnifique !**<br>*Magnificent! Magnificent!* 📌`MAGNIFIQUE` |

### Objects (close-ups)

- **la boîte** — `C2-HUB-OBJ-BOITE` **Isidore Ménard** — **La boîte de Madame. Elle est vide.**  
  *Madame's box. It's empty.* 📌`BOITE`
- **le tableau** — `C2-HUB-OBJ-TABLEAU` **Isidore Ménard** — **Le tableau de Lucien. Le fort, le sable, la lune. Et le phare… noir.**  
  *Lucien's painting. The fort, the sand, the moon. And the lighthouse… dark.* 📌`TABLEAU`
- **le journal** — `C2-HUB-OBJ-JOURNAL` **Isidore Ménard** — **Le journal d'hier. Les marées : haute mer à vingt et une heures.**  
  *Yesterday's newspaper. The tides: high water at nine p.m.* 📌`JOURNAL`
- **l'horloge** — `C2-HUB-OBJ-HORLOGE` **Isidore Ménard** — **Sept heures. Le train de Lucien part à huit heures !**  
  *Seven o'clock. Lucien's train leaves at eight!*

### Montrer (show an object to someone)

- `TABLEAU:TOT` → **C'est le tableau de la plage ! Hier, à quinze heures ! Mais… avec une lune.** — *It's the painting from the beach! Yesterday at three p.m.! But… with a moon.* 📌`TOT_MEME`
- `TABLEAU:LOI` → **Du sable ? À vingt et une heures ? Impossible ! La mer est haute !** — *Sand? At nine p.m.? Impossible! The sea is high!* 📌`LOI_SABLE`
- `TABLEAU:KER` → **Le phare est noir ? Mais non ! À vingt et une heures, il est allumé !** — *The lighthouse is dark? Oh no! At nine p.m. it's lit!* 📌`KER_PHARE`
- `TABLEAU:LUC` → **Beau, non ? La lune, la nuit…** — *Beautiful, isn't it? The moon, the night…*
- `TABLEAU:BRU` → **Un tableau ? Non merci. Je n'achète pas.** — *A painting? No thanks. I'm not buying.*
- `TABLEAU:MAI` → **Joli. Mais je ne regarde pas les tableaux. Je fais les crêpes.** — *Pretty. But I don't look at paintings. I make crêpes.*
- `TABLEAU:LEB` → **Une lune. Un fort. Simple.** — *A moon. A fort. Simple.*
- `MAGNIFIQUE:MAI` → **« Magnifique » ? C'est le mot de Monsieur Lucien !** — *'Magnificent'? That's Mr Lucien's word!* 📌`MAI_MOT`
- `MAGNIFIQUE:TOT` → **Ha ha ! Lucien dit toujours « magnifique » !** — *Ha ha! Lucien always says 'magnificent'!*
- `MAGNIFIQUE:LUC` → **« Magnifique » ? Tout le monde dit « magnifique » !** — *'Magnificent'? Everybody says 'magnificent'!*
- `MAGNIFIQUE:BRU` → **Pas moi ! Moi, je dis « parfait ».** — *Not me! I say 'perfect'.*
- `MAGNIFIQUE:KER` → **Surcouf répète tout. Tout !** — *Surcouf repeats everything. Everything!*
- `JOURNAL:LOI` → **Oui. Vingt et une heures. La plage ? Sous la mer !** — *Yes. Nine p.m. The beach? Under the sea!*
- `JOURNAL:LUC` → **Les marées ? Je ne comprends pas la mer, moi.** — *The tides? I don't understand the sea.*
- `BOITE:KER` → **À vingt et une heures, les perles sont dans la boîte. À vingt-deux heures… rien !** — *At nine p.m. the pearls are in the box. At ten p.m.… nothing!*
- `BOITE:LEB` → **Le voleur, c'est Loïc. Simple.** — *The thief is Loïc. Simple.*
- `LUC_PLAGE:TOT` → **Sur la plage ? Mais à vingt et une heures, il n'y a pas de plage !** — *On the beach? But at nine p.m. there's no beach!*
- `LUC_PLAGE:LOI` → **Sur la plage ? À vingt et une heures ? Dans la mer, alors !** — *On the beach? At nine p.m.? In the sea, then!*
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `JOURNAL` 📰 **Le journal d'hier : « Haute mer : 21 h 00 »** — *Yesterday's newspaper: 'High water: 9:00 p.m.'*
- `TABLEAU` 🖼️ **Le tableau de Lucien : le fort, du sable, la lune. Le phare est noir.** — *Lucien's painting: the fort, sand, the moon. The lighthouse is dark.*
- `BOITE` 📭 **La boîte de Madame : vide.** — *Madame's box: empty.*
- `MAGNIFIQUE` 🦜 **Surcouf dit : « Magnifique ! »** — *Surcouf says: 'Magnificent!'*
- `LUC_PLAGE` 🎨 **Lucien : « À vingt et une heures trente, je suis sur la plage. Je peins la lune. »** — *Lucien: 'At nine thirty I'm on the beach. I'm painting the moon.'*
- `BRU_CARTES` 🃏 **Monsieur Brunel : « Je joue aux cartes avec le brigadier. »** — *Mr Brunel: 'I'm playing cards with the sergeant.'*
- `LEB_CARTES` 👮 **Le brigadier : « Je joue aux cartes avec Monsieur Brunel. Toute l'heure ! »** — *The sergeant: 'I'm playing cards with Mr Brunel. The whole hour!'*
- `MAI_TOTO` 🥞 **Maïwenn : « Je fais les crêpes. Toto est avec moi. »** — *Maïwenn: 'I'm making crêpes. Toto is with me.'*
- `TOT_FENETRE` 🪟 **Toto, à la fenêtre : « Il n'y a pas de plage. Il y a la mer ! Et le phare clignote. »** — *Toto, at the window: 'There's no beach. There's the sea! And the lighthouse is flashing.'*
- `LOI_SEUL` 🛟 **Loïc : « Je dors au poste. Seul. »** — *Loïc: 'I'm sleeping at the post. Alone.'*
- `TOT_MEME` 🧢 **Toto : « C'est le tableau d'hier, à quinze heures ! Avec une lune. »** — *Toto: 'It's yesterday's painting, from three p.m.! With a moon.'*
- `LOI_SABLE` 🌊 **Loïc : « Du sable à vingt et une heures ? Impossible ! La mer est haute. »** — *Loïc: 'Sand at nine p.m.? Impossible! The sea is high.'*
- `KER_PHARE` 💡 **Madame : « À vingt et une heures, le phare est allumé ! »** — *Madame: 'At nine p.m. the lighthouse is lit!'*
- `MAI_MOT` 🗣️ **Maïwenn : « Magnifique ? C'est le mot de Monsieur Lucien ! »** — *Maïwenn: 'Magnificent? That's Mr Lucien's word!'*

### Deductions (notebook)

**M1 · La mer** — unlocks with: JOURNAL, TOT_FENETRE
- Hier, marée haute à **[vingt et une heures]**.  — options: vingt et une heures / quinze heures / vingt-deux heures
- À vingt et une heures, le fort est une **[île]**.  — options: île / plage / villa
- À vingt et une heures, sur la plage, il n'y a pas de **[sable]**.  — options: sable / mer / lune

**M2 · Le phare** — unlocks with: KER_PHARE
- Le phare s'allume à **[vingt heures trente]**.  — options: vingt heures trente / quinze heures / vingt-deux heures
- À vingt et une heures, le phare est **[allumé]**.  — options: allumé / noir

**M3 · Le tableau de Lucien** — unlocks with: TABLEAU, TOT_MEME
- Sur le tableau, il y a du **[sable]**.  — options: sable / chocolat / café
- Sur le tableau, le phare est **[noir]**.  — options: allumé / noir
- Lucien peint le tableau à **[quinze heures]**.  — options: quinze heures / vingt et une heures / vingt-deux heures

**M4 · Vingt et une heures trente** — unlocks with: BRU_CARTES, LEB_CARTES, MAI_TOTO, LUC_PLAGE
- Monsieur Brunel joue aux **[cartes]** avec le brigadier.  — options: cartes / crêpes / perles
- Maïwenn est dans la cuisine avec **[Toto]**.  — options: Toto / Loïc / Lucien
- Lucien dit : « Je suis sur la **[plage]**. »  — options: plage / terrasse / cuisine

**M5 · Surcouf** — unlocks with: MAGNIFIQUE, MAI_MOT
- Surcouf répète **[tout]**.  — options: tout / rien
- « Magnifique ! », c'est le mot de **[Lucien]**.  — options: Lucien / Monsieur Brunel / Loïc
- Lucien dit : « Je suis sur la plage. » Lucien **[ment]**.  — options: ment / nage / dort

**M6 · Pourquoi ?** (bonus) — unlocks with: LUC_PLAGE
- Personne n'achète les tableaux de Lucien. Il est **[pauvre]**.  — options: pauvre / riche
- Ce matin, à huit heures, Lucien prend le **[train]**.  — options: train / bateau

### La réunion

`C2-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien.**  
  *Ladies and gentlemen… Look carefully.*

`C2-REU-Q01` **Isidore Ménard** — **Qui prend les perles ?**  
  *Who takes the pearls?*  → answer: **Lucien**

`C2-REU-Q02` **Isidore Ménard** — **Et le tableau de Lucien… il le peint à quelle heure ?**  
  *And Lucien's painting… what time does he paint it?*  → answer: **quinze heures**

`C2-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C2-S10 · La solution — 7h45

> Setting: `villa` · present: Surcouf, Toto, Madame de Kerbriand, Maïwenn, Lucien, Monsieur Brunel, Loïc, Le brigadier, Isidore Ménard

- `C2-S10-ISI-01` **Isidore Ménard** — **La mer ne ment pas. Hier, à vingt et une heures, c'est la marée haute.**  
  *The sea doesn't lie. Yesterday at nine p.m., it's high tide.*  [Slow, savouring it.]
- `C2-S10-ISI-02` **Isidore Ménard** — **Le fort est une île. Et sur la plage… pas de sable. La mer !**  
  *The fort is an island. And on the beach… no sand. The sea!*
- `C2-S10-ISI-03` **Isidore Ménard** — **Et le phare ? À vingt heures trente, il s'allume.**  
  *And the lighthouse? At eight thirty it lights up.*
- `C2-S10-ISI-04` **Isidore Ménard** — **Mais sur le tableau de Lucien : du sable. Et le phare est noir.**  
  *But in Lucien's painting: sand. And the lighthouse is dark.*
- `C2-S10-ISI-05` **Isidore Ménard** — **Ce tableau, c'est hier, à quinze heures. Sur la plage. Avec Toto et moi !**  
  *This painting is from yesterday at three p.m. On the beach. With Toto and me!*
- `C2-S10-TOT-01` **Toto** — **C'est vrai ! Avec une lune, maintenant !**  
  *That's true! With a moon, now!*
- `C2-S10-ISI-06` **Isidore Ménard** — **Monsieur Brunel ? Non. Il joue aux cartes avec le brigadier.**  
  *Mr Brunel? No. He's playing cards with the sergeant.*
- `C2-S10-BRU-01` **Monsieur Brunel** — **Parfait !**  
  *Perfect!*  [Relieved.]
- `C2-S10-ISI-07` **Isidore Ménard** — **Maïwenn ? Non. Elle fait les crêpes avec Toto.**  
  *Maïwenn? No. She's making crêpes with Toto.*
- `C2-S10-ISI-08` **Isidore Ménard** — **Loïc ? Il est seul. Mais Loïc ne ment pas.**  
  *Loïc? He's alone. But Loïc doesn't lie.*
- `C2-S10-LOI-01` **Loïc** — **Merci, inspecteur !**  
  *Thank you, inspector!*
- `C2-S10-ISI-09` **Isidore Ménard** — **Et Surcouf répète tout. Hier soir, il dit…**  
  *And Surcouf repeats everything. Last night he says…*
- `C2-S10-PER-01` **Surcouf** — **Magnifique ! Magnifique !**  
  *Magnificent! Magnificent!*
- `C2-S10-ISI-10` **Isidore Ménard** — **« Magnifique. » C'est votre mot, Lucien.**  
  *'Magnificent.' That's your word, Lucien.*  [Raises one eyebrow very high.]
- `C2-S10-LUC-01` **Lucien** — **Non ! Ce n'est pas moi !**  
  *No! It's not me!*  [Panicking.]
- `C2-S10-ISI-11` **Isidore Ménard** — **Votre boîte de peinture, s'il vous plaît.**  
  *Your paint box, please.*  [Holds out his hand, calm.]
- ⚙️ *scene change: {"pose": {"KER": "jour2", "LUC": "caught"}}*
- `C2-S10-TOT-02` **Toto** — **Les perles ! Dans la boîte de peinture !**  
  *The pearls! In the paint box!*
- `C2-S10-KER-01` **Madame de Kerbriand** — **Mes perles !**  
  *My pearls!*  [Joy.]
- `C2-S10-LUC-02` **Lucien** — **Pardon, madame… Je suis pauvre. Personne n'achète mes tableaux.**  
  *Sorry, madame… I'm poor. Nobody buys my paintings.*  [Ashamed, very quiet.]
- `C2-S10-LEB-01` **Le brigadier** — **Monsieur Lucien… à la gendarmerie !**  
  *Mr Lucien… to the gendarmerie!*
- `C2-S10-KER-02` **Madame de Kerbriand** — **Attendez, brigadier.**  
  *Wait, sergeant.*
- `C2-S10-KER-03` **Madame de Kerbriand** — **Lucien. Vous êtes pauvre ? Alors… j'achète un tableau.**  
  *Lucien. You're poor? Then… I'm buying a painting.*
- `C2-S10-LUC-03` **Lucien** — **Vous… achetez ? Un tableau ?**  
  *You… buy? A painting?*  [Can't believe it.]
- `C2-S10-KER-04` **Madame de Kerbriand** — **Oui. Le fort. Mais… à la bonne heure !**  
  *Yes. The fort. But… at the right time!*  [Mischievous.]
- `C2-S10-LEB-02` **Le brigadier** — **Euh… et la gendarmerie ?**  
  *Er… and the gendarmerie?*
- `C2-S10-KER-05` **Madame de Kerbriand** — **Non et non ! J'ai mes perles.**  
  *No and no! I have my pearls.*
- `C2-S10-PER-02` **Surcouf** — **Non et non ! Non et non !**  
  *No and no! No and no!*
- `C2-S10-LEB-03` **Le brigadier** — **Hmm. Pas simple… Pas simple du tout.**  
  *Hmm. Not simple… Not simple at all.*  [Deflated.]

## C2-S11 · À la bonne heure — 21h00

> Setting: `plage` · present: Isidore Ménard, Toto, Madame de Kerbriand, Maïwenn, Lucien

- `C2-S11-LUC-01` **Lucien** — **Vingt et une heures. La mer, le fort… et le phare !**  
  *Nine p.m. The sea, the fort… and the lighthouse!*  [Painting happily.]
- `C2-S11-KER-01` **Madame de Kerbriand** — **Bravo, Lucien ! C'est la bonne heure.**  
  *Well done, Lucien! It's the right time.*
- `C2-S11-TOT-01` **Toto** — **Et le phare ? Il est allumé !**  
  *And the lighthouse? It's lit!*
- `C2-S11-LUC-02` **Lucien** — **Oui ! Et le fort est une île. Tout est vrai !**  
  *Yes! And the fort is an island. It's all true!*
- `C2-S11-ISI-01` **Isidore Ménard** — **La mer ne ment pas. Les tableaux… parfois.**  
  *The sea doesn't lie. Paintings… sometimes.*  [Dry, amused.]
- `C2-S11-MAI-01` **Maïwenn** — **Une galette, inspecteur ? Une crêpe ?**  
  *A galette, inspector? A crêpe?*
- `C2-S11-ISI-02` **Isidore Ménard** — **Oh oui ! Une galette… et une crêpe !**  
  *Oh yes! A galette… and a crêpe!*
- `C2-S11-TOT-02` **Toto** — **Et moi ! Une crêpe au chocolat !**  
  *Me too! A chocolate crêpe!*
- `C2-S11-ISI-03` **Isidore Ménard** — **Ah… les vacances, enfin !**  
  *Ah… holidays, at last!*  [Stretching, blissful.]
- ⚙️ *scene change: {"rain": true}*
- `C2-S11-ISI-04` **Isidore Ménard** — **Oh ? Il pleut ?**  
  *Oh? Is it raining?*  [Surprised, looking up at the sky.]
- ⚙️ *scene change: {"place": "fin2"}*
- `C2-S11-ISI-05` **Isidore Ménard** — **Il pleut. Toujours. Ah, la Bretagne !**  
  *It's raining. Always. Ah, Brittany!*  [A long theatrical sigh of fond exasperation.]

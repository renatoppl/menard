# Les Enquêtes de l'inspecteur Ménard — Affaire n° 5 : L'Affaire du Diable rouge

*Fort-de-France, Martinique, mars 1935. C'est le carnaval. Il fait chaud.* · Niveau A1 · generated from `script/case5.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C5-S01 · Dimanche · Le port — 10h00

> Setting: `port5` · present: Isidore Ménard

- `C5-S01-ISI-01` **Isidore Ménard** — **Bonjour ! C'est moi, l'inspecteur Ménard.**  
  *Hello! It's me, Inspector Ménard.*  [Steps off the gangway of the steamer, in his long grey coat, bowler and scarf.]
- `C5-S01-ISI-02` **Isidore Ménard** — **Je suis à la Martinique. À Fort-de-France !**  
  *I'm in Martinique. In Fort-de-France!*  [Amazed: palm trees, a turquoise bay, tin roofs.]  
  ↳ *Pardon ?* → **La Martinique… Fort-de-France !**
- `C5-S01-ISI-03` **Isidore Ménard** — **Aujourd'hui, c'est dimanche. Et c'est le carnaval !**  
  *Today is Sunday. And it's carnival!*
- `C5-S01-ISI-04` **Isidore Ménard** — **Il pleut… et il fait chaud ? Impossible !**  
  *It's raining… and it's hot? Impossible!*  [A warm tropical shower. He opens his umbrella, sweating under it.]
- ⚙️ *scene change: {"who": ["ISI", "ROS"]}*
- `C5-S01-ROS-01` **Rosette** — **Bonjou, monsieur ! Je suis Rosette. J'ai neuf ans.**  
  *Hello, sir! I'm Rosette. I'm nine.*  [A girl in a yellow madras dress runs up, barefoot in the warm rain, laughing.]
- `C5-S01-ROS-02` **Rosette** — **Ici, la pluie est chaude. Ce n'est pas grave !**  
  *Here the rain is warm. It doesn't matter!*  [She holds her palms up to the rain.]
- `C5-S01-ISI-05` **Isidore Ménard** — **Bonjour, Rosette. Tu es mon guide ?**  
  *Hello, Rosette. Are you my guide?*
- `C5-S01-ROS-03` **Rosette** — **Oui ! Je suis votre guide. Pour le carnaval !**  
  *Yes! I'm your guide. For the carnival!*
- ⚙️ *scene change: {"pose": {}, "rain": false}*
- `C5-S01-ROS-04` **Rosette** — **Vous avez chaud ? Avec ce manteau ?**  
  *Are you hot? With that coat?*  [The rain stops as suddenly as it began. The sun blazes.]
- `C5-S01-ISI-06` **Isidore Ménard** — **Un Parisien garde son manteau. Toujours.**  
  *A Parisian keeps his coat on. Always.*  [With dignity. A drop of sweat runs down his nose.]
- ❓ `C5-S01-Q01` **Isidore Ménard** — **Il fait chaud ou il fait froid ?**  
  *Is it hot or is it cold?*  
  options: ✅ ☀️ Il fait chaud. · ❄️ Il fait froid.
  - if wrong: `C5-S01-ISI-W01` **Isidore Ménard** — **Non… Regardez : le soleil. Il fait chaud !**  
  *No… Look: the sun. It's hot!*
- `C5-S01-ROS-05` **Rosette** — **Écoutez ma chanson ! La chanson du carnaval !**  
  *Listen to my song! The carnival song!*  [She skips on the spot, clapping the rhythm.]
- `C5-S01-ROS-06` **Rosette** — **Dimanche : toutes les couleurs !**  
  *Sunday: all the colours!*  [Sung, a skipping rhyme.]  🌱 The days and their colours (the evidence of the case).
- `C5-S01-ROS-07` **Rosette** — **Lundi : les mariages ! Blanc, blanc, blanc !**  
  *Monday: the weddings! White, white, white!*  [Sung.]
- `C5-S01-ROS-08` **Rosette** — **Mardi : rouge, rouge, rouge ! Les diables !**  
  *Tuesday: red, red, red! The devils!*  [Sung, pulling a devil face.]
- `C5-S01-ROS-09` **Rosette** — **Mercredi : noir et blanc… et Vaval brûle !**  
  *Wednesday: black and white… and Vaval burns!*  [Sung, then a big laugh.]
- `C5-S01-ISI-07` **Isidore Ménard** — **Vaval ? Qui est Vaval ?**  
  *Vaval? Who is Vaval?*
- `C5-S01-ROS-10` **Rosette** — **Le roi du carnaval ! Il est grand, très grand. Mercredi soir, il brûle !**  
  *The king of the carnival! He's big, very big. On Wednesday evening, he burns!*  
  ↳ *Pardon ?* → **Vaval : le roi du carnaval. Mercredi soir, il brûle.**
- ❓ `C5-S01-Q02` **Isidore Ménard** — **Mardi, c'est quelle couleur ?**  
  *Tuesday is which colour?*  
  options: ✅ 🔴 rouge · ⚪ blanc · 🖤 noir et blanc
  - if wrong: `C5-S01-ISI-W02` **Isidore Ménard** — **Non… Écoutez : « Mardi : rouge, rouge, rouge ! »**  
  *No… Listen: 'Tuesday: red, red, red!'*
- ❓ `C5-S01-Q03` **Isidore Ménard** — **Et les mariages, c'est quel jour ?**  
  *And the weddings are on which day?*  
  options: ✅ 👰 lundi · 😈 mardi · 🖤 mercredi
  - if wrong: `C5-S01-ISI-W03` **Isidore Ménard** — **Non… Écoutez : « Lundi : les mariages ! »**  
  *No… Listen: 'Monday: the weddings!'*
- `C5-S01-ISI-08` **Isidore Ménard** — **Et ce tableau ? « Dimanche : bateau du Havre. » C'est mon bateau !**  
  *And this board? 'Sunday: boat from Le Havre.' That's my boat!*  [Reads the harbour's chalkboard of arrivals, delighted to read French in the sun.]  🌱 The harbour board: the Guadeloupe schooner comes on Monday.
- `C5-S01-ROS-11` **Rosette** — **Et lundi : la goélette de la Guadeloupe. Elle est belle, la goélette !**  
  *And Monday: the schooner from Guadeloupe. She's beautiful, the schooner!*
- ⚙️ *scene change: {"who": ["ISI", "ROS", "LAR"]}*
- `C5-S01-LAR-01` **Monsieur Larcher** — **Inspecteur Ménard ! Bienvenue à Fort-de-France ! Je suis Monsieur Larcher.**  
  *Inspector Ménard! Welcome to Fort-de-France! I'm Monsieur Larcher.*  [A portly man in a spotless white linen suit, a gold watch chain across his waistcoat, mops his brow and bows.]
- `C5-S01-LAR-02` **Monsieur Larcher** — **Je suis le trésorier du comité du carnaval : je garde l'argent. Et vous… vous êtes notre juge !**  
  *I'm the treasurer of the carnival committee: I keep the money. And you… you're our judge!*  
  ↳ *Pardon ?* → **Moi : le trésorier. Vous : le juge !**
- `C5-S01-ISI-09` **Isidore Ménard** — **Le juge ? Moi ?**  
  *The judge? Me?*
- `C5-S01-LAR-03` **Monsieur Larcher** — **Le juge de Paris ! Mercredi soir, vous donnez le prix du carnaval.**  
  *The judge from Paris! On Wednesday evening, you give the carnival prize.*
- `C5-S01-LAR-04` **Monsieur Larcher** — **Le prix : mille francs ! Pour le plus beau groupe.**  
  *The prize: a thousand francs! For the finest group.*
- `C5-S01-ISI-10` **Isidore Ménard** — **Mille francs ! Oh là là.**  
  *A thousand francs! Oh my.*
- ❓ `C5-S01-Q04` **Isidore Ménard** — **Le prix du carnaval, c'est combien ?**  
  *How much is the carnival prize?*  
  options: 💵 cent francs · ✅ 💰 mille francs · 🪙 dix francs
  - if wrong: `C5-S01-ISI-W04` **Isidore Ménard** — **Non… Écoutez : « Mille francs ! »**  
  *No… Listen: 'A thousand francs!'*
- `C5-S01-LAR-05` **Monsieur Larcher** — **Et mercredi, mon neveu arrive. Alcide. Par la goélette de la Guadeloupe.**  
  *And on Wednesday my nephew arrives. Alcide. On the schooner from Guadeloupe.*  [Proudly.]
- `C5-S01-ISI-11` **Isidore Ménard** — **Et vous ? Vous êtes {prêt} ? Le carnaval commence !**  
  *And you? Are you ready? The carnival is starting!*  [To the player, with a wink.]
- `C5-S01-ROS-12` **Rosette** — **Venez, monsieur l'inspecteur ! Au marché !**  
  *Come on, Inspector! To the market!*  [Pulls him by the sleeve.]

## C5-S02 · Dimanche · Le marché — 11h30

> Setting: `marche5` · present: Man Lucie, Rosette, Isidore Ménard

- `C5-S02-MLU-01` **Man Lucie** — **Des capes ! Des capes rouges ! Pour mardi !**  
  *Capes! Red capes! For Tuesday!*  [A market woman in an orange madras dress and head tie, needle in hand, calling out from her stall hung with red capes.]
- `C5-S02-ROS-01` **Rosette** — **C'est Man Lucie. Ma grand-mère !**  
  *That's Man Lucie. My grandmother!*
- `C5-S02-ROS-02` **Rosette** — **« Man », c'est « madame ». Man Lucie !**  
  *'Man' means 'madame'. Man Lucie!*  [Proud to teach the Parisian.]
- `C5-S02-ISI-01` **Isidore Ménard** — **Bonjour, Man Lucie.**  
  *Hello, Man Lucie.*  [Lifts his bowler.]
- `C5-S02-MLU-02` **Man Lucie** — **Bonjou, le Parisien ! Vous avez chaud, hein ?**  
  *Hello, Parisian! You're hot, eh?*  [Laughing at his coat.]
- `C5-S02-ISI-02` **Isidore Ménard** — **Non. … Un peu.**  
  *No. … A little.*
- `C5-S02-MLU-03` **Man Lucie** — **Je couds les capes des diables. Et les robes. Regardez : la robe de mariée de Monsieur Larcher !**  
  *I sew the devils' capes. And the dresses. Look: Monsieur Larcher's wedding dress!*  [Shows a huge white wedding dress with a veil, hanging at the back of her stall.]  
  ↳ *Pardon ?* → **Je couds les capes… les robes… Et voilà : la robe de Monsieur Larcher !**
- `C5-S02-ISI-03` **Isidore Ménard** — **Une robe de mariée ? Pour Monsieur Larcher ?**  
  *A wedding dress? For Monsieur Larcher?*
- `C5-S02-MLU-04` **Man Lucie** — **Pour lundi ! Lundi, les messieurs portent une robe de mariée. C'est le carnaval !**  
  *For Monday! On Monday the gentlemen wear a wedding dress. It's carnival!*
- `C5-S02-MLU-05` **Man Lucie** — **Et Monsieur Larcher veut une grande poche. Il dit : « C'est pour mon mouchoir ! »**  
  *And Monsieur Larcher wants a big pocket. He says: 'It's for my handkerchief!'*  [Shrugs, amused.]  🌱 The big pocket in the wedding dress.
- `C5-S02-ISI-04` **Isidore Ménard** — **Une mariée avec une poche… Très moderne.**  
  *A bride with a pocket… Very modern.*
- ❓ `C5-S02-Q01` **Isidore Ménard** — **La robe de mariée, c'est pour qui ?**  
  *Who is the wedding dress for?*  
  options: ✅ Monsieur Larcher · Isidore Ménard · Rosette
  - if wrong: `C5-S02-ISI-W01` **Isidore Ménard** — **Non… Écoutez : « la robe de mariée de Monsieur Larcher ».**  
  *No… Listen: 'Monsieur Larcher's wedding dress'.*
- ⚙️ *scene change: {"who": ["MLU", "ROS", "SIM", "ISI"]}*
- `C5-S02-SIM-01` **Siméon** — **Man Lucie ! Mon masque, il est prêt ?**  
  *Man Lucie! My mask, is it ready?*  [A lean young man in a straw hat, white shirt and black waistcoat, a clarinet under his arm.]
- `C5-S02-SIM-02` **Siméon** — **Bonjour, monsieur. Je suis Siméon. Je joue de la clarinette.**  
  *Hello, sir. I'm Siméon. I play the clarinet.*  [Plays three quick notes of a biguine.]
- `C5-S02-MLU-06` **Man Lucie** — **Voilà ton masque, Siméon. Avec des miroirs !**  
  *Here's your mask, Siméon. With mirrors!*  [Holds up a big red devil mask with cow horns, studded with little round mirrors.]
- ⚙️ *scene change: {"masque": 7}*
- `C5-S02-ROS-03` **Rosette** — **On compte les miroirs ! Un, deux, trois, quatre, cinq, six, sept !**  
  *Let's count the mirrors! One, two, three, four, five, six, seven!*  🌱 Siméon's mask has seven mirrors.
- ❓ `C5-S02-Q02` **Isidore Ménard** — **Combien de miroirs ?**  
  *How many mirrors?*  
  options: 6️⃣ six · ✅ 7️⃣ sept · 8️⃣ huit
  - if wrong: `C5-S02-ISI-W02` **Isidore Ménard** — **Non… Comptez : un, deux, trois…**  
  *No… Count: one, two, three…*
- `C5-S02-MLU-07` **Man Lucie** — **Sept miroirs. Ce masque est unique !**  
  *Seven mirrors. This mask is unique!*  🌱 The seven-mirror mask is the only one.
- ⚙️ *scene change: {"masque": 0}*
- `C5-S02-SIM-03` **Siméon** — **Mais avec le masque, je ne peux pas jouer. Le masque est trop grand !**  
  *But with the mask on, I can't play. The mask is too big!*  [Tries: the clarinet bumps into the mask's chin. Everyone laughs.]  
  ↳ *Pardon ?* → **Avec le masque… pas de clarinette !**
- `C5-S02-ROS-04` **Rosette** — **Moi, je porte ton masque ! Mardi soir ! S'il te plaît, Siméon !**  
  *I'll wear your mask! On Tuesday evening! Please, Siméon!*  [Jumping.]
- `C5-S02-SIM-04` **Siméon** — **D'accord, Rosette. Mardi soir, tu portes mon masque.**  
  *All right, Rosette. On Tuesday evening, you wear my mask.*  🌱 Rosette will wear Siméon's mask on Tuesday.
- ❓ `C5-S02-Q03` **Isidore Ménard** — **Mardi soir, qui porte le masque de Siméon ?**  
  *On Tuesday evening, who wears Siméon's mask?*  
  options: ✅ Rosette · Siméon · Man Lucie
  - if wrong: `C5-S02-ISI-W03` **Isidore Ménard** — **Non… Écoutez : « Rosette, tu portes mon masque. »**  
  *No… Listen: 'Rosette, you wear my mask.'*
- `C5-S02-SIM-05` **Siméon** — **Mardi soir, mon orchestre joue pour le comité. Sous la fenêtre de Monsieur Larcher.**  
  *On Tuesday evening my band plays for the committee. Under Monsieur Larcher's window.*
- `C5-S02-SIM-06` **Siméon** — **L'année dernière, Monsieur Larcher ne paie pas. Il dit : « Demain ! Demain ! »**  
  *Last year Monsieur Larcher doesn't pay. He says: 'Tomorrow! Tomorrow!'*  [Light, but bitter underneath.]  🌱 Larcher does not pay the musicians.  
  ↳ *Pardon ?* → **L'année dernière… pas d'argent. « Demain ! »**
- `C5-S02-ROS-05` **Rosette** — **Demain, c'est lundi !**  
  *Tomorrow is Monday!*  [Laughing, she hasn't understood.]
- `C5-S02-MLU-08` **Man Lucie** — **Rosette ! Chut !**  
  *Rosette! Hush!*

## C5-S03 · Dimanche · Le bureau — 17h00

> Setting: `bureau5` · present: Monsieur Larcher, Rosette, Isidore Ménard

- `C5-S03-LAR-01` **Monsieur Larcher** — **Voilà mon bureau. Le bureau du comité. En bas, c'est mon magasin de rhum.**  
  *Here's my office. The committee office. Downstairs is my rum warehouse.*  [An upstairs office: ledgers, a ceiling fan, an iron strongbox, a tall window with a balcony over the street.]
- `C5-S03-ISI-01` **Isidore Ménard** — **Du rhum… Ça sent bon !**  
  *Rum… It smells good!*  [Sniffs.]
- `C5-S03-LAR-02` **Monsieur Larcher** — **Et voilà le prix du carnaval : la bourse !**  
  *And here's the carnival prize: the purse!*  [Takes a little gold-embroidered purse from his desk.]
- ⚙️ *scene change: {"bourse": true}*
- `C5-S03-ROS-01` **Rosette** — **Un petit sac doré ! Il est beau !**  
  *A little golden bag! It's beautiful!*
- `C5-S03-LAR-03` **Monsieur Larcher** — **Mille francs. Dans le coffre !**  
  *A thousand francs. Into the strongbox!*  [Puts the purse in the strongbox and locks it.]  🌱 Sunday: the purse is in the strongbox.
- ⚙️ *scene change: {"bourse": false}*
- `C5-S03-LAR-04` **Monsieur Larcher** — **Et la clé… sur ma montre. Toujours !**  
  *And the key… on my watch. Always!*  [The small key hangs on his gold watch chain.]
- `C5-S03-ISI-02` **Isidore Ménard** — **Toujours ?**  
  *Always?*  [One eyebrow up.]
- `C5-S03-LAR-05` **Monsieur Larcher** — **Toujours ! Ma montre en or et ma clé. Toujours sur moi.**  
  *Always! My gold watch and my key. Always on me.*  🌱 The only key hangs on Larcher's gold watch.
- ❓ `C5-S03-Q01` **Isidore Ménard** — **Où est la clé du coffre ?**  
  *Where is the strongbox key?*  
  options: ✅ ⌚ sur la montre · 🧰 dans le coffre · 🪑 sur la table
  - if wrong: `C5-S03-ISI-W01` **Isidore Ménard** — **Non… Regardez : la montre de Monsieur Larcher.**  
  *No… Look: Monsieur Larcher's watch.*
- `C5-S03-LAR-06` **Monsieur Larcher** — **Et regardez la fenêtre ! Mardi soir, le défilé passe ici. Sous ma fenêtre !**  
  *And look at the window! On Tuesday evening the parade goes by here. Under my window!*  [Opens the tall shutters onto the street.]
- `C5-S03-ROS-02` **Rosette** — **Les diables rouges ! Et Siméon, avec son masque ! Sept miroirs !**  
  *The red devils! And Siméon, with his mask! Seven mirrors!*  🌱 Larcher hears about the seven mirrors.
- `C5-S03-ISI-03` **Isidore Ménard** — **Et le rhum, Monsieur Larcher ? Ça marche ?**  
  *And the rum, Monsieur Larcher? Is business good?*  [Polite small talk.]
- `C5-S03-LAR-07` **Monsieur Larcher** — **Le rhum ? Très bien ! Très, très bien ! Et le carnaval, c'est le carnaval !**  
  *The rum? Very good! Very, very good! And carnival is carnival!*  [Beaming.]  🌱 Larcher says the rum trade is doing very well (Alcide will say the opposite).
- `C5-S03-ROS-03` **Rosette** — **Et lundi, Monsieur Larcher, vous êtes la mariée !**  
  *And on Monday, Monsieur Larcher, you're the bride!*  [Giggling.]
- `C5-S03-LAR-08` **Monsieur Larcher** — **Oui ! La plus belle mariée de Fort-de-France ! Ha ha !**  
  *Yes! The most beautiful bride in Fort-de-France! Ha ha!*
- ❓ `C5-S03-Q02` **Isidore Ménard** — **Lundi, Monsieur Larcher porte quoi ?**  
  *On Monday, what does Monsieur Larcher wear?*  
  options: ✅ 👰 une robe de mariée · 😈 une cape rouge · 🧥 un manteau gris
  - if wrong: `C5-S03-ISI-W02` **Isidore Ménard** — **Non… Lundi, c'est les mariages !**  
  *No… Monday is the weddings!*

## C5-S04 · Lundi · Les mariages — 10h00

> Setting: `rue5` · present: Isidore Ménard, Rosette, Monsieur Larcher, Siméon, Man Lucie

- `C5-S04-ROS-01` **Rosette** — **Lundi : les mariages ! Regardez, inspecteur !**  
  *Monday: the weddings! Look, Inspector!*  [The street is full of men in white wedding dresses and veils, arm in arm with women dressed as grooms.]
- `C5-S04-ISI-01` **Isidore Ménard** — **Des messieurs… en robe de mariée ?**  
  *Gentlemen… in wedding dresses?*  [Both eyebrows up.]
- `C5-S04-ROS-02` **Rosette** — **Oui ! Les messieurs sont les mariées. C'est drôle !**  
  *Yes! The gentlemen are the brides. It's funny!*
- `C5-S04-LAR-01` **Monsieur Larcher** — **Bonjour, monsieur le juge ! Je suis la mariée du comité !**  
  *Hello, Mister Judge! I'm the committee's bride!*  [Twirls in the white dress Man Lucie made, veil and all; his gold watch chain still shines across the lace.]
- `C5-S04-ISI-02` **Isidore Ménard** — **Monsieur Larcher… Une mariée avec une montre en or ?**  
  *Monsieur Larcher… A bride with a gold watch?*  🌱 The bride wears a gold watch.
- `C5-S04-LAR-02` **Monsieur Larcher** — **Une mariée moderne ! Et ma clé est toujours sur ma montre. Ha ha !**  
  *A modern bride! And my key is always on my watch. Ha ha!*
- `C5-S04-MLU-01` **Man Lucie** — **Regardez ! Le monsieur en gris ! Quel costume !**  
  *Look! The gentleman in grey! What a costume!*  [Points at the inspector. The crowd turns.]
- `C5-S04-SIM-01` **Siméon** — **Lundi, le plus beau costume : le Parisien !**  
  *Monday's best costume: the Parisian!*  [Plays a fanfare on his clarinet. The crowd applauds.]
- `C5-S04-ISI-03` **Isidore Ménard** — **Ce n'est pas un costume. C'est mon manteau.**  
  *It isn't a costume. It's my coat.*  [Offended… then he bows a little, all the same.]
- ❓ `C5-S04-Q01` **Isidore Ménard** — **Le manteau gris de l'inspecteur… c'est un costume ?**  
  *The inspector's grey coat… is it a costume?*  
  options: 🎭 Oui, c'est un costume. · ✅ 🧥 Non, c'est son manteau.
  - if wrong: `C5-S04-ISI-W01` **Isidore Ménard** — **Non ! C'est mon manteau. Toujours !**  
  *No! It's my coat. Always!*
- `C5-S04-ROS-03` **Rosette** — **Inspecteur, je joue à cache-cache ! Je me cache… dans l'escalier du magasin !**  
  *Inspector, I'm playing hide-and-seek! I'm hiding… on the warehouse stairs!*  [Runs off through the open door of the rum warehouse.]  🌱 Rosette hides on the warehouse stairs.
- ⚙️ *scene change: {"who": ["ISI", "LAR", "SIM", "MLU"]}*
- `C5-S04-LAR-03` **Monsieur Larcher** — **Ouf ! La mariée a chaud… Un verre d'eau !**  
  *Phew! The bride is hot… A glass of water!*  [Fans himself with his veil and goes into the warehouse.]  🌱 The bride goes into the warehouse.
- ⚙️ *scene change: {"who": ["ISI", "SIM", "MLU"]}*
- `C5-S04-SIM-02` **Siméon** — **Musique ! Inspecteur, vous dansez ?**  
  *Music! Inspector, will you dance?*  [Strikes up a biguine.]
- `C5-S04-ISI-04` **Isidore Ménard** — **Moi ? Danser ? Non. … Bon. Un peu.**  
  *Me? Dance? No. … All right. A little.*  [Dances a few very stiff steps, coat buttoned, bowler on.]
- `C5-S04-MLU-02` **Man Lucie** — **Bravo, le Parisien ! Encore !**  
  *Bravo, Parisian! More!*  [Clapping, laughing.]
- ⚙️ *scene change: {"who": ["ISI", "SIM", "MLU", "LAR"]}*
- `C5-S04-LAR-04` **Monsieur Larcher** — **Me voilà ! Ça va mieux !**  
  *Here I am! That's better!*  [Back from the warehouse, cheerful.]
- ⚙️ *scene change: {"who": ["ISI", "SIM", "MLU", "LAR", "ROS"]}*
- `C5-S04-ROS-04` **Rosette** — **Personne ne me trouve ! Je gagne !**  
  *Nobody finds me! I win!*  [Comes back, delighted.]
- ❓ `C5-S04-Q02` **Isidore Ménard** — **Aujourd'hui, tout est blanc : les mariées ! C'est quel jour ?**  
  *Today everything is white: the brides! Which day is it?*  
  options: ✅ 👰 lundi · 😈 mardi · 🖤 mercredi
  - if wrong: `C5-S04-ISI-W02` **Isidore Ménard** — **Non… Écoutez la chanson : « Lundi : les mariages ! »**  
  *No… Listen to the song: 'Monday: the weddings!'*
- `C5-S04-ISI-05` **Isidore Ménard** — **Lundi. Le jour blanc.**  
  *Monday. The white day.*

## C5-S05 · Mardi · Les diables rouges — 21h00

> Setting: `rue5` · present: Isidore Ménard, Man Lucie, Siméon, Rosette

- `C5-S05-ISI-01` **Isidore Ménard** — **Mardi soir. Mardi gras ! Rouge, rouge, rouge !**  
  *Tuesday evening. Mardi gras! Red, red, red!*  [The street is a river of red devils with horned masks; drums, a conch, torches.]
- `C5-S05-ROS-01` **Rosette** — **Inspecteur ! C'est moi, Rosette ! Avec le masque de Siméon !**  
  *Inspector! It's me, Rosette! With Siméon's mask!*  [The big horned mask sits on top of her head; it's almost as big as she is.]
- `C5-S05-SIM-01` **Siméon** — **Avec le masque, je ne peux pas jouer. Alors ce soir, Rosette porte mon masque !**  
  *With the mask on I can't play. So tonight Rosette wears my mask!*  [On the band cart, in a red devil suit, no mask, clarinet in hand.]
- `C5-S05-MLU-01` **Man Lucie** — **Des capes ! Des capes rouges ! Pas chères !**  
  *Capes! Red capes! Cheap!*  [Selling at her little table in front of the rum warehouse.]
- 👁 `C5-S05-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The parade: every mask has its own number of mirrors; Rosette wears the seven; a devil in black-and-white shoes dances under the window.
- ❓ `C5-S05-Q01` **Isidore Ménard** — **Le masque sur la tête de Rosette : combien de miroirs ?**  
  *The mask on Rosette's head: how many mirrors?*  
  options: 5️⃣ cinq · ✅ 7️⃣ sept · 🔟 douze
  - if wrong: `C5-S05-ISI-W01` **Isidore Ménard** — **Non… Comptez les miroirs : un, deux, trois…**  
  *No… Count the mirrors: one, two, three…*
- `C5-S05-ISI-02` **Isidore Ménard** — **Sept miroirs. Le masque de Siméon.**  
  *Seven mirrors. Siméon's mask.*
- `C5-S05-ISI-03` **Isidore Ménard** — **Tous les diables sont rouges. Mais ce diable… il a des chaussures noires et blanches. Et trois miroirs.**  
  *All the devils are red. But this devil… he has black-and-white shoes. And three mirrors.*  [One eyebrow up: a devil dancing wildly right under Larcher's window wears two-tone dandy shoes.]  
  ↳ *Pardon ?* → **Les diables : rouges. Mais ces chaussures : noires et blanches !**
- `C5-S05-ROS-02` **Rosette** — **Il danse bien, ce diable !**  
  *He dances well, that devil!*
- ❓ `C5-S05-Q02` **Isidore Ménard** — **Le diable sous la fenêtre a des chaussures de quelle couleur ?**  
  *The devil under the window has shoes of which colour?*  
  options: 🔴 rouges · ✅ 🖤 noires et blanches · 🟡 jaunes
  - if wrong: `C5-S05-ISI-W02` **Isidore Ménard** — **Non… Regardez ses chaussures !**  
  *No… Look at his shoes!*
- ⚙️ *scene change: {"time": "21h30"}*
- `C5-S05-SIM-02` **Siméon** — **Neuf heures et demie ! Encore une biguine !**  
  *Half past nine! One more biguine!*  [The band strikes up again.]
- `C5-S05-LAR-01` **Monsieur Larcher** — **Au voleur ! Au voleur !**  
  *Stop, thief! Stop, thief!*  [A shout from the office window above the warehouse. Larcher is not in the picture.]
- `C5-S05-ISI-04` **Isidore Ménard** — **La fenêtre de Monsieur Larcher !**  
  *Monsieur Larcher's window!*  [Already running for the stairs.]

## C5-S06 · Mardi · Au voleur ! — 21h35

> Setting: `bureau5` · present: Monsieur Larcher, Isidore Ménard, Siméon, Rosette, Man Lucie

- `C5-S06-LAR-01` **Monsieur Larcher** — **La bourse ! La bourse du carnaval ! Elle n'est plus là !**  
  *The purse! The carnival purse! It's gone!*  [Points at the open, empty strongbox. The white wedding dress hangs on the wall behind him.]
- `C5-S06-LAR-02` **Monsieur Larcher** — **Un diable rouge entre. Il prend la bourse. Et il saute par la fenêtre !**  
  *A red devil comes in. He takes the purse. And he jumps out of the window!*  
  ↳ *Pardon ?* → **Un diable… la bourse… la fenêtre !**
- `C5-S06-ISI-01` **Isidore Ménard** — **Monsieur Larcher. Ce soir, la bourse est dans le coffre ?**  
  *Monsieur Larcher. This evening, the purse is in the strongbox?*
- `C5-S06-LAR-03` **Monsieur Larcher** — **Oui ! À neuf heures et demie, je regarde la bourse. Elle est là, dans le coffre !**  
  *Yes! At half past nine I look at the purse. It's there, in the strongbox!*
- `C5-S06-ISI-02` **Isidore Ménard** — **Un diable rouge… un mardi gras… dans une rue pleine de diables rouges.**  
  *A red devil… on Mardi gras… in a street full of red devils.*  [At the window, looking down at hundreds of red devils dancing. Weary.]
- `C5-S06-LAR-04` **Monsieur Larcher** — **Un grand diable ! Avec sept miroirs ! Le masque de Siméon !**  
  *A tall devil! With seven mirrors! Siméon's mask!*  [Points at Siméon.]
- `C5-S06-SIM-01` **Siméon** — **Moi ? Je joue de la clarinette ! Toute la soirée !**  
  *Me? I'm playing the clarinet! All evening!*
- `C5-S06-MLU-01` **Man Lucie** — **Siméon n'est pas un voleur, Larcher !**  
  *Siméon is not a thief, Larcher!*  [Arms crossed.]
- ❓ `C5-S06-Q01` **Isidore Ménard** — **Monsieur Larcher dit : le diable a combien de miroirs ?**  
  *Monsieur Larcher says: the devil has how many mirrors?*  
  options: 3️⃣ trois · ✅ 7️⃣ sept · 🔟 douze
  - if wrong: `C5-S06-ISI-W01` **Isidore Ménard** — **Non… Écoutez : « Avec sept miroirs ! »**  
  *No… Listen: 'With seven mirrors!'*
- `C5-S06-LAR-05` **Monsieur Larcher** — **Inspecteur ! Vous êtes le juge. Trouvez la bourse ! Demain soir, Vaval brûle. Et demain soir, on donne le prix !**  
  *Inspector! You're the judge. Find the purse! Tomorrow evening Vaval burns. And tomorrow evening we give the prize!*  
  ↳ *Pardon ?* → **Trouvez la bourse ! Demain soir : Vaval… et le prix !**
- `C5-S06-ISI-03` **Isidore Ménard** — **Demain, c'est mercredi. Bon. Je cherche.**  
  *Tomorrow is Wednesday. Right. I'll look.*
- ❓ `C5-S06-Q02` **Isidore Ménard** — **On donne le prix quand ?**  
  *When do we give the prize?*  
  options: ✅ 🔥 mercredi soir · 😈 mardi soir · 👰 lundi matin
  - if wrong: `C5-S06-ISI-W02` **Isidore Ménard** — **Non… « Demain soir. » Et demain, c'est mercredi !**  
  *No… 'Tomorrow evening.' And tomorrow is Wednesday!*

## C5-S07 · Mercredi · Noir et blanc — 8h00

> Setting: `port5` · present: Isidore Ménard, Rosette, Monsieur Larcher

- `C5-S07-ROS-01` **Rosette** — **Mercredi : noir et blanc ! Regardez ma robe, inspecteur !**  
  *Wednesday: black and white! Look at my dress, Inspector!*  [Rosette twirls in a black-and-white dress.]
- `C5-S07-ISI-01` **Isidore Ménard** — **Noir et blanc… Et moi, en gris. Comme toujours.**  
  *Black and white… And me, in grey. As always.*
- `C5-S07-LAR-01` **Monsieur Larcher** — **Inspecteur ! Mon neveu arrive ! Alcide !**  
  *Inspector! My nephew is arriving! Alcide!*  [Waving towards the quay.]
- ⚙️ *scene change: {"who": ["ISI", "ROS", "LAR", "ALC"]}*
- `C5-S07-ALC-01` **Alcide** — **Mon oncle ! Bonjour ! J'arrive de la Guadeloupe !**  
  *Uncle! Hello! I've arrived from Guadeloupe!*  [A young dandy in a white suit and boater strolls up from the quay, all smiles.]
- `C5-S07-ALC-02` **Alcide** — **J'arrive ce matin. Mercredi matin, par la goélette !**  
  *I arrived this morning. Wednesday morning, on the schooner!*  🌱 Alcide says he arrived on Wednesday.
- `C5-S07-ISI-02` **Isidore Ménard** — **Bonjour, monsieur. Belles chaussures !**  
  *Good morning, sir. Nice shoes!*  [Looks down at his black-and-white two-tone shoes.]
- `C5-S07-ALC-03` **Alcide** — **Merci ! Noir et blanc. Pour mercredi !**  
  *Thank you! Black and white. For Wednesday!*
- `C5-S07-LAR-02` **Monsieur Larcher** — **Alcide, c'est une catastrophe ! Hier soir, un diable rouge prend la bourse du carnaval !**  
  *Alcide, a disaster! Last night a red devil took the carnival purse!*
- `C5-S07-ALC-04` **Alcide** — **Un diable rouge ? Hier soir ? … Ah bon.**  
  *A red devil? Last night? … Really.*  [Suddenly uneasy.]
- `C5-S07-ISI-03` **Isidore Ménard** — **Ce soir, à six heures, Vaval brûle. Et je donne le prix. Mais la bourse… où est la bourse ?**  
  *This evening at six Vaval burns. And I give the prize. But the purse… where is the purse?*
- ❓ `C5-S07-Q01` **Isidore Ménard** — **Aujourd'hui, c'est quel jour ?**  
  *Which day is it today?*  
  options: 👰 lundi · 😈 mardi · ✅ 🖤 mercredi
  - if wrong: `C5-S07-ISI-W01` **Isidore Ménard** — **Non… Regardez : noir et blanc !**  
  *No… Look: black and white!*
- `C5-S07-ROS-02` **Rosette** — **Au travail, inspecteur !**  
  *To work, Inspector!*  [Pulls him by the sleeve again.]

---

## L'enquête (investigation hub)

`C5-HUB-ISI-01` **Isidore Ménard** — **Mercredi matin. Ce soir, Vaval brûle. Posez des questions. Regardez bien. Et le carnet… pensez !**  
  *Wednesday morning. Tonight Vaval burns. Ask questions. Look carefully. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Mardi soir, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 👀 Vous voyez qui ? |
|---|---|---|---|
| **Monsieur Larcher** | **Ici. Dans mon bureau.**<br>*Here. In my office.* | **Je regarde la bourse, dans le coffre. Et un diable rouge entre ! Il prend la bourse. Il saute par la fenêtre !**<br>*I'm looking at the purse, in the strongbox. And a red devil comes in! He takes the purse. He jumps out of the window!* 📌`LAR_HISTOIRE` | **Un grand diable rouge. Avec sept miroirs. Le masque de Siméon !**<br>*A tall red devil. With seven mirrors. Siméon's mask!* 📌`LAR_SEPT` |
| **Siméon** | **Sur le char de l'orchestre. Sous la fenêtre.**<br>*On the band's float. Under the window.* | **Je joue de la clarinette. Toute la soirée. Sans masque.**<br>*I'm playing the clarinet. All evening. Without a mask.* 📌`SIM_JOUE` | **Rosette, avec mon masque. Et un diable qui danse. Il danse bien !**<br>*Rosette, with my mask. And a devil dancing. He dances well!* |
| **Man Lucie** | **Dans la rue. Devant le magasin de rhum.**<br>*In the street. In front of the rum warehouse.* | **Je vends mes capes. Et je regarde la fenêtre de Larcher. Il ne paie pas mes capes !**<br>*I'm selling my capes. And I'm watching Larcher's window. He doesn't pay for my capes!* | **Larcher, à la fenêtre. Il crie : « Au voleur ! » Mais un diable qui saute ? Non. Personne ne saute. Et rien ne tombe.**<br>*Larcher, at the window. He shouts: 'Stop, thief!' But a devil jumping? No. Nobody jumps. And nothing falls.* 📌`MLU_FENETRE` |
| **Rosette** | **Sur le char ! Avec Siméon !**<br>*On the float! With Siméon!* | **Je porte le masque de Siméon ! Toute la soirée. Il est lourd !**<br>*I'm wearing Siméon's mask! All evening. It's heavy!* 📌`ROS_MASQUE` | **Siméon. Il joue, il joue, il joue !**<br>*Siméon. He plays, and plays, and plays!* |
| **Alcide** | **Mardi soir ? Sur la goélette. En mer.**<br>*Tuesday evening? On the schooner. At sea.* | **Je dors. J'arrive mercredi matin !**<br>*I'm asleep. I arrive on Wednesday morning!* 📌`ALC_MERCREDI` | **Personne. La mer… la nuit…**<br>*Nobody. The sea… the night…* |

### Objects (close-ups)

- **le coffre** — `C5-HUB-OBJ-COFFRE` **Isidore Ménard** — **Le coffre est ouvert. Il est vide. Dimanche, la bourse dorée est ici.**  
  *The strongbox is open. It's empty. On Sunday the golden purse is here.* 📌`BOURSE_VIDE`
  - ↻ back: `C5-HUB-OBJ-SERRURE` **Isidore Ménard** — **Le coffre n'est pas cassé. On ouvre ce coffre avec la clé.**  
  *The strongbox isn't broken. You open this strongbox with the key.* 📌`SERRURE_OK`
- **la montre** — `C5-HUB-OBJ-MONTRE` **Isidore Ménard** — **La montre de Monsieur Larcher. En or. Et sur la chaîne… la clé du coffre.**  
  *Monsieur Larcher's watch. Gold. And on the chain… the strongbox key.* 📌`CLE_MONTRE`
- **la fenêtre** — `C5-HUB-OBJ-FENETRE` **Isidore Ménard** — **La fenêtre. C'est haut : quatre mètres ! En bas, la rue.**  
  *The window. It's high up: four metres! Below, the street.* 📌`FENETRE_HAUTE`
- **la robe de mariée** — `C5-HUB-OBJ-ROBE` **Isidore Ménard** — **La robe de mariée de Monsieur Larcher. La grande poche… elle est cousue. Mal cousue ! Et elle est lourde.**  
  *Monsieur Larcher's wedding dress. The big pocket… it's sewn shut. Badly sewn! And it's heavy.* 📌`ROBE_POCHE`
- **le masque** — `C5-HUB-OBJ-MASQUE` **Isidore Ménard** — **Le masque de Siméon. On compte : un, deux, trois, quatre, cinq, six, sept. Sept miroirs.**  
  *Siméon's mask. Let's count: one, two, three, four, five, six, seven. Seven mirrors.* 📌`MASQUE_SEPT`
- **le tableau du port** — `C5-HUB-OBJ-TABLEAU` **Isidore Ménard** — **Le tableau du port. Lundi : la goélette de la Guadeloupe. Mercredi : rien. Pas de bateau !**  
  *The harbour board. Monday: the schooner from Guadeloupe. Wednesday: nothing. No boat!* 📌`TABLEAU_PORT`
- **le programme** — `C5-HUB-OBJ-PROG` **Isidore Ménard** — **Le programme du carnaval. Dimanche : toutes les couleurs. Lundi : blanc. Mardi : rouge. Mercredi : noir et blanc.**  
  *The carnival programme. Sunday: all the colours. Monday: white. Tuesday: red. Wednesday: black and white.* 📌`PROGRAMME_JOURS`

### Montrer (show an object to someone)

- `BOURSE_VIDE:ROS` → **Le petit sac doré ? Je le vois le jour des mariages ! Une mariée, dans l'escalier, avec le sac doré. Et une montre en or !** — *The little golden bag? I see it on the day of the weddings! A bride, on the stairs, with the golden bag. And a gold watch!* 📌`ROS_MARIEE`
- `BOURSE_VIDE:LAR` → **Ma pauvre bourse ! Ce diable… ce diable rouge !** — *My poor purse! That devil… that red devil!*
- `BOURSE_VIDE:SIM` → **Je ne touche pas l'argent du comité. Jamais.** — *I don't touch the committee's money. Never.*
- `BOURSE_VIDE:MLU` → **Mille francs… pour le carnaval. Et le coffre est vide. Pauvre carnaval !** — *A thousand francs… for the carnival. And the strongbox is empty. Poor carnival!*
- `BOURSE_VIDE:ALC` → **Mille francs ? Mon oncle n'a pas d'argent. Personne n'achète son rhum. Et jeudi… la banque !** — *A thousand francs? My uncle has no money. Nobody buys his rum. And on Thursday… the bank!* 📌`ALC_ONCLE`
- `CLE_MONTRE:LAR` → **Ma clé est toujours sur ma montre. Toujours ! … Euh… Le diable est très fort.** — *My key is always on my watch. Always! … Er… The devil is very clever.*
- `CLE_MONTRE:ROS` → **La montre en or ! La mariée a une montre en or !** — *The gold watch! The bride has a gold watch!* 📌`ROS_MARIEE`
- `CLE_MONTRE:SIM` → **Une montre en or… et il ne paie pas les musiciens. L'année dernière : « Demain, demain ! »** — *A gold watch… and he doesn't pay the musicians. Last year: 'Tomorrow, tomorrow!'* 📌`SIM_ARGENT`
- `CLE_MONTRE:MLU` → **Larcher et sa montre ! Toujours sur lui. Même en robe de mariée !** — *Larcher and his watch! Always on him. Even in a wedding dress!*
- `CLE_MONTRE:ALC` → **La montre de mon oncle. Il l'aime beaucoup.** — *My uncle's watch. He loves it very much.*
- `ROBE_POCHE:MLU` → **Ma robe ! Dimanche, au marché, la poche est ouverte. Aujourd'hui, elle est cousue. Et mal cousue ! Ce n'est pas moi !** — *My dress! On Sunday, at the market, the pocket is open. Today it's sewn shut. And badly sewn! That's not me!* 📌`MLU_POCHE`
- `ROBE_POCHE:LAR` → **Ma robe de lundi ? Lundi, c'est fini. Laissez cette robe !** — *My Monday dress? Monday is over. Leave that dress alone!*
- `ROBE_POCHE:ROS` → **La robe de la mariée ! Lundi, elle est belle !** — *The bride's dress! On Monday it's beautiful!*
- `ROBE_POCHE:SIM` → **Monsieur Larcher en mariée… Ha ! Tout Fort-de-France rit.** — *Monsieur Larcher as a bride… Ha! All Fort-de-France laughs.*
- `ROBE_POCHE:ALC` → **Mon oncle… en robe de mariée ?!** — *My uncle… in a wedding dress?!*
- `MASQUE_SEPT:ROS` → **Le masque de Siméon ! Mardi soir, il est sur ma tête. Toute la soirée !** — *Siméon's mask! On Tuesday evening it's on my head. All evening!* 📌`ROS_MASQUE`
- `MASQUE_SEPT:SIM` → **Mon masque. Avec le masque, je ne peux pas jouer. Mardi soir, Rosette le porte.** — *My mask. With the mask on I can't play. On Tuesday evening Rosette wears it.* 📌`ROS_MASQUE`
- `MASQUE_SEPT:LAR` → **Sept miroirs ! Voilà ! C'est le diable !** — *Seven mirrors! There! That's the devil!*
- `MASQUE_SEPT:MLU` → **Ce masque ? C'est mon travail ! Sept miroirs. Ce masque est unique.** — *This mask? It's my work! Seven mirrors. This mask is unique.*
- `MASQUE_SEPT:ALC` → **Mon masque a trois miroirs. … Euh… Je n'ai pas de masque !** — *My mask has three mirrors. … Er… I don't have a mask!*
- `TABLEAU_PORT:ALC` → **Bon… J'arrive lundi. Pas mercredi. Mon oncle déteste le carnaval, alors je dis : mercredi. Mardi soir, je suis un diable rouge ! Je danse sous sa fenêtre. Et personne ne saute. Personne !** — *All right… I arrived on Monday. Not Wednesday. My uncle hates the carnival, so I say: Wednesday. On Tuesday evening I'm a red devil! I'm dancing under his window. And nobody jumps. Nobody!* 📌`ALC_DIABLE`
- `TABLEAU_PORT:LAR` → **La goélette arrive lundi ? Mais Alcide arrive mercredi…** — *The schooner arrives on Monday? But Alcide arrives on Wednesday…*
- `TABLEAU_PORT:ROS` → **Lundi, la goélette ! Elle est blanche. Très belle !** — *Monday, the schooner! She's white. Very beautiful!*
- `TABLEAU_PORT:SIM` → **Le bateau du Havre part jeudi. Au revoir, le Parisien !** — *The boat to Le Havre leaves on Thursday. Goodbye, Parisian!*
- `TABLEAU_PORT:MLU` → **Lundi, la goélette apporte du tissu. Pour mes capes.** — *On Monday the schooner brings fabric. For my capes.*
- `FENETRE_HAUTE:SIM` → **Quatre mètres ? Un diable qui saute… il se casse les jambes !** — *Four metres? A devil who jumps… he breaks his legs!*
- `FENETRE_HAUTE:LAR` → **Il saute ! Comme un chat ! C'est un diable !** — *He jumps! Like a cat! He's a devil!*
- `FENETRE_HAUTE:ROS` → **C'est haut ! Moi, je ne saute pas !** — *It's high! I don't jump!*
- `FENETRE_HAUTE:MLU` → **Je regarde cette fenêtre toute la soirée. Personne ne saute.** — *I'm watching that window all evening. Nobody jumps.* 📌`MLU_FENETRE`
- `FENETRE_HAUTE:ALC` → **Une fenêtre… Je… je ne sais pas.** — *A window… I… I don't know.*
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `BOURSE_VIDE` 🧰 **Le coffre est vide. Dimanche, la bourse dorée est dans le coffre.** — *The strongbox is empty. On Sunday the golden purse is in the strongbox.*
- `SERRURE_OK` 🔒 **Le coffre n'est pas cassé. On ouvre le coffre avec la clé.** — *The strongbox isn't broken. You open it with the key.*
- `CLE_MONTRE` ⌚ **La clé du coffre est sur la montre en or de Monsieur Larcher.** — *The strongbox key is on Monsieur Larcher's gold watch.*
- `FENETRE_HAUTE` 🪟 **De la fenêtre à la rue : quatre mètres.** — *From the window to the street: four metres.*
- `ROBE_POCHE` 👰 **La robe de mariée de Monsieur Larcher : la poche est cousue. Mal cousue. Et elle est lourde.** — *Monsieur Larcher's wedding dress: the pocket is sewn shut. Badly sewn. And it's heavy.*
- `MASQUE_SEPT` 👹 **Le masque de Siméon : sept miroirs.** — *Siméon's mask: seven mirrors.*
- `TABLEAU_PORT` 🪧 **Le tableau du port : lundi, la goélette de la Guadeloupe. Mercredi, pas de bateau.** — *The harbour board: Monday, the schooner from Guadeloupe. Wednesday, no boat.*
- `PROGRAMME_JOURS` 📋 **Dimanche : toutes les couleurs. Lundi : blanc. Mardi : rouge. Mercredi : noir et blanc.** — *Sunday: all colours. Monday: white. Tuesday: red. Wednesday: black and white.*
- `LAR_HISTOIRE` 🥃 **Monsieur Larcher : « Mardi soir, je regarde la bourse. Un diable entre. Il saute par la fenêtre. »** — *Monsieur Larcher: 'On Tuesday evening I look at the purse. A devil comes in. He jumps out of the window.'*
- `LAR_SEPT` 😈 **Monsieur Larcher : « Le diable a sept miroirs. Le masque de Siméon ! »** — *Monsieur Larcher: 'The devil has seven mirrors. Siméon's mask!'*
- `SIM_JOUE` 🎷 **Siméon : « Mardi soir, je joue de la clarinette. Toute la soirée. Sans masque. »** — *Siméon: 'On Tuesday evening I play the clarinet. All evening. Without a mask.'*
- `ROS_MASQUE` 🎀 **Rosette : « Mardi soir, le masque de Siméon est sur ma tête. Toute la soirée. »** — *Rosette: 'On Tuesday evening Siméon's mask is on my head. All evening.'*
- `MLU_FENETRE` 🧵 **Man Lucie : « Je regarde la fenêtre. Personne ne saute. Rien ne tombe. »** — *Man Lucie: 'I'm watching the window. Nobody jumps. Nothing falls.'*
- `ALC_MERCREDI` ⛵ **Alcide : « J'arrive mercredi matin, par la goélette. »** — *Alcide: 'I arrive on Wednesday morning, on the schooner.'*
- `ALC_DIABLE` 👞 **Alcide : « J'arrive lundi. Mardi soir, je danse sous la fenêtre. Personne ne saute. »** — *Alcide: 'I arrived on Monday. On Tuesday evening I'm dancing under the window. Nobody jumps.'*
- `ROS_MARIEE` 👰 **Rosette : « Le jour des mariages, une mariée dans l'escalier, avec le sac doré. Et une montre en or. »** — *Rosette: 'On the day of the weddings, a bride on the stairs, with the golden bag. And a gold watch.'*
- `MLU_POCHE` ✂️ **Man Lucie : « Dimanche, au marché, la poche est ouverte. Je ne couds pas la poche. »** — *Man Lucie: 'On Sunday, at the market, the pocket is open. I don't sew the pocket shut.'*
- `SIM_ARGENT` 💸 **Siméon : « Monsieur Larcher ne paie pas les musiciens. »** — *Siméon: 'Monsieur Larcher doesn't pay the musicians.'*
- `ALC_ONCLE` 🏦 **Alcide : « Mon oncle n'a pas d'argent. Personne n'achète son rhum. Jeudi, la banque. »** — *Alcide: 'My uncle has no money. Nobody buys his rum. Thursday, the bank.'*

### Deductions (notebook)

**R1 · Les jours et les couleurs** — unlocks with: PROGRAMME_JOURS
- Les mariées en blanc, c'est **[lundi]**.  — options: lundi / mardi / mercredi
- Les diables rouges, c'est **[mardi]**.  — options: lundi / mardi / mercredi
- Aujourd'hui, tout est noir et blanc. Aujourd'hui, c'est **[mercredi]**.  — options: lundi / mardi / mercredi

**R2 · Le masque aux sept miroirs** — unlocks with: LAR_SEPT, MASQUE_SEPT, ROS_MASQUE, SIM_JOUE
- Monsieur Larcher dit : le diable a **[sept]** miroirs.  — options: sept / trois / douze
- Sept miroirs, c'est le masque de **[Siméon]**.  — options: Siméon / Alcide / Man Lucie
- Mardi soir, ce masque est sur la tête de **[Rosette]**.  — options: Rosette / Siméon / Monsieur Larcher
- Mardi soir, Siméon **[joue]** toute la soirée, sans masque.  — options: joue / danse / dort

**R3 · La fenêtre** — unlocks with: LAR_HISTOIRE, FENETRE_HAUTE, MLU_FENETRE, ALC_DIABLE
- Monsieur Larcher dit : le diable saute par la **[fenêtre]**.  — options: fenêtre / porte / poche
- De la fenêtre à la rue : **[quatre]** mètres.  — options: quatre / deux / sept
- Sous la fenêtre, le diable qui danse avec des chaussures noires et blanches, c'est **[Alcide]**.  — options: Alcide / Siméon / Rosette
- Alcide et Man Lucie regardent la fenêtre. Qui saute par la fenêtre ? **[Personne]** !  — options: Personne / Un diable / Siméon

**R4 · La goélette** — unlocks with: ALC_MERCREDI, TABLEAU_PORT, ALC_DIABLE
- Mercredi, au port, Alcide dit : j'arrive **[mercredi]** matin.  — options: lundi / mardi / mercredi
- Le tableau du port : la goélette de la Guadeloupe arrive **[lundi]**.  — options: lundi / mardi / mercredi
- Alors, mardi soir, Alcide est un diable **[rouge]**.  — options: rouge / blanc / gris

**R5 · La bourse dorée** — unlocks with: BOURSE_VIDE, SERRURE_OK, ROS_MARIEE, CLE_MONTRE, ROBE_POCHE, MLU_POCHE
- Dimanche, la bourse est dans le **[coffre]**.  — options: coffre / marché / port
- Le coffre n'est pas cassé. On ouvre le coffre avec la **[clé]**.  — options: clé / main / cape
- Rosette voit la bourse avec une mariée, le jour des mariages. C'est **[lundi]**.  — options: lundi / mardi / mercredi
- La mariée a une montre en or. La mariée, c'est **[Monsieur Larcher]**.  — options: Monsieur Larcher / Alcide / Siméon
- Dimanche, la poche est **[ouverte]**. Aujourd'hui, elle est cousue.  — options: ouverte / rouge / petite

**R6 · Le rhum** (bonus) — unlocks with: SIM_ARGENT, ALC_ONCLE
- L'année dernière, Monsieur Larcher ne **[paie]** pas les musiciens.  — options: paie / voit / aime
- Personne n'achète le **[rhum]** de Monsieur Larcher.  — options: rhum / masque / char
- Jeudi, Monsieur Larcher paie la **[banque]**.  — options: banque / goélette / cape

### La réunion

`C5-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien.**  
  *Ladies and gentlemen… Look carefully.*

`C5-REU-Q01` **Isidore Ménard** — **Qui prend la bourse ?**  
  *Who takes the purse?*  → answer: **Monsieur Larcher**

`C5-REU-Q02` **Isidore Ménard** — **Et maintenant, la bourse… elle est où ?**  
  *And now, the purse… where is it?*  → answer: **dans la robe de mariée**

`C5-REU-Q03` **Isidore Ménard** — **Et la bourse sort du coffre… quel jour ?**  
  *And the purse leaves the strongbox… on which day?*  → answer: **lundi**

`C5-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C5-F01 · Mercredi · La poche — 17h00

> Setting: `bureau5` · present: Monsieur Larcher, Alcide, Siméon, Man Lucie, Rosette, Isidore Ménard

- `C5-F01-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Les mots ne mentent pas. Et les couleurs non plus !**  
  *Ladies and gentlemen… Words don't lie. And neither do colours!*  [Slow, savouring it.]
- `C5-F01-ISI-02` **Isidore Ménard** — **Mardi soir, Monsieur Larcher dit : un diable entre, avec sept miroirs.**  
  *On Tuesday evening, Monsieur Larcher says: a devil comes in, with seven mirrors.*
- `C5-F01-ISI-03` **Isidore Ménard** — **Mais le masque aux sept miroirs est sur la tête de Rosette. Toute la soirée.**  
  *But the seven-mirror mask is on Rosette's head. All evening.*
- `C5-F01-ROS-01` **Rosette** — **C'est vrai ! Il est lourd !**  
  *That's true! It's heavy!*
- `C5-F01-ISI-04` **Isidore Ménard** — **Et sous la fenêtre, un diable danse. Avec des chaussures noires et blanches…**  
  *And under the window a devil is dancing. In black-and-white shoes…*  [Looks down at Alcide's shoes.]
- `C5-F01-ALC-01` **Alcide** — **…C'est moi. J'arrive lundi, pas mercredi. Mardi soir, je danse ! Mon oncle déteste le carnaval…**  
  *…It's me. I arrived on Monday, not Wednesday. On Tuesday evening I dance! My uncle hates the carnival…*  [Ashamed, then proud.]
- `C5-F01-ALC-02` **Alcide** — **Et personne ne saute par la fenêtre. Personne !**  
  *And nobody jumps out of the window. Nobody!*
- `C5-F01-MLU-01` **Man Lucie** — **Moi aussi, je regarde la fenêtre. Personne !**  
  *I'm watching the window too. Nobody!*
- `C5-F01-ISI-05` **Isidore Ménard** — **Alors, mardi soir, il n'y a pas de diable. Et la bourse n'est pas dans le coffre.**  
  *So on Tuesday evening there is no devil. And the purse is not in the strongbox.*
- `C5-F01-ISI-06` **Isidore Ménard** — **La bourse sort du coffre lundi. Le jour des mariages. Le jour blanc.**  
  *The purse leaves the strongbox on Monday. The day of the weddings. The white day.*
- `C5-F01-ROS-02` **Rosette** — **Lundi, je la vois ! Une mariée, dans l'escalier, avec le sac doré. Et une montre en or !**  
  *On Monday I see it! A bride, on the stairs, with the golden bag. And a gold watch!*
- `C5-F01-ISI-07` **Isidore Ménard** — **Une mariée avec une montre en or. Et sur la montre… la clé du coffre.**  
  *A bride with a gold watch. And on the watch… the strongbox key.*
- ⚙️ *scene change: {"pose": {"ROS": "noirblanc", "MLU": "noirblanc", "LAR": "honte"}}*
- `C5-F01-LAR-01` **Monsieur Larcher** — **… Oui. C'est moi.**  
  *… Yes. It's me.*  [A long silence. He sits down heavily. All the pomp has gone out of him.]
- `C5-F01-LAR-02` **Monsieur Larcher** — **Personne n'achète mon rhum. Jeudi, je paie la banque. Et je n'ai pas d'argent.**  
  *Nobody buys my rum. On Thursday I pay the bank. And I have no money.*  [Quietly.]  
  ↳ *Pardon ?* → **Pas d'argent… Et jeudi, la banque.**
- `C5-F01-LAR-03` **Monsieur Larcher** — **Un Larcher ne demande pas d'argent. Alors… je prends la bourse. Pardon. Pardon, Siméon.**  
  *A Larcher doesn't ask for money. So… I take the purse. I'm sorry. I'm sorry, Siméon.*
- `C5-F01-LAR-05` **Monsieur Larcher** — **Lundi, tout le monde est dans la rue. Personne au bureau. Et mardi, tout le monde est un diable rouge…**  
  *On Monday everyone is out in the street. Nobody in the office. And on Tuesday everyone is a red devil…*  [Quietly.]
- `C5-F01-ISI-08` **Isidore Ménard** — **Et la bourse est… dans la poche de la mariée.**  
  *And the purse is… in the bride's pocket.*  [Points at the white dress on the wall.]
- `C5-F01-MLU-02` **Man Lucie** — **Ma poche ! Cousue ! Mes ciseaux… Voilà !**  
  *My pocket! Sewn up! My scissors… There!*  [Snips the clumsy stitches. Something gold drops into her hand.]
- ⚙️ *scene change: {"bourse": true}*
- `C5-F01-ROS-03` **Rosette** — **Le petit sac doré !**  
  *The little golden bag!*
- `C5-F01-SIM-01` **Siméon** — **Monsieur Larcher… Ici, on demande. Et on aide.**  
  *Monsieur Larcher… Here, people ask. And people help.*  [Not angry. Tired, and kind.]
- `C5-F01-MLU-03` **Man Lucie** — **Le carnaval, c'est pour tout le monde. Même pour toi, Larcher.**  
  *Carnival is for everyone. Even for you, Larcher.*
- `C5-F01-ALC-03` **Alcide** — **Mon oncle, je vends ton rhum. À la Guadeloupe ! Je vends très bien !**  
  *Uncle, I'll sell your rum. In Guadeloupe! I sell very well!*
- `C5-F01-LAR-04` **Monsieur Larcher** — **Toi ? Tu danses… et tu vends ?**  
  *You? You dance… and you sell?*  [A tiny smile, at last.]
- `C5-F01-ROS-04` **Rosette** — **Il danse très bien !**  
  *He dances very well!*

## C5-F02 · Mercredi · Vaval — 18h00

> Setting: `savane5` · present: Isidore Ménard, Rosette, Siméon, Man Lucie, Monsieur Larcher, Alcide

- `C5-F02-ROS-01` **Rosette** — **Six heures ! Le soleil se couche ! Vaval brûle !**  
  *Six o'clock! The sun is setting! Vaval is burning!*  [On the Savane, the giant papier-mâché king goes up in flames against the sunset. The crowd is all in black and white.]
- `C5-F02-MLU-04` **Man Lucie** — **Vaval, pa kité nou !**  
  *Vaval, don't leave us! (Creole)*  [The whole crowd takes up the cry, laughing and wailing.]
- `C5-F02-ISI-01` **Isidore Ménard** — **Mesdames, messieurs ! Le prix du carnaval… mille francs…**  
  *Ladies and gentlemen! The carnival prize… a thousand francs…*  [Holding up the golden purse.]
- `C5-F02-ISI-02` **Isidore Ménard** — **… pour l'orchestre de Siméon ! Et pour les capes de Man Lucie !**  
  *… for Siméon's band! And for Man Lucie's capes!*
- `C5-F02-SIM-01` **Siméon** — **Pour nous ? Merci, monsieur le juge !**  
  *For us? Thank you, Mister Judge!*
- `C5-F02-MLU-01` **Man Lucie** — **Merci, le Parisien !**  
  *Thank you, Parisian!*
- `C5-F02-LAR-01` **Monsieur Larcher** — **Et ma robe de mariée… pour Vaval !**  
  *And my wedding dress… for Vaval!*  [Throws the white dress onto the fire. The crowd cheers.]
- `C5-F02-ISI-03` **Isidore Ménard** — **Au revoir, la mariée.**  
  *Goodbye, bride.*
- `C5-F02-ALC-01` **Alcide** — **Mon oncle ! On danse ?**  
  *Uncle! Shall we dance?*  [Holds out a hand to Larcher, who hesitates… then takes it.]
- `C5-F02-ROS-02` **Rosette** — **Inspecteur ! Mercredi : noir et blanc ! Et vous ? Gris !**  
  *Inspector! Wednesday: black and white! And you? Grey!*  [Hands on her hips.]
- `C5-F02-ISI-04` **Isidore Ménard** — **Un Parisien garde son manteau. Toujours. Mais un juge… non !**  
  *A Parisian keeps his coat on. Always. But a judge… no!*  [At last he takes off the grey coat: underneath, a white shirt and a black waistcoat, and his black bowler. Black and white!]
- ⚙️ *scene change: {"pose": {"ROS": "noirblanc", "MLU": "noirblanc", "ISI": "noirblanc"}}*
- `C5-F02-ROS-03` **Rosette** — **Noir et blanc ! Bravo, inspecteur !**  
  *Black and white! Well done, Inspector!*  [Claps.]
- `C5-F02-ISI-05` **Isidore Ménard** — **Mercredi : noir et blanc. Je suis prêt !**  
  *Wednesday: black and white. I'm ready!*  [Delighted with himself.]

## C5-F03 · Mercredi · La chanson — 18h30

> Setting: `fin5` · present: 

- `C5-F03-ROS-01` **Rosette** — **Dimanche : toutes les couleurs !**  
  *Sunday: all the colours!*  [Everyone sings the carnival rhyme round the fire, dancing.]
- `C5-F03-SIM-01` **Siméon** — **Lundi : les mariages !**  
  *Monday: the weddings!*
- `C5-F03-MLU-01` **Man Lucie** — **Mardi : rouge, rouge, rouge !**  
  *Tuesday: red, red, red!*
- `C5-F03-LAR-01` **Monsieur Larcher** — **Mercredi : noir et blanc…**  
  *Wednesday: black and white…*
- `C5-F03-ALC-01` **Alcide** — **… et Vaval brûle !**  
  *… and Vaval burns!*
- `C5-F03-ISI-01` **Isidore Ménard** — **Et jeudi ?**  
  *And Thursday?*  [Out of breath from dancing.]
- `C5-F03-ROS-02` **Rosette** — **Jeudi ? Jeudi… on dort !**  
  *Thursday? Thursday… we sleep!*
- `C5-F03-ISI-02` **Isidore Ménard** — **Enfin !**  
  *At last!*  [Collapses happily onto a bench, fanning himself with his bowler.]

## C5-F04 · Jeudi · Les accras — 8h30

> Setting: `fin5b` · present: 

- `C5-F04-ROS-01` **Rosette** — **Jeudi ! Tout le monde dort… Mais pas vous, inspecteur !**  
  *Thursday! Everybody's asleep… But not you, Inspector!*  [Thursday morning, the quay almost empty. Rosette is back in her yellow madras dress.]
- `C5-F04-ISI-01` **Isidore Ménard** — **Le bateau du Havre part à dix heures. Au revoir, la Martinique…**  
  *The boat to Le Havre leaves at ten. Goodbye, Martinique…*  [Sitting on a crate in front of the steamer, in shirtsleeves and waistcoat, his grey coat folded over his knee.]
- `C5-F04-MLU-01` **Man Lucie** — **Pas sans manger, le Parisien ! Voilà : des accras !**  
  *Not without eating, Parisian! Here: accras!*  [Hands him a cone of brown paper full of small golden fritters.]
- `C5-F04-ISI-02` **Isidore Ménard** — **Des accras ? Qu'est-ce que c'est ?**  
  *Accras? What's that?*
- `C5-F04-ROS-02` **Rosette** — **Des petits beignets. Avec de la morue. Et un peu de piment !**  
  *Little fritters. With salt cod. And a little hot pepper!*
- `C5-F04-ISI-03` **Isidore Ménard** — **Mmm… C'est bon. Très bon !**  
  *Mmm… It's good. Very good!*  [Takes one, then another.]
- `C5-F04-ISI-04` **Isidore Ménard** — **… Aïe ! C'est chaud ! Très, très chaud !**  
  *… Ouch! It's hot! Very, very hot!*  [The hot pepper arrives. Eyes watering, he fans his open mouth with his hand (the bowler stays on).]
- `C5-F04-MLU-02` **Man Lucie** — **C'est le piment, le Parisien ! Ha ha !**  
  *That's the hot pepper, Parisian! Ha ha!*
- `C5-F04-ISI-05` **Isidore Ménard** — **La pluie est chaude. Le soleil est chaud. Et les accras sont chauds !**  
  *The rain is warm. The sun is hot. And the accras are hot!*
- `C5-F04-ROS-03` **Rosette** — **Vous revenez, inspecteur ? Pour le carnaval ?**  
  *Will you come back, Inspector? For the carnival?*
- `C5-F04-ISI-06` **Isidore Ménard** — **Peut-être… Dimanche : toutes les couleurs. Lundi : les mariages…**  
  *Perhaps… Sunday: all the colours. Monday: the weddings…*  [Humming the rhyme.]
- `C5-F04-ROS-04` **Rosette** — **Mardi : rouge ! Mercredi : noir et blanc !**  
  *Tuesday: red! Wednesday: black and white!*
- `C5-F04-ISI-07` **Isidore Ménard** — **Et jeudi… les accras !**  
  *And Thursday… accras!*  [Takes one more, very carefully.]

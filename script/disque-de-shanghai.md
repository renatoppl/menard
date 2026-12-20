# Les Enquêtes de l'inspecteur Ménard — Affaire n° 6 : Le Disque de Shanghai

*Shanghai, la Concession française, janvier 1935. Il fait froid. Il y a du brouillard sur le fleuve.* · Niveau A1 · generated from `script/case6.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C6-S01 · Le quai de France — 15h00

> Setting: `quai6` · present: Isidore Ménard

- `C6-S01-ISI-01` **Isidore Ménard** — **Bonjour ! C'est moi, l'inspecteur Ménard.**  
  *Hello! It's me, Inspector Ménard.*  [Steps off the gangway of the steamer from Marseille, tips his bowler hat.]
- `C6-S01-ISI-02` **Isidore Ménard** — **Je suis à Shanghai. En Chine ! Cinq semaines de bateau…**  
  *I'm in Shanghai. In China! Five weeks on a boat…*  [Wobbles: his legs still think they are at sea.]  
  ↳ *Pardon ?* → **Shanghai… la Chine… le bateau.**
- `C6-S01-ISI-03` **Isidore Ménard** — **Shanghai… Le mystère ! Les dragons ! Les bandits !**  
  *Shanghai… Mystery! Dragons! Bandits!*  [Peers into the river mist, eyes wide, delighted and a little scared.]
- ⚙️ *scene change: {"who": ["ISI", "NGU"]}*
- `C6-S01-NGU-01` **Brigadier Nguyen** — **Monsieur Ménard ! Bonjour, monsieur le professeur !**  
  *Mr Ménard! Hello, sir, my teacher!*  [A young officer in the dark uniform of the Concession police salutes, then can't help a big smile.]
- `C6-S01-ISI-04` **Isidore Ménard** — **Nguyen ! Mon petit Nguyen !**  
  *Nguyen! My little Nguyen!*  [Moved. Shakes his hand with both of his.]
- `C6-S01-ISI-05` **Isidore Ménard** — **En 1920, à Paris, Nguyen est un petit garçon. C'est mon élève.**  
  *In 1920, in Paris, Nguyen is a little boy. He's my pupil.*  [To the player, proudly.]  
  ↳ *Pardon ?* → **Paris, 1920 : Nguyen, petit garçon, mon élève.**
- `C6-S01-NGU-02` **Brigadier Nguyen** — **Aujourd'hui, je suis brigadier. Dans la police de la Concession française.**  
  *Today I'm a sergeant. In the police of the French Concession.*  
  ↳ *Pardon ?* → **Aujourd'hui… brigadier. Police française.**
- `C6-S01-ISI-06` **Isidore Ménard** — **Brigadier ! Bravo !**  
  *A sergeant! Well done!*
- ❓ `C6-S01-Q01` **Isidore Ménard** — **Nguyen, c'est… ?**  
  *Nguyen is… ?*  
  options: ✅ 👮 un policier · 🦹 un bandit · 🎤 un chanteur
  - if wrong: `C6-S01-ISI-W01` **Isidore Ménard** — **Non… Regardez l'uniforme. Il est brigadier !**  
  *No… Look at the uniform. He's a sergeant!*
- `C6-S01-ISI-07` **Isidore Ménard** — **Alors, Nguyen… les bandits ? Les dragons ? Le mystère ?**  
  *So, Nguyen… the bandits? The dragons? The mystery?*  [Rubbing his hands.]
- `C6-S01-NGU-03` **Brigadier Nguyen** — **Le mystère ? Monsieur… ici, il y a des tramways, des banques, des cinémas.**  
  *The mystery? Sir… here there are trams, banks, cinemas.*  [Patient, amused.]  
  ↳ *Pardon ?* → **Ici : tramways, banques, cinémas. Pas de dragons.**
- `C6-S01-NGU-04` **Brigadier Nguyen** — **Et en janvier, il fait froid. Comme à Paris.**  
  *And in January it's cold. Like in Paris.*
- `C6-S01-ISI-08` **Isidore Ménard** — **Il fait froid… Il y a du brouillard… Comme à Paris !**  
  *It's cold… There's fog… Like in Paris!*  [Deeply disappointed, turns up his collar.]
- ❓ `C6-S01-Q02` **Isidore Ménard** — **À Shanghai, en janvier, il fait chaud ou il fait froid ?**  
  *In Shanghai in January, is it hot or cold?*  
  options: ☀️ Il fait chaud. · ✅ 🥶 Il fait froid.
  - if wrong: `C6-S01-ISI-W02` **Isidore Ménard** — **Non… Nguyen dit : il fait froid. Comme à Paris.**  
  *No… Nguyen says: it's cold. Like in Paris.*
- ⚙️ *scene change: {"carillon": [4, 3]}*
- `C6-S01-ISI-09` **Isidore Ménard** — **Oh ! Qu'est-ce que c'est ?**  
  *Oh! What's that?*  [Looks up, startled, at the bells rolling over the water.]
- `C6-S01-NGU-05` **Brigadier Nguyen** — **C'est l'horloge de la Douane. Là-bas, sur le quai.**  
  *It's the Customs House clock. Over there, on the quay.*  [Points along the waterfront to a tall clock tower in the mist.]
- ⚙️ *scene change: {"who": ["ISI", "NGU", "AHF"], "carillon": null}*
- `C6-S01-AHF-01` **Ah-Fu** — **Journal ! Journal ! Le journal en français !**  
  *Paper! Paper! The newspaper in French!*  [A small boy runs up with a stack of newspapers under his arm.]
- `C6-S01-AHF-02` **Ah-Fu** — **Monsieur ! C'est le carillon ! Quatre fois… et trois BONG. Il est trois heures !**  
  *Sir! It's the chimes! Four times… and three BONGs. It's three o'clock!*
- `C6-S01-NGU-06` **Brigadier Nguyen** — **C'est Ah-Fu. Il vend le journal. Il connaît tout : les tramways, les rues… et l'horloge !**  
  *This is Ah-Fu. He sells the newspaper. He knows everything: the trams, the streets… and the clock!*  
  ↳ *Pardon ?* → **Ah-Fu vend le journal. Il connaît l'horloge.**
- `C6-S01-AHF-03` **Ah-Fu** — **J'ai dix ans. À la maison, je parle chinois. À l'école, je parle français !**  
  *I'm ten. At home I speak Chinese. At school I speak French!*  [Proud.]
- `C6-S01-ISI-10` **Isidore Ménard** — **Bonjour, Ah-Fu. Moi, je ne parle pas chinois. Pas un mot !**  
  *Hello, Ah-Fu. Me, I don't speak Chinese. Not a word!*  [Rueful.]
- ⚙️ *scene change: {"pose": {"AHF": "count"}}*
- `C6-S01-AHF-04` **Ah-Fu** — **Écoutez, monsieur. C'est un jeu. Le jeu du carillon !**  
  *Listen, sir. It's a game. The chimes game!*  [He counts on his fingers like a teacher.]
- `C6-S01-AHF-05` **Ah-Fu** — **La petite musique, une fois : et quart.**  
  *The little tune, once: quarter past.*  [One finger.]
- `C6-S01-AHF-06` **Ah-Fu** — **Deux fois : et demie.**  
  *Twice: half past.*  [Two fingers.]
- `C6-S01-AHF-07` **Ah-Fu** — **Trois fois : moins le quart.**  
  *Three times: quarter to.*  [Three fingers.]
- `C6-S01-AHF-08` **Ah-Fu** — **Quatre fois… et BONG, BONG : c'est l'heure !**  
  *Four times… and BONG, BONG: it's the hour!*  [Four fingers, then he swings both arms like a bell.]
- `C6-S01-AHF-12` **Ah-Fu** — **Attention ! Quatre heures moins le quart, c'est avant quatre heures !**  
  *Careful! A quarter to four is before four o'clock!*  [Wags a finger at the inspector.]
- `C6-S01-ISI-11` **Isidore Ménard** — **Une fois, et quart. Deux fois, et demie. Trois fois, moins le quart. Très bien !**  
  *Once, quarter past. Twice, half past. Three times, quarter to. Very good!*  [Repeats it slowly, counting on his own long fingers.]  
  ↳ *Pardon ?* → **Une fois : et quart. Deux fois : et demie. Trois fois : moins le quart.**
- ❓ `C6-S01-Q03` **Ah-Fu** — **Deux fois, c'est… ?**  
  *Twice is… ?*  
  options: 1️⃣ et quart · ✅ 2️⃣ et demie · 3️⃣ moins le quart
  - if wrong: `C6-S01-AHF-W03` **Ah-Fu** — **Non ! Deux fois : et demie !**  
  *No! Twice: half past!*
- ⚙️ *scene change: {"carillon": [1, 0], "pose": {}}*
- `C6-S01-AHF-09` **Ah-Fu** — **Écoutez !**  
  *Listen!*
- ❓ `C6-S01-Q04` **Ah-Fu** — **Une fois. Il est… ?**  
  *Once. It's… ?*  
  options: ✅ 🕰️ trois heures et quart · 🕰️ trois heures et demie · 🕰️ quatre heures moins le quart
  - if wrong: `C6-S01-AHF-W04` **Ah-Fu** — **Non ! Une fois : et quart. Trois heures et quart !**  
  *No! Once: quarter past. A quarter past three!*
- ⚙️ *scene change: {"carillon": null, "watch": "15h05", "time": "15h15"}*
- `C6-S01-ISI-12` **Isidore Ménard** — **Trois heures et quart ? Ma montre dit : trois heures cinq.**  
  *A quarter past three? My watch says: five past three.*  [Pulls out an old pocket watch and frowns at it.]
- `C6-S01-AHF-10` **Ah-Fu** — **Votre montre n'est pas à l'heure, monsieur. L'horloge de la Douane, elle, est toujours à l'heure !**  
  *Your watch isn't right, sir. The Customs House clock is always right!*
- `C6-S01-ISI-13` **Isidore Ménard** — **Alors, j'écoute l'horloge. Pas ma montre.**  
  *Then I'll listen to the clock. Not my watch.*  [Puts the watch away, solemn.]
- ⚙️ *scene change: {"watch": null}*
- `C6-S01-NGU-07` **Brigadier Nguyen** — **Aujourd'hui, c'est jeudi. Et ce soir, une surprise : le studio des Disques Étoile !**  
  *Today is Thursday. And tonight, a surprise: the Étoile Records studio!*
- `C6-S01-NGU-08` **Brigadier Nguyen** — **La grande chanteuse Lin Mei fait un disque. Une chanson en français !**  
  *The great singer Lin Mei is making a record. A song in French!*
- `C6-S01-ISI-14` **Isidore Ménard** — **Un disque ? Une chanteuse ? Ce n'est pas un mystère, ça.**  
  *A record? A singer? That's not a mystery.*  [A little disappointed.]
- `C6-S01-NGU-09` **Brigadier Nguyen** — **Non, monsieur. C'est de la musique.**  
  *No, sir. It's music.*  [Smiling.]
- `C6-S01-AHF-11` **Ah-Fu** — **Le studio est près du quai. Le soir, je vends le journal en bas, à la grande porte !**  
  *The studio is near the quay. In the evening I sell the newspaper downstairs, at the main door!*
- `C6-S01-NGU-10` **Brigadier Nguyen** — **Mais d'abord… le tramway ! Et un café russe.**  
  *But first… the tram! And a Russian café.*
- `C6-S01-ISI-15` **Isidore Ménard** — **Un café… russe ? À Shanghai ?**  
  *A café… a Russian one? In Shanghai?*  [One eyebrow up.]

## C6-S02 · Le tramway — 15h20

> Setting: `avenue6` · present: Isidore Ménard, Brigadier Nguyen, Ah-Fu

- `C6-S02-AHF-01` **Ah-Fu** — **Le tramway ! Ding ding ! Vite, monsieur !**  
  *The tram! Ding ding! Quick, sir!*
- `C6-S02-ISI-01` **Isidore Ménard** — **Un tramway ! Comme à Paris !**  
  *A tram! Like in Paris!*  [Delighted, at last something he knows.]
- `C6-S02-NGU-01` **Brigadier Nguyen** — **Voilà l'avenue Édouard-VII. Regardez bien.**  
  *Here is Avenue Édouard-VII. Look carefully.*
- `C6-S02-NGU-02` **Brigadier Nguyen** — **À gauche, c'est la Concession française. Ici, je suis policier.**  
  *On the left is the French Concession. Here, I'm a policeman.*  [Points left.]
- `C6-S02-NGU-03` **Brigadier Nguyen** — **À droite, c'est la Concession internationale. Là-bas, il y a une autre police.**  
  *On the right is the International Settlement. Over there, there's another police force.*  [Points right.]
- `C6-S02-NGU-04` **Brigadier Nguyen** — **Là-bas, je ne suis pas policier.**  
  *Over there, I'm not a policeman.*  
  ↳ *Pardon ?* → **Ici, oui. Là-bas, non.**
- `C6-S02-ISI-02` **Isidore Ménard** — **Deux polices… dans une avenue !**  
  *Two police forces… in one avenue!*  [Amazed.]
- ❓ `C6-S02-Q01` **Isidore Ménard** — **Nguyen est policier… à gauche ou à droite ?**  
  *Nguyen is a policeman… on the left or on the right?*  
  options: ✅ ⬅️ à gauche : la Concession française · ➡️ à droite : la Concession internationale
  - if wrong: `C6-S02-ISI-W01` **Isidore Ménard** — **Non… Nguyen dit : à gauche, ici, je suis policier.**  
  *No… Nguyen says: on the left, here, I'm a policeman.*
- ⚙️ *scene change: {"carillon": [2, 0]}*
- `C6-S02-AHF-02` **Ah-Fu** — **Écoutez ! Le carillon ! Combien de fois ?**  
  *Listen! The chimes! How many times?*
- ❓ `C6-S02-Q02` **Ah-Fu** — **Deux fois ! Il est… ?**  
  *Twice! It's… ?*  
  options: 🕰️ trois heures et quart · ✅ 🕰️ trois heures et demie · 🕰️ quatre heures moins le quart
  - if wrong: `C6-S02-AHF-W02` **Ah-Fu** — **Non ! Deux fois : et demie !**  
  *No! Twice: half past!*
- ⚙️ *scene change: {"carillon": null, "time": "15h30"}*
- `C6-S02-AHF-03` **Ah-Fu** — **Ce tramway va du quai à l'avenue Joffre. Quinze minutes ! Je connais tous les tramways.**  
  *This tram goes from the quay to Avenue Joffre. Fifteen minutes! I know all the trams.*
- `C6-S02-ISI-03` **Isidore Ménard** — **Quinze minutes. Merci, Ah-Fu.**  
  *Fifteen minutes. Thank you, Ah-Fu.*  [Writes it in his little notebook.]
- ❓ `C6-S02-Q03` **Isidore Ménard** — **Le tramway, du quai à l'avenue Joffre : combien de minutes ?**  
  *The tram, from the quay to Avenue Joffre: how many minutes?*  
  options: 5️⃣ cinq minutes · ✅ 🚋 quinze minutes · 🐌 une heure
  - if wrong: `C6-S02-ISI-W03` **Isidore Ménard** — **Non… Ah-Fu dit : quinze minutes.**  
  *No… Ah-Fu says: fifteen minutes.*
- `C6-S02-AHF-04` **Ah-Fu** — **Moi, je descends ici. Au revoir, monsieur ! Ce soir, au studio !**  
  *I get off here. Goodbye, sir! Tonight, at the studio!*  [Jumps off the moving tram with his papers.]
- `C6-S02-ISI-04` **Isidore Ménard** — **Au revoir, Ah-Fu !**  
  *Goodbye, Ah-Fu!*  [Waves, worried, then relieved: the boy lands perfectly.]

## C6-S03 · Le café d'Olga — 16h00

> Setting: `cafe6` · present: Isidore Ménard, Brigadier Nguyen, Madame Olga

- `C6-S03-OLG-01` **Madame Olga** — **Bonjour, bonjour ! Entrez ! Il fait froid ! Du thé ?**  
  *Hello, hello! Come in! It's cold! Some tea?*  [Bustling out from behind the counter and her big brass samovar.]
- `C6-S03-NGU-01` **Brigadier Nguyen** — **Voici l'avenue Joffre. Et voici Madame Olga. Elle est russe. Son café, c'est le café des musiciens.**  
  *Here's Avenue Joffre. And here's Madame Olga. She's Russian. Her café is the musicians' café.*  
  ↳ *Pardon ?* → **L'avenue Joffre. Madame Olga. Le café des musiciens.**
- `C6-S03-OLG-02` **Madame Olga** — **À Shanghai, il y a beaucoup de Russes. Moi, je suis de Moscou.**  
  *In Shanghai there are many Russians. Me, I'm from Moscow.*  [Pours tea from the samovar.]
- `C6-S03-ISI-01` **Isidore Ménard** — **Des Russes, à Shanghai… Encore une surprise !**  
  *Russians, in Shanghai… Another surprise!*
- `C6-S03-OLG-03` **Madame Olga** — **Du thé, un gâteau… et de la musique ! Regardez mes disques.**  
  *Tea, a cake… and music! Look at my records.*  [Waves proudly at a shelf of gramophone records.]
- ⚙️ *scene change: {"shelfZoom": true}*
- `C6-S03-OLG-04` **Madame Olga** — **Douze disques. Douze chansons russes. Je connais toutes les chansons !**  
  *Twelve records. Twelve Russian songs. I know all the songs!*
- ❓ `C6-S03-Q01` **Isidore Ménard** — **Madame Olga a combien de disques ?**  
  *How many records does Madame Olga have?*  
  options: 🔟 dix · ✅ 💿 douze · ➕ treize
  - if wrong: `C6-S03-ISI-W01` **Isidore Ménard** — **Non… Comptez : un, deux, trois… douze.**  
  *No… Count: one, two, three… twelve.*
- ⚙️ *scene change: {"shelfZoom": null, "who": ["ISI", "NGU", "OLG", "VAS"], "pose": {"VAS": "violon"}}*
- `C6-S03-ISI-02` **Isidore Ménard** — **Oh… C'est beau. Qui joue ?**  
  *Oh… It's beautiful. Who's playing?*  [A violin is playing a slow, tender melody in the corner.]
- `C6-S03-OLG-05` **Madame Olga** — **C'est Vassiliev. Il joue ici tous les soirs.**  
  *It's Vassiliev. He plays here every evening.*
- ⚙️ *scene change: {"pose": {"VAS": "standing"}}*
- `C6-S03-VAS-01` **Vassiliev** — **Bonjour, monsieur.**  
  *Good afternoon, sir.*  [Lowers his violin, bows slightly. A worn, elegant coat, tired eyes.]
- `C6-S03-NGU-02` **Brigadier Nguyen** — **Monsieur Vassiliev est violoniste. Et il fait la musique des chansons.**  
  *Mr Vassiliev is a violinist. And he makes the music for songs.*
- `C6-S03-ISI-03` **Isidore Ménard** — **Cette musique… c'est une chanson ?**  
  *That music… is it a song?*
- `C6-S03-VAS-02` **Vassiliev** — **Oui. « La Lune de Shanghai ». C'est la chanson de Lin Mei. Ce soir, nous faisons le disque.**  
  *Yes. 'The Moon of Shanghai'. It's Lin Mei's song. Tonight we make the record.*  
  ↳ *Pardon ?* → **« La Lune de Shanghai ». Lin Mei. Le disque : ce soir.**
- `C6-S03-VAS-03` **Vassiliev** — **Cette musique, c'est ma musique. Le compositeur, c'est moi. Pour Lin Mei.**  
  *This music is my music. The composer is me. For Lin Mei.*  [Quietly proud.]
- `C6-S03-OLG-06` **Madame Olga** — **Vassiliev compose tout ! Mais il ne dit rien. Il est trop gentil.**  
  *Vassiliev composes everything! But he says nothing. He's too kind.*
- `C6-S03-VAS-04` **Vassiliev** — **Olga… s'il te plaît.**  
  *Olga… please.*  [Embarrassed.]
- ❓ `C6-S03-Q02` **Isidore Ménard** — **La musique de « La Lune de Shanghai », c'est de qui ?**  
  *Whose is the music of 'The Moon of Shanghai'?*  
  options: ✅ 🎻 de Vassiliev · 🎤 de Lin Mei · 🫖 d'Olga
  - if wrong: `C6-S03-ISI-W02` **Isidore Ménard** — **Non… Vassiliev dit : c'est ma musique.**  
  *No… Vassiliev says: it's my music.*
- `C6-S03-ISI-04` **Isidore Ménard** — **Et vous, monsieur, vous connaissez le studio ?**  
  *And you, sir, do you know the studio?*
- `C6-S03-VAS-05` **Vassiliev** — **Oui. Je connais tout : le piano, la machine, la cire. Je travaille là-bas tous les jours.**  
  *Yes. I know everything: the piano, the machine, the wax. I work there every day.*  
  ↳ *Pardon ?* → **Le studio ? Je connais tout. Tous les jours.**
- `C6-S03-OLG-07` **Madame Olga** — **Mangez ! Un gâteau ! Et toi, Vassiliev : au studio ! Six heures !**  
  *Eat! A cake! And you, Vassiliev: to the studio! Six o'clock!*  [Pushes plates at everyone, then shoos Vassiliev.]
- `C6-S03-VAS-06` **Vassiliev** — **Oui, oui. À six heures, au studio.**  
  *Yes, yes. At six o'clock, at the studio.*  [Lays his violin in its case.]

## C6-S04 · Le studio — 18h00

> Setting: `studio6` · present: Isidore Ménard, Brigadier Nguyen, Monsieur Bertin

- ⚙️ *scene change: {"carillon": [4, 6]}*
- ⚙️ *scene change: {"carillon": null}*
- `C6-S04-ISI-01` **Isidore Ménard** — **Le studio est au deuxième étage. Quarante marches ! Ouf !**  
  *The studio is on the second floor. Forty steps! Phew!*  [Arrives at the top of the stairs, out of breath, holding his hat.]
- `C6-S04-BER-01` **Monsieur Bertin** — **Bienvenue aux Disques Étoile ! Je suis Monsieur Bertin. Le directeur !**  
  *Welcome to Étoile Records! I'm Mr Bertin. The director!*  [A round, important man in a fine suit, arms wide.]
- `C6-S04-ISI-06` **Isidore Ménard** — **Bonsoir, monsieur. Il fait chaud, ici !**  
  *Good evening, sir. It's hot in here!*  [Already unwinding his scarf.]
- `C6-S04-BER-02` **Monsieur Bertin** — **Ce sont les lampes. Et l'armoire : la cire est toujours chaude.**  
  *It's the lamps. And the cabinet: the wax is always warm.*  [Pats a tall metal cabinet with a little heater glowing under it.]
- `C6-S04-BER-03` **Monsieur Bertin** — **Regardez : les disques de cire. Sans musique. Pour la machine.**  
  *Look: the wax discs. Without music. For the machine.*  [Opens the cabinet: blank wax discs, amber and smooth, on the top shelf.]
- ⚙️ *scene change: {"cabZoom": true}*
- `C6-S04-BER-04` **Monsieur Bertin** — **Un, deux, trois, quatre, cinq. Cinq disques sans musique.**  
  *One, two, three, four, five. Five discs without music.*  [Counts them with a fat finger.]
- `C6-S04-BER-16` **Monsieur Bertin** — **Un disque de cire est épais. Et fragile !**  
  *A wax disc is thick. And fragile!*  [Taps the edge of one, very carefully.]
- ❓ `C6-S04-Q01` **Isidore Ménard** — **Combien de disques sans musique ?**  
  *How many discs without music?*  
  options: 3️⃣ trois · ✅ 5️⃣ cinq · 7️⃣ sept
  - if wrong: `C6-S04-ISI-W01` **Isidore Ménard** — **Non… Comptez : un, deux, trois, quatre, cinq.**  
  *No… Count: one, two, three, four, five.*
- ⚙️ *scene change: {"cabZoom": null}*
- `C6-S04-ISI-07` **Isidore Ménard** — **Et la fenêtre est ouverte ? En janvier ?**  
  *And the window is open? In January?*
- `C6-S04-BER-05` **Monsieur Bertin** — **Avec les lampes, il fait trop chaud. La fenêtre est toujours ouverte.**  
  *With the lamps it's too hot. The window is always open.*
- ⚙️ *scene change: {"who": ["ISI", "NGU", "BER", "LIN", "VAS"], "pose": {"VAS": "violon"}}*
- `C6-S04-LIN-01` **Lin Mei** — **Bonsoir ! Je suis Lin Mei.**  
  *Good evening! I'm Lin Mei.*  [A young star in a long dark-blue qipao and a short fur jacket, simple and warm.]
- `C6-S04-ISI-02` **Isidore Ménard** — **Mademoiselle… enchanté !**  
  *Mademoiselle… delighted!*  [Bows very low. A fan.]
- `C6-S04-LIN-02` **Lin Mei** — **Ce soir, je chante « La Lune de Shanghai ». En français !**  
  *Tonight I sing 'The Moon of Shanghai'. In French!*
- `C6-S04-BER-06` **Monsieur Bertin** — **Silence ! On commence ! Vassiliev, la machine !**  
  *Silence! We're starting! Vassiliev, the machine!*  [Claps his hands.]
- `C6-S04-VAS-01` **Vassiliev** — **La machine est prête.**  
  *The machine is ready.*  [Sets the cutting needle on a wax disc, then picks up his violin.]
- ⚙️ *scene change: {"rec": true, "waxes": 4, "pose": {"VAS": "violon", "LIN": "sing"}}*
- `C6-S04-LIN-03` **Lin Mei** — **La lune… la lune de Shanghai…**  
  *The moon… the moon of Shanghai…*  [She sings, eyes closed. The violin answers her.]
- ⚙️ *scene change: {"carillon": [1, 0]}*
- ⚙️ *scene change: {"rec": false, "pose": {"VAS": "violon"}}*
- `C6-S04-BER-07` **Monsieur Bertin** — **Stop ! Stop ! Le carillon !**  
  *Stop! Stop! The chimes!*  [Furious, waving both arms.]
- `C6-S04-BER-08` **Monsieur Bertin** — **Le carillon est sur le disque ! Une fois !**  
  *The chimes are on the record! Once!*
- `C6-S04-ISI-03` **Isidore Ménard** — **Le carillon est sur le disque… Alors, le disque dit l'heure !**  
  *The chimes are on the record… So the record tells the time!*  [Fascinated.]
- ❓ `C6-S04-Q02` **Brigadier Nguyen** — **Sur le disque, le carillon : une fois. Il est… ?**  
  *On the record, the chimes: once. It's… ?*  
  options: ✅ 🕰️ six heures et quart · 🕰️ six heures et demie · 🕰️ sept heures moins le quart
  - if wrong: `C6-S04-NGU-W02` **Brigadier Nguyen** — **Non… Une fois : et quart. Six heures et quart.**  
  *No… Once: quarter past. A quarter past six.*
- ⚙️ *scene change: {"time": "18h15"}*
- `C6-S04-BER-09` **Monsieur Bertin** — **Un disque de cire… perdu ! Je le casse.**  
  *One wax disc… wasted! I'll break it.*  [Snaps the spoiled disc in two and drops it in the bin.]
- `C6-S04-BER-10` **Monsieur Bertin** — **La règle : le carillon sonne… et après, on chante. Quinze minutes sans carillon !**  
  *The rule: the chimes ring… and after that, we sing. Fifteen minutes without chimes!*  
  ↳ *Pardon ?* → **Le carillon… et après, on chante !**
- `C6-S04-VAS-02` **Vassiliev** — **Nous attendons. Six heures et demie.**  
  *We wait. Half past six.*  [Calm, tuning his violin.]
- ⚙️ *scene change: {"time": "18h30", "carillon": [2, 0]}*
- `C6-S04-BER-11` **Monsieur Bertin** — **Deux fois ! Six heures et demie. Maintenant… on chante !**  
  *Twice! Half past six. Now… we sing!*
- ⚙️ *scene change: {"carillon": null, "rec": true, "waxes": 3, "pose": {"VAS": "violon", "LIN": "sing"}}*
- `C6-S04-LIN-04` **Lin Mei** — **La lune… la lune de Shanghai… la lune sur le fleuve…**  
  *The moon… the moon of Shanghai… the moon on the river…*  [She sings the whole song. Everyone holds their breath.]
- ⚙️ *scene change: {"rec": false, "pose": {"VAS": "violon"}}*
- `C6-S04-BER-12` **Monsieur Bertin** — **Parfait ! C'est le bon !**  
  *Perfect! That's the one!*  [Ecstatic.]
- `C6-S04-LIN-05` **Lin Mei** — **Merci, Vassiliev. Votre violon… c'est la lune !**  
  *Thank you, Vassiliev. Your violin… it's the moon!*
- `C6-S04-VAS-03` **Vassiliev** — **Merci, Lin Mei.**  
  *Thank you, Lin Mei.*  [Moved, very quiet.]
- `C6-S04-BER-13` **Monsieur Bertin** — **J'écris dans la cire : « Prise 2 ». Et maintenant, dans la boîte !**  
  *I write in the wax: 'Take 2'. And now, into the box!*  [Scratches the number into the centre of the wax with a stylus, slides the disc into a flat box.]
- ⚙️ *scene change: {"box": true}*
- `C6-S04-BER-14` **Monsieur Bertin** — **La boîte, dans l'armoire. Et je ferme à clé.**  
  *The box, in the cabinet. And I lock it.*  [Turns a little key.]
- `C6-S04-ISI-04` **Isidore Ménard** — **La clé de l'armoire… Vous avez la clé ? Vous seul ?**  
  *The cabinet key… You have the key? You alone?*
- `C6-S04-BER-15` **Monsieur Bertin** — **Moi… et Vassiliev. Il travaille ici tous les jours.**  
  *Me… and Vassiliev. He works here every day.*
- ⚙️ *scene change: {"cabZoom": true}*
- ❓ `C6-S04-Q03` **Isidore Ménard** — **Maintenant, combien de disques sans musique ?**  
  *Now, how many discs without music?*  
  options: ✅ 3️⃣ trois · 4️⃣ quatre · 5️⃣ cinq
  - if wrong: `C6-S04-ISI-W03` **Isidore Ménard** — **Non… Comptez : un, deux, trois. Deux disques ont la chanson.**  
  *No… Count: one, two, three. Two discs have the song.*
- ⚙️ *scene change: {"cabZoom": null}*

## C6-S05 · L'étiquette — 18h40

> Setting: `studio6` · present: Isidore Ménard, Brigadier Nguyen, Monsieur Bertin, Lin Mei, Vassiliev

- ⚙️ *scene change: {"carillon": [3, 0]}*
- ❓ `C6-S05-Q01` **Brigadier Nguyen** — **Trois fois. Il est… ?**  
  *Three times. It's… ?*  
  options: 🕰️ sept heures et quart · 🕰️ sept heures et demie · ✅ 🕰️ sept heures moins le quart
  - if wrong: `C6-S05-NGU-W01` **Brigadier Nguyen** — **Non… Trois fois : moins le quart. Sept heures moins le quart.**  
  *No… Three times: quarter to. A quarter to seven.*
- ⚙️ *scene change: {"carillon": null, "time": "18h45"}*
- `C6-S05-BER-01` **Monsieur Bertin** — **Et voilà l'étiquette du disque ! Regardez !**  
  *And here's the record's label! Look!*  [Holds up a round printed paper label, very proud.]
- ⚙️ *scene change: {"label": "bertin"}*
- 👁 `C6-S05-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The printed label credits the music to L. Bertin.
- `C6-S05-LIN-01` **Lin Mei** — **« Musique : L. Bertin » ? Mais… la musique, c'est Vassiliev !**  
  *'Music: L. Bertin'? But… the music is Vassiliev's!*  [Shocked.]
- `C6-S05-BER-02` **Monsieur Bertin** — **Le studio, c'est moi. Le piano, c'est moi. La cire, c'est moi. Alors… la musique, c'est moi !**  
  *The studio is me. The piano is me. The wax is me. So… the music is me!*  [Pompous logic, finger raised.]  
  ↳ *Pardon ?* → **Le studio est à moi. Alors, la musique… aussi !**
- `C6-S05-VAS-01` **Vassiliev** — **Bien sûr, monsieur le directeur.**  
  *Of course, Director.*  [Cold, perfectly controlled. Only his hand tightens on the violin case.]
- `C6-S05-ISI-01` **Isidore Ménard** — **Hmm.**  
  *Hmm.*  [One eyebrow up. He writes something in his notebook.]
- ❓ `C6-S05-Q02` **Isidore Ménard** — **Sur l'étiquette, la musique est de qui ?**  
  *On the label, whose is the music?*  
  options: 🎻 Vassiliev · ✅ 💼 Bertin · 🎤 Lin Mei
  - if wrong: `C6-S05-ISI-W02` **Isidore Ménard** — **Non… Regardez l'étiquette : « Musique : L. Bertin ».**  
  *No… Look at the label: 'Music: L. Bertin'.*
- ⚙️ *scene change: {"label": null}*
- `C6-S05-BER-03` **Monsieur Bertin** — **Demain, vendredi, à dix heures du matin, l'usine fait les disques. Mille disques !**  
  *Tomorrow, Friday, at ten in the morning, the factory makes the records. A thousand records!*  
  ↳ *Pardon ?* → **Demain matin, dix heures : l'usine. Mille disques !**
- `C6-S05-LIN-02` **Lin Mei** — **Moi, je reste ici. Avec Vassiliev, je répète la deuxième chanson. Au piano.**  
  *I'm staying here. With Vassiliev, I'm rehearsing the second song. At the piano.*  
  ↳ *Pardon ?* → **Je reste. Je répète avec Vassiliev.**
- `C6-S05-BER-04` **Monsieur Bertin** — **Moi, je dîne au Cercle. Bonsoir !**  
  *Me, I'm dining at the Club. Good evening!*  [Puts on his hat and coat.]
- ⚙️ *scene change: {"time": "19h00", "carillon": [4, 7]}*
- `C6-S05-NGU-01` **Brigadier Nguyen** — **Sept heures ! On mange ? Chez Madame Olga !**  
  *Seven o'clock! Shall we eat? At Madame Olga's!*
- ⚙️ *scene change: {"carillon": null}*
- `C6-S05-ISI-02` **Isidore Ménard** — **Bonsoir, mademoiselle. Bonsoir, monsieur Vassiliev.**  
  *Good evening, mademoiselle. Good evening, Mr Vassiliev.*
- `C6-S05-VAS-02` **Vassiliev** — **Bonsoir.**  
  *Good evening.*  [Doesn't look up from the piano.]
- ⚙️ *scene change: {"who": ["ISI", "NGU", "AHF", "LIN", "VAS"], "pose": {"VAS": "standing"}}*
- `C6-S05-AHF-01` **Ah-Fu** — **Journal ! Le journal du soir !**  
  *Paper! The evening paper!*  [Pops his head in at the door.]
- `C6-S05-AHF-02` **Ah-Fu** — **Le soir, je suis en bas, à la grande porte. Jusqu'à huit heures et quart !**  
  *In the evening I'm downstairs, at the main door. Until a quarter past eight!*
- `C6-S05-ISI-03` **Isidore Ménard** — **Jusqu'à huit heures et quart… Bon courage, Ah-Fu !**  
  *Until a quarter past eight… Good luck, Ah-Fu!*  [Buys a paper.]

## C6-S06 · Le soir chez Olga — 20h45

> Setting: `cafe6` · present: Isidore Ménard, Brigadier Nguyen, Madame Olga

- `C6-S06-OLG-01` **Madame Olga** — **Du bortsch ! Des pirojki ! Mangez, mangez !**  
  *Borscht! Pirozhki! Eat, eat!*  [Plates everywhere. Steam from the samovar.]
- `C6-S06-ISI-01` **Isidore Ménard** — **Délicieux, madame !**  
  *Delicious, madame!*  [Mouth full.]
- ⚙️ *scene change: {"who": ["ISI", "NGU", "OLG", "VAS"], "pose": {"VAS": "carton"}}*
- `C6-S06-OLG-02` **Madame Olga** — **Ah ! Vassiliev ! Neuf heures moins le quart ! Tu es en retard !**  
  *Ah! Vassiliev! A quarter to nine! You're late!*  [Points at her wall clock, scolding.]
- `C6-S06-VAS-01` **Vassiliev** — **En retard ? Je suis parti du studio à huit heures moins le quart. Le tramway est lent.**  
  *Late? I left the studio at a quarter to eight. The tram is slow.*  [A little too quick. He carries his violin case and a big flat music portfolio.]  
  ↳ *Pardon ?* → **Parti à huit heures moins le quart. Le tramway… lent.**
- `C6-S06-ISI-02` **Isidore Ménard** — **Huit heures moins le quart…**  
  *A quarter to eight…*  [To himself. One eyebrow rises, all alone.]
- ❓ `C6-S06-Q01` **Isidore Ménard** — **Vassiliev arrive au café à quelle heure ?**  
  *What time does Vassiliev arrive at the café?*  
  options: 🕰️ huit heures moins le quart · 🕰️ huit heures et demie · ✅ 🕰️ neuf heures moins le quart
  - if wrong: `C6-S06-ISI-W01` **Isidore Ménard** — **Non… Regardez la pendule. Olga dit : neuf heures moins le quart !**  
  *No… Look at the clock. Olga says: a quarter to nine!*
- `C6-S06-OLG-05` **Madame Olga** — **Et ce grand carton ?**  
  *And this big portfolio?*
- `C6-S06-VAS-03` **Vassiliev** — **Ma musique, Olga.**  
  *My music, Olga.*  [Puts the portfolio down by the record shelf.]
- `C6-S06-VAS-02` **Vassiliev** — **Olga, je joue ?**  
  *Olga, shall I play?*
- `C6-S06-OLG-03` **Madame Olga** — **Joue !**  
  *Play!*
- ⚙️ *scene change: {"pose": {"VAS": "violon"}}*
- `C6-S06-NGU-01` **Brigadier Nguyen** — **Monsieur Ménard… la vie à Shanghai, c'est ça : du thé, de la musique, des amis.**  
  *Mr Ménard… life in Shanghai is this: tea, music, friends.*  [Warm, raising his tea glass.]
- `C6-S06-ISI-03` **Isidore Ménard** — **Et le mystère ?**  
  *And the mystery?*
- `C6-S06-NGU-02` **Brigadier Nguyen** — **Pas de mystère, monsieur. Pas ce soir.**  
  *No mystery, sir. Not tonight.*  [Laughs.]
- ⚙️ *scene change: {"time": "21h45", "records": 13, "pose": {"VAS": "standing"}}*
- `C6-S06-ISI-04` **Isidore Ménard** — **Dix heures moins le quart ! Au lit !**  
  *A quarter to ten! Bedtime!*  [Stands, stretches, yawns hugely.]
- ⚙️ *scene change: {"shelfZoom": true}*
- 👁 `C6-S06-LOOK2` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 Olga's shelf now holds thirteen records (the master is there).
- ⚙️ *scene change: {"shelfZoom": null}*
- `C6-S06-OLG-04` **Madame Olga** — **Bonne nuit, monsieur l'inspecteur !**  
  *Good night, inspector!*

## C6-S07 · Le disque ! — 8h00

> Setting: `studio6` · present: Isidore Ménard, Brigadier Nguyen, Monsieur Bertin

- ⚙️ *scene change: {"carillon": [4, 8]}*
- ⚙️ *scene change: {"carillon": null}*
- `C6-S07-BER-01` **Monsieur Bertin** — **Inspecteur ! Brigadier ! Le disque ! Le disque de Lin Mei !**  
  *Inspector! Sergeant! The record! Lin Mei's record!*  [Hair everywhere, no tie, in a panic.]
- `C6-S07-ISI-01` **Isidore Ménard** — **Calmez-vous, monsieur. Qu'est-ce qu'il y a ?**  
  *Calm down, sir. What's the matter?*
- `C6-S07-BER-02` **Monsieur Bertin** — **Ce matin, vendredi, à sept heures et demie, j'ouvre l'armoire. La boîte est là.**  
  *This morning, Friday, at half past seven, I open the cabinet. The box is there.*
- `C6-S07-BER-03` **Monsieur Bertin** — **Mais le disque dans la boîte… il n'a pas de numéro ! Pas de « Prise 2 » !**  
  *But the disc in the box… it has no number! No 'Take 2'!*
- `C6-S07-BER-04` **Monsieur Bertin** — **J'écoute… et c'est un violon ! Ce n'est pas Lin Mei !**  
  *I listen… and it's a violin! It isn't Lin Mei!*
- `C6-S07-ISI-02` **Isidore Ménard** — **Alors, le disque de Lin Mei…**  
  *So, Lin Mei's record…*
- `C6-S07-BER-05` **Monsieur Bertin** — **Volé ! Et à dix heures, l'usine ! Mille disques !**  
  *Stolen! And at ten, the factory! A thousand records!*  [Collapses onto the piano stool.]
- `C6-S07-NGU-01` **Brigadier Nguyen** — **Monsieur Bertin, et la grande porte, la nuit ?**  
  *Mr Bertin, and the main door, at night?*
- `C6-S07-BER-06` **Monsieur Bertin** — **La grande porte ? Le soir, à dix heures, je ferme. La clé de la grande porte : moi seul ! Ce matin, elle est fermée.**  
  *The main door? In the evening, at ten, I lock it. The key to the main door: me alone! This morning it's locked.*  
  ↳ *Pardon ?* → **Dix heures du soir : je ferme. Ma clé. Seulement moi.**
- `C6-S07-ISI-03` **Isidore Ménard** — **Huit heures. L'usine, à dix heures. Nous avons deux heures.**  
  *Eight o'clock. The factory, at ten. We have two hours.*  [Takes out his notebook. Suddenly very calm.]
- ⚙️ *scene change: {"who": ["ISI", "NGU", "BER", "LIN", "VAS", "OLG", "AHF"]}*
- `C6-S07-LIN-01` **Lin Mei** — **Mon disque ? Volé ?**  
  *My record? Stolen?*  [Arriving, pale.]
- `C6-S07-VAS-01` **Vassiliev** — **Volé ? … Non.**  
  *Stolen? … No.*  [Arriving behind her with his violin case. Very still.]
- `C6-S07-OLG-01` **Madame Olga** — **Des pirojki pour tout le monde ! … Oh. Qu'est-ce qu'il y a ?**  
  *Pirozhki for everyone! … Oh. What's going on?*  [A basket on her arm.]
- `C6-S07-AHF-01` **Ah-Fu** — **Journal ! … Monsieur ? Pourquoi tout le monde est triste ?**  
  *Paper! … Sir? Why is everyone sad?*
- `C6-S07-NGU-02` **Brigadier Nguyen** — **Monsieur Ménard… c'est un mystère. Enfin !**  
  *Mr Ménard… it's a mystery. At last!*  [Half a smile.]
- `C6-S07-ISI-04` **Isidore Ménard** — **Enfin. Au travail !**  
  *At last. To work!*

---

## L'enquête (investigation hub)

`C6-HUB-ISI-01` **Isidore Ménard** — **Huit heures et demie. Le disque de Lin Mei… volé. À dix heures, l'usine. Posez des questions. Regardez. Écoutez. Et avec le carnet : pensez !**  
  *Half past eight. Lin Mei's record… stolen. At ten, the factory. Ask questions. Look. Listen. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Hier soir, après sept heures, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 👀 Vous voyez qui ? |
|---|---|---|---|
| **Lin Mei** | **Ici, au studio. Et à huit heures, je pars. J'entends le carillon : quatre fois, et huit BONG.**<br>*Here, at the studio. And at eight I leave. I hear the chimes: four times, and eight BONGs.* 📌`LIN_PART` | **Je répète la deuxième chanson, avec Vassiliev, au piano. Pas de machine, pas de disque.**<br>*I rehearse the second song, with Vassiliev, at the piano. No machine, no record.* 📌`LIN_REPETE` | **Vassiliev. À huit heures moins le quart, il dit : « Bonsoir ! » Et il sort du studio. Avant moi.**<br>*Vassiliev. At a quarter to eight, he says: 'Good evening!' And he goes out of the studio. Before me.* 📌`LIN_VAS` |
| **Vassiliev** | **Ici, avec Lin Mei. Et à huit heures moins le quart, je pars.**<br>*Here, with Lin Mei. And at a quarter to eight, I leave.* 📌`VAS_PART` | **Je prends le tramway. Et chez Olga, je joue du violon. Jusqu'à minuit.**<br>*I take the tram. And at Olga's, I play the violin. Until midnight.* | **Lin Mei, au piano. Après, la rue, le brouillard… personne. Et chez Olga : vous !**<br>*Lin Mei, at the piano. Then the street, the fog… nobody. And at Olga's: you!* |
| **Monsieur Bertin** | **Au Cercle. Je dîne de sept heures et demie à neuf heures et demie.**<br>*At the Club. I dine from half past seven to half past nine.* | **À dix heures, je reviens ici. Je ferme la grande porte, à clé. Tout est noir. Je ne monte pas au studio.**<br>*At ten I come back here. I lock the main door. Everything is dark. I don't go up to the studio.* 📌`PORTE_NUIT` | **Au Cercle ? Des banquiers. Et mon dîner !**<br>*At the Club? Bankers. And my dinner!* |
| **Madame Olga** | **Dans mon café. Toute la soirée. Toute !**<br>*In my café. All evening. All of it!* | **Je fais le bortsch. Et Vassiliev arrive à neuf heures moins le quart. Ma pendule ne ment pas !**<br>*I make the borscht. And Vassiliev arrives at a quarter to nine. My clock doesn't lie!* 📌`VAS_OLGA` | **Vassiliev joue chez moi jusqu'à minuit. Et l'inspecteur, le brigadier… et des musiciens !**<br>*Vassiliev plays at my place until midnight. And the inspector, the sergeant… and musicians!* |
| **Ah-Fu** | **En bas, à la grande porte. Je vends le journal du soir. Jusqu'à huit heures et quart.**<br>*Downstairs, at the main door. I sell the evening paper. Until a quarter past eight.* 📌`AHF_PORTE` | **À huit heures, Mademoiselle Lin Mei part. Je compte les BONG avec elle : huit ! Et à huit heures et quart, je rentre à la maison.**<br>*At eight, Miss Lin Mei leaves. I count the BONGs with her: eight! And at a quarter past eight I go home.* | **Vous et le brigadier, à sept heures. Après, Mademoiselle Lin Mei. Seulement elle. La grande porte, c'est la seule porte ! Et Monsieur Vassiliev ? Je ne le vois pas.**<br>*You and the sergeant, at seven. Then Miss Lin Mei. Only her. The main door is the only door! And Mr Vassiliev? I don't see him.* 📌`AHF_PAS_VAS` |

### Objects (close-ups)

- **l'armoire** — `C6-HUB-OBJ-ARMOIRE` **Isidore Ménard** — **L'armoire. Elle n'est pas cassée. La boîte de « La Lune de Shanghai »… et les disques sans musique. Comptons : un, deux. Deux disques.**  
  *The cabinet. It isn't broken. The box of 'The Moon of Shanghai'… and the discs without music. Let's count: one, two. Two discs.* 📌`CIRE_2`
- **le disque de la boîte** — `C6-HUB-OBJ-DISQUE` **Isidore Ménard** — **Le disque de la boîte. Pas de numéro. Écoutons…**  
  *The disc from the box. No number. Let's listen…* 📌`DISQUE_VIOLON`
- **l'étiquette** — `C6-HUB-OBJ-ETIQ` **Isidore Ménard** — **L'étiquette du disque : « Musique : L. Bertin ».**  
  *The record's label: 'Music: L. Bertin'.* 📌`ETIQ_BERTIN`
- **la carte** — `C6-HUB-OBJ-CARTE` **Isidore Ménard** — **Par terre, près de l'armoire, une carte : « Disques Lotus. Rue de Nankin. Vendredi, dix heures. »**  
  *On the floor, near the cabinet, a card: 'Lotus Records. Nanking Road. Friday, ten o'clock.'* 📌`CARTE_LOTUS`
- **la fenêtre** — `C6-HUB-OBJ-FENETRE` **Isidore Ménard** — **La fenêtre est ouverte. Là-bas, dans le brouillard : l'horloge de la Douane.**  
  *The window is open. Over there, in the fog: the Customs House clock.* 📌`FENETRE`

### Montrer (show an object to someone)

- `DISQUE_VIOLON:OLG` → **Un disque de cire ? Épais ? … Oh ! Ce matin, chez moi, il y a treize disques. Treize ! Un disque épais. Sans étiquette.** — *A wax disc? Thick? … Oh! This morning, at my place, there are thirteen records. Thirteen! A thick record. With no label.* 📌`OLGA_13`
- `DISQUE_VIOLON:LIN` → **Ce violon… c'est Vassiliev. Personne ne joue comme lui.** — *That violin… it's Vassiliev. Nobody plays like him.* 📌`VIOLON_VAS`
- `DISQUE_VIOLON:BER` → **Un violon ! Moi, je ne joue pas du violon. Je joue… un peu de piano.** — *A violin! I don't play the violin. I play… a little piano.*
- `DISQUE_VIOLON:VAS` → **Un violon. À Shanghai, il y a beaucoup de violons.** — *A violin. In Shanghai there are lots of violins.*
- `DISQUE_VIOLON:AHF` → **Le carillon est dans le disque ! Écoutez bien, monsieur. Combien de fois ?** — *The chimes are in the record! Listen carefully, sir. How many times?*
- `CARTE_LOTUS:LIN` → **Disques Lotus… Oui, j'ai la même carte. Dans mon sac. Regardez. Monsieur Chen, le directeur de Lotus, veut ma voix. C'est un homme honnête. Mais je dis non.** — *Lotus Records… Yes, I have the same card. In my bag. Look. Mr Chen, the director of Lotus, wants my voice. He's an honest man. But I say no.* 📌`LIN_CARTE`
- `CARTE_LOTUS:BER` → **Lotus ! Ils veulent toutes mes chansons ! … Lin Mei, c'est votre carte ?** — *Lotus! They want all my songs! … Lin Mei, is this your card?*
- `CARTE_LOTUS:VAS` → **Une carte… Je ne sais pas.** — *A card… I don't know.*
- `CARTE_LOTUS:OLG` → **La rue de Nankin ? C'est de l'autre côté de l'avenue. La Concession internationale.** — *Nanking Road? It's on the other side of the avenue. The International Settlement.*
- `CARTE_LOTUS:AHF` → **Lotus ? Rue de Nankin ? Le tramway, et après, à pied. Je connais !** — *Lotus? Nanking Road? The tram, and then on foot. I know it!*
- `ETIQ_BERTIN:VAS` → **« Musique : L. Bertin »… Dix chansons. Dix ! Et sur les disques, jamais mon nom.** — *'Music: L. Bertin'… Ten songs. Ten! And on the records, never my name.* 📌`VAS_NOM`
- `ETIQ_BERTIN:LIN` → **Ce n'est pas juste. La musique est de Vassiliev.** — *It's not fair. The music is Vassiliev's.*
- `ETIQ_BERTIN:BER` → **Le studio paie tout. Alors, mon nom ! C'est normal.** — *The studio pays for everything. So, my name! It's normal.*
- `ETIQ_BERTIN:OLG` → **Pauvre Vassiliev. Toujours le nom d'un autre.** — *Poor Vassiliev. Always someone else's name.*
- `CIRE_2:BER` → **Deux disques sans musique ? Mais hier soir : trois ! Et l'armoire est fermée à clé. La clé de l'armoire : moi… et Vassiliev.** — *Two discs without music? But last night: three! And the cabinet is locked. The cabinet key: me… and Vassiliev.* 📌`CLES`
- `CIRE_2:VAS` → **La cire ? Je ne compte pas la cire, moi.** — *The wax? I don't count the wax.*
- `AHF_PAS_VAS:VAS` → **L'enfant ne voit pas bien. Il y a du brouillard !** — *The child doesn't see well. There's fog!*
- `AHF_PAS_VAS:AHF` → **Je vois très bien ! Je vois tous les tramways !** — *I see very well! I see all the trams!*
- `VAS_OLGA:VAS` → **Neuf heures moins le quart… Oui. Le tramway est lent.** — *A quarter to nine… Yes. The tram is slow.*
- `VAS_OLGA:AHF` → **Du quai à l'avenue Joffre ? Quinze minutes. Toujours !** — *From the quay to Avenue Joffre? Fifteen minutes. Always!* 📌`TRAM_15`
- `VAS_PART:AHF` → **Huit heures moins le quart ? Je ne vois pas Monsieur Vassiliev ! Et du quai à l'avenue Joffre, en tramway : quinze minutes.** — *A quarter to eight? I don't see Mr Vassiliev! And from the quay to Avenue Joffre, by tram: fifteen minutes.* 📌`TRAM_15`
- `VAS_PART:LIN` → **Oui. À huit heures moins le quart, il dit « Bonsoir ! ». Et il sort du studio.** — *Yes. At a quarter to eight, he says 'Good evening!'. And he goes out of the studio.*
- `VAS_PART:OLG` → **Huit heures moins le quart ? Mais il arrive chez moi à neuf heures moins le quart !** — *A quarter to eight? But he arrives at my place at a quarter to nine!*
- `VAS_OLGA:OLG` → **Neuf heures moins le quart. Et ce matin, mes disques… treize ! Un disque épais, sans étiquette.** — *A quarter to nine. And this morning, my records… thirteen! A thick record, with no label.* 📌`OLGA_13`
- `CIRE_2:OLG` → **Des disques de cire ? Épais ? … Chez moi, ce matin, il y a un disque épais. Treize disques !** — *Wax discs? Thick? … At my place this morning there's a thick record. Thirteen records!* 📌`OLGA_13`
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `LIN_PART` 🕗 **Lin Mei part du studio à huit heures. Elle entend le carillon : quatre fois, et huit BONG.** — *Lin Mei leaves the studio at eight. She hears the chimes: four times, and eight BONGs.*
- `LIN_REPETE` 🎹 **Avant huit heures, Lin Mei et Vassiliev répètent au piano. Pas de machine, pas de disque.** — *Before eight, Lin Mei and Vassiliev rehearse at the piano. No machine, no record.*
- `LIN_VAS` 👋 **Lin Mei : à huit heures moins le quart, Vassiliev dit « Bonsoir ! » et il sort du studio.** — *Lin Mei: at a quarter to eight, Vassiliev says 'Good evening!' and goes out of the studio.*
- `VAS_PART` 🗣️ **Vassiliev dit : « Je pars du studio à huit heures moins le quart. »** — *Vassiliev says: 'I leave the studio at a quarter to eight.'*
- `VAS_OLGA` ☕ **Olga : Vassiliev arrive au café, avenue Joffre, à neuf heures moins le quart.** — *Olga: Vassiliev arrives at the café, on Avenue Joffre, at a quarter to nine.*
- `TRAM_15` 🚋 **Ah-Fu : du quai à l'avenue Joffre, en tramway : quinze minutes. Toujours.** — *Ah-Fu: from the quay to Avenue Joffre, by tram: fifteen minutes. Always.*
- `CLES` 🔑 **L'armoire est fermée à clé. La clé de l'armoire : Bertin et Vassiliev.** — *The cabinet is locked. The cabinet key: Bertin and Vassiliev.*
- `PORTE_NUIT` 🚪 **À dix heures du soir, Bertin ferme la grande porte. La clé de la grande porte : lui seul.** — *At ten in the evening, Bertin locks the main door. The main door key: only he has it.*
- `AHF_PORTE` 📰 **Ah-Fu est en bas, à la grande porte, jusqu'à huit heures et quart.** — *Ah-Fu is downstairs, at the main door, until a quarter past eight.*
- `AHF_PAS_VAS` 🚫 **La grande porte, c'est la seule porte. Ah-Fu ne voit pas Vassiliev partir.** — *The main door is the only door. Ah-Fu doesn't see Vassiliev leave.*
- `CIRE_2` 🕯️ **Ce matin, dans l'armoire : deux disques sans musique. Hier soir : trois.** — *This morning, in the cabinet: two discs without music. Last night: three.*
- `DISQUE_VIOLON` 🎻 **Le disque de la boîte : un violon joue « La Lune de Shanghai ». Et on entend le carillon !** — *The disc in the box: a violin plays 'The Moon of Shanghai'. And you can hear the chimes!*
- `ETIQ_BERTIN` 🏷️ **L'étiquette dit : « Musique : L. Bertin ».** — *The label says: 'Music: L. Bertin'.*
- `CARTE_LOTUS` 🪷 **Par terre : une carte des Disques Lotus. « Vendredi, dix heures. »** — *On the floor: a Lotus Records card. 'Friday, ten o'clock.'*
- `FENETRE` 🪟 **La fenêtre du studio est ouverte. On entend le carillon de la Douane.** — *The studio window is open. You can hear the Customs House chimes.*
- `VIOLON_VAS` 🎻 **Lin Mei : ce violon, c'est Vassiliev. Personne ne joue comme lui.** — *Lin Mei: that violin is Vassiliev. Nobody plays like him.*
- `LIN_CARTE` 👜 **Lin Mei a sa carte des Disques Lotus dans son sac.** — *Lin Mei has her Lotus Records card in her bag.*
- `VAS_NOM` ✍️ **Vassiliev : dix chansons, et jamais son nom sur les disques.** — *Vassiliev: ten songs, and never his name on the records.*
- `OLGA_13` 💿 **Chez Olga, ce matin : treize disques. Un disque épais, sans étiquette.** — *At Olga's this morning: thirteen records. A thick record with no label.*

### Deductions (notebook)

**H1 · Le carillon** — unlocks with: FENETRE, DISQUE_VIOLON
- La fenêtre du studio est **[ouverte]** : on entend le carillon.  — options: ouverte / fermée
- Une fois, c'est **[et quart]**.  — options: et quart / et demie / moins le quart
- Deux fois, c'est **[et demie]**.  — options: et quart / et demie / moins le quart
- Trois fois, c'est **[moins le quart]**.  — options: et quart / et demie / moins le quart
- Dans le disque de la boîte, le carillon sonne **[une fois]**.  — options: une fois / deux fois / trois fois

**H2 · Le disque de la boîte** — unlocks with: CIRE_2, CLES, DISQUE_VIOLON, VIOLON_VAS
- Hier soir, après « La Lune de Shanghai » : **[trois]** disques sans musique.  — options: trois / cinq / deux
- Ce matin, il y a **[deux]** disques sans musique.  — options: deux / trois / quatre
- Alors, hier soir, quelqu'un fait **[un disque]**.  — options: un disque / deux disques / trois disques
- L'armoire n'est pas cassée. La clé de l'armoire : Bertin et **[Vassiliev]**.  — options: Vassiliev / Lin Mei / Olga
- Dans le disque de la boîte, on entend **[un violon]**.  — options: un violon / Lin Mei / un piano
- Ce violon, c'est **[Vassiliev]**.  — options: Vassiliev / Bertin / Ah-Fu

**H3 · L'heure du disque** — unlocks with: LIN_REPETE, LIN_PART, VAS_OLGA, PORTE_NUIT, DISQUE_VIOLON
- Avant huit heures, Lin Mei et Vassiliev répètent. Pas de **[machine]**.  — options: machine / piano / musique
- Lin Mei part à **[huit heures]**.  — options: huit heures / sept heures / huit heures et demie
- Vassiliev arrive chez Olga à **[neuf heures moins le quart]**.  — options: neuf heures moins le quart / huit heures et demie / huit heures moins le quart
- À neuf heures et quart, Vassiliev est **[chez Olga]**.  — options: chez Olga / au studio / au Cercle
- La nuit, après dix heures, la grande porte est **[fermée]**.  — options: fermée / ouverte
- Le disque de la boîte : le carillon sonne une fois. C'est à **[huit heures et quart]**.  — options: sept heures et quart / huit heures et quart / neuf heures et quart

**H4 · Huit heures moins le quart** — unlocks with: VAS_PART, LIN_VAS, AHF_PORTE, AHF_PAS_VAS, TRAM_15, VAS_OLGA
- Vassiliev dit : « Je pars à **[huit heures moins le quart]**. »  — options: huit heures moins le quart / huit heures / huit heures et quart
- Huit heures moins le quart, et quinze minutes de tramway : **[huit heures]**.  — options: huit heures / huit heures et demie / neuf heures moins le quart
- Mais Vassiliev arrive chez Olga à **[neuf heures moins le quart]**.  — options: neuf heures moins le quart / huit heures / huit heures moins le quart
- Ah-Fu est à la porte jusqu'à **[huit heures et quart]**.  — options: huit heures et quart / sept heures / huit heures moins le quart
- Pour sortir, il y a **[une porte]**.  — options: une porte / deux portes / trois portes
- Ah-Fu **[ne voit pas]** Vassiliev partir.  — options: ne voit pas / voit
- Alors, après « Bonsoir ! », Vassiliev reste **[en haut]**.  — options: en haut / dans la rue / chez Olga

**H5 · Pourquoi ?** — unlocks with: ETIQ_BERTIN, VAS_NOM, CARTE_LOTUS, LIN_CARTE
- Sur l'étiquette, la musique est de **[Bertin]**.  — options: Bertin / Vassiliev / Olga
- Mais le compositeur, c'est **[Vassiliev]**.  — options: Vassiliev / Bertin / Olga
- Vassiliev : dix chansons, et **[jamais]** son nom sur les disques.  — options: jamais / toujours
- La carte par terre : Disques Lotus, vendredi, à **[dix heures]**.  — options: dix heures / huit heures / midi
- Lin Mei a sa carte dans **[son sac]**.  — options: son sac / la boîte / l'armoire

**H6 · Le café d'Olga** — unlocks with: OLGA_13, VAS_OLGA
- Jeudi, à quatre heures, Olga a **[douze]** disques.  — options: douze / treize / dix
- Jeudi, à neuf heures moins le quart, **[Vassiliev]** arrive au café.  — options: Vassiliev / Lin Mei / Bertin
- Jeudi soir, à dix heures moins le quart, Olga a **[treize]** disques.  — options: treize / douze / onze
- Le disque numéro treize est épais. Comme un disque de **[cire]**.  — options: cire / papier / verre

**H7 · La montre de l'inspecteur** (bonus) — unlocks with: 
- Sur le quai, le carillon sonne une fois : il est trois heures **[et quart]**.  — options: et quart / et demie / moins le quart
- La montre de l'inspecteur dit : trois heures **[cinq]**.  — options: cinq / dix / vingt
- La montre a **[dix]** minutes de retard.  — options: dix / cinq / quinze

### La réunion

`C6-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Il est dix heures moins le quart. Écoutez bien.**  
  *Ladies and gentlemen… It's a quarter to ten. Listen carefully.*

`C6-REU-Q01` **Isidore Ménard** — **Hier soir, qui prend le disque de Lin Mei ?**  
  *Last night, who takes Lin Mei's record?*  → answer: **Vassiliev**

`C6-REU-Q02` **Isidore Ménard** — **Et maintenant, le disque de Lin Mei… il est où ?**  
  *And now, Lin Mei's record… where is it?*  → answer: **chez Olga, avec les disques russes**

`C6-REU-Q04` **Isidore Ménard** — **Et le disque de la boîte : Vassiliev fait ce disque à quelle heure ?**  
  *And the disc in the box: at what time does Vassiliev make it?*  → answer: **à huit heures et quart**

`C6-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C6-S08 · La solution — 9h45

> Setting: `studio6` · present: Isidore Ménard, Brigadier Nguyen, Monsieur Bertin, Lin Mei, Vassiliev, Madame Olga, Ah-Fu

- `C6-S08-ISI-01` **Isidore Ménard** — **Hier soir, à six heures et demie, Lin Mei chante. Le disque est parfait. Il va dans la boîte.**  
  *Last night at half past six, Lin Mei sings. The record is perfect. It goes into the box.*
- `C6-S08-ISI-02` **Isidore Ménard** — **Cinq disques sans musique. Deux prises. Il reste trois disques.**  
  *Five discs without music. Two takes. Three discs are left.*
- `C6-S08-ISI-03` **Isidore Ménard** — **Ce matin : deux disques. Alors, la nuit, quelqu'un fait un disque. Ici.**  
  *This morning: two discs. So in the night, someone makes a record. Here.*
- `C6-S08-ISI-04` **Isidore Ménard** — **Un disque avec un violon. Et un violon comme ça, à Shanghai… c'est Vassiliev.**  
  *A record with a violin. And a violin like that, in Shanghai… is Vassiliev.*
- `C6-S08-VAS-01` **Vassiliev** — **Un violon, c'est un violon.**  
  *A violin is a violin.*  [Cold.]
- `C6-S08-ISI-05` **Isidore Ménard** — **Mais ce disque dit l'heure. Le carillon ! Écoutez !**  
  *But this record tells the time. The chimes! Listen!*  [Lowers the needle onto the disc from the box.]
- ⚙️ *scene change: {"carillon": [1, 0, 7.1]}*
- `C6-S08-AHF-01` **Ah-Fu** — **Une fois ! Et quart !**  
  *Once! Quarter past!*
- ⚙️ *scene change: {"carillon": null}*
- `C6-S08-ISI-06` **Isidore Ménard** — **Et quart… Mais quelle heure ?**  
  *Quarter past… But which hour?*
- `C6-S08-ISI-07` **Isidore Ménard** — **Avant huit heures, Lin Mei est là. Pas de machine. Pas de disque.**  
  *Before eight, Lin Mei is here. No machine. No record.*
- `C6-S08-LIN-01` **Lin Mei** — **Nous répétons au piano. C'est tout.**  
  *We rehearse at the piano. That's all.*
- `C6-S08-ISI-08` **Isidore Ménard** — **À huit heures, Lin Mei part. Ah-Fu compte les BONG.**  
  *At eight, Lin Mei leaves. Ah-Fu counts the BONGs.*
- `C6-S08-ISI-09` **Isidore Ménard** — **Et à neuf heures moins le quart, Vassiliev arrive chez Olga.**  
  *And at a quarter to nine, Vassiliev arrives at Olga's.*
- `C6-S08-OLG-01` **Madame Olga** — **Neuf heures moins le quart. Ma pendule ne ment pas.**  
  *A quarter to nine. My clock doesn't lie.*  [Sadly.]
- `C6-S08-ISI-17` **Isidore Ménard** — **Sept heures et quart ? Non : Lin Mei est là. Neuf heures et quart ? Non : Vassiliev est chez Olga.**  
  *A quarter past seven? No: Lin Mei is here. A quarter past nine? No: Vassiliev is at Olga's.*
- `C6-S08-ISI-10` **Isidore Ménard** — **Alors, le carillon sonne une fois… à huit heures et quart !**  
  *So the chimes ring once… at a quarter past eight!*
- `C6-S08-ISI-11` **Isidore Ménard** — **Monsieur Vassiliev, vous dites : je pars à huit heures moins le quart.**  
  *Mr Vassiliev, you say: I leave at a quarter to eight.*
- `C6-S08-ISI-12` **Isidore Ménard** — **Mais Ah-Fu est en bas, à la grande porte. C'est la seule porte. Et Ah-Fu ne vous voit pas.**  
  *But Ah-Fu is downstairs, at the main door. It's the only door. And Ah-Fu doesn't see you.*
- `C6-S08-AHF-02` **Ah-Fu** — **Après sept heures, je vois seulement Mademoiselle Lin Mei !**  
  *After seven, I only see Miss Lin Mei!*
- `C6-S08-ISI-13` **Isidore Ménard** — **Vous dites « Bonsoir ! » à Lin Mei… et vous restez en haut. Pas dans la rue.**  
  *You say 'Good evening!' to Lin Mei… and you stay upstairs. Not in the street.*
- `C6-S08-ISI-14` **Isidore Ménard** — **À huit heures et quart, vous faites un disque de violon. Pour la boîte.**  
  *At a quarter past eight, you make a violin record. For the box.*
- `C6-S08-ISI-15` **Isidore Ménard** — **Et le disque de Lin Mei… dans votre carton. Chez Olga. Avec les disques russes.**  
  *And Lin Mei's record… in your portfolio. To Olga's. With the Russian records.*
- `C6-S08-ISI-18` **Isidore Ménard** — **Et la carte de Lotus, par terre… c'est votre carte, monsieur Vassiliev.**  
  *And the Lotus card on the floor… it's your card, Mr Vassiliev.*
- `C6-S08-OLG-02` **Madame Olga** — **Chez moi ? Le disque épais ! Treize disques !**  
  *At my place? The thick record! Thirteen records!*
- `C6-S08-ISI-16` **Isidore Ménard** — **Où cacher un disque ? Avec les disques !**  
  *Where do you hide a record? With the records!*  [Very pleased with himself.]
- `C6-S08-VAS-02` **Vassiliev** — **… Oui. C'est moi.**  
  *… Yes. It's me.*  [A long silence. Very quietly.]
- `C6-S08-VAS-03` **Vassiliev** — **Dix chansons. Dix ! Et sur les disques, jamais mon nom. Toujours « Bertin ».**  
  *Ten songs. Ten! And on the records, never my name. Always 'Bertin'.*
- `C6-S08-VAS-04` **Vassiliev** — **Monsieur Chen, des Disques Lotus, dit : « Chez nous, votre nom. » Mais il ne sait pas : ce disque est volé.**  
  *Mr Chen, of Lotus Records, says: 'With us, your name.' But he doesn't know: this record is stolen.*
- `C6-S08-VAS-05` **Vassiliev** — **Le disque de la boîte… c'est ma signature. C'est ma musique.**  
  *The disc in the box… is my signature. It's my music.*
- `C6-S08-BER-01` **Monsieur Bertin** — **Voleur ! Brigadier, arrêtez-le !**  
  *Thief! Sergeant, arrest him!*  [Purple.]
- `C6-S08-VAS-06` **Vassiliev** — **Pardon, Lin Mei.**  
  *Forgive me, Lin Mei.*  [He grabs his violin case and runs out of the door.]
- ⚙️ *scene change: {"who": ["ISI", "NGU", "BER", "LIN", "OLG", "AHF"]}*
- `C6-S08-NGU-01` **Brigadier Nguyen** — **Il part ! Chez Olga ! Vite !**  
  *He's leaving! To Olga's! Quick!*

## C6-S09 · La frontière — 10h00

> Setting: `avenue6` · present: Isidore Ménard, Brigadier Nguyen, Ah-Fu

- `C6-S09-AHF-01` **Ah-Fu** — **Le tramway ! Ding ding ! Vite, monsieur !**  
  *The tram! Ding ding! Quick, sir!*
- ⚙️ *scene change: {"who": ["ISI", "NGU", "AHF", "VAS"], "pose": {"VAS": "disque"}, "vasFar": true}*
- `C6-S09-NGU-01` **Brigadier Nguyen** — **Là ! Vassiliev ! Avec le disque !**  
  *There! Vassiliev! With the record!*  [Across the avenue, a tall figure in a worn coat clutches a thick record in a plain cardboard sleeve.]
- ⚙️ *scene change: {"pose": {"VAS": "disque", "NGU": "stop"}}*
- `C6-S09-NGU-02` **Brigadier Nguyen** — **Il traverse l'avenue Édouard-VII… Je ne peux pas. Là-bas, ce n'est pas ma police.**  
  *He's crossing Avenue Édouard-VII… I can't. Over there, it isn't my police.*  [Stops dead at the kerb, furious.]  
  ↳ *Pardon ?* → **Là-bas : pas ma police. Je ne peux pas.**
- `C6-S09-ISI-01` **Isidore Ménard** — **Vous, non. Mais moi… ici, je ne suis pas policier. Je suis… un touriste !**  
  *You can't. But me… here, I'm not a policeman. I'm… a tourist!*  [Raises his umbrella like a flag and crosses the tram lines with long strides.]
- ⚙️ *scene change: {"carillon": [4, 10]}*
- `C6-S09-AHF-02` **Ah-Fu** — **Quatre fois… et dix BONG ! Dix heures !**  
  *Four times… and ten BONGs! Ten o'clock!*
- ⚙️ *scene change: {"carillon": null, "vasFar": false}*
- `C6-S09-ISI-02` **Isidore Ménard** — **Dix heures, monsieur Vassiliev. Monsieur Chen attend. Vous allez chez lui ?**  
  *Ten o'clock, Mr Vassiliev. Mr Chen is waiting. Are you going to him?*  [Gently, standing beside him on the far side.]
- `C6-S09-VAS-01` **Vassiliev** — **Je… je ne sais pas.**  
  *I… I don't know.*
- `C6-S09-ISI-03` **Isidore Ménard** — **Votre nom… sur un disque volé ? C'est ça que vous voulez ?**  
  *Your name… on a stolen record? Is that what you want?*
- `C6-S09-VAS-02` **Vassiliev** — **Non.**  
  *No.*  [Looks at the box in his hands for a long time.]
- ⚙️ *scene change: {"who": ["ISI", "NGU", "AHF", "VAS", "LIN", "BER"]}*
- `C6-S09-LIN-01` **Lin Mei** — **Vassiliev ! Votre musique est belle. Ne volez pas : signez !**  
  *Vassiliev! Your music is beautiful. Don't steal: sign!*  [Out of breath, arriving with Bertin.]
- `C6-S09-ISI-04` **Isidore Ménard** — **Monsieur Bertin… une nouvelle étiquette, peut-être ?**  
  *Mr Bertin… a new label, perhaps?*
- `C6-S09-BER-01` **Monsieur Bertin** — **Une nouvelle étiquette ? … Bon. Bon ! « Musique : V. Vassiliev ».**  
  *A new label? … All right. All right! 'Music: V. Vassiliev'.*  [Grumbling, then, to his own surprise, sincere.]
- `C6-S09-VAS-03` **Vassiliev** — **Merci.**  
  *Thank you.*  [He walks back across the avenue and gives the record to Lin Mei.]
- ⚙️ *scene change: {"pose": {"VAS": "standing"}}*
- `C6-S09-NGU-03` **Brigadier Nguyen** — **Monsieur Vassiliev, le disque est là. Mais demain : au bureau de police. Et des excuses.**  
  *Mr Vassiliev, the record is here. But tomorrow: the police station. And apologies.*  [Firm, but not unkind.]
- `C6-S09-VAS-04` **Vassiliev** — **Oui, brigadier.**  
  *Yes, sergeant.*
- `C6-S09-ISI-05` **Isidore Ménard** — **Et maintenant… vite, à l'usine !**  
  *And now… quick, to the factory!*

## C6-S10 · Une semaine après — 20h00

> Setting: `cafe6` · present: Isidore Ménard, Brigadier Nguyen, Madame Olga, Lin Mei, Vassiliev, Monsieur Bertin, Ah-Fu

- `C6-S10-OLG-01` **Madame Olga** — **Silence ! Le disque !**  
  *Silence! The record!*  [Winds the café gramophone with great ceremony.]
- `C6-S10-LIN-01` **Lin Mei** — **« Musique : V. Vassiliev. » Enfin !**  
  *'Music: V. Vassiliev.' At last!*  [Reads the label aloud, beaming.]
- `C6-S10-VAS-01` **Vassiliev** — **Mon nom… sur un disque.**  
  *My name… on a record.*  [Holds the record up to the light. His eyes shine.]
- ⚙️ *scene change: {"label": null, "place": "fin6"}*
- `C6-S10-BER-01` **Monsieur Bertin** — **Mille disques ! Toute la Concession danse !**  
  *A thousand records! The whole Concession is dancing!*
- `C6-S10-AHF-01` **Ah-Fu** — **Et moi, je vends le disque avec le journal !**  
  *And I sell the record with the newspaper!*
- `C6-S10-NGU-01` **Brigadier Nguyen** — **Alors, monsieur Ménard… Shanghai, c'est le mystère ?**  
  *So, Mr Ménard… is Shanghai mystery?*
- `C6-S10-ISI-01` **Isidore Ménard** — **Non, Nguyen. Shanghai, c'est un tramway, une chanson… et une horloge.**  
  *No, Nguyen. Shanghai is a tram, a song… and a clock.*
- `C6-S10-OLG-02` **Madame Olga** — **Et maintenant… on danse ! Inspecteur, venez !**  
  *And now… we dance! Inspector, come!*  [Grabs Isidore by both hands.]
- `C6-S10-ISI-02` **Isidore Ménard** — **Moi ? Danser ? Oh là là…**  
  *Me? Dance? Oh dear…*  [He dances. Badly. Happily.]

## C6-S11 · Le dernier jour — 12h00

> Setting: `fin6b` · present: 

- `C6-S11-ISI-01` **Isidore Ménard** — **Le dernier jour à Shanghai. Mon bateau part à une heure.**  
  *My last day in Shanghai. My boat leaves at one.*  [A small, steamy dumpling restaurant in the old town. Isidore sits at a wooden table, his suitcase at his feet.]
- `C6-S11-AHF-01` **Ah-Fu** — **Monsieur, avant le bateau : des petits raviolis de Shanghai !**  
  *Sir, before the boat: little Shanghai dumplings!*  [Sets a round bamboo basket on the table and lifts the lid: steam.]
- `C6-S11-ISI-02` **Isidore Ménard** — **Des raviolis ? Qu'est-ce que c'est ?**  
  *Dumplings? What are they?*
- `C6-S11-AHF-02` **Ah-Fu** — **Des petits raviolis… avec de la soupe dedans !**  
  *Little dumplings… with soup inside!*
- `C6-S11-ISI-03` **Isidore Ménard** — **De la soupe… dans un ravioli ? C'est un mystère !**  
  *Soup… inside a dumpling? It's a mystery!*  [One eyebrow all the way up.]
- `C6-S11-NGU-01` **Brigadier Nguyen** — **Voilà les baguettes, monsieur.**  
  *Here are the chopsticks, sir.*  [Hands him two chopsticks.]
- `C6-S11-ISI-04` **Isidore Ménard** — **Des baguettes ? Mais ce n'est pas du pain !**  
  *Baguettes? But that's not bread!*  [Turns the chopsticks over, baffled: in French, a baguette is also a loaf.]
- `C6-S11-AHF-03` **Ah-Fu** — **Une baguette, deux baguettes. Comme ça ! Et la cuillère, en dessous.**  
  *One chopstick, two chopsticks. Like this! And the spoon underneath.*  [Shows him, very serious, like a little schoolmaster.]
- `C6-S11-ISI-05` **Isidore Ménard** — **Un, deux… Oh ! Le ravioli tombe !**  
  *One, two… Oh! The dumpling falls!*  [The dumpling escapes and lands back in the basket.]
- `C6-S11-NGU-02` **Brigadier Nguyen** — **Doucement, monsieur. Doucement.**  
  *Gently, sir. Gently.*  [Laughing.]
- `C6-S11-ISI-06` **Isidore Ménard** — **Ah ! … Aïe, c'est chaud ! … Mmm. Délicieux !**  
  *Ah! … Ouch, it's hot! … Mmm. Delicious!*  [Got it. The hot soup surprises him, then he beams.]
- `C6-S11-AHF-04` **Ah-Fu** — **Vous voyez ? La soupe est dedans. Ce n'est pas un mystère !**  
  *You see? The soup is inside. It's not a mystery!*
- ⚙️ *scene change: {"carillon": [1, 0]}*
- `C6-S11-AHF-05` **Ah-Fu** — **Une fois ! Midi et quart, monsieur !**  
  *Once! A quarter past twelve, sir!*
- ⚙️ *scene change: {"carillon": null, "time": "12h15"}*
- `C6-S11-ISI-07` **Isidore Ménard** — **Midi et quart… Encore un ravioli. Le bateau peut attendre !**  
  *A quarter past twelve… One more dumpling. The boat can wait!*  [Takes one more, very carefully this time.]

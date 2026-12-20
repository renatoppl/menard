# Les Enquêtes de l'inspecteur Ménard — Affaire n° 4 : Les Treize Desserts

*Aubagne, Noël 1934. Il fait froid. Le mistral souffle.* · Niveau A1+ · generated from `script/case4.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C4-S01 · La gare d'Aubagne — 15h00

> Setting: `gare_aubagne` · present: Isidore Ménard

- `C4-S01-ISI-01` **Isidore Ménard** — **Bonjour ! C'est moi, l'inspecteur Ménard.**  
  *Hello! It's me, Inspector Ménard.*  [Tips his bowler hat, and immediately has to hold it on: a gust of wind.]
- `C4-S01-ISI-02` **Isidore Ménard** — **Je suis en Provence. À Aubagne. Et c'est Noël !**  
  *I'm in Provence. In Aubagne. And it's Christmas!*  [Arms wide.]  
  ↳ *Pardon ?* → **La Provence… Aubagne… Noël !**
- `C4-S01-ISI-03` **Isidore Ménard** — **Et regardez : le soleil ! Il ne pleut pas ! Incroyable !**  
  *And look: the sun! It's not raining! Incredible!*  [Looks up at the hard blue sky, amazed.]
- ⚙️ *scene change: {"who": ["ISI", "TOT"], "pose": {"TOT": "winter"}}*
- `C4-S01-TOT-01` **Toto** — **Inspecteur ! Votre chapeau !**  
  *Inspector! Your hat!*  [A huge gust: the bowler takes off. Toto jumps and catches it.]
- `C4-S01-ISI-04` **Isidore Ménard** — **Oh là là ! Quel vent ! Merci, Toto.**  
  *Oh my! What a wind! Thank you, Toto.*  [Jams the hat back on with both hands.]
- `C4-S01-TOT-02` **Toto** — **C'est le mistral ! Maman dit : en Provence, il y a le mistral.**  
  *It's the mistral! Mum says: in Provence there's the mistral.*
- ❓ `C4-S01-Q01` **Isidore Ménard** — **Il pleut ? Ou il y a du vent ?**  
  *Is it raining? Or is it windy?*  
  options: 🌧️ Il pleut. · ✅ 🌬️ Il y a du vent.
  - if wrong: `C4-S01-ISI-W01` **Isidore Ménard** — **Non… Regardez : le soleil. Et le vent !**  
  *No… Look: the sun. And the wind!*
- `C4-S01-ISI-05` **Isidore Ménard** — **Toto va chez son grand-père. Pour Noël.**  
  *Toto is going to his grandfather's. For Christmas.*  [To the player, confidentially.]
- `C4-S01-TOT-03` **Toto** — **Mon grand-père… Pépé. Je ne connais pas Pépé.**  
  *My grandfather… Pépé. I don't know Pépé.*  [Suddenly shy.]
- `C4-S01-ISI-06` **Isidore Ménard** — **Moi, je suis professeur. Et aujourd'hui… je suis le taxi de Toto !**  
  *Me, I'm a teacher. And today… I'm Toto's taxi!*  [Very pleased with his joke.]
- `C4-S01-TOT-06` **Toto** — **Aubagne… Inspecteur, regardez ! Aubagne, c'est sur les enveloppes de Maman !**  
  *Aubagne… Inspector, look! Aubagne is on Mum's envelopes!*  [Points at the station sign, delighted.]
- `C4-S01-TOT-07` **Toto** — **Chaque mois, Maman a une enveloppe. Sans nom. Avec de l'argent !**  
  *Every month Mum gets an envelope. No name. With money!*  [Happy chatter, hopping from foot to foot.]
- `C4-S01-TOT-08` **Toto** — **Maman dit : c'est un ange. Un ange de Provence !**  
  *Mum says: it's an angel. An angel from Provence!*
- `C4-S01-ISI-08` **Isidore Ménard** — **Un ange ! En Provence, il y a le mistral… et des anges !**  
  *An angel! In Provence there's the mistral… and angels!*  [Amused, holding his hat on. A joke, nothing more.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "TIT"], "pose": {"TOT": "winter", "TIT": "lamb"}}*
- `C4-S01-TIT-01` **Titin** — **Bonjour ! Je suis Titin. Le berger. Et voilà mon agneau !**  
  *Hello! I'm Titin. The shepherd. And here's my lamb!*  [Warm, rough, slow. The lamb bleats.]
- `C4-S01-TOT-04` **Toto** — **Un agneau ! Bonjour, l'agneau !**  
  *A lamb! Hello, lamb!*
- `C4-S01-TIT-07` **Titin** — **Ce soir, l'agneau va à la messe de minuit. Là, à l'église !**  
  *Tonight the lamb is going to midnight mass. There, at the church!*  [Points at the church tower just behind the station.]  
  ↳ *Pardon ?* → **Ce soir… l'agneau… la messe… là, à l'église !**
- `C4-S01-TIT-03` **Titin** — **Et vous, Toto ? Peuchère ! Pépé vous attend !**  
  *And you, Toto? Goodness! Pépé is waiting for you!*
- `C4-S01-ISI-07` **Isidore Ménard** — **Le mas, c'est loin ?**  
  *Is the farmhouse far?*
- `C4-S01-TIT-04` **Titin** — **Le mas, c'est la maison de Pépé. Par la route : quinze minutes.**  
  *The mas is Pépé's house. By the road: fifteen minutes.*  [Points along the white road.]
- `C4-S01-TOT-05` **Toto** — **Et ce petit chemin ?**  
  *And this little path?*  [Points to a narrow path between the olive trees.]
- `C4-S01-TIT-05` **Titin** — **Le chemin des oliviers ? Plus court : dix minutes.**  
  *The olive-grove path? Shorter: ten minutes.*
- ❓ `C4-S01-Q02` **Isidore Ménard** — **Le chemin des oliviers : dix minutes ou quinze minutes ?**  
  *The olive-grove path: ten minutes or fifteen minutes?*  
  options: ✅ 🫒 dix minutes · 🛣️ quinze minutes
  - if wrong: `C4-S01-ISI-W02` **Isidore Ménard** — **Non… Titin dit : plus court. Dix minutes.**  
  *No… Titin says: shorter. Ten minutes.*
- `C4-S01-TIT-06` **Titin** — **Mais avec l'agneau… la route ! En route !**  
  *But with the lamb… the road! Let's go!*

## C4-S02 · Le mas — 16h00

> Setting: `mas` · present: Pépé Fortuné, Toto, Isidore Ménard

- `C4-S02-PEP-01` **Pépé Fortuné** — **Toto ? Mon petit Toto !**  
  *Toto? My little Toto!*  [Pépé gets up from his armchair, slowly. A silence. Then he opens his arms.]
- `C4-S02-TOT-01` **Toto** — **…Pépé ?**  
  *…Pépé?*  [Shy, then he runs to him.]
- `C4-S02-PEP-02` **Pépé Fortuné** — **Neuf ans… Neuf ans, je ne parle pas à ta maman. Et maintenant… tu es là.**  
  *Nine years… For nine years I haven't spoken to your mum. And now… you're here.*  [Gruff, moved, hiding it.]  
  ↳ *Pardon ?* → **Ta maman et moi… fâchés. Neuf ans. Mais toi, tu es là !**
- `C4-S02-PEP-03` **Pépé Fortuné** — **Regarde ! Pour toi. Un sapin ! Comme dans le Nord !**  
  *Look! For you. A Christmas tree! Like in the North!*  [Points at the huge bare tree that reaches the beams.]
- `C4-S02-TOT-02` **Toto** — **Il est grand ! Très grand !**  
  *It's big! Very big!*
- ❓ `C4-S02-Q01` **Isidore Ménard** — **Le sapin est grand ou petit ?**  
  *Is the tree big or small?*  
  options: ✅ 🌲 grand · 🌱 petit
  - if wrong: `C4-S02-ISI-W01` **Isidore Ménard** — **Petit ? Regardez ! Il touche le plafond !**  
  *Small? Look! It touches the ceiling!*
- ⚙️ *scene change: {"who": ["PEP", "CLA", "TOT", "ISI"]}*
- `C4-S02-CLA-01` **Tante Clarisse** — **Un sapin… En Provence, c'est la crèche. Pas le sapin.**  
  *A Christmas tree… In Provence it's the crib. Not the tree.*  [Disapproving, but she smiles at Toto.]
- `C4-S02-PEP-04` **Pépé Fortuné** — **C'est pour Toto ! Zou !**  
  *It's for Toto! Come on!*  [Taps his cane on the floor. End of discussion.]
- `C4-S02-PEP-05` **Pépé Fortuné** — **Voilà ma famille. Clarisse, ma fille. Elle fait tout ici.**  
  *Here's my family. Clarisse, my daughter. She does everything here.*
- `C4-S02-CLA-02` **Tante Clarisse** — **Bonjour, monsieur l'inspecteur. Bonjour, Toto.**  
  *Hello, inspector. Hello, Toto.*  [Precise, polite.]
- ⚙️ *scene change: {"who": ["PEP", "CLA", "GTN", "MIR", "TOT", "ISI"]}*
- `C4-S02-GTN-01` **Oncle Gaston** — **Et moi, c'est Gaston ! Le fils. De Marseille ! Vous aimez le nougat ?**  
  *And I'm Gaston! The son. From Marseille! Do you like nougat?*  [Mouth full, offering a piece.]
- `C4-S02-GTN-02` **Oncle Gaston** — **Moi, je viens une fois par an. À Noël !**  
  *Me, I come once a year. At Christmas!*  [Laughing, mouth full.]
- `C4-S02-MIR-01` **Mireille** — **Bonjour… Je suis Mireille. La fille de Gaston.**  
  *Hello… I'm Mireille. Gaston's daughter.*  [Shy.]
- `C4-S02-PEP-06` **Pépé Fortuné** — **Et ça, c'est mon coffre. Et voilà ma clé.**  
  *And that's my strongbox. And here's my key.*  [Taps the small iron key on a red ribbon round his neck, then the strongbox at the foot of the tree.]
- `C4-S02-PEP-07` **Pépé Fortuné** — **Ma clé est toujours sur moi. Toujours !**  
  *My key is always on me. Always!*
- `C4-S02-ISI-01` **Isidore Ménard** — **Toujours ? La nuit aussi ?**  
  *Always? At night too?*  [One eyebrow up.]
- `C4-S02-PEP-09` **Pépé Fortuné** — **La nuit aussi ! Dans le coffre, il y a mon argent. L'argent des santons.**  
  *At night too! In the strongbox there's my money. The santon money.*
- `C4-S02-PEP-10` **Pépé Fortuné** — **Et mon cahier. Moi, l'argent, je ne compte pas. J'écris dans le cahier !**  
  *And my account book. Me, I don't count the money. I write in the book!*  [Proud of his system.]
- `C4-S02-ISI-03` **Isidore Ménard** — **Un cahier : on écrit les chiffres. Moi, je compte tout !**  
  *An account book: you write the figures in it. Me, I count everything!*  [Teacher's voice, to the player; then, proudly.]
- ❓ `C4-S02-Q02` **Isidore Ménard** — **Où est la clé de Pépé ?**  
  *Where is Pépé's key?*  
  options: ✅ 🧓 sur Pépé · 🍽️ sur la table · 🧰 dans le coffre
  - if wrong: `C4-S02-ISI-W02` **Isidore Ménard** — **Non… Regardez : le ruban rouge. Sur Pépé !**  
  *No… Look: the red ribbon. On Pépé!*
- `C4-S02-CLA-03` **Tante Clarisse** — **Pépé, vos gouttes. Une bouteille neuve. Sur la cheminée, comme toujours !**  
  *Pépé, your drops. A new bottle. On the mantelpiece, as always!*  [She sets a brand-new little bottle of sleeping drops on the mantelpiece, where it always stands.]
- `C4-S02-PEP-11` **Pépé Fortuné** — **Cinq gouttes le soir, et au lit. Je sais, je sais !**  
  *Five drops in the evening, and off to bed. I know, I know!*  [Grumbling.]
- `C4-S02-ISI-04` **Isidore Ménard** — **Des gouttes… pour dormir.**  
  *Drops… for sleeping.*  [To the player.]

## C4-S03 · Le sapin — 17h00

> Setting: `mas` · present: Toto, Isidore Ménard

- ⚙️ *scene change: {"bells": 5}*
- `C4-S03-ISI-08` **Isidore Ménard** — **Écoutez ! Les cloches du village.**  
  *Listen! The village bells.*  [Far off across the hills, the church bells ring the hour.]
- `C4-S03-TOT-07` **Toto** — **Un, deux, trois, quatre, cinq ! Cinq heures !**  
  *One, two, three, four, five! Five o'clock!*  [Counting the strokes on his fingers.]
- ⚙️ *scene change: {"bells": false}*
- `C4-S03-ISI-01` **Isidore Ménard** — **Toto, on décore le sapin ! Voilà les boules dorées.**  
  *Toto, let's decorate the tree! Here are the gold baubles.*  [Opens a box of gold glass baubles on red ribbons.]
- ⚙️ *scene change: {"baubles": 3}*
- `C4-S03-ISI-02` **Isidore Ménard** — **Comptons. Une, deux, trois…**  
  *Let's count. One, two, three…*
- ⚙️ *scene change: {"baubles": 7}*
- `C4-S03-TOT-01` **Toto** — **…quatre, cinq, six, sept…**  
  *…four, five, six, seven…*  [Hangs each one as he counts.]
- ⚙️ *scene change: {"baubles": 12}*
- `C4-S03-TOT-02` **Toto** — **…huit, neuf, dix, onze, douze ! Douze boules !**  
  *…eight, nine, ten, eleven, twelve! Twelve baubles!*
- `C4-S03-ISI-03` **Isidore Ménard** — **Douze boules dorées. Très bien.**  
  *Twelve gold baubles. Very good.*
- ❓ `C4-S03-Q01` **Isidore Ménard** — **Combien de boules dorées ?**  
  *How many gold baubles?*  
  options: 🔟 dix · ✅ 🎄 douze · ✨ treize
  - if wrong: `C4-S03-ISI-W01` **Isidore Ménard** — **Non… Comptez encore : une, deux, trois…**  
  *No… Count again: one, two, three…*
- ⚙️ *scene change: {"candles": 12}*
- `C4-S03-ISI-04` **Isidore Ménard** — **Et douze bougies.**  
  *And twelve candles.*  [Clips small white wax candles onto the branches.]
- `C4-S03-ISI-05` **Isidore Ménard** — **Et l'étoile… en haut !**  
  *And the star… on top!*  [Everyone would need a ladder. Isidore simply reaches up and sets the star on the very top.]
- ⚙️ *scene change: {"star": true}*
- `C4-S03-TOT-03` **Toto** — **Inspecteur ! Vous êtes grand comme le sapin !**  
  *Inspector! You're as tall as the tree!*  [Delighted.]
- `C4-S03-ISI-06` **Isidore Ménard** — **Grand comme le sapin… Merci, Toto.**  
  *As tall as the tree… Thank you, Toto.*  [Dry.]
- ⚙️ *scene change: {"who": ["CLA", "TOT", "ISI"]}*
- `C4-S03-CLA-01` **Tante Clarisse** — **Toto. Un jeu. Ferme les yeux.**  
  *Toto. A game. Close your eyes.*  [She unhooks the little gold thimble from her belt. Light, playful.]
- `C4-S03-TOT-04` **Toto** — **Ils sont fermés !**  
  *They're closed!*  [Hands over his eyes.]
- ⚙️ *scene change: {"thimble": true}*
- `C4-S03-CLA-02` **Tante Clarisse** — **Où est mon dé ? Cherche !**  
  *Where's my thimble? Look for it!*  [She has hung it among the baubles.]
- 👁 `C4-S03-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C4-S03-TOT-05` **Toto** — **Là ! Dans le sapin ! Comme une boule !**  
  *There! In the tree! Like a bauble!*  [Triumphant.]
- ⚙️ *scene change: {"thimble": false}*
- `C4-S03-CLA-03` **Tante Clarisse** — **Bravo, Toto !**  
  *Well done, Toto!*  [Back to business at once.]
- `C4-S03-CLA-04` **Tante Clarisse** — **Les bougies : on les allume ce soir. Pas avant !**  
  *The candles: we light them tonight. Not before!*
- ⚙️ *scene change: {"who": ["TOT", "ISI"]}*
- `C4-S03-TOT-06` **Toto** — **Je dessine le sapin. Pour maman !**  
  *I'm drawing the tree. For mum!*  [Crayons out, tongue between his teeth.]
- `C4-S03-ISI-07` **Isidore Ménard** — **Un très beau dessin. Avec douze boules.**  
  *A very nice drawing. With twelve baubles.*

## C4-S04 · L'atelier de Pépé — 17h30

> Setting: `atelier4` · present: Pépé Fortuné, Toto, Isidore Ménard

- `C4-S04-PEP-01` **Pépé Fortuné** — **Mon atelier. Ici, je fais les santons.**  
  *My workshop. Here I make the santons.*  [Proud, gentle.]
- `C4-S04-ISI-01` **Isidore Ménard** — **Les santons… Ce sont les petits personnages de la crèche.**  
  *Santons… They're the little figures of the Christmas crib.*  [To the player.]
- `C4-S04-TOT-01` **Toto** — **Un berger ! Un boulanger ! Un mouton !**  
  *A shepherd! A baker! A sheep!*  [Running along the shelves.]
- 👁 `C4-S04-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C4-S04-TOT-02` **Toto** — **Et là ? Sous le drap ?**  
  *And there? Under the cloth?*  [Points at a tall figure hidden under a white cloth on a high shelf.]
- `C4-S04-PEP-02` **Pépé Fortuné** — **Ça ? Secret ! C'est pour demain.**  
  *That? Secret! It's for tomorrow.*  [A wink.]
- `C4-S04-TOT-03` **Toto** — **Oh ! Regardez ce santon ! Il est très beau !**  
  *Oh! Look at this santon! It's very beautiful!*  [He has found a small figure hidden behind a lump of clay.]
- `C4-S04-PEP-03` **Pépé Fortuné** — **Ce santon… ce n'est pas moi. Qui fait ce santon ?**  
  *This santon… it isn't mine. Who makes this santon?*  [Turns it in his fingers, astonished.]
- ⚙️ *scene change: {"who": ["PEP", "MIR", "TOT", "ISI"]}*
- `C4-S04-MIR-01` **Mireille** — **…C'est moi, Pépé.**  
  *…It's me, Pépé.*  [Blushing.]
- `C4-S04-PEP-04` **Pépé Fortuné** — **Toi, Mireille ? Tu fais des santons ?**  
  *You, Mireille? You make santons?*
- `C4-S04-MIR-02` **Mireille** — **Oui. La nuit. En secret.**  
  *Yes. At night. In secret.*
- `C4-S04-PEP-05` **Pépé Fortuné** — **Il est beau. Très beau. Tu es une santonnière, Mireille !**  
  *It's beautiful. Very beautiful. You're a santon-maker, Mireille!*  [Moved, tears in his eyes.]
- ❓ `C4-S04-Q01` **Isidore Ménard** — **Qui fait ce santon ?**  
  *Who makes this santon?*  
  options: ✅ Mireille · Pépé Fortuné · Toto
  - if wrong: `C4-S04-ISI-W01` **Isidore Ménard** — **Non… Écoutez : « C'est moi, Pépé. »**  
  *No… Listen: 'It's me, Pépé.'*
- ⚙️ *scene change: {"who": ["PEP", "MIR", "CLA", "GTN", "TOT", "ISI"]}*
- `C4-S04-CLA-01` **Tante Clarisse** — **Bravo, Mireille.**  
  *Well done, Mireille.*  [She claps, like everyone.]
- `C4-S04-GTN-01` **Oncle Gaston** — **Pépé ! Une lettre de Marseille. Un monsieur veut acheter le mas. Dix mille francs !**  
  *Pépé! A letter from Marseille. A gentleman wants to buy the mas. Ten thousand francs!*  [Waving a letter.]
- `C4-S04-PEP-06` **Pépé Fortuné** — **Vendre le mas ? Jamais !**  
  *Sell the mas? Never!*  [Thundering.]
- `C4-S04-GTN-02` **Oncle Gaston** — **Bon, bon… Et ta clé, Pépé… tu dors avec ?**  
  *All right, all right… And your key, Pépé… do you sleep with it?*  [Joking. But his eyes stay on the key.]
- `C4-S04-PEP-07` **Pépé Fortuné** — **Oui ! Je dors avec !**  
  *Yes! I sleep with it!*

## C4-S05 · Le gros souper — 19h00

> Setting: `mas` · present: Pépé Fortuné, Tante Clarisse, Oncle Gaston, Mireille, Toto, Isidore Ménard

- ⚙️ *scene change: {"card": true}*
- `C4-S05-CLA-01` **Tante Clarisse** — **Le programme de la veillée.**  
  *The programme for Christmas Eve.*  [She reads from her handwritten card, very precise.]
- `C4-S05-CLA-02` **Tante Clarisse** — **À dix-neuf heures, Pépé et Toto vont porter la bûche.**  
  *At seven p.m., Pépé and Toto are going to carry the Yule log.*
- `C4-S05-TOT-01` **Toto** — **Moi ?!**  
  *Me?!*
- `C4-S05-CLA-03` **Tante Clarisse** — **À dix-neuf heures trente, nous allons manger le gros souper.**  
  *At seven thirty, we're going to eat the big supper.*
- `C4-S05-CLA-04` **Tante Clarisse** — **À vingt-trois heures, nous allons partir à la messe.**  
  *At eleven p.m., we're going to leave for mass.*
- `C4-S05-CLA-05` **Tante Clarisse** — **Et à minuit… Toto va mettre le petit Jésus dans la crèche.**  
  *And at midnight… Toto is going to put the baby Jesus in the crib.*  [Warmly, looking at Toto.]
- `C4-S05-TOT-02` **Toto** — **Je vais mettre le petit Jésus ! Moi ! Moi !**  
  *I'm going to put the baby Jesus in! Me! Me!*  [Jumping.]
- ❓ `C4-S05-Q01` **Isidore Ménard** — **Toto va mettre le petit Jésus. C'est maintenant ? Ou c'est à minuit ?**  
  *Toto is going to put the baby Jesus in. Is it now? Or at midnight?*  
  options: ⏱️ maintenant · ✅ 🕛 à minuit
  - if wrong: `C4-S05-ISI-W01` **Isidore Ménard** — **Non… « Il va mettre » : pas maintenant. Plus tard. À minuit !**  
  *No… 'He's going to put': not now. Later. At midnight!*
- `C4-S05-ISI-01` **Isidore Ménard** — **Très bien. « Il va mettre » : pas maintenant. Plus tard.**  
  *Very good. 'He's going to put': not now. Later.*
- ⚙️ *scene change: {"card": false}*
- `C4-S05-PEP-01` **Pépé Fortuné** — **La bûche ! Toto, avec moi. Trois fois autour de la table !**  
  *The log! Toto, with me. Three times round the table!*  [The oldest and the youngest carry the olive log three times round the table.]
- `C4-S05-TOT-03` **Toto** — **Une… deux… trois !**  
  *One… two… three!*
- `C4-S05-CLA-06` **Tante Clarisse** — **Le vin cuit. Pour tout le monde.**  
  *The cooked wine. For everyone.*  [She pours sweet cooked wine for everyone (a drop for Toto) and hands Pépé his glass like all the others.]
- `C4-S05-PEP-02` **Pépé Fortuné** — **Et un, et deux, et trois ! Joyeux Noël !**  
  *And one, and two, and three! Merry Christmas!*  [He pours a little wine on the log three times, then drinks his glass.]
- `C4-S05-ISI-02` **Isidore Ménard** — **Ah ! Du pain ! Un couteau, s'il vous plaît.**  
  *Ah! Bread! A knife, please.*  [He takes a knife to cut the round olive-oil bread.]
- `C4-S05-GTN-01` **Oncle Gaston** — **Non ! Pas le couteau !**  
  *No! Not the knife!*
- `C4-S05-MIR-01` **Mireille** — **La pompe… avec la main !**  
  *The pompe… by hand!*
- `C4-S05-CLA-07` **Tante Clarisse** — **Avec un couteau, vous allez être pauvre. Toute l'année.**  
  *With a knife, you're going to be poor. All year.*  
  ↳ *Pardon ?* → **Un couteau… pauvre… toute l'année.**
- `C4-S05-ISI-03` **Isidore Ménard** — **Je suis professeur. Je suis déjà pauvre.**  
  *I'm a teacher. I'm already poor.*  [Puts the knife down very slowly.]
- ⚙️ *scene change: {"dessertsZoom": 13}*
- `C4-S05-TOT-04` **Toto** — **Les desserts ! Il y a beaucoup de desserts !**  
  *The desserts! There are lots of desserts!*
- `C4-S05-CLA-08` **Tante Clarisse** — **Treize desserts. Comme toujours.**  
  *Thirteen desserts. As always.*
- `C4-S05-ISI-04` **Isidore Ménard** — **Comptons. Un, deux, trois… treize !**  
  *Let's count. One, two, three… thirteen!*
- ❓ `C4-S05-Q02` **Isidore Ménard** — **Combien de desserts ?**  
  *How many desserts?*  
  options: 🍽️ douze · ✅ 🍯 treize · 🍰 quatorze
  - if wrong: `C4-S05-ISI-W02` **Isidore Ménard** — **Non… Comptez : un, deux, trois…**  
  *No… Count: one, two, three…*
- ⚙️ *scene change: {"dessertsZoom": null}*
- `C4-S05-PEP-03` **Pépé Fortuné** — **Silence !**  
  *Silence!*  [Taps his cane on the table.]
- `C4-S05-PEP-07` **Pépé Fortuné** — **Demain… je vais ouvrir mon coffre. Je vais compter mon argent.**  
  *Tomorrow… I'm going to open my strongbox. I'm going to count my money.*  [Slowly. Nobody speaks.]
- `C4-S05-PEP-08` **Pépé Fortuné** — **Et je vais faire un cadeau. À tout le monde !**  
  *And I'm going to give a present. To everyone!*  [He looks round the table, at Toto, at Mireille, moved.]
- `C4-S05-GTN-03` **Oncle Gaston** — **Un cadeau ? …Combien ?**  
  *A present? …How much?*  [Stops chewing and looks at the strongbox.]
- `C4-S05-MIR-02` **Mireille** — **Oh !**  
  *Oh!*  [Claps her hands to her mouth. Clarisse says nothing.]
- `C4-S05-CLA-14` **Tante Clarisse** — **Encore un peu de vin cuit, Pépé ?**  
  *A little more cooked wine, Pépé?*  [Calm. She takes his glass to the kitchen and brings it back full.]
- ⚙️ *scene change: {"time": "22h00"}*
- `C4-S05-CLA-10` **Tante Clarisse** — **Pépé, vos gouttes ? Cinq gouttes, comme tous les soirs.**  
  *Pépé, your drops? Five drops, as every evening.*  [Holds out the little bottle of sleeping drops.]
- `C4-S05-PEP-05` **Pépé Fortuné** — **Non ! Pas ce soir ! C'est Noël ! La messe !**  
  *No! Not tonight! It's Christmas! Mass!*
- ⚙️ *scene change: {"pose": {"TOT": "standing", "PEP": "asleep"}}*
- `C4-S05-PEP-06` **Pépé Fortuné** — **Allez… allez à la messe. Moi… je dors…**  
  *Go… go to mass. Me… I'm sleeping…*  [Ten minutes later he is fast asleep in his armchair, not in his bed. Everyone looks at each other: he never misses midnight mass.]
- `C4-S05-TOT-05` **Toto** — **Pépé dort ?**  
  *Is Pépé asleep?*
- `C4-S05-MIR-03` **Mireille** — **Pépé ne va pas au lit ?**  
  *Isn't Pépé going to bed?*  [Softly.]
- `C4-S05-CLA-11` **Tante Clarisse** — **Il est fatigué. Laissez-le.**  
  *He's tired. Leave him.*
- ⚙️ *scene change: {"time": "23h00"}*
- `C4-S05-CLA-12` **Tante Clarisse** — **Il fait froid. Mon châle !**  
  *It's cold. My shawl!*  [She puts on her thick white wool shawl.]
- ⚙️ *scene change: {"treeLit": false}*
- `C4-S05-CLA-13` **Tante Clarisse** — **Les bougies du sapin : on les éteint.**  
  *The tree candles: we put them out.*  [She blows out the candles one by one.]
- 👁 `C4-S05-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C4-S05-ISI-05` **Isidore Ménard** — **En route. À la messe !**  
  *Off we go. To mass!*  [Everyone takes a lantern.]

## C4-S06 · La messe de minuit — 23h15

> Setting: `eglise_village` · present: Tante Clarisse, Oncle Gaston, Titin, Mireille, Toto, Isidore Ménard

- `C4-S06-ISI-01` **Isidore Ménard** — **L'église du village. Toutes les bougies… C'est beau.**  
  *The village church. All the candles… It's beautiful.*  [Whispering.]
- `C4-S06-CLA-02` **Tante Clarisse** — **Moi, je reste derrière. Près de la petite porte.**  
  *Me, I'm staying at the back. Near the little door.*  [She sits on the back bench, by the small side door.]
- `C4-S06-MIR-01` **Mireille** — **Moi, je suis Marie. Et j'ai le petit Jésus. À minuit, Toto va le mettre dans la crèche.**  
  *I'm Mary. And I have the baby Jesus. At midnight Toto is going to put him in the crib.*  [Proud, in her blue cloak, holding the little clay baby.]
- `C4-S06-GTN-01` **Oncle Gaston** — **Oh là là… La messe est longue. Et j'ai faim !**  
  *Oh my… Mass is long. And I'm hungry!*  [He slips out of the door.]
- ⚙️ *scene change: {"who": ["CLA", "TIT", "MIR", "TOT", "ISI"], "time": "23h15"}*
- `C4-S06-TOT-01` **Toto** — **Tonton Gaston part !**  
  *Uncle Gaston's leaving!*
- `C4-S06-ISI-02` **Isidore Ménard** — **Chut, Toto.**  
  *Shh, Toto.*
- ⚙️ *scene change: {"who": ["TIT", "MIR", "TOT", "ISI"], "time": "23h50", "shawl": true}*
- 👁 `C4-S06-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- ⚙️ *scene change: {"time": "0h00", "bells": true}*
- `C4-S06-ISI-03` **Isidore Ménard** — **Écoutez ! Les cloches. Minuit !**  
  *Listen! The bells. Midnight!*  [Twelve strokes ring out.]
- `C4-S06-TOT-02` **Toto** — **Un, deux, trois… douze ! Minuit !**  
  *One, two, three… twelve! Midnight!*
- ⚙️ *scene change: {"bells": false}*
- `C4-S06-TIT-01` **Titin** — **Voilà mon agneau, pour le petit Jésus…**  
  *Here's my lamb, for the baby Jesus…*  [The shepherds come up the aisle with pipe and drum. Titin carries the lamb.]
- ⚙️ *scene change: {"pose": {"TOT": "winter", "MIR": "marie", "TIT": "nolamb"}, "lamb": "run"}*
- `C4-S06-TIT-02` **Titin** — **Oh ! Peuchère ! L'agneau !**  
  *Oh! Goodness! The lamb!*  [The lamb wriggles free.]
- `C4-S06-TOT-03` **Toto** — **L'agneau court ! Je cours aussi !**  
  *The lamb is running! I'm running too!*  [Toto runs after the lamb, out towards the door.]
- ⚙️ *scene change: {"who": ["GTN", "TIT", "MIR", "ISI"], "lamb": null, "pose": {"MIR": "marie", "TIT": "nolamb", "GTN": "lamb"}}*
- `C4-S06-GTN-03` **Oncle Gaston** — **Mmf ! Un agneau !**  
  *Mmf! A lamb!*  [Gaston comes back in through the door, his mouth full: the lamb runs straight into his arms.]
- ⚙️ *scene change: {"who": ["GTN", "TIT", "MIR", "TOT", "ISI"]}*
- `C4-S06-TOT-04` **Toto** — **Tonton Gaston ! Tu manges ?!**  
  *Uncle Gaston! Are you eating?!*
- `C4-S06-MIR-02` **Mireille** — **Alors… c'est moi.**  
  *Then… it's me.*  [Mary, alone at the crib, gently lays the little Jesus in the manger.]
- ⚙️ *scene change: {"pose": {"MIR": "marie2", "TIT": "nolamb", "GTN": "lamb", "TOT": "winter"}, "jesus": "creche"}*
- ❓ `C4-S06-Q01` **Isidore Ménard** — **Qui met le petit Jésus dans la crèche ?**  
  *Who puts the baby Jesus in the crib?*  
  options: Toto · ✅ Mireille · Titin
  - if wrong: `C4-S06-ISI-W01` **Isidore Ménard** — **Non… Regardez la crèche. Et Marie !**  
  *No… Look at the crib. And Mary!*
- ⚙️ *scene change: {"who": ["CLA", "GTN", "TIT", "MIR", "TOT", "ISI"], "time": "0h30", "shawl": false}*
- `C4-S06-ISI-04` **Isidore Ménard** — **Le dernier chant… « Il est né le divin enfant ».**  
  *The last carol… 'He is born, the divine child'.*  [Everyone sings. At the back, on her bench by the little door, Clarisse sings too.]

## C4-S07 · La route — 0h45

> Setting: `oliviers` · present: Tante Clarisse, Oncle Gaston, Mireille, Titin, Isidore Ménard

- `C4-S07-ISI-01` **Isidore Ménard** — **Le mistral ! Mon chapeau !**  
  *The mistral! My hat!*  [He holds his hat on with both hands. Nobody can talk in this wind.]
- `C4-S07-MIR-01` **Mireille** — **On ne parle pas ! Le vent !**  
  *We can't talk! The wind!*  [Shouting, laughing.]
- `C4-S07-GTN-01` **Oncle Gaston** — **Quoi ?**  
  *What?*  [He hasn't heard a word.]
- `C4-S07-ISI-02` **Isidore Ménard** — **Et Toto dort. Il court beaucoup, ce soir.**  
  *And Toto's asleep. He ran a lot tonight.*  [Toto sleeps on Titin's back, the lamb in his arms.]

## C4-S08 · Ma clé ! — 1h00

> Setting: `mas` · present: Pépé Fortuné, Tante Clarisse, Oncle Gaston, Mireille, Titin, Toto, Isidore Ménard

- `C4-S08-PEP-01` **Pépé Fortuné** — **Hmm ? Quoi ?… Ma clé ! Ma clé !**  
  *Hmm? What?… My key! My key!*  [Pépé wakes up, feels his neck: the red ribbon is cut. The key is gone.]
- ⚙️ *scene change: {"pose": {"PEP": "nokey", "TOT": "standing"}}*
- `C4-S08-CLA-01` **Tante Clarisse** — **Pépé ! Calmez-vous !**  
  *Pépé! Calm down!*
- `C4-S08-PEP-02` **Pépé Fortuné** — **Le ruban est coupé ! Et le coffre… fermé. Et ma clé… pas là !**  
  *The ribbon is cut! And the strongbox… locked. And my key… not here!*
- `C4-S08-GTN-01` **Oncle Gaston** — **Un voleur ! Ici ? À Noël ?**  
  *A thief! Here? At Christmas?*
- `C4-S08-ISI-01` **Isidore Ménard** — **Silence ! Personne ne parle. Un par un.**  
  *Silence! Nobody talks. One at a time.*  [He raises one hand. Everyone freezes.]
- `C4-S08-ISI-04` **Isidore Ménard** — **Pépé, votre argent est dans le coffre ?**  
  *Pépé, is your money in the strongbox?*
- `C4-S08-PEP-04` **Pépé Fortuné** — **Oui ! Mon argent. Et mon cahier !**  
  *Yes! My money. And my account book!*
- `C4-S08-ISI-03` **Isidore Ménard** — **Une heure du matin… Au travail.**  
  *One in the morning… To work.*  [Takes out his notebook.]

---

## L'enquête (investigation hub)

`C4-HUB-ISI-02` **Isidore Ménard** — **Une heure du matin. La clé, le coffre, l'argent… Posez des questions. Regardez bien. Et le carnet… pensez !**  
  *One in the morning. The key, the strongbox, the money… Ask questions. Look carefully. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 À minuit, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 👀 Vous voyez qui ? |
|---|---|---|---|
| **Pépé Fortuné** | **Ici. Dans mon fauteuil.**<br>*Here. In my armchair.* | **Je dors… Mais j'entends les cloches. Minuit. Et une main… sur mon cou !**<br>*I'm sleeping… But I hear the bells. Midnight. And a hand… on my neck!* 📌`PEPE_DORT` | **Personne. Je dors, je vous dis ! Moi ! Avant la messe ! Jamais !**<br>*Nobody. I'm asleep, I tell you! Me! Before mass! Never!* |
| **Tante Clarisse** | **À l'église. Derrière, sur le banc, près de la petite porte. Avec mon châle.**<br>*In church. At the back, on the bench, near the little door. With my shawl.* 📌`CLA_BANC` | **Je regarde la crèche. Toto met le petit Jésus. C'est très beau.**<br>*I'm looking at the crib. Toto puts the baby Jesus in. It's very beautiful.* 📌`CLA_MINUIT` | **Gaston ! Il part à onze heures et quart. Pour manger, bien sûr.**<br>*Gaston! He leaves at quarter past eleven. To eat, of course.* 📌`CLA_GASTON` |
| **Oncle Gaston** | **À l'église ! … Bon. À la porte de l'église.**<br>*In church! … All right. At the church door.* | **J'ai un agneau dans les bras ! Avec Titin.**<br>*I've got a lamb in my arms! With Titin.* | **Titin. Et l'agneau !**<br>*Titin. And the lamb!* |
| **Mireille** | **À la crèche. Je suis Marie.**<br>*At the crib. I'm Mary.* | **Je mets le petit Jésus dans la crèche. Toto court après l'agneau !**<br>*I put the baby Jesus in the crib. Toto is running after the lamb!* 📌`MIR_JESUS` | **Tout le monde… devant. Derrière, je ne regarde pas.**<br>*Everyone… at the front. At the back, I don't look.* |
| **Titin** | **À la grande porte, avec Gaston. Après minuit, toujours avec Gaston.**<br>*At the main door, with Gaston. After midnight, always with Gaston.* | **À la porte, je regarde dehors. Après minuit… une petite lumière, dans les oliviers !**<br>*At the door, I'm looking outside. After midnight… a little light, in the olive trees!* 📌`LUMIERE` | **Gaston. Avec du nougat dans la bouche !**<br>*Gaston. With nougat in his mouth!* 📌`TIT_GASTON` |
| **Toto** | **Dans l'église ! Je cours !**<br>*In the church! I'm running!* | **Je cours après l'agneau… Je ne mets pas le petit Jésus.**<br>*I'm running after the lamb… I don't put the baby Jesus in.* 📌`TOT_AGNEAU` | **Tonton Gaston, à la porte ! Avec du nougat !**<br>*Uncle Gaston, at the door! With nougat!* |

### Objects (close-ups)

- **le sapin** — `C4-HUB-OBJ-SAPIN` **Isidore Ménard** — **Le sapin. Comptons les boules : une, deux… onze, douze… treize ? Ce n'est pas une boule. C'est une clé !**  
  *The tree. Let's count the baubles: one, two… eleven, twelve… thirteen? That's not a bauble. It's a key!* 📌`CLE_SAPIN`
- **le ruban** — `C4-HUB-OBJ-RUBAN` **Isidore Ménard** — **Le ruban de Pépé. Il est coupé. Avec des ciseaux.**  
  *Pépé's ribbon. It's cut. With scissors.* 📌`RUBAN`
- **le coffre** — `C4-HUB-OBJ-COFFRE2` **Isidore Ménard** — **Avec la clé… Le coffre est ouvert. L'argent est là : mille, deux mille, trois mille francs. Mais le cahier… il n'est pas là !**  
  *With the key… The strongbox is open. The money is here: one thousand, two thousand, three thousand francs. But the account book… it isn't here!* 📌`COFFRE_ARGENT`
- **la cheminée** — `C4-HUB-OBJ-CHEM2` **Isidore Ménard** — **Dans la cheminée, un petit papier brûlé. Une page de cahier : « … Total : huit mille francs… »**  
  *In the fireplace, a small burnt paper. A page from an account book: '… Total: eight thousand francs…'* 📌`CAHIER_FEU`
- **les desserts** — `C4-HUB-OBJ-DESS` **Isidore Ménard** — **Les desserts. Un, deux… douze. Hier soir, treize ! Il manque le nougat noir.**  
  *The desserts. One, two… twelve. Last night, thirteen! The black nougat is missing.* 📌`DESSERTS_12`
- **le programme** — `C4-HUB-OBJ-PROG` **Isidore Ménard** — **Le programme de Clarisse. « À minuit, Toto va mettre le petit Jésus dans la crèche. »**  
  *Clarisse's programme. 'At midnight, Toto is going to put the baby Jesus in the crib.'* 📌`PROGRAMME`
- **la bouteille** — `C4-HUB-OBJ-BOUT2` **Isidore Ménard** — **Les gouttes de Pépé : « Cinq gouttes, le soir. » Hier, à seize heures : une bouteille neuve. Maintenant, il manque cinq gouttes !**  
  *Pépé's drops: 'Five drops, in the evening.' Yesterday at four p.m.: a new bottle. Now five drops are missing!* 📌`GOUTTES2`
- **le dessin de Toto** — `C4-HUB-OBJ-DESSIN` **Isidore Ménard** — **Le dessin de Toto. Le sapin, avec douze boules.**  
  *Toto's drawing. The tree, with twelve baubles.* 📌`DESSIN`
- **l'atelier** — `C4-HUB-OBJ-SANTON` **Isidore Ménard** — **Dans l'atelier, sous le drap… un santon très grand. Avec un chapeau melon !**  
  *In the workshop, under the cloth… a very tall santon. With a bowler hat!* 📌`SANTON_DRAP`

### Montrer (show an object to someone)

- `CLE_SAPIN:TOT` → **Une clé dans le sapin ? Non ! Moi, je cherche. Tante Clarisse cache !** — *A key in the tree? No! I'm the one who looks. Aunt Clarisse hides!* 📌`TOT_JEU2`
- `CLE_SAPIN:CLA` → **Dans le sapin ? Les enfants… Toto, peut-être ?** — *In the tree? Children… Toto, perhaps?*
- `CLE_SAPIN:GTN` → **Moi, je ne touche pas le sapin. Je touche le nougat !** — *I don't touch the tree. I touch the nougat!*
- `CLE_SAPIN:PEP` → **Ma clé ! Dans le sapin ? Qui fait ça ?** — *My key! In the tree? Who does that?*
- `CLE_SAPIN:MIR` → **Dans le sapin ? Comme une boule… Je ne comprends pas.** — *In the tree? Like a bauble… I don't understand.*
- `COFFRE_ARGENT:GTN` → **Trois mille ? C'est tout ? …Ce n'est pas moi ! Moi, je mange le nougat !** — *Three thousand? That's all? …It wasn't me! Me, I eat nougat!*
- `COFFRE_ARGENT:PEP` → **Mon argent… Et mon cahier ? Où est mon cahier ?!** — *My money… And my account book? Where's my book?!*
- `COFFRE_ARGENT:CLA` → **L'argent est là. Le cahier ? Pépé oublie. Il a quatre-vingts ans.** — *The money's here. The book? Pépé forgets. He's eighty.*
- `COFFRE_ARGENT:TOT` → **De l'argent ! Comme dans les enveloppes de Maman ! Chaque mois, d'Aubagne… L'ange de Provence !** — *Money! Like in Mum's envelopes! Every month, from Aubagne… The angel from Provence!* 📌`TOT_ANGE`
- `CAHIER_FEU:PEP` → **Mon cahier ! Huit mille ! Moi, je ne compte pas… le cahier compte !** — *My book! Eight thousand! I don't count… the book counts!*
- `CAHIER_FEU:GTN` → **Huit mille francs ? Pépé est riche ! Et moi… rien !** — *Eight thousand francs? Pépé is rich! And me… nothing!*
- `DESSERTS_12:GTN` → **Bon… À onze heures et demie, je rentre. J'ai faim ! Je mange le nougat noir. Pépé dort. La clé ? Sur Pépé, avec le ruban rouge.** — *All right… At half past eleven I go home. I'm hungry! I eat the black nougat. Pépé's asleep. The key? On Pépé, with the red ribbon.* 📌`GAS_NOUGAT`
- `DESSERTS_12:TOT` → **Treize… douze ! Tonton Gaston ! Il a du nougat à la porte de l'église !** — *Thirteen… twelve! Uncle Gaston! He's got nougat at the church door!*
- `DESSERTS_12:CLA` → **Douze ? Gaston, bien sûr. Toujours Gaston.** — *Twelve? Gaston, of course. Always Gaston.*
- `PROGRAMME:MIR` → **« Toto va mettre le petit Jésus » ? Non ! C'est moi ! L'agneau court !** — *'Toto is going to put the baby Jesus in'? No! It's me! The lamb runs!*
- `PROGRAMME:TOT` → **Je vais mettre le petit Jésus… et je cours après l'agneau !** — *I'm going to put the baby Jesus in… and I run after the lamb!*
- `PROGRAMME:CLA` → **Mon programme. Tout est parfait, comme toujours. À minuit, Toto met le petit Jésus. Parfait.** — *My programme. Everything is perfect, as always. At midnight Toto puts the baby Jesus in. Perfect.*
- `GOUTTES2:PEP` → **Il manque cinq gouttes ? Mais hier soir, pas de gouttes ! Clarisse, tu es témoin !** — *Five drops are missing? But last night, no drops! Clarisse, you're my witness!* 📌`PEPE_GOUTTES`
- `GOUTTES2:TOT` → **La petite bouteille ? Après les desserts, elle est dans la cuisine. Près du vin cuit !** — *The little bottle? After the desserts it's in the kitchen. Next to the cooked wine!* 📌`TOT_BOUTEILLE2`
- `GOUTTES2:CLA` → **Ses gouttes ? Oui, tous les soirs. Cinq. Mais hier soir, non. Il dit non !** — *His drops? Yes, every evening. Five. But last night, no. He says no!*
- `GOUTTES2:GTN` → **Des gouttes ? Moi, je prends du nougat.** — *Drops? Me, I take nougat.*
- `CLA_BANC:CLA` → **Mon châle ? Je suis sur le banc. Derrière. Toujours !** — *My shawl? I'm on the bench. At the back. The whole time!*
- `CLA_BANC:TOT` → **Le châle blanc de Tante Clarisse ! Pour le froid !** — *Aunt Clarisse's white shawl! For the cold!*
- `RUBAN:CLA` → **Des ciseaux ? Tout le monde a des ciseaux !** — *Scissors? Everybody has scissors!*
- `RUBAN:GTN` → **Coupé ? Moi, j'ai un couteau. Pour le nougat. Pas pour les rubans !** — *Cut? I've got a knife. For nougat. Not for ribbons!*
- `RUBAN:PEP` → **Mon ruban ! Ma clé ! Trouvez ma clé !** — *My ribbon! My key! Find my key!*
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `CLE_SAPIN` 🔑 **Dans le sapin : douze boules… et une clé. La clé du coffre !** — *In the tree: twelve baubles… and a key. The strongbox key!*
- `RUBAN` 🎀 **Le ruban rouge de Pépé : coupé. Avec des ciseaux.** — *Pépé's red ribbon: cut. With scissors.*
- `COFFRE_ARGENT` 💰 **Dans le coffre : trois mille francs. Le cahier de Pépé n'est pas là.** — *In the strongbox: three thousand francs. Pépé's account book isn't there.*
- `CAHIER_FEU` 🔥 **Dans la cheminée, une page du cahier, brûlée : « … Total : huit mille francs… »** — *In the fireplace, a burnt page of the account book: '… Total: eight thousand francs…'*
- `DESSERTS_12` 🍯 **Hier soir : treize desserts. Cette nuit : douze. Il manque le nougat noir.** — *Last night: thirteen desserts. Tonight: twelve. The black nougat is missing.*
- `PROGRAMME` 📋 **Le programme : « À minuit, Toto va mettre le petit Jésus dans la crèche. »** — *The programme: 'At midnight, Toto is going to put the baby Jesus in the crib.'*
- `GOUTTES2` 💧 **La bouteille de Pépé : neuve à seize heures. Cette nuit, il manque cinq gouttes.** — *Pépé's bottle: new at four p.m. Tonight five drops are missing.*
- `DESSIN` 🖍️ **Le dessin de Toto : le sapin, douze boules.** — *Toto's drawing: the tree, twelve baubles.*
- `SANTON_DRAP` 🎩 **Dans l'atelier, sous le drap : un santon avec un chapeau melon !** — *In the workshop, under the cloth: a santon with a bowler hat!*
- `PEPE_DORT` 🔔 **Pépé : « J'entends les cloches. Minuit. Et une main sur mon cou ! »** — *Pépé: 'I hear the bells. Midnight. And a hand on my neck!'*
- `CLA_MINUIT` ⛪ **Clarisse : « À minuit, je regarde la crèche. Toto met le petit Jésus. »** — *Clarisse: 'At midnight I'm looking at the crib. Toto puts the baby Jesus in.'*
- `CLA_BANC` 🧣 **Clarisse : « À l'église, je suis sur le banc, derrière. Avec mon châle. »** — *Clarisse: 'In church I'm on the bench at the back. With my shawl.'*
- `CLA_GASTON` 🚪 **Clarisse : « Gaston part à onze heures et quart. »** — *Clarisse: 'Gaston leaves at quarter past eleven.'*
- `MIR_JESUS` 👶 **Mireille : « Je mets le petit Jésus. Toto court après l'agneau. »** — *Mireille: 'I put the baby Jesus in. Toto runs after the lamb.'*
- `TOT_AGNEAU` 🐑 **Toto : « Je cours après l'agneau. Je ne mets pas le petit Jésus. »** — *Toto: 'I run after the lamb. I don't put the baby Jesus in.'*
- `TIT_GASTON` 🧑‍🌾 **Titin : « Gaston, à la porte, avec du nougat. Après minuit, toujours avec moi. »** — *Titin: 'Gaston, at the door, with nougat. After midnight, always with me.'*
- `LUMIERE` 🏮 **Titin : « Après minuit, une petite lumière dans les oliviers. »** — *Titin: 'After midnight, a little light in the olive trees.'*
- `GAS_NOUGAT` 🍬 **Gaston : « À onze heures et demie, je mange le nougat. Pépé dort. La clé est sur Pépé. »** — *Gaston: 'At half past eleven I eat the nougat. Pépé's asleep. The key is on Pépé.'*
- `TOT_JEU2` 🎲 **Toto : « Dans le jeu, moi, je cherche. Tante Clarisse cache ! »** — *Toto: 'In the game, I'm the one who looks. Aunt Clarisse hides!'*
- `PEPE_GOUTTES` 🧓 **Pépé : « Hier soir, je ne prends pas mes gouttes ! »** — *Pépé: 'Last night I don't take my drops!'*
- `TOT_BOUTEILLE2` 🍶 **Toto : « Après les desserts, la petite bouteille est dans la cuisine. Près du vin cuit. »** — *Toto: 'After the desserts, the little bottle is in the kitchen. Next to the cooked wine.'*
- `TOT_ANGE` 👼 **Toto : « Chaque mois, Maman a une enveloppe d'Aubagne. Avec de l'argent. L'ange de Provence ! »** — *Toto: 'Every month Mum gets an envelope from Aubagne. With money. The angel from Provence!'*

### Deductions (notebook)

**N1 · Le programme** — unlocks with: PROGRAMME, MIR_JESUS
- Le programme dit : à minuit, Toto **[va mettre]** le petit Jésus.  — options: va mettre / met / mange
- « Toto va mettre », c'est **[plus tard]**.  — options: plus tard / maintenant / hier
- Mais à minuit, Toto **[court]** après l'agneau.  — options: court / dort / mange
- À minuit, **[Mireille]** met le petit Jésus.  — options: Mireille / Toto / Clarisse

**N2 · La clé** — unlocks with: RUBAN, CLE_SAPIN, DESSIN, TOT_JEU2
- Hier soir, la clé est sur **[Pépé]**.  — options: Pépé / le sapin / la table
- Cette nuit, le ruban est **[coupé]**.  — options: coupé / blanc / long
- À dix-sept heures, dans le dessin de Toto, il y a **[douze]** boules.  — options: douze / treize / dix
- Dans le sapin, comme une boule, il y a la **[clé]** de Pépé.  — options: clé / bougie / étoile
- Dans le jeu du dé, Toto cherche. Et **[Tante Clarisse]** cache.  — options: Tante Clarisse / Gaston / Mireille

**N3 · Les cloches** — unlocks with: PEPE_DORT, GAS_NOUGAT, TIT_GASTON
- Pépé entend les cloches. La main sur son cou, c'est à **[minuit]**.  — options: minuit / onze heures / une heure
- À onze heures et demie, Gaston mange le **[nougat]**. La clé est encore sur Pépé.  — options: nougat / pain / poisson
- À minuit, Gaston est à la porte de l'église, avec l'**[agneau]**.  — options: agneau / âne / étoile

**N4 · Minuit** — unlocks with: CLA_MINUIT, LUMIERE, MIR_JESUS
- À vingt-trois heures cinquante, sur le banc, derrière, il y a le châle de **[Clarisse]**.  — options: Clarisse / Mireille / Toto
- Le chemin des oliviers, c'est **[dix]** minutes.  — options: dix / quinze / treize
- Après minuit, Titin voit une **[lumière]** dans les oliviers.  — options: lumière / étoile / cloche
- **[Clarisse]** dit : « Toto met le petit Jésus. » C'est le programme !  — options: Clarisse / Mireille / Toto
- À minuit, **[Clarisse]** n'est pas à l'église.  — options: Clarisse / Mireille / Toto

**N5 · Le cahier** — unlocks with: COFFRE_ARGENT, CAHIER_FEU
- Dans le coffre, il y a l'**[argent]**. Le cahier n'est pas là.  — options: argent / agneau / étoile
- Le cahier dit : huit mille francs. Dans le coffre : **[trois]** mille.  — options: trois / huit / dix
- Le voleur ne prend pas l'argent. Il prend le **[cahier]**.  — options: cahier / pain / dé
- Le cahier est dans le **[feu]**.  — options: feu / coffre / sapin

**N6 · Le vin cuit** (bonus) — unlocks with: GOUTTES2, PEPE_GOUTTES, TOT_BOUTEILLE2
- Pépé prend **[cinq]** gouttes, le soir.  — options: cinq / dix / treize
- Hier soir, Pépé dit **[non]** aux gouttes.  — options: non / oui / merci
- Mais cette nuit, il manque **[cinq]** gouttes.  — options: cinq / dix / treize
- Après les desserts, la bouteille est dans la **[cuisine]**.  — options: cuisine / cheminée / crèche
- Les gouttes de Pépé, tous les soirs, c'est **[Clarisse]**.  — options: Clarisse / Gaston / Toto

**N7 · Le santon secret** (bonus) — unlocks with: SANTON_DRAP
- Sous le drap, il y a un santon avec un **[chapeau melon]**.  — options: chapeau melon / agneau / sapin
- Ce santon, c'est **[l'inspecteur]**.  — options: l'inspecteur / Toto / Pépé

**N8 · L'ange de Provence** (bonus) — unlocks with: TOT_ANGE
- Chaque mois, la maman de Toto a une enveloppe d'**[Aubagne]**.  — options: Aubagne / Arles / Avignon
- Gaston vient **[une fois]** par an. À Noël.  — options: une fois / douze fois / treize fois
- Chaque soir, **[Clarisse]** donne les gouttes. Pépé dort… La clé ? Facile !  — options: Clarisse / Gaston / Mireille
- L'ange de Provence, c'est **[Tante Clarisse]**.  — options: Tante Clarisse / Gaston / Pépé

### La réunion

`C4-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien.**  
  *Ladies and gentlemen… Look carefully.*

`C4-REU-Q04` **Isidore Ménard** — **À minuit, qui ouvre le coffre ?**  
  *At midnight, who opens the strongbox?*  → answer: **Tante Clarisse**

`C4-REU-Q02` **Isidore Ménard** — **Et cette nuit, la clé du coffre… elle est où ?**  
  *And tonight, the strongbox key… where is it?*  → answer: **dans le sapin**

`C4-REU-Q03` **Isidore Ménard** — **Et à minuit, à l'église… qui met le petit Jésus dans la crèche ?**  
  *And at midnight, in church… who puts the baby Jesus in the crib?*  → answer: **Mireille**

`C4-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C4-S10 · La solution — 3h00

> Setting: `mas` · present: Pépé Fortuné, Tante Clarisse, Oncle Gaston, Mireille, Titin, Toto, Isidore Ménard

- `C4-S10-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Les mots ne mentent pas.**  
  *Ladies and gentlemen… Words don't lie.*  [Slow, savouring it.]
- `C4-S10-ISI-02` **Isidore Ménard** — **Hier soir, Pépé dort. Il ne dort jamais avant la messe. Jamais !**  
  *Last night Pépé sleeps. He never sleeps before mass. Never!*
- `C4-S10-ISI-14` **Isidore Ménard** — **Une bouteille neuve… et il manque cinq gouttes. Quelqu'un met les gouttes dans le vin cuit de Pépé.**  
  *A new bottle… and five drops are missing. Someone puts the drops in Pépé's cooked wine.*  
  ↳ *Pardon ?* → **Cinq gouttes… dans le vin cuit de Pépé.**
- `C4-S10-PEP-03` **Pépé Fortuné** — **Dans mon vin cuit ?!**  
  *In my cooked wine?!*
- `C4-S10-ISI-04` **Isidore Ménard** — **À onze heures et demie, Gaston mange le nougat. Et la clé est sur Pépé.**  
  *At half past eleven, Gaston eats the nougat. And the key is on Pépé.*
- `C4-S10-GTN-01` **Oncle Gaston** — **C'est vrai ! Le nougat, c'est moi. Mais la clé… non !**  
  *That's true! The nougat was me. But the key… no!*
- `C4-S10-ISI-05` **Isidore Ménard** — **À minuit, les cloches. Pépé sent une main sur son cou. Le ruban est coupé. Avec des ciseaux.**  
  *At midnight, the bells. Pépé feels a hand on his neck. The ribbon is cut. With scissors.*
- `C4-S10-ISI-06` **Isidore Ménard** — **Et à minuit, Gaston est à la porte de l'église. Avec un agneau dans les bras !**  
  *And at midnight Gaston is at the church door. With a lamb in his arms!*
- `C4-S10-TIT-01` **Titin** — **C'est vrai ! Peuchère !**  
  *That's true! Goodness!*
- `C4-S10-ISI-07` **Isidore Ménard** — **Et la clé ? Dans le sapin. Comme un dé. Comme une boule dorée.**  
  *And the key? In the tree. Like a thimble. Like a gold bauble.*
- `C4-S10-TOT-01` **Toto** — **Le jeu de Tante Clarisse…**  
  *Aunt Clarisse's game…*  [In a very small voice.]
- `C4-S10-ISI-08` **Isidore Ménard** — **Madame Clarisse. À minuit, vous êtes où ?**  
  *Madame Clarisse. At midnight, where are you?*
- `C4-S10-CLA-01` **Tante Clarisse** — **À l'église. Je regarde la crèche. Toto met le petit Jésus. C'est très beau.**  
  *In church. I'm looking at the crib. Toto puts the baby Jesus in. It's very beautiful.*  [Calm.]
- `C4-S10-ISI-09` **Isidore Ménard** — **Toto. À minuit, tu mets le petit Jésus ?**  
  *Toto. At midnight, do you put the baby Jesus in?*
- `C4-S10-TOT-02` **Toto** — **…Non. Je cours après l'agneau.**  
  *…No. I'm running after the lamb.*
- `C4-S10-MIR-01` **Mireille** — **C'est moi. Je mets le petit Jésus.**  
  *It's me. I put the baby Jesus in.*
- `C4-S10-ISI-10` **Isidore Ménard** — **Votre programme dit : « Toto va mettre le petit Jésus. » Mais à minuit… Mireille met le petit Jésus.**  
  *Your programme says: 'Toto is going to put the baby Jesus in.' But at midnight… Mireille puts the baby Jesus in.*
- `C4-S10-ISI-11` **Isidore Ménard** — **Vous ne voyez pas l'agneau. Vous ne voyez pas Mireille. Vous voyez… votre programme.**  
  *You don't see the lamb. You don't see Mireille. You see… your programme.*
- `C4-S10-ISI-15` **Isidore Ménard** — **Votre châle est sur le banc. Mais vous… vous êtes sur le chemin des oliviers. Dix minutes !**  
  *Your shawl is on the bench. But you… you're on the olive-grove path. Ten minutes!*
- `C4-S10-ISI-16` **Isidore Ménard** — **Après minuit, Titin voit une lumière dans les oliviers. Et vous rentrez par la petite porte. Pour le dernier chant.**  
  *After midnight Titin sees a light in the olive trees. And you come back in by the little door. For the last carol.*
- `C4-S10-ISI-17` **Isidore Ménard** — **Et le coffre ? L'argent est là. Le voleur ne prend pas l'argent… il prend le cahier. Pourquoi ?**  
  *And the strongbox? The money is there. The thief doesn't take the money… he takes the account book. Why?*  [One eyebrow up.]
- `C4-S10-ISI-19` **Isidore Ménard** — **Le cahier dit : huit mille francs. Dans le coffre : trois mille. Il manque cinq mille francs !**  
  *The book says: eight thousand francs. In the strongbox: three thousand. Five thousand francs are missing!*
- `C4-S10-GTN-02` **Oncle Gaston** — **Ce n'est pas moi ! Moi, je viens une fois par an !**  
  *It wasn't me! I only come once a year!*
- `C4-S10-ISI-20` **Isidore Ménard** — **Une fois par an… Toto. Chaque mois, ta maman a une enveloppe ?**  
  *Once a year… Toto. Every month, your mum gets an envelope?*  [Gently.]
- `C4-S10-TOT-03` **Toto** — **Oui… d'Aubagne. Avec de l'argent. Un ange de Provence… Tante Clarisse ?**  
  *Yes… from Aubagne. With money. An angel from Provence… Aunt Clarisse?*  [Slowly, then wide-eyed, turning to her.]
- ⚙️ *scene change: {"pose": {"PEP": "nokey", "TOT": "standing", "CLA": "sad"}}*
- `C4-S10-CLA-02` **Tante Clarisse** — **…Trente ans.**  
  *…Thirty years.*  [A long silence. She unhooks the scissors from her belt and puts them on the table.]
- `C4-S10-CLA-04` **Tante Clarisse** — **Trente ans, je travaille ici. Le pain, le linge, les poules, Pépé… Et pas un franc pour moi.**  
  *Thirty years I've worked here. The bread, the washing, the hens, Pépé… And not one franc for me.*  [Tired, very dignified.]  
  ↳ *Pardon ?* → **Trente ans… je travaille. Pas un franc pour moi.**
- `C4-S10-CLA-05` **Tante Clarisse** — **Ma sœur n'a pas d'argent. Alors, chaque mois… un petit billet. Pour Toto.**  
  *My sister has no money. So every month… a small banknote. For Toto.*  [Looking at Toto.]
- ⚙️ *scene change: {"pose": {"PEP": "moved", "TOT": "standing", "CLA": "sad"}}*
- `C4-S10-CLA-06` **Tante Clarisse** — **Demain, Pépé va compter. Sans le cahier, personne ne sait. Alors… le cahier, dans le feu.**  
  *Tomorrow Pépé is going to count. Without the book, nobody knows. So… the book, into the fire.*
- `C4-S10-CLA-08` **Tante Clarisse** — **Minuit… les cloches. Pépé bouge ! J'ai peur. Vite, les ciseaux… Et la clé, dans le sapin. Comme mon dé.**  
  *Midnight… the bells. Pépé moves! I'm frightened. Quick, the scissors… And the key, in the tree. Like my thimble.*  [Quietly, reliving it.]  
  ↳ *Pardon ?* → **Minuit… Pépé bouge. Vite, les ciseaux. La clé… dans le sapin.**
- `C4-S10-CLA-07` **Tante Clarisse** — **Et le vin cuit… Pardon, Pépé.**  
  *And the cooked wine… I'm sorry, Pépé.*
- `C4-S10-PEP-04` **Pépé Fortuné** — **Neuf ans… Moi, je ne fais rien pour ma fille. Et toi, Clarisse… tu fais tout.**  
  *Nine years… I do nothing for my daughter. And you, Clarisse… you do everything.*  [Ashamed and quiet, the tyrant gone soft.]
- `C4-S10-PEP-02` **Pépé Fortuné** — **…Clarisse. Trente ans. Et moi… je ne dis jamais merci.**  
  *…Clarisse. Thirty years. And I… I never say thank you.*  [Ashamed, the tyrant gone quiet.]
- `C4-S10-ISI-13` **Isidore Ménard** — **Ce n'est pas une affaire pour la police. C'est une affaire de famille. Et c'est Noël.**  
  *This isn't a case for the police. It's a family matter. And it's Christmas.*

## C4-S11 · Noël — 12h00

> Setting: `mas` · present: Pépé Fortuné, Tante Clarisse, Oncle Gaston, Mireille, Titin, Toto, Isidore Ménard

- `C4-S11-PEP-06` **Pépé Fortuné** — **Mon coffre. Ici, devant tout le monde.**  
  *My strongbox. Here, in front of everyone.*  [Christmas noon. Under the tree, his key back on a new red ribbon, Pépé opens the strongbox.]
- `C4-S11-PEP-07` **Pépé Fortuné** — **Je vais compter… mille, deux mille… Non ! Je ne compte pas !**  
  *I'm going to count… one thousand, two thousand… No! I don't count!*  [He starts counting the bundles, stops, and laughs.]
- `C4-S11-PEP-08` **Pépé Fortuné** — **Pour toi, Clarisse. Trente ans… Merci.**  
  *For you, Clarisse. Thirty years… Thank you.*  [He puts a bundle of notes in her hands.]
- `C4-S11-CLA-01` **Tante Clarisse** — **Pépé… merci.**  
  *Pépé… thank you.*  [Her voice breaks a little.]
- `C4-S11-PEP-09` **Pépé Fortuné** — **Et toi, Mireille… l'atelier ! Tu vas faire les santons avec moi.**  
  *And you, Mireille… the workshop! You're going to make santons with me.*  [Mireille throws her arms round him.]
- `C4-S11-GTN-01` **Oncle Gaston** — **Et moi ?**  
  *And me?*
- `C4-S11-PEP-03` **Pépé Fortuné** — **Toi ? Le nougat !**  
  *You? The nougat!*  [Everyone laughs, Gaston loudest.]
- `C4-S11-TOT-01` **Toto** — **Pépé ! Un cadeau ?**  
  *Pépé! A present?*
- `C4-S11-PEP-04` **Pépé Fortuné** — **Pour toi, Toto. Regarde.**  
  *For you, Toto. Look.*  [A small santon of a boy in a blue cap.]
- `C4-S11-TOT-02` **Toto** — **C'est moi ! Un santon de moi !**  
  *It's me! A santon of me!*
- `C4-S11-TOT-04` **Toto** — **Oh ! Tante Clarisse ! Une lettre de Maman. Pour toi. Pour Noël !**  
  *Oh! Aunt Clarisse! A letter from Mum. For you. For Christmas!*  [Digs a crumpled letter out of his pocket.]
- `C4-S11-CLA-02` **Tante Clarisse** — **« Merci, Clarisse. Merci pour tout. »**  
  *'Thank you, Clarisse. Thank you for everything.'*  [She reads it aloud, and has to stop.]
- `C4-S11-TOT-05` **Toto** — **Tante Clarisse… tu es l'ange de Maman !**  
  *Aunt Clarisse… you're Mum's angel!*
- `C4-S11-PEP-10` **Pépé Fortuné** — **Toto… demain, je vais écrire à ta maman.**  
  *Toto… tomorrow, I'm going to write to your mum.*  [Gruff, wiping his eye.]
- `C4-S11-PEP-05` **Pépé Fortuné** — **Et pour vous, monsieur l'inspecteur… regardez la crèche.**  
  *And for you, inspector… look at the crib.*
- ⚙️ *scene change: {"place": "fin4", "who": []}*
- `C4-S11-ISI-01` **Isidore Ménard** — **Moi ? Dans la crèche ? Avec mon chapeau ?**  
  *Me? In the crib? With my hat?*  [Bends down to the crib: among the santons, a tall thin clay figure in a bowler hat.]
- `C4-S11-TOT-03` **Toto** — **Et votre parapluie !**  
  *And your umbrella!*
- `C4-S11-ISI-02` **Isidore Ménard** — **Treize desserts… douze. Douze boules… treize. Simple. Très simple.**  
  *Thirteen desserts… twelve. Twelve baubles… thirteen. Simple. Very simple.*
- `C4-S11-ISI-04` **Isidore Ménard** — **Et maintenant… la pompe. Avec la main !**  
  *And now… the pompe. By hand!*  [He breaks the round olive-oil bread with his hands, no knife this time, and takes a big happy bite.]
- `C4-S11-ISI-03` **Isidore Ménard** — **Joyeux Noël !**  
  *Merry Christmas!*  [Mouth full, to the player, raising his glass of cooked wine.]
- ⚙️ *scene change: {"place": "fin4b", "who": []}*
- `C4-S11-GTN-02` **Oncle Gaston** — **Inspecteur ! Vous aimez le nougat ?**  
  *Inspector! Do you like nougat?*  [Holding out a piece of white nougat across the lunch table, exactly as on the first day.]
- `C4-S11-ISI-05` **Isidore Ménard** — **Mmm… Oui ! J'aime le nougat. Et la pompe. Et les figues…**  
  *Mmm… Yes! I like nougat. And the pompe. And the figs…*  [Mouth full, eyes closed in bliss.]
- `C4-S11-TOT-06` **Toto** — **Inspecteur ! Vous mangez tous les desserts !**  
  *Inspector! You're eating all the desserts!*  [Laughing.]
- `C4-S11-ISI-06` **Isidore Ménard** — **Je compte les desserts, Toto. Un par un !**  
  *I'm counting the desserts, Toto. One by one!*  [He takes another one. Everyone laughs.]

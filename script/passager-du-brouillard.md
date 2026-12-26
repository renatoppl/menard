# Les Enquêtes de l'inspecteur Ménard — Affaire n° 7 : Le Passager du brouillard

*Chamonix, février 1935. Le téléphérique du Brévent. Au-dessus des nuages, le soleil. En dessous, le brouillard.* · Niveau A2 · generated from `script/case7.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C7-S01 · La lettre — 16h30

> Setting: `gare7` · present: Isidore Ménard

- `C7-S01-ISI-01` **Isidore Ménard** — **Chamonix ! La neige… et là-haut, le mont Blanc !**  
  *Chamonix! The snow… and up there, Mont Blanc!*  [Steps off the little electric train with his suitcase and umbrella, staring up at the white mountains.]
- `C7-S01-ISI-02` **Isidore Ménard** — **Hier soir, j'ai pris le train de nuit à Paris. Ce matin, j'ai changé de train. Et me voilà !**  
  *Last night I took the night train in Paris. This morning I changed trains. And here I am!*  
  ↳ *Pardon ?* → **Hier soir : le train de nuit. Ce matin : un autre train. Et me voilà !**
- ⚙️ *scene change: {"who": ["ISI", "FAU"]}*
- `C7-S01-FAU-01` **Monsieur Faure** — **Inspecteur Ménard ? Edmond Faure. Merci ! Merci d'être venu !**  
  *Inspector Ménard? Edmond Faure. Thank you! Thank you for coming!*  [A big man in a huge shaggy grey wolf-fur coat grabs his hand and shakes it hard.]
- `C7-S01-FAU-02` **Monsieur Faure** — **Jeudi, j'ai reçu une lettre. Une lettre terrible ! Lisez.**  
  *On Thursday I got a letter. A terrible letter! Read it.*  [Pulls a folded letter from his coat, glancing over his shoulder.]
- ⚙️ *scene change: {"letter": true}*
- 👁 `C7-S01-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The anonymous letter, engine-drawn: « Si vous montez samedi, vous ne descendrez pas. » No envelope.
- `C7-S01-ISI-03` **Isidore Ménard** — **« Si vous montez samedi, vous ne descendrez pas. »**  
  *'If you go up on Saturday, you won't come down.'*  [Reads it aloud, slowly.]
- `C7-S01-ISI-04` **Isidore Ménard** — **Pas de nom. Pas de signature. Et l'enveloppe ?**  
  *No name. No signature. And the envelope?*
- `C7-S01-FAU-03` **Monsieur Faure** — **L'enveloppe ? Je… je l'ai jetée.**  
  *The envelope? I… I threw it away.*  [A little too fast.]
- ⚙️ *scene change: {"letter": null}*
- `C7-S01-FAU-10` **Monsieur Faure** — **Ce soir, on dort à l'hôtel du Brévent, en haut du téléphérique.**  
  *Tonight we sleep at the Brévent hotel, at the top of the cable car.*  [Points up at the summit.]
- `C7-S01-FAU-12` **Monsieur Faure** — **Demain, samedi, on descend pour le déjeuner du maire. Et le soir, on remonte… Samedi soir !**  
  *Tomorrow, Saturday, we come down for the mayor's lunch. And in the evening we go up again… On Saturday evening!*  [Counts on his fingers, then stops, frightened: Saturday, like in the letter.]  
  ↳ *Pardon ?* → **Samedi, on descend. Et samedi soir, on remonte !**
- ❓ `C7-S01-Q03` **Isidore Ménard** — **Samedi, Monsieur Faure descend pour le déjeuner. Et le soir… ?**  
  *On Saturday Mr Faure goes down for lunch. And in the evening…?*  
  options: ✅ 🚠 il remonte à l'hôtel · 🚂 il va à Paris · 🎿 il fait du ski
  - if wrong: `C7-S01-ISI-W03` **Isidore Ménard** — **Non… Il dort à l'hôtel, là-haut. Alors, samedi soir, il remonte.**  
  *No… He's sleeping at the hotel, up there. So on Saturday evening he goes up again.*
- `C7-S01-FAU-11` **Monsieur Faure** — **Dimanche matin, il y a le conseil de Chamonix, à l'hôtel.**  
  *On Sunday morning there's the Chamonix council, at the hotel.*
- `C7-S01-FAU-05` **Monsieur Faure** — **Le conseil choisit un ingénieur pour un nouveau téléphérique. Moi… ou Monsieur Rey, de Lyon. Mon ennemi !**  
  *The council chooses an engineer for a new cable car. Me… or Mr Rey, from Lyon. My enemy!*  
  ↳ *Pardon ?* → **Le conseil choisit : moi ou Monsieur Rey.**
- `C7-S01-ISI-05` **Isidore Ménard** — **Et vous avez peur.**  
  *And you're afraid.*
- `C7-S01-FAU-06` **Monsieur Faure** — **Oui ! Alors, j'ai envoyé un télégramme au célèbre inspecteur Ménard. Protégez-moi, inspecteur !**  
  *Yes! So I sent a telegram to the famous Inspector Ménard. Protect me, inspector!*
- `C7-S01-ISI-06` **Isidore Ménard** — **Moi ? Garde du corps ? Je suis inspecteur, pas garde du corps…**  
  *Me? A bodyguard? I'm an inspector, not a bodyguard…*  [One eyebrow up.]
- `C7-S01-FAU-07` **Monsieur Faure** — **Ma sacoche ! Mes plans sont dedans. Mon téléphérique !**  
  *My satchel! My plans are in it. My cable car!*  [Clutches a fat leather satchel under his arm.]
- `C7-S01-FAU-08` **Monsieur Faure** — **Et regardez : pas de skis ! Je ne skie pas. Je suis ingénieur, pas sportif !**  
  *And look: no skis! I don't ski. I'm an engineer, not a sportsman!*  [Laughs loudly and slaps his round belly.]
- ⚙️ *scene change: {"who": ["ISI", "FAU", "DEL", "COL"]}*
- `C7-S01-DEL-01` **Delphine Arnaud** — **Pardon ! Vous êtes l'inspecteur Ménard ? Le célèbre inspecteur !**  
  *Excuse me! Are you Inspector Ménard? The famous inspector!*  [A young woman in a cloche hat and a smart coat, a camera round her neck.]
- `C7-S01-DEL-02` **Delphine Arnaud** — **Delphine Arnaud. Je suis journaliste, à Paris.**  
  *Delphine Arnaud. I'm a journalist, in Paris.*
- `C7-S01-COL-01` **Colette** — **Et moi, c'est Colette ! J'ai huit ans. Je tousse ! Keuf, keuf !**  
  *And I'm Colette! I'm eight. I've got a cough! Cough, cough!*  [A little girl in a cream pompom hat and mustard mittens, very proud of her cough.]
- `C7-S01-DEL-03` **Delphine Arnaud** — **Le docteur a dit : pour la toux, la montagne.**  
  *The doctor said: for a cough, the mountains.*
- `C7-S01-COL-02` **Colette** — **Maman, tu es journaliste… maintenant ?**  
  *Mummy, you're a journalist… now?*  [Puzzled, looking up at her mother.]
- `C7-S01-DEL-04` **Delphine Arnaud** — **Chut, Colette !**  
  *Shh, Colette!*  [Smiles a little too brightly.]
- `C7-S01-ISI-07` **Isidore Ménard** — **Hmm.**  
  *Hmm.*  [One eyebrow rises, all on its own.]
- ⚙️ *scene change: {"who": ["ISI", "FAU", "DEL", "COL", "MAR", "JOS"]}*
- `C7-S01-JOS-01` **Josette Pelletier** — **Bonjour ! Nous sommes en voyage de noces ! Marcel et Josette Pelletier, de Paris.**  
  *Hello! We're on our honeymoon! Marcel and Josette Pelletier, from Paris.*  [Young and pretty, ice skates over her shoulder, on her husband's arm.]
- `C7-S01-MAR-01` **Marcel Pelletier** — **Bonjour… Oh. Monsieur Faure.**  
  *Hello… Oh. Mr Faure.*  [Sees Faure and goes pale.]
- `C7-S01-FAU-09` **Monsieur Faure** — **Pelletier.**  
  *Pelletier.*  [Cold as ice.]
- ❓ `C7-S01-Q02` **Isidore Ménard** — **Colette est à la montagne. Pourquoi ?**  
  *Colette is in the mountains. Why?*  
  options: ✅ 😷 pour sa toux · 🎿 pour le ski · 🏫 pour l'école
  - if wrong: `C7-S01-ISI-W02` **Isidore Ménard** — **Non… Le docteur a dit : pour la toux, la montagne.**  
  *No… The doctor said: for a cough, the mountains.*
- `C7-S01-ISI-08` **Isidore Ménard** — **Bon. Au téléphérique !**  
  *Right. To the cable car!*

## C7-S02 · La cabine — 17h00

> Setting: `cabine7` · present: Isidore Ménard, Monsieur Joly, Monsieur Faure, Delphine Arnaud, Colette, Marcel Pelletier, Josette Pelletier

- `C7-S02-JOL-01` **Monsieur Joly** — **Bonsoir, mesdames et messieurs ! Je suis Joly, le conducteur de la cabine.**  
  *Good evening, ladies and gentlemen! I'm Joly, the cabin conductor.*  [A neat man in a navy uniform and cap, a ticket punch on a strap.]
- `C7-S02-JOL-02` **Monsieur Joly** — **Je compte : un, deux, trois, quatre, cinq, six… et moi : sept. Sept personnes. Fermez la porte !**  
  *I count: one, two, three, four, five, six… and me: seven. Seven people. Close the door!*
- `C7-S02-ISI-01` **Isidore Ménard** — **À Planpraz, nous avons changé de cabine. Et maintenant… on monte encore ?**  
  *At Planpraz we changed cabins. And now… we go up again?*  [Grips his umbrella.]
- `C7-S02-JOL-03` **Monsieur Joly** — **Oui, monsieur. De Planpraz au Brévent. Et ici, il n'y a pas de pylône. Pas un !**  
  *Yes, sir. From Planpraz to the Brévent. And here there's no pylon. Not one!*
- `C7-S02-JOL-04` **Monsieur Joly** — **Mille trois cent vingt mètres de vide !**  
  *Thirteen hundred and twenty metres of empty air!*  [Delighted with the effect.]  
  ↳ *Pardon ?* → **Pas de pylône. Mille trois cent vingt mètres de vide !**
- `C7-S02-ISI-02` **Isidore Ménard** — **Le vide… Ne regardez pas en bas, Ménard. Ne regardez pas en bas…**  
  *Empty air… Don't look down, Ménard. Don't look down…*  [Shuts his eyes and holds his umbrella in both hands like a lifebelt.]
- ❓ `C7-S02-Q01` **Isidore Ménard** — **Entre Planpraz et le Brévent, il y a combien de pylônes ?**  
  *Between Planpraz and the Brévent, how many pylons are there?*  
  options: ✅ 🕳️ zéro : pas de pylône · 🗼 un pylône · 🗼 trois pylônes
  - if wrong: `C7-S02-ISI-W01` **Isidore Ménard** — **Non… Monsieur Joly dit : pas de pylône. Pas un !**  
  *No… Mr Joly says: no pylon. Not one!*
- `C7-S02-COL-01` **Colette** — **Monsieur ! Et là-haut, au plafond, c'est quoi ?**  
  *Sir! And up there, on the ceiling, what's that?*  [Points at a square hatch in the ceiling.]
- `C7-S02-JOL-05` **Monsieur Joly** — **C'est la trappe. Pour monter sur le toit de la cabine. Pour réparer le câble.**  
  *It's the hatch. For climbing onto the roof of the cabin. For repairing the cable.*
- `C7-S02-JOL-06` **Monsieur Joly** — **Moi seul, je monte sur le toit. Et le verrou est toujours fermé. Toujours !**  
  *Only I go up on the roof. And the bolt is always shut. Always!*  [Taps the little bolt proudly.]
- `C7-S02-COL-02` **Colette** — **Je peux monter sur le toit ?**  
  *Can I climb onto the roof?*
- `C7-S02-JOL-07` **Monsieur Joly** — **Non, mademoiselle !**  
  *No, miss!*  [Laughs.]
- `C7-S02-JOL-08` **Monsieur Joly** — **Et voici le téléphone. Avec ce téléphone, on parle à la station, en haut. Il marche toujours, même sans courant.**  
  *And here's the telephone. With this telephone you talk to the station, at the top. It always works, even without current.*
- `C7-S02-JOL-09` **Monsieur Joly** — **La lampe marche avec le courant du câble. Pas de courant… pas de lumière !**  
  *The lamp runs on the cable's current. No current… no light!*
- ❓ `C7-S02-Q02` **Isidore Ménard** — **La trappe, c'est pour… ?**  
  *The hatch is for… ?*  
  options: ✅ ⬆️ monter sur le toit · 🕳️ regarder le vide · 🪟 ouvrir la fenêtre
  - if wrong: `C7-S02-ISI-W02` **Isidore Ménard** — **Non… La trappe : pour monter sur le toit. Pour réparer le câble.**  
  *No… The hatch: for climbing onto the roof. For repairing the cable.*
- ⚙️ *scene change: {"place": "vue7"}*
- `C7-S02-COL-03` **Colette** — **Regardez ! Les nuages sont en dessous !**  
  *Look! The clouds are underneath!*
- `C7-S02-ISI-03` **Isidore Ménard** — **Je ne regarde pas, Colette. Je ne regarde pas…**  
  *I'm not looking, Colette. I'm not looking…*

## C7-S03 · Le sommet — 17h30

> Setting: `sommet7` · present: Isidore Ménard, Monsieur Mollard, Félix, Colette

- `C7-S03-MOL-01` **Monsieur Mollard** — **Bienvenue au Brévent ! Deux mille cinq cents mètres. Je suis Mollard, le mécanicien.**  
  *Welcome to the Brévent! Two thousand five hundred metres. I'm Mollard, the mechanic.*  [A sturdy man in blue work clothes and a cap, a little stiff.]
- `C7-S03-MOL-02` **Monsieur Mollard** — **Vos valises ? Je les ai montées. Elles sont dans vos chambres.**  
  *Your suitcases? I've carried them up. They're in your rooms.*
- `C7-S03-ISI-01` **Isidore Ménard** — **Merci, monsieur. Vous avez monté ma valise… Et moi, je suis monté dans la cabine. Mes jambes tremblent encore !**  
  *Thank you, sir. You carried my suitcase up… And I came up in the cabin. My legs are still shaking!*  
  ↳ *Pardon ?* → **Vous avez monté ma valise. Moi, je suis monté… en tremblant !**
- `C7-S03-MOL-03` **Monsieur Mollard** — **L'hôtel et la station, c'est la même maison. Ici, tout est sous le même toit.**  
  *The hotel and the station are the same building. Here, everything is under one roof.*
- `C7-S03-FEL-01` **Félix** — **Et moi, c'est Félix ! J'ai dix ans. J'habite ici, au sommet, avec Papa et Maman !**  
  *And I'm Félix! I'm ten. I live here, at the top, with Papa and Maman!*  [A boy in a red knitted cap and knickerbockers.]
- `C7-S03-COL-02` **Colette** — **Et ma valise ? Elle est montée toute seule ?**  
  *And my suitcase? Did it come up all by itself?*  [Eyes wide, half believing it.]
- `C7-S03-FEL-03` **Félix** — **Mais non ! Une valise ne monte pas toute seule ! Papa a monté ta valise.**  
  *Of course not! A suitcase doesn't go up by itself! Papa carried your suitcase up.*  [Laughing, proud of his father.]
- `C7-S04-ISI-03` **Isidore Ménard** — **Est… ou a. Un petit mot. Une grande différence.**  
  *Est… or a. A little word. A big difference.*  [Delighted: the old schoolteacher wakes up.]
- `C7-S03-ISI-04` **Isidore Ménard** — **Colette est montée. Qui monte ? Colette ! Monsieur Mollard a monté la valise. Qu'est-ce qui monte ? La valise !**  
  *Colette went up. Who goes up? Colette! Mr Mollard carried the suitcase up. What goes up? The suitcase!*  [The schoolteacher, one finger raised.]  
  ↳ *Pardon ?* → **Colette est montée : elle monte. Monsieur Mollard a monté la valise : il porte la valise.**
- ❓ `C7-S04-Q03` **Isidore Ménard** — **Monsieur Mollard a monté la valise. Qui porte la valise ?**  
  *Mr Mollard carried the suitcase up. Who carries the suitcase?*  
  options: ✅ 🔧 Monsieur Mollard · 🧳 la valise, toute seule
  - if wrong: `C7-S04-ISI-W03` **Isidore Ménard** — **Non… Monsieur Mollard a monté la valise : il porte la valise.**  
  *No… Mr Mollard carried the suitcase up: he carries it.*
- `C7-S03-FEL-02` **Félix** — **Demain, je vous montre ma longue-vue. Avec ma longue-vue, je vois tout !**  
  *Tomorrow I'll show you my telescope. With my telescope I see everything!*
- ⚙️ *scene change: {"who": ["ISI", "MOL", "FEL", "HEL", "FAU", "DEL", "COL"]}*
- `C7-S03-HEL-01` **Madame Faure** — **Edmond ! Enfin ! … Et voici le célèbre inspecteur.**  
  *Edmond! At last! … And here's the famous inspector.*  [A tall, elegant woman in a fur-trimmed coat and a violet silk scarf.]
- `C7-S03-FAU-01` **Monsieur Faure** — **Ma femme, Hélène. Nous sommes arrivés à midi, de Grenoble.**  
  *My wife, Hélène. We arrived at noon, from Grenoble.*
- `C7-S03-FAU-02` **Monsieur Faure** — **Ah, le Brévent ! Je connais bien. En 1930, j'ai travaillé ici.**  
  *Ah, the Brévent! I know it well. In 1930 I worked here.*  [Pats the station wall like an old horse.]
- `C7-S03-HEL-02` **Madame Faure** — **Oh, la jolie petite fille !**  
  *Oh, what a pretty little girl!*  [Bends down and hugs Colette.]
- `C7-S03-COL-01` **Colette** — **Ça sent la violette !**  
  *That smells of violets!*
- `C7-S03-HEL-03` **Madame Faure** — **C'est mon parfum. Toujours la violette.**  
  *It's my perfume. Always violet.*
- `C7-S03-HEL-04` **Madame Faure** — **Pardon. J'ai une migraine. Je vais dans ma chambre.**  
  *Excuse me. I have a migraine. I'm going to my room.*
- ❓ `C7-S03-Q01` **Isidore Ménard** — **Le parfum de Madame Faure, c'est… ?**  
  *Madame Faure's perfume is… ?*  
  options: ✅ 🪻 la violette · 🌹 la rose · 🚬 le tabac
  - if wrong: `C7-S03-ISI-W01` **Isidore Ménard** — **Non… Colette dit : ça sent la violette !**  
  *No… Colette says: it smells of violets!*
- ⚙️ *scene change: {"who": ["ISI", "MOL", "FEL", "REY"]}*
- `C7-S03-REY-01` **Monsieur Rey** — **Faure est arrivé ? Bonsoir, monsieur. Armand Rey, ingénieur, de Lyon.**  
  *Has Faure arrived? Good evening, sir. Armand Rey, engineer, from Lyon.*  [A thin, precise man with a small moustache and a roll of drawings under his arm.]
- `C7-S03-REY-02` **Monsieur Rey** — **Vous êtes son garde du corps ? Bonne chance.**  
  *You're his bodyguard? Good luck.*  [Dry.]

## C7-S04 · Au-dessus des nuages — 9h00

> Setting: `sommet7` · present: Isidore Ménard, Félix

- `C7-S04-ISI-01` **Isidore Ménard** — **Oh ! Une mer de nuages ! Et au-dessus… le soleil et le mont Blanc !**  
  *Oh! A sea of clouds! And above it… the sun and Mont Blanc!*  [Steps out on the terrace, dazzled.]
- `C7-S04-FEL-01` **Félix** — **Bonjour, inspecteur ! Venez ! Ma longue-vue !**  
  *Good morning, inspector! Come! My telescope!*  [At a brass telescope on a tripod.]
- `C7-S04-FEL-02` **Félix** — **Avec ma longue-vue, je vois tout : les skieurs, les chamois, les cabines…**  
  *With my telescope I see everything: skiers, chamois, cabins…*
- `C7-S04-FEL-03` **Félix** — **Et ce matin, à sept heures, j'ai vu Monsieur Faure. Il a monté un grand sac dans l'escalier. Un long sac, comme ça !**  
  *And this morning, at seven, I saw Mr Faure. He carried a big bag up the stairs. A long bag, like this!*  [Spreads his arms wide.]  
  ↳ *Pardon ?* → **Sept heures : Monsieur Faure. Un grand sac. Dans l'escalier.**
- `C7-S04-ISI-02` **Isidore Ménard** — **Un grand sac ? À sept heures du matin ? Hmm.**  
  *A big bag? At seven in the morning? Hmm.*  [Notes it, half amused.]

## C7-S05 · La salle des machines — 9h30

> Setting: `machines7` · present: Isidore Ménard, Monsieur Mollard, Félix, Colette

- `C7-S05-MOL-01` **Monsieur Mollard** — **Voici la salle des machines. Le cœur du téléphérique !**  
  *Here's the machine room. The heart of the cable car!*  [Proud now, wiping his hands on a rag.]
- `C7-S05-MOL-02` **Monsieur Mollard** — **La grande roue tire le câble. Et le câble tire la cabine.**  
  *The big wheel pulls the cable. And the cable pulls the cabin.*
- `C7-S05-MOL-03` **Monsieur Mollard** — **Et ce levier : en haut, tout marche. En bas, on arrête tout. La cabine s'arrête… et la lampe s'éteint.**  
  *And this lever: up, everything runs. Down, we stop everything. The cabin stops… and the lamp goes out.*  
  ↳ *Pardon ?* → **Le levier en haut : tout marche. En bas : tout s'arrête.**
- `C7-S05-MOL-04` **Monsieur Mollard** — **Ne touchez jamais le levier ! Jamais !**  
  *Never touch the lever! Never!*  [Very serious, to the children.]
- `C7-S05-FEL-01` **Félix** — **Moi, je ne touche jamais !**  
  *Me, I never touch it!*  [Hands behind his back.]
- `C7-S05-MOL-05` **Monsieur Mollard** — **Avec ce téléphone, je parle à Joly, dans la cabine.**  
  *With this telephone I talk to Joly, in the cabin.*
- `C7-S05-MOL-06` **Monsieur Mollard** — **Et ce petit escalier monte à l'hôtel. Pour moi, c'est pratique !**  
  *And this little staircase goes up to the hotel. Handy for me!*  [Points at a narrow wooden staircase in the corner.]
- `C7-S05-MOL-07` **Monsieur Mollard** — **Là-haut, il y a une galerie, au-dessus de la cabine. Pour regarder le toit de la cabine.**  
  *Up there is a walkway, above the cabin. For looking at the cabin's roof.*  [Points up at a narrow iron walkway under the roof beams.]
- `C7-S05-MOL-08` **Monsieur Mollard** — **Et voici le tableau des clés : la cave, les skis, la porte… et le grenier.**  
  *And here's the key board: the cellar, the skis, the door… and the attic.*
- ⚙️ *scene change: {"keysZoom": true}*
- 👁 `C7-S05-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The key board, engine-drawn: the GRENIER hook is already empty. Nobody remarks on it.
- ⚙️ *scene change: {"keysZoom": null}*
- `C7-S05-COL-01` **Colette** — **Un grenier ? Il y a un grenier ?**  
  *An attic? There's an attic?*
- `C7-S05-MOL-09` **Monsieur Mollard** — **Oui, au-dessus de la galerie. Mais personne ne monte au grenier. Il fait moins vingt !**  
  *Yes, above the walkway. But nobody goes up to the attic. It's minus twenty!*
- ❓ `C7-S05-Q01` **Isidore Ménard** — **Le levier en bas : qu'est-ce qui se passe ?**  
  *The lever down: what happens?*  
  options: ✅ 🔌 La cabine s'arrête et la lampe s'éteint. · 💨 La cabine va plus vite. · 🤷 Rien.
  - if wrong: `C7-S05-ISI-W01` **Isidore Ménard** — **Non… Monsieur Mollard dit : en bas, on arrête tout. Et la lampe s'éteint.**  
  *No… Mr Mollard says: down, we stop everything. And the lamp goes out.*
- ⚙️ *scene change: {"who": ["ISI", "MOL", "FEL", "COL", "MAT"]}*
- `C7-S05-MAT-01` **Père Mathurin** — **Mollard ! C'est moi. J'ai… euh… le paquet.**  
  *Mollard! It's me. I've got… er… the parcel.*  [An old guide with a white moustache appears at the back door, a worn leather sack over his shoulder.]
- `C7-S05-MOL-10` **Monsieur Mollard** — **Chut ! Pas maintenant, Mathurin ! Ce soir, à cinq heures et demie. À la porte de derrière.**  
  *Shh! Not now, Mathurin! This evening, at half past five. At the back door.*  [Glances at the inspector, whispering.]
- `C7-S05-COL-02` **Colette** — **Ça sent le tabac !**  
  *That smells of tobacco!*
- `C7-S05-MAT-02` **Père Mathurin** — **Bonjour, monsieur. Mathurin, guide. Moi, les téléphériques… pfff ! La montagne, c'est à pied !**  
  *Good morning, sir. Mathurin, guide. Me, cable cars… pfff! The mountain is for walking!*
- `C7-S05-ISI-01` **Isidore Ménard** — **Hmm.**  
  *Hmm.*  [One eyebrow up.]
- ❓ `C7-S05-Q02` **Isidore Ménard** — **Le sac de Mathurin sent… ?**  
  *Mathurin's sack smells of… ?*  
  options: ✅ 🚬 le tabac · 🪻 la violette · 🧀 le fromage
  - if wrong: `C7-S05-ISI-W02` **Isidore Ménard** — **Non… Colette dit : ça sent le tabac !**  
  *No… Colette says: it smells of tobacco!*

## C7-S06 · Les skis de monsieur Rey — 10h00

> Setting: `skis7` · present: Isidore Ménard, Monsieur Rey

- `C7-S06-REY-01` **Monsieur Rey** — **Mes skis ! On a volé mes skis !**  
  *My skis! Someone has stolen my skis!*  [Bursts out of the ski room, furious, waving his arms.]
- `C7-S06-ISI-01` **Isidore Ménard** — **Calmez-vous, monsieur Rey. Où étaient vos skis ?**  
  *Calm down, Mr Rey. Where were your skis?*
- ⚙️ *scene change: {"pose": {}}*
- `C7-S06-REY-02` **Monsieur Rey** — **Ici ! Hier soir, à dix heures, ils étaient là, au numéro quatre. Ce matin, à neuf heures et demie : rien !**  
  *Here! Last night, at ten, they were there, at number four. This morning, at half past nine: nothing!*  
  ↳ *Pardon ?* → **Hier soir : ici. Ce matin : rien !**
- 👁 `C7-S06-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The ski board, engine-drawn: slot 4 « M. Rey » is empty.
- `C7-S06-ISI-02` **Isidore Ménard** — **Hmm… Sur le porte-skis, il y a des poils. Des poils gris.**  
  *Hmm… On the ski rack there are hairs. Grey hairs.*  [Picks a few grey hairs off the rack with two fingers and holds them up to the light.]
- `C7-S06-REY-03` **Monsieur Rey** — **Et le plus drôle : la fixation gauche est cassée ! Qui vole des skis cassés ?**  
  *And the funny part: the left binding is broken! Who steals broken skis?*
- ⚙️ *scene change: {"who": ["ISI", "REY", "FEL", "COL", "DEL", "FAU"]}*
- `C7-S06-ISI-04` **Isidore Ménard** — **Qui est venu ici, ce matin ?**  
  *Who came here this morning?*
- `C7-S06-DEL-01` **Delphine Arnaud** — **Moi ? À sept heures et demie, je cherchais le petit déjeuner. C'est tout.**  
  *Me? At half past seven I was looking for breakfast. That's all.*  [Smooth.]
- `C7-S06-COL-01` **Colette** — **Maman, à sept heures et demie, tu étais dans le couloir. Devant la chambre de Monsieur Faure…**  
  *Mummy, at half past seven you were in the corridor. In front of Mr Faure's room…*
- `C7-S06-DEL-02` **Delphine Arnaud** — **Chut, Colette !**  
  *Shh, Colette!*
- `C7-S06-FEL-01` **Félix** — **Et à sept heures, Monsieur Faure a monté un grand sac. Je l'ai vu !**  
  *And at seven, Mr Faure carried a big bag up. I saw him!*
- `C7-S06-FAU-01` **Monsieur Faure** — **Mes instruments ! Je mesure le vent, sur le toit de la station. Je suis ingénieur !**  
  *My instruments! I measure the wind, on the station roof. I'm an engineer!*  [Laughs, a bit too loud.]
- `C7-S06-FAU-02` **Monsieur Faure** — **Et les skis ? Moi, je ne skie pas. Les skis, pour moi : non merci !**  
  *And skis? Me, I don't ski. Skis, for me: no thank you!*
- `C7-S06-REY-04` **Monsieur Rey** — **Bien sûr. Faure ne skie pas. Faure ne fait rien. Faure parle !**  
  *Of course. Faure doesn't ski. Faure doesn't do anything. Faure talks!*  [Sour.]
- ❓ `C7-S06-Q01` **Isidore Ménard** — **Les skis de Monsieur Rey : la fixation est… ?**  
  *Mr Rey's skis: the binding is… ?*  
  options: ✅ 🔩 cassée · ✨ neuve
  - if wrong: `C7-S06-ISI-W01` **Isidore Ménard** — **Non… Monsieur Rey dit : la fixation gauche est cassée.**  
  *No… Mr Rey says: the left binding is broken.*
- ❓ `C7-S06-Q02` **Isidore Ménard** — **Sur le porte-skis, l'inspecteur trouve… ?**  
  *On the ski rack, the inspector finds… ?*  
  options: ✅ 🐺 des poils gris · 🚬 du tabac · 🪻 du parfum
  - if wrong: `C7-S06-ISI-W02` **Isidore Ménard** — **Non… Regardez : des poils gris.**  
  *No… Look: grey hairs.*
- `C7-S06-ISI-05` **Isidore Ménard** — **Des skis cassés… un grand sac… des poils gris. Pour le moment, c'est un mystère.**  
  *Broken skis… a big bag… grey hairs. For now, it's a mystery.*
- `C7-S06-FAU-03` **Monsieur Faure** — **Allez ! Tout le monde en bas ! Le déjeuner du maire, à midi et demi ! Hélène reste ici, avec sa migraine.**  
  *Come on! Everybody down! The mayor's lunch, at half past twelve! Hélène is staying here, with her migraine.*

## C7-S07 · Le déjeuner du maire — 12h30

> Setting: `restaurant7` · present: Isidore Ménard, Monsieur Faure, Monsieur Rey, Delphine Arnaud, Colette

- `C7-S07-ISI-04` **Isidore Ménard** — **Nous sommes descendus à Chamonix, pour le déjeuner du maire.**  
  *We've come down to Chamonix, for the mayor's lunch.*
- `C7-S07-ISI-01` **Isidore Ménard** — **Une truite aux amandes… Délicieux !**  
  *Trout with almonds… Delicious!*  [A warm Chamonix hotel dining room, Mont Blanc in the window; the mayor at the head of the table.]
- `C7-S07-FAU-01` **Monsieur Faure** — **Monsieur le maire ! Mon téléphérique est le meilleur. Le plus moderne !**  
  *Mr Mayor! My cable car is the best. The most modern!*  [Stands, glass raised.]
- `C7-S07-REY-01` **Monsieur Rey** — **Le plus moderne ? Monsieur Faure, votre câble est trop fin. J'ai fait le calcul.**  
  *The most modern? Mr Faure, your cable is too thin. I've done the calculation.*  [Unrolls a page of figures on the tablecloth.]
- `C7-S07-FAU-02` **Monsieur Faure** — **Mon câble est parfait !**  
  *My cable is perfect!*
- ⚙️ *scene change: {"pose": {"REY": "colere"}}*
- `C7-S07-REY-02` **Monsieur Rey** — **Votre téléphérique va tomber, Faure. Et vous avec !**  
  *Your cable car is going to fall, Faure. And you with it!*  [Very cold.]
- ⚙️ *scene change: {"who": ["ISI", "FAU", "REY", "DEL", "COL", "MAR", "JOS"]}*
- `C7-S07-JOS-01` **Josette Pelletier** — **Oh ! Il a dit : « vous allez tomber » !**  
  *Oh! He said: 'you're going to fall'!*  [At the next table, hand over her mouth.]
- ⚙️ *scene change: {"pose": {}}*
- `C7-S07-FAU-04` **Monsieur Faure** — **Dix mille francs, Pelletier. Lundi. Vous avez signé ce papier.**  
  *Ten thousand francs, Pelletier. Monday. You signed this paper.*  [Waves a small signed paper, then puts it back in the inside pocket of his wolf-fur coat.]
- `C7-S07-MAR-01` **Marcel Pelletier** — **Lundi… Oui, monsieur Faure.**  
  *Monday… Yes, Mr Faure.*  [Very pale.]
- `C7-S07-JOS-02` **Josette Pelletier** — **Marcel ? Quel papier ?**  
  *Marcel? What paper?*
- `C7-S07-MAR-02` **Marcel Pelletier** — **Rien, ma chérie. Rien.**  
  *Nothing, darling. Nothing.*
- ❓ `C7-S07-Q01` **Isidore Ménard** — **Le papier de Marcel est où ?**  
  *Where is Marcel's paper?*  
  options: ✅ 🧥 dans le manteau de Monsieur Faure · 👖 dans la poche de Marcel · 🍽️ sur la table
  - if wrong: `C7-S07-ISI-W01` **Isidore Ménard** — **Non… Monsieur Faure met le papier dans son manteau.**  
  *No… Mr Faure puts the paper in his coat.*
- `C7-S07-DEL-01` **Delphine Arnaud** — **Monsieur Faure, vous avez peur ?**  
  *Mr Faure, are you afraid?*  [Notebook open.]
- `C7-S07-FAU-05` **Monsieur Faure** — **Peur ? Avec l'inspecteur Ménard ? Non !**  
  *Afraid? With Inspector Ménard here? No!*
- `C7-S07-DEL-02` **Delphine Arnaud** — **Et votre femme ? Elle a peur aussi ?**  
  *And your wife? Is she afraid too?*
- `C7-S07-FAU-06` **Monsieur Faure** — **Ma femme ? Elle a une migraine ! Vous posez beaucoup de questions, madame.**  
  *My wife? She has a migraine! You ask a lot of questions, madame.*  [Laughs, but his eyes don't.]
- `C7-S07-COL-01` **Colette** — **Maman pose toujours des questions. C'est son travail. Elle écrit des rapports pour un monsieur, à Paris…**  
  *Mummy always asks questions. It's her job. She writes reports for a man in Paris…*
- `C7-S07-DEL-03` **Delphine Arnaud** — **Chut, Colette ! Mange ta truite.**  
  *Shh, Colette! Eat your trout.*
- `C7-S07-FAU-07` **Monsieur Faure** — **Une cigarette, inspecteur ? Du tabac suisse ! Ici, tout le monde fume suisse. La frontière est à côté !**  
  *A cigarette, inspector? Swiss tobacco! Here everyone smokes Swiss. The border is next door!*  [Offers a silver cigarette case.]
- `C7-S07-ISI-02` **Isidore Ménard** — **Non merci. Je ne fume pas.**  
  *No thank you. I don't smoke.*
- `C7-S07-FAU-08` **Monsieur Faure** — **Atchoum ! Pardon… La montagne, le froid…**  
  *Atchoo! Sorry… The mountains, the cold…*  [Sneezes into a huge handkerchief.]
- `C7-S07-ISI-03` **Isidore Ménard** — **À vos souhaits, monsieur Faure.**  
  *Bless you, Mr Faure.*
- ❓ `C7-S07-Q02` **Isidore Ménard** — **Monsieur Rey dit : « Votre téléphérique va tomber, Faure. Et… »**  
  *Mr Rey says: 'Your cable car is going to fall, Faure. And…'*  
  options: ✅ 🐺 vous avec ! · 📐 moi avec ! · 🎖️ le maire avec !
  - if wrong: `C7-S07-ISI-W02` **Isidore Ménard** — **Non… Monsieur Rey dit : et vous avec !**  
  *No… Mr Rey says: and you with it!*

## C7-S08 · On remonte — 17h00

> Setting: `planpraz7` · present: Isidore Ménard, Monsieur Joly, Monsieur Faure, Monsieur Rey, Delphine Arnaud, Colette, Marcel Pelletier, Josette Pelletier

- `C7-S08-ISI-02` **Isidore Ménard** — **Ici, à Planpraz, on change de cabine. Et on remonte à l'hôtel, pour la nuit.**  
  *Here, at Planpraz, we change cabins. And we go back up to the hotel for the night.*  [Resigned, both hands on his umbrella.]
- `C7-S08-JOS-01` **Josette Pelletier** — **Quel brouillard ! Et il fait déjà nuit !**  
  *What fog! And it's dark already!*
- `C7-S08-JOL-01` **Monsieur Joly** — **La dernière cabine ! Montez, s'il vous plaît !**  
  *The last cabin! All aboard, please!*
- ⚙️ *scene change: {"place": "cabine7", "fog": true, "who": ["ISI", "JOL", "FAU", "REY", "DEL", "COL", "MAR", "JOS"]}*
- `C7-S08-FAU-01` **Monsieur Faure** — **Moi, je m'assois ici, au fond. J'ai froid.**  
  *Me, I'll sit here, at the back. I'm cold.*  [Sinks onto the bench, pulling his huge coat round him.]
- `C7-S08-REY-01` **Monsieur Rey** — **Je m'assois à côté de Faure. Pour le surveiller.**  
  *I'll sit next to Faure. To keep an eye on him.*  [Dry.]
- `C7-S08-MAR-01` **Marcel Pelletier** — **Josette et moi, de l'autre côté.**  
  *Josette and I, on the other side.*  [Sits down next to Faure, not looking at him.]
- `C7-S08-JOL-02` **Monsieur Joly** — **Je compte : un, deux, trois, quatre, cinq, six, sept… et moi : huit. Huit personnes. On part !**  
  *I count: one, two, three, four, five, six, seven… and me: eight. Eight people. We're off!*
- ⚙️ *scene change: {"seats": true}*
- 👁 `C7-S08-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The seating plan, engine-drawn: one long bench. Delphine and Colette, then Rey, Faure (right under the hatch), Marcel and Josette. The inspector and Joly stand at the front.
- ⚙️ *scene change: {"seats": null}*
- ❓ `C7-S08-Q01` **Isidore Ménard** — **Dans la cabine, il y a combien de personnes ?**  
  *How many people are in the cabin?*  
  options: 7️⃣ sept · ✅ 8️⃣ huit · 9️⃣ neuf
  - if wrong: `C7-S08-ISI-W01` **Isidore Ménard** — **Non… Monsieur Joly compte : huit. Avec lui.**  
  *No… Mr Joly counts: eight. Including himself.*
- ❓ `C7-S08-Q02` **Isidore Ménard** — **Monsieur Faure est assis à côté de qui ?**  
  *Who is Mr Faure sitting next to?*  
  options: ✅ 📐 Monsieur Rey · 👧 Colette · 🚡 Monsieur Joly
  - if wrong: `C7-S08-ISI-W02` **Isidore Ménard** — **Non… Regardez le plan : Monsieur Rey est à côté de Monsieur Faure.**  
  *No… Look at the plan: Mr Rey is next to Mr Faure.*
- `C7-S08-COL-01` **Colette** — **Le brouillard ! On ne voit rien !**  
  *The fog! You can't see anything!*
- `C7-S08-ISI-01` **Isidore Ménard** — **Tant mieux. Je ne vois pas le vide.**  
  *All the better. I can't see the drop.*  [Eyes firmly shut.]

## C7-S09 · Le noir — 17h12

> Setting: `cabine7` · present: Isidore Ménard, Monsieur Joly, Monsieur Faure, Monsieur Rey, Delphine Arnaud, Colette, Marcel Pelletier, Josette Pelletier

- ⚙️ *scene change: {"dark": true}*
- `C7-S09-JOS-01` **Josette Pelletier** — **Oh ! Marcel ! Il fait noir !**  
  *Oh! Marcel! It's dark!*  [The cabin jolts to a stop, swinging. The lamp goes out.]
- `C7-S09-JOL-01` **Monsieur Joly** — **Ne bougez pas ! Restez assis. C'est le courant.**  
  *Don't move! Stay seated. It's the current.*
- `C7-S09-COL-01` **Colette** — **Maman… j'ai peur.**  
  *Mummy… I'm scared.*
- `C7-S09-DEL-01` **Delphine Arnaud** — **Je suis là, Colette. Je te tiens.**  
  *I'm here, Colette. I've got you.*
- `C7-S09-ISI-01` **Isidore Ménard** — **Un, deux, trois… Respirez, Ménard. Respirez.**  
  *One, two, three… Breathe, Ménard. Breathe.*
- `C7-S09-REY-01` **Monsieur Rey** — **Qui a ouvert la fenêtre ?!**  
  *Who opened the window?!*  [A window bangs open; an icy wind blows in.]
- `C7-S09-JOL-02` **Monsieur Joly** — **Fermez ! Fermez la fenêtre !**  
  *Shut it! Shut the window!*
- `C7-S09-COL-02` **Colette** — **Quelqu'un marche sur le toit !**  
  *Someone's walking on the roof!*  [A small 'click' above, then something heavy on the roof.]
- `C7-S09-JOL-03` **Monsieur Joly** — **Mais non, mademoiselle. C'est le vent.**  
  *No, no, miss. It's the wind.*
- `C7-S09-FAU-01` **Monsieur Faure** — **Aaaaah !**  
  *Aaaaah!*  [A cry, from above and outside, fading into the fog.]
- `C7-S09-JOS-02` **Josette Pelletier** — **Il tombe ! Quelqu'un tombe !**  
  *He's falling! Someone's falling!*
- `C7-S09-REY-02` **Monsieur Rey** — **Faure ? Faure ! Répondez !**  
  *Faure? Faure! Answer!*
- `C7-S09-JOL-04` **Monsieur Joly** — **Allô ! La station ? Ici Joly. Un passager est tombé !**  
  *Hello! The station? Joly here. A passenger has fallen!*  [On the telephone, in the dark.]
- `C7-S09-MOL-01` **Monsieur Mollard** — **Quoi ?! … Attendez. Je… je remets le courant.**  
  *What?! … Wait. I… I'm putting the current back on.*  [On the telephone, far away, out of breath.]
- ❓ `C7-S09-Q01` **Isidore Ménard** — **Dans le noir, Colette a entendu… ?**  
  *In the dark, Colette heard… ?*  
  options: ✅ 👣 des pas sur le toit · 🚂 un train · 🎵 une chanson
  - if wrong: `C7-S09-ISI-W01` **Isidore Ménard** — **Non… Colette dit : quelqu'un marche sur le toit !**  
  *No… Colette says: someone's walking on the roof!*

## C7-S10 · Sept — 17h17

> Setting: `cabine7` · present: Isidore Ménard, Monsieur Joly, Monsieur Rey, Delphine Arnaud, Colette, Marcel Pelletier, Josette Pelletier

- `C7-S10-ISI-01` **Isidore Ménard** — **La lumière !**  
  *The light!*
- `C7-S10-REY-01` **Monsieur Rey** — **Faure ! Faure n'est plus là !**  
  *Faure! Faure isn't here any more!*  [Staring at the empty seat beside him.]
- `C7-S10-JOL-01` **Monsieur Joly** — **La fenêtre est ouverte !**  
  *The window is open!*  [Slams it shut, white as a sheet.]
- ⚙️ *scene change: {"window": null}*
- `C7-S10-JOS-01` **Josette Pelletier** — **Il est tombé ! Je l'ai vu ! J'ai vu Monsieur Faure tomber par la fenêtre !**  
  *He fell! I saw it! I saw Mr Faure fall out of the window!*  [Sobbing into Marcel's shoulder.]
- `C7-S10-ISI-02` **Isidore Ménard** — **Vous l'avez vu, madame ? Dans le noir ?**  
  *You saw it, madame? In the dark?*  [Gently.]
- `C7-S10-JOS-02` **Josette Pelletier** — **Oui ! Je l'ai vu ! J'en suis sûre !**  
  *Yes! I saw it! I'm sure!*
- `C7-S10-DEL-01` **Delphine Arnaud** — **Le cri… il venait d'en haut. Pas de la fenêtre.**  
  *The cry… it came from above. Not from the window.*  [Quietly, frowning up at the ceiling.]
- `C7-S10-JOL-03` **Monsieur Joly** — **D'en haut ? La trappe est fermée. Toujours !**  
  *From above? The hatch is shut. Always!*  [One quick glance at the ceiling. He doesn't look at the bolt.]
- `C7-S10-JOL-02` **Monsieur Joly** — **Je compte… un, deux, trois, quatre, cinq, six… et moi : sept. Sept !**  
  *I count… one, two, three, four, five, six… and me: seven. Seven!*
- 👁 `C7-S10-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 The empty seat under the hatch; seven people.
- `C7-S10-ISI-03` **Isidore Ménard** — **Huit personnes… et maintenant, sept.**  
  *Eight people… and now, seven.*
- `C7-S10-ISI-04` **Isidore Ménard** — **Monsieur Faure a peur. Il appelle l'inspecteur Ménard. Et l'inspecteur Ménard est là… à trois mètres.**  
  *Mr Faure is afraid. He calls for Inspector Ménard. And Inspector Ménard is there… three metres away.*  [Bitter, to himself.]
- ❓ `C7-S10-Q01` **Isidore Ménard** — **Maintenant, dans la cabine, il y a combien de personnes ?**  
  *Now how many people are in the cabin?*  
  options: 8️⃣ huit · ✅ 7️⃣ sept · 6️⃣ six
  - if wrong: `C7-S10-ISI-W01` **Isidore Ménard** — **Non… Monsieur Joly compte : sept.**  
  *No… Mr Joly counts: seven.*
- `C7-S10-REY-02` **Monsieur Rey** — **Sous la cabine, il y a quatre cents mètres de vide…**  
  *Under the cabin there are four hundred metres of empty air…*  [Hoarse.]

## C7-S11 · La station — 17h30

> Setting: `sommet7` · present: Isidore Ménard, Monsieur Mollard, Félix, Madame Faure

- `C7-S11-MOL-01` **Monsieur Mollard** — **Un passager est tombé ! Un passager !**  
  *A passenger has fallen! A passenger!*  [Runs out of the machine room as the cabin slides into the station.]
- `C7-S11-HEL-01` **Madame Faure** — **Edmond ! … Edmond est tombé ! Oh non ! Edmond !**  
  *Edmond! … Edmond has fallen! Oh no! Edmond!*  [Comes running onto the platform in her coat and violet scarf, before the cabin doors have even opened.]
- ⚙️ *scene change: {"who": ["ISI", "MOL", "FEL", "HEL", "REY", "DEL", "COL", "MAR", "JOS", "JOL"]}*
- `C7-S11-REY-01` **Monsieur Rey** — **Madame… je suis désolé. Votre mari…**  
  *Madame… I'm sorry. Your husband…*
- `C7-S11-MOL-02` **Monsieur Mollard** — **Le courant s'est arrêté… Le levier est descendu. Tout seul ! Je ne comprends pas.**  
  *The current stopped… The lever went down. All by itself! I don't understand.*  [Doesn't look at his son.]
- `C7-S11-FEL-01` **Félix** — **Papa… ?**  
  *Papa… ?*  [Looks at his father strangely, then says nothing.]
- ⚙️ *scene change: {"pose": {"HEL": "pleure", "JOS": "choc"}}*
- `C7-S11-MOL-03` **Monsieur Mollard** — **La tempête arrive. Ce soir, pas de cabine. Personne ne descend !**  
  *The storm's coming. No more cabins tonight. Nobody goes down!*
- ❓ `C7-S11-Q01` **Isidore Ménard** — **Ce soir, on peut descendre à Chamonix ?**  
  *Can we go down to Chamonix tonight?*  
  options: ✅ 🌨️ Non : la tempête. · 🚡 Oui : la dernière cabine.
  - if wrong: `C7-S11-ISI-W01` **Isidore Ménard** — **Non… Monsieur Mollard dit : la tempête arrive. Personne ne descend !**  
  *No… Mr Mollard says: the storm's coming. Nobody goes down!*

## C7-S12 · L'ombre sur le toit — 18h30

> Setting: `salon7` · present: Isidore Ménard, Madame Faure, Monsieur Rey, Delphine Arnaud, Colette, Marcel Pelletier, Josette Pelletier, Monsieur Mollard, Félix

- ⚙️ *scene change: {"who": ["ISI", "HEL", "REY", "DEL", "COL", "MAR", "JOS", "MOL", "FEL", "MAT"]}*
- `C7-S12-MAT-01` **Père Mathurin** — **J'ai trouvé ça. Sous le câble, plus bas. Sur la neige.**  
  *I found this. Under the cable, further down. On the snow.*  [The old guide stumbles in out of the storm, snow on his shoulders, holding a huge wolf-fur coat and a fur hat.]
- `C7-S12-HEL-01` **Madame Faure** — **Le manteau d'Edmond ! Son chapeau !**  
  *Edmond's coat! His hat!*  [Dabs her eyes with a violet handkerchief.]
- `C7-S12-MAT-06` **Père Mathurin** — **J'ai cherché l'homme. Partout ! Un manteau, un chapeau… mais pas d'homme.**  
  *I looked for the man. Everywhere! A coat, a hat… but no man.*  [Shakes his white head, out of breath.]
- ⚙️ *scene change: {"coat": true, "pose": {"HEL": "pleure"}}*
- `C7-S12-MAT-02` **Père Mathurin** — **Et à cinq heures et demie, derrière la station, j'ai vu la cabine arriver. Avec la lumière de la station…**  
  *And at half past five, behind the station, I saw the cabin come in. With the station's light…*
- `C7-S12-MAT-03` **Père Mathurin** — **… sur le toit de la cabine, il y avait une ombre. Un homme !**  
  *… on the roof of the cabin there was a shadow. A man!*
- `C7-S12-REY-01` **Monsieur Rey** — **Sur le toit ? Vous avez bu, Mathurin !**  
  *On the roof? You've been drinking, Mathurin!*
- `C7-S12-MAT-04` **Père Mathurin** — **Un petit génépi. Pour le froid.**  
  *A little génépi. For the cold.*  [Pats the flask in his pocket.]
- `C7-S12-JOS-01` **Josette Pelletier** — **Il a bu ! Une ombre sur le toit ! Ha !**  
  *He's been drinking! A shadow on the roof! Ha!*
- `C7-S12-ISI-01` **Isidore Ménard** — **Hmm.**  
  *Hmm.*  [He doesn't laugh.]
- `C7-S12-DEL-03` **Delphine Arnaud** — **Et son portefeuille ? Il n'est pas dans le manteau !**  
  *And his wallet? It isn't in the coat!*  [Searches the pockets with quick, practised fingers.]
- `C7-S12-ISI-02` **Isidore Ménard** — **Les poches sont vides…**  
  *The pockets are empty…*
- ⚙️ *scene change: {"pose": {"HEL": "pleure", "DEL": "telephone"}}*
- `C7-S12-DEL-01` **Delphine Arnaud** — **Allô, la poste ? Un télégramme pour Paris, s'il vous plaît : « Colis tombé. Je reste. »**  
  *Hello, the post office? A telegram for Paris, please: 'Parcel fallen. Staying on.'*  [At the wall telephone, low voice.]
- `C7-S12-COL-01` **Colette** — **Maman, quel colis ?**  
  *Mummy, what parcel?*
- `C7-S12-DEL-02` **Delphine Arnaud** — **Chut, Colette !**  
  *Shh, Colette!*
- ⚙️ *scene change: {"pose": {"HEL": "pleure"}}*
- `C7-S12-ISI-03` **Isidore Ménard** — **Une lettre… une cabine… et le vide.**  
  *A letter… a cabin… and empty air.*  [Stares into the fire.]
- `C7-S12-MAT-05` **Père Mathurin** — **Cette nuit, personne ne descend. Même à skis. Même moi !**  
  *Tonight nobody goes down. Not even on skis. Not even me!*  [Listens to the storm and shakes his head.]
- `C7-S12-ISI-04` **Isidore Ménard** — **Demain, le brigadier. Ce soir… tout le monde au lit.**  
  *Tomorrow, the police. Tonight… everybody to bed.*
- ❓ `C7-S12-Q01` **Isidore Ménard** — **Mathurin a vu… ?**  
  *Mathurin saw… ?*  
  options: ✅ 👤 une ombre sur le toit de la cabine, à la station · ❄️ Monsieur Faure dans la neige · 🤷 rien
  - if wrong: `C7-S12-ISI-W01` **Isidore Ménard** — **Non… Mathurin dit : à la station, sur le toit de la cabine, il y avait une ombre.**  
  *No… Mathurin says: at the station, on the roof of the cabin, there was a shadow.*
- ❓ `C7-S12-Q02` **Isidore Ménard** — **Dans le manteau, il y a le portefeuille ?**  
  *Is the wallet in the coat?*  
  options: ✅ 🫙 Non : les poches sont vides. · 👛 Oui.
  - if wrong: `C7-S12-ISI-W02` **Isidore Ménard** — **Non… Madame Arnaud cherche : pas de portefeuille.**  
  *No… Mrs Arnaud looks: no wallet.*

## C7-S13 · Le fantôme — 2h00

> Setting: `salon7` · present: Colette

- `C7-S13-COL-01` **Colette** — **J'ai soif… Je descends à la cuisine.**  
  *I'm thirsty… I'll go down to the kitchen.*  [In her nightdress, tiptoeing down the dark stairs with a candle.]
- ⚙️ *scene change: {"ghost": true}*
- `C7-S13-COL-02` **Colette** — **Oh ! Un fantôme ! Un fantôme gris… avec un jambon !**  
  *Oh! A ghost! A grey ghost… with a ham!*  [A grey shape slips across the corridor, a ham under its arm.]
- `C7-S13-COL-03` **Colette** — **« Atchoum ! » Le fantôme a éternué !**  
  *'Atchoo!' The ghost sneezed!*
- ⚙️ *scene change: {"ghost": false, "who": ["COL", "DEL"], "pose": {"COL": "nuit", "DEL": "lampe"}}*
- `C7-S13-COL-04` **Colette** — **Et là… Maman ? Maman sort de la chambre de Monsieur Faure. Avec une lampe !**  
  *And there… Mummy? Mummy's coming out of Mr Faure's room. With a torch!*  [Her mother, in a dressing gown, a torch in her hand, slips out of a door down the corridor.]
- ⚙️ *scene change: {"who": ["COL", "ISI"], "pose": {"COL": "nuit"}}*
- `C7-S13-ISI-01` **Isidore Ménard** — **Colette ? Qu'est-ce que tu fais ? Au lit !**  
  *Colette? What are you doing? Back to bed!*  [In the doorway, sleepy, his coat over his pyjamas, bowler hat on.]
- `C7-S13-COL-05` **Colette** — **Inspecteur ! Un fantôme ! Avec un jambon ! Et il éternue !**  
  *Inspector! A ghost! With a ham! And it sneezes!*
- `C7-S13-ISI-02` **Isidore Ménard** — **Tu rêves, Colette. Les fantômes ne mangent pas de jambon. Au lit !**  
  *You're dreaming, Colette. Ghosts don't eat ham. Bed!*  [Yawns enormously.]
- ❓ `C7-S13-Q01` **Isidore Ménard** — **Le fantôme… ?**  
  *The ghost… ?*  
  options: ✅ 🤧 éternue · 🎵 chante · 😷 tousse
  - if wrong: `C7-S13-ISI-W01` **Isidore Ménard** — **Non… Colette dit : le fantôme a éternué. Atchoum !**  
  *No… Colette says: the ghost sneezed. Atchoo!*

## C7-S14 · Le jambon — 8h00

> Setting: `salon7` · present: Isidore Ménard, Colette, Félix, Monsieur Mollard, Madame Faure, Delphine Arnaud

- `C7-S14-MOL-01` **Monsieur Mollard** — **Ma femme est furieuse : « Qui a mangé le jambon ? » La moitié du jambon a disparu !**  
  *My wife is furious: 'Who ate the ham?' Half the ham has disappeared!*  [Comes in from the kitchen.]
- `C7-S14-COL-01` **Colette** — **C'est le fantôme !**  
  *It's the ghost!*
- `C7-S14-DEL-01` **Delphine Arnaud** — **Colette, tu as rêvé.**  
  *Colette, you dreamed it.*  [Everyone smiles.]
- `C7-S14-COL-02` **Colette** — **Keuf, keuf !**  
  *Cough, cough!*
- `C7-S14-ISI-01` **Isidore Ménard** — **Tu tousses, Colette.**  
  *You're coughing, Colette.*
- `C7-S14-COL-03` **Colette** — **Moi, je tousse. Je n'éternue pas ! Le fantôme, lui, il éternue !**  
  *Me, I cough. I don't sneeze! The ghost, he sneezes!*
- `C7-S14-FEL-01` **Félix** — **Et le plateau de Madame Faure ? Hier soir, Maman a monté un plateau : une soupe, du pain.**  
  *And Madame Faure's tray? Last night Maman carried a tray up: soup, bread.*
- `C7-S14-FEL-02` **Félix** — **Madame Faure a dit : je ne mange pas. Ce matin… le plateau est vide !**  
  *Madame Faure said: I'm not eating. This morning… the tray is empty!*
- ⚙️ *scene change: {"pose": {"HEL": "froide"}}*
- `C7-S14-HEL-01` **Madame Faure** — **J'ai… j'ai eu faim. La nuit. C'est normal.**  
  *I… I got hungry. In the night. It's normal.*  [Too quickly.]
- ❓ `C7-S14-Q01` **Isidore Ménard** — **Qui tousse ?**  
  *Who coughs?*  
  options: ✅ 👧 Colette · 👻 le fantôme
  - if wrong: `C7-S14-ISI-W01` **Isidore Ménard** — **Non… Colette dit : moi, je tousse. Le fantôme, lui, il éternue.**  
  *No… Colette says: me, I cough. The ghost, he sneezes.*
- ❓ `C7-S14-Q02` **Isidore Ménard** — **Le plateau de Madame Faure, ce matin, est… ?**  
  *Madame Faure's tray, this morning, is… ?*  
  options: ✅ 🫙 vide · 🍲 plein
  - if wrong: `C7-S14-ISI-W02` **Isidore Ménard** — **Non… Félix dit : le plateau est vide.**  
  *No… Félix says: the tray is empty.*

## C7-S15 · Le brigadier — 10h00

> Setting: `sommet7` · present: Isidore Ménard, Félix, Colette

- `C7-S15-FEL-01` **Félix** — **Inspecteur ! Il n'y a plus de vent ! Vite, ma longue-vue !**  
  *Inspector! The wind has stopped! Quick, my telescope!*  [On the snowed-in terrace, scarf over his nose, pointing at the brass telescope.]
- ⚙️ *scene change: {"scope": true}*
- 👁 `C7-S15-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*  🌱 Through the telescope, engine-drawn: the whole slope is white and smooth. No ski tracks, no footprints.
- `C7-S15-ISI-04` **Isidore Ménard** — **La neige est toute blanche.**  
  *The snow is all white.*  [One eye to the telescope, sweeping slowly from left to right.]
- `C7-S15-FEL-02` **Félix** — **Pas de traces de skis. Pas de traces de pas. Rien !**  
  *No ski tracks. No footprints. Nothing!*
- ❓ `C7-S15-Q05` **Isidore Ménard** — **Dehors, dans la neige, il y a des traces ?**  
  *Outside, in the snow, are there any tracks?*  
  options: 🎿 Oui, des traces de skis. · 👣 Oui, des traces de pas. · ✅ ❄️ Non. La neige est toute blanche.
  - if wrong: `C7-S15-ISI-W05` **Isidore Ménard** — **Non… Regardez bien. La neige est toute blanche.**  
  *No… Look carefully. The snow is all white.*
- ⚙️ *scene change: {"scope": null, "place": "salon7", "light": "jour", "storm": true, "coat": true, "who": ["ISI", "GAI", "JOL", "REY", "MAR", "JOS", "COL", "DEL"]}*
- `C7-S15-GAI-01` **Brigadier Gaillard** — **Brigadier Gaillard, gendarmerie de Chamonix ! Le vent s'est arrêté une heure. Je suis monté avec la cabine.**  
  *Sergeant Gaillard, Chamonix gendarmerie! The wind dropped for an hour. I came up with the cabin.*  [A broad gendarme in a dark cape and kepi, snow on his moustache.]
- `C7-S15-JOL-01` **Monsieur Joly** — **Un seul voyage ! Personne n'est descendu. Et le vent revient !**  
  *Just one trip! Nobody went down. And the wind's coming back!*  [Behind him, snow on his navy cap, closing the door with his shoulder.]
- `C7-S15-GAI-02` **Brigadier Gaillard** — **Un homme est tombé, hein ? Et où est-il ? Sous la neige ! Avec cette tempête, on ne trouve rien. On cherche au printemps.**  
  *A man fell, eh? And where is he? Under the snow! In this storm we won't find anything. We'll look in the spring.*  [Stamps the snow off his boots.]  
  ↳ *Pardon ?* → **L'homme ? Sous la neige ! On cherche au printemps.**
- `C7-S15-GAI-16` **Brigadier Gaillard** — **Bon. Qui était à côté de la fenêtre ?**  
  *Right. Who was next to the window?*
- `C7-S15-REY-01` **Monsieur Rey** — **Moi, à côté de Faure. Et de l'autre côté : Monsieur et Madame Pelletier.**  
  *Me, next to Faure. And on the other side: Mr and Mrs Pelletier.*
- `C7-S15-GAI-03` **Brigadier Gaillard** — **Pelletier ! Vos gants !**  
  *Pelletier! Your gloves!*  [Snatches Marcel's gloves and peers at them.]
- ⚙️ *scene change: {"pose": {"GAI": "accuse", "JOS": "choc"}}*
- `C7-S15-GAI-04` **Brigadier Gaillard** — **Des poils gris ! Des poils de loup ! Comme le manteau de Monsieur Faure !**  
  *Grey hairs! Wolf hairs! Like Mr Faure's coat!*
- `C7-S15-GAI-05` **Brigadier Gaillard** — **Et dans votre poche… ce papier : « Je dois dix mille francs à Monsieur Faure. Marcel Pelletier. » Voilà le motif !**  
  *And in your pocket… this paper: 'I owe Mr Faure ten thousand francs. Marcel Pelletier.' There's the motive!*
- `C7-S15-JOS-01` **Josette Pelletier** — **Marcel… Dans le noir, tu as lâché ma main. Pendant une minute !**  
  *Marcel… In the dark, you let go of my hand. For a minute!*  [Horrified.]
- `C7-S15-GAI-06` **Brigadier Gaillard** — **Monsieur Pelletier, je vous arrête !**  
  *Mr Pelletier, I'm arresting you!*
- `C7-S15-ISI-01` **Isidore Ménard** — **Un moment, brigadier.**  
  *One moment, sergeant.*  [Raises his umbrella like a schoolmaster's pointer.]
- ❓ `C7-S15-Q01` **Isidore Ménard** — **Monsieur Faure est tombé par la fenêtre ? Dans le noir, Colette a entendu… ?**  
  *Did Mr Faure fall out of the window? In the dark, Colette heard… ?*  
  options: ✅ 👣 des pas sur le toit · 🚂 un train · 🤷 rien
  - if wrong: `C7-S15-ISI-W01` **Isidore Ménard** — **Non… Souvenez-vous : dans le noir, Colette a dit : quelqu'un marche sur le toit !**  
  *No… Remember: in the dark, Colette said: someone's walking on the roof!*
- ❓ `C7-S15-Q02` **Isidore Ménard** — **Et le cri, il venait d'où ?**  
  *And the cry, where did it come from?*  
  options: ✅ ⬆️ d'en haut · 🪟 de la fenêtre · 🚪 de la porte
  - if wrong: `C7-S15-ISI-W02` **Isidore Ménard** — **Non… Madame Arnaud a dit : le cri venait d'en haut.**  
  *No… Mrs Arnaud said: the cry came from above.*
- ⚙️ *scene change: {"pose": {"JOS": "choc"}}*
- `C7-S15-GAI-07` **Brigadier Gaillard** — **Des pas sur le toit ? Un cri en haut ? Bah !**  
  *Steps on the roof? A cry from above? Bah!*
- ⚙️ *scene change: {"pose": {"MAR": "aveu", "JOS": "choc"}}*
- `C7-S15-MAR-01` **Marcel Pelletier** — **D'accord ! D'accord ! J'ai pris mon papier. C'est tout !**  
  *All right! All right! I took my paper. That's all!*  [Bursts out.]
- `C7-S15-MAR-02` **Marcel Pelletier** — **Dans le noir, j'ai touché le manteau. Il était sur le banc. Vide ! Personne dedans !**  
  *In the dark, I touched the coat. It was on the bench. Empty! Nobody inside it!*
- `C7-S15-MAR-03` **Marcel Pelletier** — **J'ai pris mon papier dans la poche. Et puis… le manteau est monté. Tout seul ! Vers le plafond !**  
  *I took my paper from the pocket. And then… the coat went up. All by itself! Towards the ceiling!*  [Still frightened by the memory.]
- `C7-S15-GAI-08` **Brigadier Gaillard** — **Le manteau est monté tout seul ? Ha ! Et moi, je suis le président de la République !**  
  *The coat went up all by itself? Ha! And I'm the President of the Republic!*
- `C7-S15-ISI-02` **Isidore Ménard** — **Un manteau ne monte pas tout seul, brigadier. Est monté… ou… quelqu'un a monté le manteau.**  
  *A coat doesn't go up by itself, sergeant. Went up… or… someone carried the coat up.*  [Eyebrow.]
- ❓ `C7-S15-Q03` **Isidore Ménard** — **Le manteau est monté. Pourquoi ?**  
  *The coat went up. Why?*  
  options: ✅ 🙋 Quelqu'un a monté le manteau. · 🧥 Le manteau est monté tout seul. · 🌬️ C'est le vent.
  - if wrong: `C7-S15-ISI-W06` **Isidore Ménard** — **Non… Une valise ne monte pas toute seule. Un manteau non plus !**  
  *No… A suitcase doesn't go up by itself. Nor does a coat!*
- ⚙️ *scene change: {"pose": {}}*
- `C7-S15-GAI-09` **Brigadier Gaillard** — **Bon. Je ne vous arrête pas, Pelletier… pour le moment. Ne quittez pas l'hôtel. Et ce papier, je le garde.**  
  *All right. I'm not arresting you, Pelletier… for now. Don't leave the hotel. And this paper, I'm keeping it.*
- `C7-S15-JOS-02` **Josette Pelletier** — **Marcel… dix mille francs ? Le casino ?**  
  *Marcel… ten thousand francs? The casino?*
- `C7-S15-MAR-04` **Marcel Pelletier** — **Pardon, Josette.**  
  *I'm sorry, Josette.*  [Head down.]
- ⚙️ *scene change: {"who": ["ISI", "GAI", "MAT", "COL", "DEL", "REY"]}*
- `C7-S15-GAI-10` **Brigadier Gaillard** — **Alors, qui ? Le portefeuille de Monsieur Faure a disparu ! Qui a trouvé le manteau ? Vous, Mathurin !**  
  *So who? Mr Faure's wallet has disappeared! Who found the coat? You, Mathurin!*
- `C7-S15-GAI-11` **Brigadier Gaillard** — **Un vieux guide. Pas d'argent. Il déteste les téléphériques. Mathurin, votre sac !**  
  *An old guide. No money. He hates cable cars. Mathurin, your sack!*
- `C7-S15-MAT-01` **Père Mathurin** — **Mon sac ? Non !**  
  *My sack? No!*  [Clutches his old leather sack.]
- ⚙️ *scene change: {"sac": true}*
- `C7-S15-GAI-12` **Brigadier Gaillard** — **Ah ah ! … Du tabac ? Du tabac suisse ?**  
  *Aha! … Tobacco? Swiss tobacco?*  [Pulls out packets of cigarettes with foreign labels.]
- `C7-S15-COL-01` **Colette** — **Ça sent le tabac !**  
  *That smells of tobacco!*
- `C7-S15-MAT-02` **Père Mathurin** — **Bon… oui. Je suis contrebandier. Pas voleur ! Le portefeuille, je ne l'ai jamais vu.**  
  *All right… yes. I'm a smuggler. Not a thief! The wallet, I've never seen it.*
- `C7-S15-MAT-03` **Père Mathurin** — **Et l'ombre sur le toit… je n'ai pas rêvé ! Quand la cabine est arrivée, il y avait un homme sur le toit !**  
  *And the shadow on the roof… I didn't dream it! When the cabin came in, there was a man on the roof!*
- ❓ `C7-S15-Q04` **Isidore Ménard** — **Mathurin est… ?**  
  *Mathurin is… ?*  
  options: ✅ 🚬 contrebandier, pas voleur · 👛 voleur · 📐 ingénieur
  - if wrong: `C7-S15-ISI-W04` **Isidore Ménard** — **Non… Mathurin dit : je suis contrebandier. Pas voleur !**  
  *No… Mathurin says: I'm a smuggler. Not a thief!*
- ⚙️ *scene change: {"sac": null}*
- `C7-S15-GAI-13` **Brigadier Gaillard** — **Du tabac ? … Quel tabac ? Je ne vois rien. Aujourd'hui, je cherche un homme. Pas du tabac.**  
  *Tobacco? … What tobacco? I don't see anything. Today I'm looking for a man. Not tobacco.*  [Pushes the packets back into the sack, looking at the ceiling.]
- `C7-S15-GAI-14` **Brigadier Gaillard** — **Alors, inspecteur ? Qu'est-ce qui s'est passé ?**  
  *So, inspector? What happened?*
- `C7-S15-ISI-03` **Isidore Ménard** — **Je ne sais pas encore, brigadier. Mais je vais trouver.**  
  *I don't know yet, sergeant. But I'm going to find out.*  [Takes out his notebook.]
- `C7-S15-GAI-15` **Brigadier Gaillard** — **Voici les affaires de Monsieur Faure. Sa sacoche, ses papiers. Cherchez, inspecteur !**  
  *Here are Mr Faure's things. His satchel, his papers. Search, inspector!*  [Drops the fat leather satchel on the table.]

---

## L'enquête (investigation hub)

`C7-HUB-ISI-01` **Isidore Ménard** — **Dimanche, onze heures. Dehors, la tempête. Ici, tout le monde. Posez des questions. Regardez. Et avec le carnet : réfléchissez !**  
  *Sunday, eleven o'clock. Outside, the storm. In here, everyone. Ask questions. Look. And with the notebook: think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Hier, à cinq heures, vous étiez où ? | ✋ Qu'est-ce que vous avez fait ? | 👀 Vous avez vu quoi ? Vous avez entendu quoi ? |
|---|---|---|---|
| **Madame Faure** | **À cinq heures ? Dans ma chambre. Avec ma migraine. Toute la soirée.**<br>*At five? In my room. With my migraine. All evening.* 📌`HEL_CHAMBRE` | **J'ai dormi un peu. Puis j'ai entendu : « Un passager est tombé ! » Et j'ai couru.**<br>*I slept a little. Then I heard: 'A passenger has fallen!' And I ran.* | **Personne. J'étais seule.**<br>*Nobody. I was alone.* |
| **Monsieur Rey** | **Dans la cabine. À côté de Faure.**<br>*In the cabin. Next to Faure.* | **Dans le noir, j'ai entendu la fenêtre. Puis le cri. J'ai appelé Faure. Pas de réponse.**<br>*In the dark I heard the window. Then the cry. I called Faure. No answer.* | **Avant le noir, Faure était nerveux. Il regardait sa montre. Toujours sa montre !**<br>*Before the dark, Faure was nervous. He kept looking at his watch. Always his watch!* |
| **Delphine Arnaud** | **Dans la cabine, avec Colette. Devant.**<br>*In the cabin, with Colette. At the front.* | **Dans le noir, j'ai tenu Colette. Et le cri… il venait d'en haut. Pas de la fenêtre. J'en suis sûre.**<br>*In the dark I held Colette. And the cry… it came from above. Not from the window. I'm sure of it.* 📌`CRI_HAUT` | **Je n'ai rien vu. Il faisait noir. Mais Colette a dit : « Quelqu'un marche sur le toit ! »**<br>*I didn't see anything. It was dark. But Colette said: 'Someone's walking on the roof!'* |
| **Monsieur Mollard** | **Dans la salle des machines. Toute la soirée. Je n'ai pas quitté la salle.**<br>*In the machine room. All evening. I didn't leave the room.* 📌`MOL_SALLE` | **À cinq heures douze, le levier est descendu. Tout seul ! Joly a téléphoné. Puis j'ai remis le courant.**<br>*At twelve minutes past five, the lever went down. All by itself! Joly telephoned. Then I put the current back on.* | **Personne. Félix était à la longue-vue.**<br>*Nobody. Félix was at the telescope.* |
| **Félix** | **Dans l'entrée. Puis sur la terrasse, à la longue-vue. Mais avec le brouillard, je n'ai rien vu.**<br>*In the hall. Then on the terrace, at the telescope. But with the fog, I didn't see anything.* | **À cinq heures dix, dans l'entrée, Papa a monté la malle de Madame Faure. Elle était lourde !**<br>*At ten past five, in the hall, Papa carried Madame Faure's trunk up. It was heavy!* 📌`FEL_MALLE` | **Samedi matin, à sept heures, Monsieur Faure a monté un grand sac. Vers le grenier !**<br>*On Saturday morning, at seven, Mr Faure carried a big bag up. Towards the attic!* 📌`FEL_SAC` |
| **Colette** | **Dans la cabine, avec Maman.**<br>*In the cabin, with Mummy.* | **Dans le noir, j'ai entendu des pas. Sur le toit ! Toc, toc, toc. Personne ne me croit !**<br>*In the dark I heard footsteps. On the roof! Thump, thump, thump. Nobody believes me!* 📌`PAS_TOIT` | **Cette nuit, j'ai vu le fantôme. Il avait un jambon. Il a éternué ! Et après, Maman est sortie de la chambre de Monsieur Faure. Avec une lampe.**<br>*Last night I saw the ghost. It had a ham. It sneezed! And afterwards Mummy came out of Mr Faure's room. With a torch.* 📌`COL_NUIT` |
| **Monsieur Joly** | **Dans la cabine, devant, au téléphone.**<br>*In the cabin, at the front, by the telephone.* | **Dans le noir, j'ai dit : restez assis ! Puis le cri. Alors, j'ai téléphoné à la station.**<br>*In the dark I said: stay seated! Then the cry. So I telephoned the station.* | **Personne n'est sorti par la porte. Et la trappe… le verrou est toujours fermé. Toujours !**<br>*Nobody went out by the door. And the hatch… the bolt is always shut. Always!* 📌`JOL_VERROU` |

### Objects (close-ups)

- **le manteau** — `C7-HUB-OBJ-MANTEAU` **Isidore Ménard** — **Le manteau de Monsieur Faure. Un grand manteau de loup. Les poches sont vides : pas de portefeuille. Pas de papier.**  
  *Mr Faure's coat. A big wolf-fur coat. The pockets are empty: no wallet. No paper.* 📌`MANTEAU`
- **la cabine** — `C7-HUB-OBJ-CABINE` **Isidore Ménard** — **La cabine, à la station. La fenêtre s'ouvre de l'intérieur. Une fenêtre ne s'ouvre pas toute seule.**  
  *The cabin, in the station. The window opens from the inside. A window doesn't open by itself.* 📌`FENETRE_INT`
- **le toit de la cabine** — `C7-HUB-OBJ-TOIT` **Isidore Ménard** — **De la galerie, je regarde le toit de la cabine. Il y a du givre. Et dans le givre… des pas ! Des pas d'homme !**  
  *From the walkway I look at the roof of the cabin. There's frost. And in the frost… footprints! A man's footprints!* 📌`TOIT_PAS`
- **le levier** — `C7-HUB-OBJ-LEVIER` **Isidore Ménard** — **Le levier de la salle des machines. En haut, tout marche. En bas, tout s'arrête. Hmm… un parfum ?**  
  *The machine-room lever. Up, everything runs. Down, everything stops. Hmm… a perfume?* 📌`LEVIER`
- **le tableau des clés** — `C7-HUB-OBJ-CLES` **Isidore Ménard** — **Le tableau des clés. La cave, les skis, la porte… Et le grenier ? La clé du grenier n'est pas là !**  
  *The key board. The cellar, the skis, the door… And the attic? The attic key isn't there!* 📌`CLE_GRENIER`
- **la lettre et l'enveloppe** — `C7-HUB-OBJ-LETTRE` **Isidore Ménard** — **La lettre : « Si vous montez samedi, vous ne descendrez pas. » Pas de nom. Et l'enveloppe ?**  
  *The letter: 'If you go up on Saturday, you won't come down.' No name. And the envelope?* 📌`LETTRE`
  - ↻ back: `C7-HUB-OBJ-LETTRE-B` **Isidore Ménard** — **L'enveloppe ! Dans la sacoche de Monsieur Faure. Il a dit : « Je l'ai jetée. » Non ! Le tampon de la poste : Grenoble, jeudi, huit heures.**  
  *The envelope! In Mr Faure's satchel. He said: 'I threw it away.' No! The postmark: Grenoble, Thursday, eight o'clock.* 📌`TAMPON`
- **le registre** — `C7-HUB-OBJ-REGISTRE` **Isidore Ménard** — **Le registre de l'hôtel. Monsieur et Madame Faure habitent à Grenoble. Monsieur Rey, à Lyon. Madame Arnaud, à Paris. Les Pelletier, à Paris : à Chamonix depuis lundi.**  
  *The hotel register. Mr and Mrs Faure live in Grenoble. Mr Rey, in Lyon. Mrs Arnaud, in Paris. The Pelletiers, in Paris: in Chamonix since Monday.* 📌`REGISTRE`
- **le tableau des skis** — `C7-HUB-OBJ-SKIS` **Isidore Ménard** — **Le tableau des skis. Numéro quatre : « M. Rey ». Toujours vide. Les skis de Monsieur Rey… toujours pas là.**  
  *The ski board. Number four: 'M. Rey'. Still empty. Mr Rey's skis… still not there.* 📌`SKIS_REY`

### Montrer (show an object to someone)

- `FEL_MALLE:MOL` → **Félix… Bon. C'est vrai. Madame Faure m'a demandé : « Montez ma malle, s'il vous plaît. » J'ai monté la malle. Cinq minutes ! C'est interdit, je sais. La salle des machines était vide. Quand je suis revenu, le levier était en bas. J'ai pensé : c'est Félix. Alors, je n'ai rien dit.** — *Félix… All right. It's true. Madame Faure asked me: 'Carry my trunk up, please.' I carried the trunk up. Five minutes! It's forbidden, I know. The machine room was empty. When I came back, the lever was down. I thought: it's Félix. So I said nothing.* 📌`MOL_AVOUE`
- `HEL_CHAMBRE:MOL` → **Dans sa chambre ? Non. J'ai monté la malle dans sa chambre, à cinq heures dix. Il n'y avait personne.** — *In her room? No. I carried the trunk up to her room at ten past five. There was nobody there.* 📌`CHAMBRE_VIDE`
- `CHAMBRE_VIDE:FEL` → **Madame Faure ? Mais elle est descendue ! Par le petit escalier. Je l'ai vue !** — *Madame Faure? But she went down! By the little staircase. I saw her!* 📌`HEL_DESCEND`
- `LEVIER:COL` → **Ça sent la violette ! Comme Madame Faure !** — *That smells of violets! Like Madame Faure!* 📌`LEVIER_VIOLETTE`
- `TOIT_PAS:JOL` → **Des pas sur le toit ? … Le verrou ! Je n'ai pas regardé ! … Oh non. Le verrou de la trappe est ouvert.** — *Footprints on the roof? … The bolt! I didn't look! … Oh no. The hatch bolt is open.* 📌`VERROU_OUVERT`
- `COL_NUIT:DEL` → **Colette… Bon. Inspecteur, je ne suis pas journaliste. Je suis inspectrice. À La Prévoyante, une compagnie d'assurance. Voici ma carte.** — *Colette… All right. Inspector, I'm not a journalist. I'm an inspector. At La Prévoyante, an insurance company. Here's my card.* 📌`DEL_PREVOYANTE`
- `DEL_PREVOYANTE:DEL` → **Monsieur Faure a pris une assurance chez nous, en janvier. Cinq cent mille francs ! Pour un accident : le double. Pour un suicide : rien. Et l'argent va à Madame Faure. Alors, je suis venue.** — *Mr Faure took out insurance with us, in January. Five hundred thousand francs! For an accident: double. For a suicide: nothing. And the money goes to Madame Faure. So I came.* 📌`ASSURANCE`
- `ASSURANCE:REY` → **Faure a besoin d'argent ? Bien sûr ! Son câble est trop fin. Trois villes ont payé, et Faure n'a rien construit. Au conseil, avec mon calcul, Faure est fini.** — *Faure needs money? Of course! His cable is too thin. Three towns have paid, and Faure has built nothing. At the council, with my calculation, Faure is finished.* 📌`REY_CALCUL`
- `MOL_AVOUE:FEL` → **Papa ! Je n'ai pas touché le levier ! Jamais !** — *Papa! I didn't touch the lever! Never!*
- `CLE_GRENIER:MOL` → **La clé du grenier ? … Elle n'est pas au tableau ? Mais personne ne monte au grenier !** — *The attic key? … It isn't on the board? But nobody goes up to the attic!*
- `FEL_SAC:HEL` → **Un grand sac ? Les instruments d'Edmond. Il mesure le vent.** — *A big bag? Edmond's instruments. He measures the wind.*
- `SKIS_REY:REY` → **Mes skis… Et avec la fixation cassée ! C'est ridicule !** — *My skis… And with the broken binding! It's ridiculous!*
- `TAMPON:HEL` → **Grenoble ? Nous habitons à Grenoble. Et alors ? Tout le monde peut poster une lettre à Grenoble !** — *Grenoble? We live in Grenoble. So what? Anyone can post a letter in Grenoble!*
- `TAMPON:REY` → **Jeudi matin ? J'étais à Lyon. Au bureau, avec dix ingénieurs.** — *Thursday morning? I was in Lyon. At the office, with ten engineers.*
- `LEVIER_VIOLETTE:HEL` → **La violette ? Beaucoup de dames aiment la violette !** — *Violets? Lots of ladies like violets!*
- `CHAMBRE_VIDE:HEL` → **Vide ? J'étais… aux toilettes. Oui. Aux toilettes.** — *Empty? I was… in the bathroom. Yes. In the bathroom.*
- `CRI_HAUT:REY` → **D'en haut ? … Oui. C'est vrai. Le cri venait d'en haut.** — *From above? … Yes. It's true. The cry came from above.*
- `JOL_VERROU:COL` → **Le verrou ? Moi, j'ai entendu « clic ». En haut !** — *The bolt? Me, I heard 'click'. Up above!*
- `PAS_TOIT:JOL` → **Des pas ? C'était le vent, mademoiselle.** — *Footsteps? It was the wind, miss.*
- `MANTEAU:HEL` → **Le manteau d'Edmond… Oh, Edmond !** — *Edmond's coat… Oh, Edmond!*
- `HEL_DESCEND:HEL` → **Descendue ? Moi ? … Pour chercher de l'aspirine. Pour ma migraine !** — *Went down? Me? … To look for aspirin. For my migraine!*
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `HEL_CHAMBRE` 🛏️ **Madame Faure : « À cinq heures, j'étais dans ma chambre. Toute la soirée. »** — *Madame Faure: 'At five I was in my room. All evening.'*
- `MOL_SALLE` ⚙️ **Monsieur Mollard : « Je n'ai pas quitté la salle des machines. »** — *Mr Mollard: 'I didn't leave the machine room.'*
- `FEL_MALLE` 🧳 **Félix : « À cinq heures dix, Papa a monté la malle de Madame Faure. »** — *Félix: 'At ten past five, Papa carried Madame Faure's trunk up.'*
- `FEL_SAC` 🎒 **Félix : samedi, à sept heures, Monsieur Faure a monté un grand sac vers le grenier.** — *Félix: on Saturday at seven, Mr Faure carried a big bag up towards the attic.*
- `PAS_TOIT` 👣 **Colette : dans le noir, des pas sur le toit de la cabine.** — *Colette: in the dark, footsteps on the roof of the cabin.*
- `COL_NUIT` 👻 **Colette : la nuit, un fantôme avec un jambon. Il éternue. Et Maman sort de la chambre de Monsieur Faure.** — *Colette: in the night, a ghost with a ham. It sneezes. And Mummy comes out of Mr Faure's room.*
- `CRI_HAUT` ⬆️ **Madame Arnaud : le cri venait d'en haut. Pas de la fenêtre.** — *Mrs Arnaud: the cry came from above. Not from the window.*
- `JOL_VERROU` 🔒 **Monsieur Joly : « Le verrou de la trappe est toujours fermé. »** — *Mr Joly: 'The hatch bolt is always shut.'*
- `MANTEAU` 🧥 **Le manteau de Monsieur Faure : les poches sont vides. Pas de portefeuille, pas de papier.** — *Mr Faure's coat: the pockets are empty. No wallet, no paper.*
- `FENETRE_INT` 🪟 **La fenêtre de la cabine s'ouvre de l'intérieur.** — *The cabin window opens from the inside.*
- `TOIT_PAS` 🧊 **Sur le toit de la cabine, dans le givre : des pas d'homme.** — *On the roof of the cabin, in the frost: a man's footprints.*
- `LEVIER` 🕹️ **Le levier de la salle des machines. Un parfum ?** — *The machine-room lever. A perfume?*
- `CLE_GRENIER` 🔑 **La clé du grenier n'est pas au tableau.** — *The attic key isn't on the board.*
- `LETTRE` ✉️ **La lettre : « Si vous montez samedi, vous ne descendrez pas. »** — *The letter: 'If you go up on Saturday, you won't come down.'*
- `TAMPON` 📮 **L'enveloppe est dans la sacoche de Monsieur Faure. Le tampon : Grenoble, jeudi, huit heures.** — *The envelope is in Mr Faure's satchel. The postmark: Grenoble, Thursday, eight o'clock.*
- `REGISTRE` 📖 **Le registre : Monsieur et Madame Faure habitent à Grenoble.** — *The register: Mr and Mrs Faure live in Grenoble.*
- `SKIS_REY` 🎿 **Les skis de Monsieur Rey : toujours pas là.** — *Mr Rey's skis: still not there.*
- `MOL_AVOUE` 🔧 **Monsieur Mollard a monté la malle de Madame Faure. Cinq minutes, la salle des machines était vide. Après, le levier était en bas.** — *Mr Mollard carried Madame Faure's trunk up. For five minutes the machine room was empty. Afterwards, the lever was down.*
- `CHAMBRE_VIDE` 🚪 **À cinq heures dix, dans la chambre de Madame Faure, il n'y avait personne.** — *At ten past five there was nobody in Madame Faure's room.*
- `HEL_DESCEND` 🪜 **Félix : à cinq heures dix, Madame Faure est descendue par le petit escalier.** — *Félix: at ten past five, Madame Faure went down by the little staircase.*
- `LEVIER_VIOLETTE` 🪻 **Colette : le levier sent la violette.** — *Colette: the lever smells of violets.*
- `VERROU_OUVERT` 🔓 **Le verrou de la trappe est ouvert.** — *The hatch bolt is open.*
- `DEL_PREVOYANTE` 🪪 **Madame Arnaud n'est pas journaliste : elle est inspectrice à La Prévoyante, une compagnie d'assurance.** — *Mrs Arnaud isn't a journalist: she's an inspector at La Prévoyante, an insurance company.*
- `ASSURANCE` 📑 **En janvier, Monsieur Faure a pris une assurance : cinq cent mille francs, le double pour un accident, rien pour un suicide. L'argent va à Madame Faure.** — *In January Mr Faure took out insurance: five hundred thousand francs, double for an accident, nothing for a suicide. The money goes to Madame Faure.*
- `REY_CALCUL` 📐 **Monsieur Rey : le câble de Monsieur Faure est trop fin. Trois villes ont payé, et Faure n'a rien construit.** — *Mr Rey: Mr Faure's cable is too thin. Three towns have paid, and Faure has built nothing.*

### Deductions (notebook)

**K1 · Le cri** — unlocks with: PAS_TOIT, CRI_HAUT, VERROU_OUVERT, TOIT_PAS, FENETRE_INT
- Entre Planpraz et le Brévent, sous la cabine, il y a **[le vide]**.  — options: le vide / un pylône / une gare
- Dans le noir, Colette a entendu des pas sur le **[toit]**.  — options: toit / banc / quai
- Le cri venait d'en **[haut]**.  — options: haut / bas
- Monsieur Joly dit : le verrou est toujours fermé. Mais ce matin, le verrou est **[ouvert]**.  — options: ouvert / fermé
- Sur le toit de la cabine, dans le givre, il y a des **[pas d'homme]**.  — options: pas d'homme / skis / poils gris
- Dans le noir, Monsieur Faure **[est monté sur le toit]**.  — options: est monté sur le toit / est tombé par la fenêtre / est sorti par la porte

**K2 · Le manteau** — unlocks with: MANTEAU
- Dans le noir, Marcel a pris **[son papier]** dans le manteau.  — options: son papier / le portefeuille / la lettre
- Le manteau était sur le banc. Il était **[vide]**.  — options: vide / lourd / mouillé
- Puis le manteau est parti vers le **[plafond]**.  — options: plafond / sol / quai
- Un manteau ne monte pas tout seul. **[Monsieur Faure]** a monté le manteau.  — options: Monsieur Faure / Marcel / Le vent
- Le portefeuille n'est pas dans le manteau. Il est **[avec Monsieur Faure]**.  — options: avec Monsieur Faure / dans le sac de Mathurin / dans la neige

**K3 · Le levier** — unlocks with: FEL_MALLE, MOL_AVOUE, HEL_CHAMBRE, CHAMBRE_VIDE, HEL_DESCEND, LEVIER_VIOLETTE
- À cinq heures dix, Monsieur Mollard a monté **[la malle de Madame Faure]**.  — options: la malle de Madame Faure / les skis / un plateau
- Pendant cinq minutes, la salle des machines était **[vide]**.  — options: vide / pleine
- Un levier ne descend pas tout seul. **[Quelqu'un]** a descendu le levier.  — options: Quelqu'un / Le vent / Le froid
- Monsieur Mollard est entré dans la chambre avec la malle. La chambre était **[vide]**.  — options: vide / fermée / chaude
- À cinq heures dix, **[Madame Faure]** est descendue par le petit escalier.  — options: Madame Faure / Madame Arnaud / Josette
- Le petit escalier va de l'hôtel à **[la salle des machines]**.  — options: la salle des machines / la terrasse / la cuisine
- Le levier sent **[la violette]**.  — options: la violette / le tabac / le fromage

**K4 · La lettre** — unlocks with: LETTRE, TAMPON, REGISTRE
- Monsieur Faure dit : « L'enveloppe ? Je l'ai **[jetée]**. »  — options: jetée / gardée / mangée
- Mais l'enveloppe est dans sa **[sacoche]**.  — options: sacoche / poche / malle
- Le tampon de la poste : **[Grenoble]**, jeudi, huit heures.  — options: Grenoble / Lyon / Paris
- Monsieur et Madame Faure habitent à **[Grenoble]**.  — options: Grenoble / Lyon / Paris
- Alors, qui a écrit la lettre ? **[Monsieur Faure]**.  — options: Monsieur Faure / Monsieur Rey / Marcel

**K5 · Les skis volés** — unlocks with: SKIS_REY, FEL_SAC, CLE_GRENIER
- Les skis de Monsieur Rey ont une fixation **[cassée]**.  — options: cassée / neuve
- Samedi, à sept heures, Monsieur Faure a monté un grand sac vers le **[grenier]**.  — options: grenier / quai / restaurant
- Un grand sac, long comme ça… Dans le sac, il y a **[des skis]**.  — options: des skis / des instruments / un jambon
- La clé du grenier n'est pas au **[tableau]**.  — options: tableau / restaurant / train

**K6 · La nuit** — unlocks with: COL_NUIT
- La nuit, le fantôme a mangé du **[jambon]**.  — options: jambon / fromage / chocolat
- Colette tousse. Le fantôme, lui, **[éternue]**.  — options: éternue / chante / tousse
- Le plateau de Madame Faure, ce matin, est **[vide]**.  — options: vide / plein
- Un fantôme ne mange pas de jambon. Le fantôme, c'est **[un homme]**.  — options: un homme / un rêve / un chat
- Dimanche matin, la neige est **[toute blanche]**.  — options: toute blanche / pleine de traces / toute grise

**K7 · Pourquoi ?** — unlocks with: DEL_PREVOYANTE, ASSURANCE, REY_CALCUL
- Madame Arnaud travaille pour **[une compagnie d'assurance]**.  — options: une compagnie d'assurance / un journal / la gendarmerie
- En janvier, Monsieur Faure a pris une assurance : **[cinq cent mille]** francs.  — options: cinq cent mille / dix mille / cent
- Pour un accident, l'assurance paie le **[double]**. Pour un suicide : rien.  — options: double / quart
- L'argent de l'assurance va à **[Madame Faure]**.  — options: Madame Faure / Monsieur Rey / Madame Arnaud
- Monsieur Rey dit : le câble de Monsieur Faure est trop **[fin]**.  — options: fin / long / lourd

**K8 · Les petits mensonges** (bonus) — unlocks with: MOL_AVOUE, DEL_PREVOYANTE
- Marcel a menti : dans le noir, il a pris **[son papier]**.  — options: son papier / le portefeuille
- Mathurin a menti : dans son sac, il y a du **[tabac]**.  — options: tabac / jambon
- Monsieur Mollard a menti : il a quitté **[la salle des machines]**.  — options: la salle des machines / la cabine
- Madame Arnaud a menti : elle n'est pas **[journaliste]**.  — options: journaliste / inspectrice
- Ils ont menti… pour un petit **[secret]**. Pas pour un crime.  — options: secret / voyage

### La réunion

`C7-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Il est six heures. Dehors, la tempête. Ici… la vérité.**  
  *Ladies and gentlemen… It's six o'clock. Outside, the storm. In here… the truth.*

`C7-REU-Q01` **Isidore Ménard** — **Samedi, à cinq heures douze, qui a mis le levier en bas ?**  
  *On Saturday at twelve minutes past five, who put the lever down?*  → answer: **Madame Faure**

`C7-REU-Q02` **Isidore Ménard** — **Et Monsieur Faure… il est où, maintenant ?**  
  *And Mr Faure… where is he now?*  → answer: **ici, au grenier, au-dessus de nous**

`C7-REU-Q03` **Isidore Ménard** — **Dans le noir, Monsieur Faure… ?**  
  *In the dark, Mr Faure… ?*  → answer: **est monté sur le toit de la cabine**

`C7-REU-Q04` **Isidore Ménard** — **Et la lettre de menace ? Qui a écrit la lettre ?**  
  *And the threatening letter? Who wrote the letter?*  → answer: **Monsieur Faure**

`C7-REU-Q05` **Isidore Ménard** — **Pourquoi ?**  
  *Why?*  → answer: **pour l'argent de l'assurance**

`C7-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C7-S16 · La vérité — 18h00

> Setting: `salon7` · present: Isidore Ménard, Brigadier Gaillard, Madame Faure, Monsieur Rey, Delphine Arnaud, Colette, Marcel Pelletier, Josette Pelletier, Père Mathurin, Monsieur Mollard, Félix, Monsieur Joly

- `C7-S16-ISI-01` **Isidore Ménard** — **Samedi, à cinq heures, huit personnes montent dans la cabine. Et Monsieur Faure s'assoit… sous la trappe.**  
  *On Saturday at five, eight people get into the cabin. And Mr Faure sits down… under the hatch.*
- `C7-S16-ISI-02` **Isidore Ménard** — **À cinq heures douze, la cabine s'arrête. Le levier est en bas. Qui a mis le levier en bas ?**  
  *At twelve minutes past five, the cabin stops. The lever is down. Who put the lever down?*
- `C7-S16-ISI-03` **Isidore Ménard** — **Monsieur Mollard ? Non. Il a monté une malle. La malle de Madame Faure.**  
  *Mr Mollard? No. He carried a trunk up. Madame Faure's trunk.*
- `C7-S16-ISI-04` **Isidore Ménard** — **Et pendant ce temps, Madame Faure est descendue. Par le petit escalier. À la salle des machines.**  
  *And meanwhile, Madame Faure went down. By the little staircase. To the machine room.*
- `C7-S16-MOL-01` **Monsieur Mollard** — **C'est vrai. Et pardon, Félix. J'ai pensé : c'est toi.**  
  *It's true. And I'm sorry, Félix. I thought: it's you.*  [Puts a big hand on his son's head.]
- `C7-S16-FEL-01` **Félix** — **Moi, je ne touche jamais le levier !**  
  *Me, I never touch the lever!*
- ⚙️ *scene change: {"pose": {}}*
- `C7-S16-ISI-05` **Isidore Ménard** — **Le levier n'est pas descendu tout seul. Madame Faure a descendu le levier. Il sent la violette.**  
  *The lever didn't go down by itself. Madame Faure pulled the lever down. It smells of violets.*
- `C7-S16-ISI-22` **Isidore Ménard** — **Et à la station, Monsieur Mollard a crié : « Un passager est tombé ! » Un passager. Pas de nom.**  
  *And at the station, Mr Mollard shouted: 'A passenger has fallen!' A passenger. No name.*
- `C7-S16-ISI-23` **Isidore Ménard** — **Mais vous, madame, vous avez crié : « Edmond est tombé ! » Avant tout le monde.**  
  *But you, madame, you cried: 'Edmond has fallen!' Before everyone else.*  [Turns to her, both eyebrows up.]
- ⚙️ *scene change: {"pose": {"HEL": "froide"}}*
- `C7-S16-HEL-01` **Madame Faure** — **C'est ridicule !**  
  *This is ridiculous!*  [Violet handkerchief in hand, but her voice is hard now.]
- `C7-S16-ISI-06` **Isidore Ménard** — **Dans le noir, Monsieur Faure ouvre la fenêtre. Bang ! Tout le monde regarde la fenêtre.**  
  *In the dark, Mr Faure opens the window. Bang! Everyone looks at the window.*
- `C7-S16-ISI-07` **Isidore Ménard** — **Il pose son manteau sur le banc. Il ouvre le verrou. Clic ! Et il monte sur le toit. Avec son manteau.**  
  *He puts his coat down on the bench. He opens the bolt. Click! And he climbs onto the roof. With his coat.*
- `C7-S16-MAR-01` **Marcel Pelletier** — **Le manteau est monté… avec lui !**  
  *The coat went up… with him!*
- `C7-S16-ISI-08` **Isidore Ménard** — **Colette entend des pas sur le toit. Et à la station, Mathurin voit une ombre sur la cabine. Personne ne les croit.**  
  *Colette hears footsteps on the roof. And at the station, Mathurin sees a shadow on the cabin. Nobody believes them.*
- `C7-S16-MAT-01` **Père Mathurin** — **Je n'avais pas bu ! Enfin… pas beaucoup.**  
  *I hadn't been drinking! Well… not much.*
- `C7-S16-ISI-09` **Isidore Ménard** — **Sur le toit, Monsieur Faure jette son manteau et son chapeau dans le vide. Et il crie : « Aaaah ! »**  
  *On the roof, Mr Faure throws his coat and his hat into the void. And he cries out: 'Aaaah!'*
- `C7-S16-ISI-10` **Isidore Ménard** — **Tout le monde pense : il est tombé. Mais Monsieur Faure n'est pas tombé. Il est monté.**  
  *Everyone thinks: he fell. But Mr Faure didn't fall. He went up.*
- `C7-S16-JOS-01` **Josette Pelletier** — **Mais… je l'ai vu tomber ! … Non. J'ai entendu le cri. Et j'ai imaginé.**  
  *But… I saw him fall! … No. I heard the cry. And I imagined it.*  [Her hand slowly leaves her mouth.]
- `C7-S16-REY-01` **Monsieur Rey** — **Mais… et après ? Il est où ?**  
  *But… and then? Where is he?*
- `C7-S16-ISI-11` **Isidore Ménard** — **Il est resté sur le toit, dans le brouillard, jusqu'à la station. Le passager du brouillard !**  
  *He stayed on the roof, in the fog, all the way to the station. The passenger in the fog!*
- `C7-S16-ISI-12` **Isidore Ménard** — **Ici, il est passé dans la galerie. Et il est monté au grenier. Avec la clé du tableau.**  
  *Here, he crossed onto the walkway. And he went up to the attic. With the key from the board.*
- `C7-S16-ISI-13` **Isidore Ménard** — **Au grenier, il a caché un grand sac. Samedi matin. Et dans le sac… les skis de Monsieur Rey !**  
  *In the attic he had hidden a big bag. On Saturday morning. And in the bag… Mr Rey's skis!*
- ⚙️ *scene change: {"pose": {"HEL": "froide", "REY": "colere"}}*
- `C7-S16-REY-02` **Monsieur Rey** — **Mes skis !**  
  *My skis!*
- ⚙️ *scene change: {"pose": {"HEL": "froide"}}*
- `C7-S16-ISI-14` **Isidore Ménard** — **Pour partir samedi, dans la nuit, vers la Suisse. Mais la tempête est arrivée !**  
  *To leave on Saturday, in the night, for Switzerland. But the storm came!*
- `C7-S16-ISI-20` **Isidore Ménard** — **« Je ne skie pas », dit Monsieur Faure… Il skie. Un peu.**  
  *'I don't ski,' says Mr Faure… He skis. A little.*
- `C7-S16-ISI-21` **Isidore Ménard** — **Alors, il attend. La nuit, il mange la soupe de Madame Faure… et le jambon !**  
  *So he waits. At night he eats Madame Faure's soup… and the ham!*
- `C7-S16-ISI-15` **Isidore Ménard** — **La lettre ? C'est Monsieur Faure. L'enveloppe vient de Grenoble, jeudi. Et il ne l'a pas jetée.**  
  *The letter? It's Mr Faure. The envelope comes from Grenoble, Thursday. And he didn't throw it away.*
- `C7-S16-ISI-16` **Isidore Ménard** — **Une lettre de menace, et puis un homme tombe : ce n'est pas un suicide. C'est un crime, ou un accident. Et l'assurance paie !**  
  *A threatening letter, and then a man falls: it isn't suicide. It's a crime, or an accident. And the insurance pays!*
- `C7-S16-ISI-17` **Isidore Ménard** — **Pourquoi ? Son câble est trop fin. Il n'a plus d'argent. Et il a une assurance : cinq cent mille francs. Le double pour un accident !**  
  *Why? His cable is too thin. He has no money left. And he has insurance: five hundred thousand francs. Double for an accident!*
- `C7-S16-DEL-01` **Delphine Arnaud** — **Et La Prévoyante ne paie pas.**  
  *And La Prévoyante isn't paying.*  [Snaps her notebook shut.]
- `C7-S16-ISI-18` **Isidore Ménard** — **Un homme tombe dans le vide. Six témoins. Et un célèbre inspecteur ! Monsieur Faure n'a pas besoin d'un garde du corps. Il a besoin d'un témoin.**  
  *A man falls into the void. Six witnesses. And a famous inspector! Mr Faure doesn't need a bodyguard. He needs a witness.*
- `C7-S16-COL-01` **Colette** — **« Atchoum ! » Le fantôme !**  
  *'Atchoo!' The ghost!*  [Points at the ceiling: a sneeze came from the trapdoor above.]
- `C7-S16-ISI-19` **Isidore Ménard** — **À vos souhaits, monsieur Faure.**  
  *Bless you, Mr Faure.*  [Looking up at the ceiling, very politely.]
- `C7-S16-HEL-02` **Madame Faure** — **… Bravo, inspecteur. Bravo.**  
  *… Well done, inspector. Well done.*  [Folds her violet handkerchief. Very cold now.]
- `C7-S16-HEL-03` **Madame Faure** — **Nous avons des dettes partout. Avec cet argent… une nouvelle vie, en Suisse !**  
  *We have debts everywhere. With that money… a new life, in Switzerland!*  [For the first time she sounds tired, and true.]
- `C7-S16-GAI-01` **Brigadier Gaillard** — **Au grenier ! Vite !**  
  *To the attic! Quick!*

## C7-S17 · Le grenier — 18h15

> Setting: `grenier7` · present: Isidore Ménard, Brigadier Gaillard, Monsieur Mollard, Monsieur Faure, Père Mathurin

- `C7-S17-GAI-01` **Brigadier Gaillard** — **Gendarmerie ! Ne bougez pas !**  
  *Gendarmerie! Don't move!*  [Climbs up the ladder, kepi first.]
- `C7-S17-GAI-03` **Brigadier Gaillard** — **Une couverture grise, un jambon, un portefeuille… Voilà le fantôme !**  
  *A grey blanket, a ham, a wallet… There's our ghost!*  [Looks round the attic, hands on hips.]
- `C7-S17-FAU-01` **Monsieur Faure** — **Restez là ! Je pars !**  
  *Stay back! I'm leaving!*  [In shirtsleeves and Rey's ski cap, half a ham on a crate behind him, he snaps on Rey's skis by the open snow door.]
- `C7-S17-ISI-01` **Isidore Ménard** — **Monsieur Faure ! Les skis de Monsieur Rey… la fixation est cassée !**  
  *Mr Faure! Mr Rey's skis… the binding is broken!*
- `C7-S17-FAU-02` **Monsieur Faure** — **Quoi ?**  
  *What?*  [Pushes off into the storm through the snow door.]
- ⚙️ *scene change: {"pose": {"FAU": "neige"}}*
- `C7-S17-FAU-03` **Monsieur Faure** — **Aaaah !**  
  *Aaaah!*  [The binding snaps. He goes head first into a huge snowdrift. Only his legs stick out.]
- `C7-S17-MAT-01` **Père Mathurin** — **Je vous aide, monsieur. La montagne, c'est à pied !**  
  *Let me help you, sir. The mountain is for walking!*  [Pulls him out by the boots.]
- `C7-S17-FAU-04` **Monsieur Faure** — **Atchoum !**  
  *Atchoo!*  [Covered in snow, sneezing.]
- `C7-S17-ISI-02` **Isidore Ménard** — **Monsieur Faure, vous n'êtes pas tombé. Vous êtes monté. Et maintenant… vous descendez. Avec le brigadier.**  
  *Mr Faure, you didn't fall. You went up. And now… you're going down. With the sergeant.*
- `C7-S17-GAI-02` **Brigadier Gaillard** — **Edmond Faure, je vous arrête. Et Madame Faure aussi.**  
  *Edmond Faure, I'm arresting you. And Madame Faure too.*
- `C7-S17-FAU-05` **Monsieur Faure** — **Hélène… pardon.**  
  *Hélène… I'm sorry.*  [Hangs his head.]

## C7-S18 · Lundi — 10h00

> Setting: `sommet7` · present: Isidore Ménard, Monsieur Rey, Delphine Arnaud, Colette, Félix, Marcel Pelletier, Josette Pelletier, Père Mathurin, Brigadier Gaillard

- `C7-S18-REY-01` **Monsieur Rey** — **Le conseil a choisi : mon téléphérique ! Avec un câble… très épais.**  
  *The council has chosen: my cable car! With a very… thick cable.*  [Beaming, his skis mended under his arm.]
- `C7-S18-MAR-01` **Marcel Pelletier** — **Inspecteur… Je vais payer ma dette. Petit à petit. Avec mon travail.**  
  *Inspector… I'm going to pay my debt. Little by little. With my work.*
- `C7-S18-JOS-01` **Josette Pelletier** — **Et le casino ? Plus jamais !**  
  *And the casino? Never again!*  [Her arm firmly through his.]
- `C7-S18-ISI-01` **Isidore Ménard** — **Bravo, Marcel. Dire la vérité, c'est le plus difficile.**  
  *Well done, Marcel. Telling the truth is the hardest thing.*
- `C7-S18-GAI-01` **Brigadier Gaillard** — **Le tabac de Mathurin ? Quel tabac ? Je ne vois rien.**  
  *Mathurin's tobacco? What tobacco? I don't see anything.*  [Winks.]
- `C7-S18-MAT-01` **Père Mathurin** — **Merci, brigadier.**  
  *Thank you, sergeant.*
- `C7-S18-DEL-01` **Delphine Arnaud** — **Inspecteur, à La Prévoyante, nous cherchons des inspecteurs. Vous voulez travailler avec moi ?**  
  *Inspector, at La Prévoyante we're looking for inspectors. Would you like to work with me?*
- `C7-S18-ISI-02` **Isidore Ménard** — **Non merci, madame. Je suis professeur.**  
  *No thank you, madame. I'm a teacher.*
- `C7-S18-DEL-02` **Delphine Arnaud** — **Dommage. Alors… à la prochaine fois, inspecteur.**  
  *Pity. Well then… until next time, inspector.*  [A smile: a rival, and maybe a friend.]
- `C7-S18-COL-01` **Colette** — **Inspecteur ! La luge ! Venez !**  
  *Inspector! The sled! Come on!*
- ⚙️ *scene change: {"place": "luge7"}*
- `C7-S18-FEL-01` **Félix** — **L'inspecteur est descendu en luge !**  
  *The inspector went down on the sled!*  [Isidore shoots down the little slope, bowler hat on, umbrella up, yelling.]
- `C7-S18-COL-02` **Colette** — **Et qui a monté la luge ?**  
  *And who carried the sled up?*
- `C7-S18-ISI-03` **Isidore Ménard** — **L'inspecteur… a monté la luge. Ouf !**  
  *The inspector… carried the sled up. Phew!*  [Drags the sled back up, puffing, very happy.]
- ⚙️ *scene change: {"place": "sommet7", "light": "jour", "luge": true}*
- `C7-S18-ISI-04` **Isidore Ménard** — **Une petite fille, un vieux guide, un petit garçon… Ils avaient raison. Il faut écouter tout le monde.**  
  *A little girl, an old guide, a little boy… They were right. You have to listen to everyone.*

## C7-S19 · La fondue — 19h00

> Setting: `fin7` · present: Isidore Ménard, Colette, Félix, Monsieur Mollard, Père Mathurin, Delphine Arnaud

- `C7-S19-MOL-01` **Monsieur Mollard** — **Ce soir, une fondue ! Le fromage de la montagne !**  
  *Tonight, a fondue! Mountain cheese!*  [The Mollards' kitchen table, a big pot of melted cheese in the middle.]
- `C7-S19-ISI-01` **Isidore Ménard** — **Une fondue… Comment ça marche ?**  
  *A fondue… How does it work?*
- `C7-S19-FEL-01` **Félix** — **Un morceau de pain, sur la fourchette. Dans le fromage. Et on tourne !**  
  *A piece of bread, on the fork. Into the cheese. And you stir!*
- `C7-S19-ISI-02` **Isidore Ménard** — **Je tourne… je tourne… Oh ! Le fromage monte… et descend… et monte !**  
  *I stir… I stir… Oh! The cheese goes up… and down… and up!*  [A string of cheese a metre long.]
- `C7-S19-COL-01` **Colette** — **Le fromage est monté tout seul ?**  
  *Did the cheese go up all by itself?*
- `C7-S19-ISI-03` **Isidore Ménard** — **Non, Colette. J'ai monté le fromage. Avec ma fourchette !**  
  *No, Colette. I lifted the cheese up. With my fork!*  [Triumphant, cheese everywhere.]
- `C7-S19-MAT-01` **Père Mathurin** — **À l'inspecteur !**  
  *To the inspector!*  [Raises a little glass.]
- `C7-S19-ISI-04` **Isidore Ménard** — **Délicieux. La montagne, c'est à pied… mais la fondue, c'est assis !**  
  *Delicious. The mountain is for walking… but fondue is for sitting!*

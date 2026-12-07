# Les Enquêtes de l'inspecteur Ménard — Affaire n° 2 : La Dame du Fort

*Saint-Malo, août 1934. Il fait chaud.* · Niveau A1 · generated from `script/case2.json` — do not edit by hand.

Legend: **bold** = spoken French · *italic* = English gloss (never shown to players) · [brackets] = stage direction · 🌱 = planted clue · ❓ = Isidore's comprehension check


## C2-S01 · La plage du Sillon — 15h00

> Setting: `plage` · present: Isidore Ménard, Toto, Loïc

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
- `C2-S01-TOT-01` **Toto** — **Inspecteur ! Inspecteur Ménard !**  
  *Inspector! Inspector Ménard!*  [Runs up with a bucket and a spade.]
- `C2-S01-ISI-05` **Isidore Ménard** — **Toto ?! Toto, à Saint-Malo !**  
  *Toto?! Toto, in Saint-Malo!*  [Both eyebrows up: delight.]
- `C2-S01-TOT-02` **Toto** — **Oui ! Je suis en vacances. Avec maman.**  
  *Yes! I'm on holiday. With mum.*
- `C2-S01-TOT-03` **Toto** — **Regardez ! Mon château de sable !**  
  *Look! My sandcastle!*
- `C2-S01-ISI-06` **Isidore Ménard** — **Oh ! Il est très beau.**  
  *Oh! It's very beautiful.*
- `C2-S01-LOI-01` **Loïc** — **Attention ! La mer monte !**  
  *Careful! The tide is coming in!*  [Blows his whistle from the lifeguard post.]
- `C2-S01-LOI-02` **Loïc** — **Bonjour. Je suis Loïc. Je suis maître-nageur.**  
  *Hello. I'm Loïc. I'm the lifeguard.*
- `C2-S01-LOI-03` **Loïc** — **Ici, la mer monte vite. Très vite !**  
  *Here the sea comes in fast. Very fast!*  🌱 la mer monte vite
- ⚙️ *scene change: {"castle": false}*
- `C2-S01-TOT-04` **Toto** — **Oh non ! Mon château !**  
  *Oh no! My castle!*  [A wave flattens the sandcastle.]
- ❓ `C2-S01-Q02` **Isidore Ménard** — **La mer monte ou la mer descend ?**  
  *Is the sea coming in or going out?*  
  options: ✅ ⬆️ Elle monte. · ⬇️ Elle descend.
  - if wrong: `C2-S01-ISI-W02` **Isidore Ménard** — **Non… Regardez le château de Toto.**  
  *No… Look at Toto's castle.*
- `C2-S01-ISI-07` **Isidore Ménard** — **Et le fort, là-bas ?**  
  *And the fort, over there?*  [Points his umbrella at Fort National, out in the sea.]
- `C2-S01-LOI-04` **Loïc** — **C'est le Fort National. Marée basse : on marche. Marée haute : c'est une île !**  
  *That's Fort National. Low tide: you can walk. High tide: it's an island!*  🌱 marée haute / basse  
  ↳ *Pardon ?* → **La mer est basse : on marche. La mer est haute : c'est une île.**
- `C2-S01-LOI-05` **Loïc** — **Regardez le tableau : marée haute à vingt heures trente.**  
  *Look at the board: high tide at eight thirty p.m.*  [Taps the board on his lifeguard post.]  🌱 board 20 h 30
- `C2-S01-LOI-06` **Loïc** — **Après dix-neuf heures : pas de fort ! C'est dangereux.**  
  *After seven p.m.: no fort! It's dangerous.*  🌱 no fort after 19 h
- ❓ `C2-S01-Q03` **Isidore Ménard** — **Marée haute… à quelle heure ?**  
  *High tide… at what time?*  
  options: 🕖 dix-neuf heures · ✅ 🕣 vingt heures trente · 🕥 vingt-deux heures trente
  - if wrong: `C2-S01-ISI-W03` **Isidore Ménard** — **Non… Regardez le tableau.**  
  *No… Look at the board.*
- `C2-S01-ISI-08` **Isidore Ménard** — **La mer, c'est une horloge. La mer ne ment pas.**  
  *The sea is a clock. The sea doesn't lie.*  [Very pleased with his new motto.]  🌱 ment
- `C2-S01-TOT-05` **Toto** — **Inspecteur ! Venez ! Il y a un perroquet ! Il parle !**  
  *Inspector! Come! There's a parrot! It talks!*
- `C2-S01-ISI-09` **Isidore Ménard** — **Un perroquet qui parle ? Allons-y !**  
  *A talking parrot? Let's go!*

## C2-S02 · La villa — 17h00

> Setting: `villa` · present: Surcouf, Toto, Madame de Kerbriand, Maïwenn, Gaspard, Monsieur Brunel, Isidore Ménard

- `C2-S02-PER-01` **Surcouf** — **Bonjour ! Bonjour !**  
  *Hello! Hello!*
- `C2-S02-TOT-01` **Toto** — **C'est Surcouf ! Il répète tout !**  
  *It's Surcouf! He repeats everything!*  🌱 Surcouf repeats
- `C2-S02-ISI-01` **Isidore Ménard** — **Bonjour, Surcouf.**  
  *Hello, Surcouf.*
- `C2-S02-PER-02` **Surcouf** — **Bonjour, Surcouf ! Bonjour, Surcouf !**  
  *Hello, Surcouf! Hello, Surcouf!*
- `C2-S02-ISI-02` **Isidore Ménard** — **Ha ! C'est vrai. Il répète tout.**  
  *Ha! It's true. He repeats everything.*
- `C2-S02-KER-01` **Madame de Kerbriand** — **Bonjour, monsieur ! Je suis Madame de Kerbriand. C'est ma villa.**  
  *Hello, sir! I'm Madame de Kerbriand. This is my villa.*  [Taps her cane on the floor.]
- `C2-S02-ISI-03` **Isidore Ménard** — **Isidore Ménard. Inspecteur. En vacances.**  
  *Isidore Ménard. Inspector. On holiday.*
- `C2-S02-KER-02` **Madame de Kerbriand** — **Et voici Gaspard, mon neveu.**  
  *And this is Gaspard, my nephew.*
- `C2-S02-GAS-01` **Gaspard** — **Bonjour. Zut, il fait chaud !**  
  *Hello. Darn, it's hot!*  [Fans himself with his tennis racket.]  🌱 Gaspard says « Zut »
- `C2-S02-PER-03` **Surcouf** — **Zut ! Zut !**  
  *Darn! Darn!*
- `C2-S02-KER-03` **Madame de Kerbriand** — **Et voici Maïwenn. Elle travaille ici. Trente ans !**  
  *And this is Maïwenn. She works here. Thirty years!*
- `C2-S02-MAI-01` **Maïwenn** — **Bonjour, monsieur. Une galette ? Une crêpe ?**  
  *Hello, sir. A galette? A crêpe?*  [Holds out a plate.]
- `C2-S02-ISI-04` **Isidore Ménard** — **Une galette, c'est salé. Une crêpe, c'est sucré. C'est ça ?**  
  *A galette is savoury. A crêpe is sweet. Is that right?*
- `C2-S02-MAI-02` **Maïwenn** — **Oui ! C'est ça.**  
  *Yes! That's it.*
- ❓ `C2-S02-Q01` **Isidore Ménard** — **Une crêpe, c'est… ?**  
  *A crêpe is…?*  
  options: ✅ 🍯 sucré · 🧂 salé
  - if wrong: `C2-S02-ISI-W01` **Isidore Ménard** — **Non… Écoutez : une crêpe, c'est sucré.**  
  *No… Listen: a crêpe is sweet.*
- `C2-S02-PER-04` **Surcouf** — **Galette ! Galette !**  
  *Galette! Galette!*
- `C2-S02-BRU-01` **Monsieur Brunel** — **Et moi, je suis Monsieur Brunel. De Paris. Parfait, parfait !**  
  *And I'm Mr Brunel. From Paris. Perfect, perfect!*  [Rubs his hands. His straw hat lies on the table.]  🌱 Brunel says « Parfait »
- `C2-S02-ISI-05` **Isidore Ménard** — **Votre chapeau, monsieur ? Sur la table ?**  
  *Your hat, sir? On the table?*  [Polite, points at the straw hat with his umbrella.]  🌱 hat on the table
- `C2-S02-BRU-02` **Monsieur Brunel** — **Oui, oui. Parfait !**  
  *Yes, yes. Perfect!*
- `C2-S02-BRU-03` **Monsieur Brunel** — **Madame, j'achète la villa. Pour un hôtel. Un grand hôtel !**  
  *Madame, I'm buying the villa. For a hotel. A big hotel!*
- `C2-S02-KER-04` **Madame de Kerbriand** — **Non ! Non et non !**  
  *No! No and no!*
- `C2-S02-GAS-02` **Gaspard** — **Un jour, la villa est à moi. Et moi, je vends la villa à Monsieur Brunel !**  
  *One day, the villa will be mine. And I'll sell the villa to Mr Brunel!*  🌱 motive  
  ↳ *Pardon ?* → **Un jour : la villa, c'est pour moi. Et moi… je vends. À Monsieur Brunel !**
- `C2-S02-BRU-04` **Monsieur Brunel** — **Parfait !**  
  *Perfect!*
- `C2-S02-KER-05` **Madame de Kerbriand** — **Ah oui ? Écoute bien, Gaspard.**  
  *Oh really? Listen carefully, Gaspard.*
- `C2-S02-KER-06` **Madame de Kerbriand** — **Demain, à neuf heures, je vais chez le notaire.**  
  *Tomorrow at nine I'm going to the notary.*  
  ↳ *Pardon ?* → **Demain. Neuf heures. Le notaire.**
- `C2-S02-KER-07` **Madame de Kerbriand** — **Je signe. Et la villa est pour Maïwenn !**  
  *I sign. And the villa is for Maïwenn!*
- `C2-S02-MAI-03` **Maïwenn** — **Pour moi ?!**  
  *For me?!*
- `C2-S02-GAS-03` **Gaspard** — **Quoi ?! Zut alors !**  
  *What?! Oh, darn it!*
- `C2-S02-BRU-05` **Monsieur Brunel** — **Hmm…**  
  *Hmm…*  [His smile disappears for one second.]
- ❓ `C2-S02-Q02` **Isidore Ménard** — **Le notaire… c'est à quelle heure ?**  
  *The notary… at what time?*  
  options: ✅ 🕘 neuf heures · 🕖 dix-neuf heures · 🕣 vingt heures trente
  - if wrong: `C2-S02-ISI-W02` **Isidore Ménard** — **Non… Écoutez : demain, à neuf heures.**  
  *No… Listen: tomorrow at nine.*
- `C2-S02-KER-08` **Madame de Kerbriand** — **Et ce soir, je vais au fort. Comme tous les soirs. Je regarde le soleil.**  
  *And this evening I'm going to the fort. Like every evening. I watch the sun.*  🌱 every evening at the fort
- `C2-S02-TOT-02` **Toto** — **Regardez ! Le tableau ! Marée haute… vingt heures… trente !**  
  *Look! The board! High tide… eight… thirty!*  [Reads the chalkboard slowly, very proud.]  🌱 board 20 h 30 at 17 h
- `C2-S02-ISI-06` **Isidore Ménard** — **Bravo, Toto ! Tu lis très bien.**  
  *Well done, Toto! You read very well.*
- 👁 `C2-S02-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C2-S02-BRU-06` **Monsieur Brunel** — **Bon. Je pars. À l'hôtel. Au revoir… parfait, parfait.**  
  *Right. I'm leaving. To the hotel. Goodbye… perfect, perfect.*  [Leaves. His hat stays on the table. Nobody mentions it.]
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "MAI", "GAS", "ISI"]}*
- `C2-S02-GAS-04` **Gaspard** — **Moi, je vais nager. Il fait trop chaud !**  
  *I'm going swimming. It's too hot!*  🌱 Gaspard swims
- `C2-S02-TOT-03` **Toto** — **Et moi, je reste ici. Avec Surcouf !**  
  *And I'm staying here. With Surcouf!*  🌱 Toto stays
- `C2-S02-PER-05` **Surcouf** — **Avec Surcouf ! Avec Surcouf !**  
  *With Surcouf! With Surcouf!*

## C2-S03 · Le soir — 19h00

> Setting: `plage` · present: Isidore Ménard

- `C2-S03-ISI-01` **Isidore Ménard** — **Dix-neuf heures. Une galette, la mer, le soleil… les vacances !**  
  *Seven p.m. A galette, the sea, the sun… holidays!*  [Eats a galette, blissful.]
- ⚙️ *scene change: {"who": ["ISI", "GAS"], "pose": {"GAS": "swim"}}*
- `C2-S03-GAS-01` **Gaspard** — **Bonsoir, inspecteur ! Je nage ! L'eau est bonne !**  
  *Good evening, inspector! I'm swimming! The water's lovely!*  [In his striped bathing suit, dripping, very sunburnt.]  🌱 Gaspard swimming at 19 h
- `C2-S03-ISI-02` **Isidore Ménard** — **Bonsoir, Gaspard ! Oh là là… vous êtes rouge !**  
  *Good evening, Gaspard! Oh my… you're red!*
- ⚙️ *scene change: {"who": ["ISI", "GAS", "KER"]}*
- `C2-S03-KER-01` **Madame de Kerbriand** — **Bonsoir ! Je vais au fort. Comme tous les soirs !**  
  *Good evening! I'm going to the fort. Like every evening!*  [Walks briskly toward the fort, a basket on her arm.]
- `C2-S03-ISI-03` **Isidore Ménard** — **Au fort ? Maintenant ?**  
  *To the fort? Now?*  [One eyebrow up, mouth full of galette.]
- `C2-S03-KER-02` **Madame de Kerbriand** — **Pas de problème, inspecteur ! J'ai le temps !**  
  *No problem, inspector! I have time!*  [Already walking away, cane swinging.]
- ⚙️ *scene change: {"who": ["ISI", "GAS"]}*
- ❓ `C2-S03-Q01` **Isidore Ménard** — **Madame va où ?**  
  *Where is Madame going?*  
  options: ✅ 🏯 au fort · 🏨 à l'hôtel · 📜 chez le notaire
  - if wrong: `C2-S03-ISI-W01` **Isidore Ménard** — **Non… Écoutez : « Je vais au fort. »**  
  *No… Listen: 'I'm going to the fort.'*
- `C2-S03-ISI-04` **Isidore Ménard** — **Hmm… La mer monte, non ?**  
  *Hmm… The tide is coming in, isn't it?*  [Looks at the sea. Then at his galette.]
- `C2-S03-ISI-05` **Isidore Ménard** — **Bah ! Je suis en vacances.**  
  *Bah! I'm on holiday.*  [Takes another bite. (He will regret this.)]

## C2-S04 · Le matin — 9h30

> Setting: `plage` · present: Isidore Ménard, Toto, Loïc

- `C2-S04-ISI-01` **Isidore Ménard** — **Le lendemain. Neuf heures et demie. La plage est calme…**  
  *The next day. Half past nine. The beach is calm…*
- `C2-S04-TOT-01` **Toto** — **Inspecteur ! Regardez ! Le bateau !**  
  *Inspector! Look! The boat!*  [Points at a fishing boat coming back from the fort.]
- ⚙️ *scene change: {"who": ["ISI", "TOT", "KER", "LOI"], "pose": {"KER": "wet"}}*
- `C2-S04-KER-01` **Madame de Kerbriand** — **Toute la nuit ! Toute la nuit au fort !**  
  *All night! All night at the fort!*  [Soaked, wrapped in a blanket, furious, shaking her cane.]
- `C2-S04-LOI-01` **Loïc** — **Madame ! Ça va ?**  
  *Madame! Are you all right?*
- `C2-S04-KER-02` **Madame de Kerbriand** — **Non, ça ne va pas ! J'ai froid ! J'ai faim !**  
  *No, I'm not all right! I'm cold! I'm hungry!*
- `C2-S04-KER-03` **Madame de Kerbriand** — **Et le notaire ! Neuf heures ! Il est neuf heures et demie !**  
  *And the notary! Nine o'clock! It's half past nine!*
- ❓ `C2-S04-Q01` **Isidore Ménard** — **Le notaire, c'est à quelle heure ?**  
  *The notary is at what time?*  
  options: ✅ 🕘 neuf heures · 🕤 neuf heures et demie · 🕙 dix heures
  - if wrong: `C2-S04-ISI-W01` **Isidore Ménard** — **Non… Madame dit : « Neuf heures ! »**  
  *No… Madame says: 'Nine o'clock!'*
- ⚙️ *scene change: {"who": ["ISI", "TOT", "KER", "LEB", "LOI"]}*
- `C2-S04-LEB-01` **Le brigadier** — **Brigadier Le Bihan. Gendarmerie. Un problème ?**  
  *Sergeant Le Bihan. Gendarmerie. A problem?*  [Arrives on foot, out of breath, very important.]
- `C2-S04-KER-04` **Madame de Kerbriand** — **Le tableau de la villa dit : marée haute à vingt-deux heures trente !**  
  *The villa's board says: high tide at ten thirty p.m.!*  🌱 Madame read 22 h 30
- `C2-S04-LOI-02` **Loïc** — **Hein ?**  
  *Huh?*  [Frowns. Looks at his own board.]
- `C2-S04-LEB-02` **Le brigadier** — **Un accident. Simple. Très simple.**  
  *An accident. Simple. Very simple.*  [Proudly. He has stolen Isidore's catchphrase.]
- `C2-S04-ISI-02` **Isidore Ménard** — **Hé ! C'est ma phrase !**  
  *Hey! That's my line!*
- `C2-S04-KER-05` **Madame de Kerbriand** — **Un accident ? Non ! Ce n'est pas un accident !**  
  *An accident? No! It's not an accident!*
- `C2-S04-LEB-03` **Le brigadier** — **Alors… c'est le neveu ! Gaspard ! Il veut la villa !**  
  *Then… it's the nephew! Gaspard! He wants the villa!*
- `C2-S04-TOT-02` **Toto** — **Inspecteur ! Une enquête ! S'il vous plaît !**  
  *Inspector! An investigation! Please!*
- `C2-S04-ISI-03` **Isidore Ménard** — **Une enquête ? Mais… je suis en vacances !**  
  *An investigation? But… I'm on holiday!*
- `C2-S04-TOT-03` **Toto** — **S'il vous plaît, s'il vous plaît !**  
  *Please, please!*
- `C2-S04-ISI-04` **Isidore Ménard** — **Bon. D'accord. À la villa !**  
  *Right. All right. To the villa!*  [Sighs, then both eyebrows rise: he is secretly delighted.]

## C2-S05 · Le tableau — 10h30

> Setting: `villa` · present: Surcouf, Toto, Madame de Kerbriand, Maïwenn, Gaspard, Le brigadier, Isidore Ménard

- `C2-S05-ISI-01` **Isidore Ménard** — **Bon. Le tableau.**  
  *Right. The board.*  [Walks straight to the chalkboard.]
- 👁 `C2-S05-LOOK` **Isidore — Regardez bien !** *(freeze-frame: the player explores the panel)*
- `C2-S05-KER-01` **Madame de Kerbriand** — **Voilà ! Marée haute : vingt-deux heures trente ! C'est écrit !**  
  *There! High tide: ten thirty p.m.! It's written there!*
- ❓ `C2-S05-Q01` **Isidore Ménard** — **Le tableau dit… ?**  
  *The board says…?*  
  options: 🕣 vingt heures trente · ✅ 🕥 vingt-deux heures trente
  - if wrong: `C2-S05-ISI-W01` **Isidore Ménard** — **Non… Regardez le tableau.**  
  *No… Look at the board.*
- `C2-S05-ISI-02` **Isidore Ménard** — **Hmm. Vingt-deux heures trente.**  
  *Hmm. Ten thirty p.m.*  [One eyebrow up. Says nothing else.]
- `C2-S05-PER-01` **Surcouf** — **Chut ! Parfait ! Chut !**  
  *Shh! Perfect! Shh!*  [Bobs his head.]
- `C2-S05-MAI-01` **Maïwenn** — **Oh ! Surcouf dit une nouvelle phrase !**  
  *Oh! Surcouf is saying a new sentence!*  🌱 new parrot phrase
- `C2-S05-TOT-01` **Toto** — **Ha ha ! Chut, Surcouf !**  
  *Ha ha! Shh, Surcouf!*
- `C2-S05-LEB-01` **Le brigadier** — **Gaspard ! C'est toi ! Tu veux la villa !**  
  *Gaspard! It's you! You want the villa!*
- `C2-S05-GAS-01` **Gaspard** — **Zut, zut, zut ! Ce n'est pas moi !**  
  *Darn, darn, darn! It's not me!*
- ⚙️ *scene change: {"who": ["PER", "TOT", "KER", "MAI", "GAS", "BRU", "LEB", "ISI"]}*
- `C2-S05-BRU-01` **Monsieur Brunel** — **Bonjour, bonjour ! Oh… un problème ?**  
  *Hello, hello! Oh… a problem?*  [Arrives with his straw hat on his head. Nobody mentions it.]
- `C2-S05-ISI-03` **Isidore Ménard** — **Stop ! Tout le monde reste ici.**  
  *Stop! Everyone stays here.*  [Raises his umbrella like a baton.]
- `C2-S05-ISI-04` **Isidore Ménard** — **Mais d'abord… le fort. À marée basse.**  
  *But first… the fort. At low tide.*

## C2-S06 · Le fort — 16h00

> Setting: `fort` · present: Isidore Ménard, Toto, Loïc

- `C2-S06-LOI-01` **Loïc** — **Marée basse. On marche. Allez !**  
  *Low tide. We can walk. Come on!*
- `C2-S06-TOT-01` **Toto** — **Le sable est mouillé !**  
  *The sand is wet!*
- `C2-S06-ISI-01` **Isidore Ménard** — **Voilà le fort. Et Madame est ici… toute la nuit.**  
  *Here's the fort. And Madame is here… all night.*
- `C2-S06-TOT-02` **Toto** — **Oh ! Le châle de Madame !**  
  *Oh! Madame's shawl!*  [Picks up a wet shawl from the rocks.]
- `C2-S06-ISI-02` **Isidore Ménard** — **Loïc, une question. Hier soir, la mer monte. À quelle heure le chemin est sous l'eau ?**  
  *Loïc, a question. Last night the tide comes in. At what time is the path under water?*  
  ↳ *Pardon ?* → **Hier soir… le chemin… sous l'eau… à quelle heure ?**
- `C2-S06-LOI-02` **Loïc** — **À vingt heures. Et à vingt heures trente, c'est la marée haute.**  
  *At eight p.m. And at eight thirty, it's high tide.*
- `C2-S06-ISI-03` **Isidore Ménard** — **Et à vingt-deux heures trente ?**  
  *And at ten thirty p.m.?*
- `C2-S06-LOI-03` **Loïc** — **À vingt-deux heures trente ? Ha ! La mer descend !**  
  *At ten thirty p.m.? Ha! The sea is going out!*
- ❓ `C2-S06-Q01` **Isidore Ménard** — **À vingt-deux heures trente, la mer… ?**  
  *At ten thirty p.m., the sea…?*  
  options: ⬆️ monte · ✅ ⬇️ descend
  - if wrong: `C2-S06-ISI-W01` **Isidore Ménard** — **Non… Écoutez Loïc : « La mer descend ! »**  
  *No… Listen to Loïc: 'The sea is going out!'*
- `C2-S06-ISI-04` **Isidore Ménard** — **La mer ne ment pas. Les gens… parfois.**  
  *The sea doesn't lie. People… sometimes.*  [Looks back at the villa across the bay.]
- `C2-S06-LOI-04` **Loïc** — **Inspecteur, vite ! La mer monte !**  
  *Inspector, quick! The tide is coming in!*  [Blows his whistle.]
- `C2-S06-ISI-05` **Isidore Ménard** — **À la villa ! À vous, maintenant. Vous êtes {prêt} ?**  
  *To the villa! Your turn now. Are you ready?*  [Turns to the player.]

---

## L'enquête (investigation hub)

`C2-HUB-ISI-01` **Isidore Ménard** — **On rejoue la soirée ! Posez des questions. Regardez les objets. Et le carnet… pensez !**  
  *Let's replay the evening! Ask questions. Look at the objects. And the notebook… think!*

### Questions (Isidore asks, the witness answers)

| | 📍 Hier, à dix-sept heures trente, vous êtes où ? | ✋ Qu'est-ce que vous faites ? | 👀 Vous voyez qui ? |
|---|---|---|---|
| **Madame de Kerbriand** | **Dans le jardin. Je lis.**<br>*In the garden. I'm reading.* | **Je lis. À dix-neuf heures, je regarde le tableau : vingt-deux heures trente. Et je vais au fort.**<br>*I read. At seven p.m. I look at the board: ten thirty. And I go to the fort.* 📌`KER_19H` | **Personne. Je lis mon livre !**<br>*Nobody. I'm reading my book!* |
| **Gaspard** | **Dans la mer ! Je nage.**<br>*In the sea! I'm swimming.* 📌`GAS_MER` | **Je nage. Deux heures ! Regardez : je suis rouge !**<br>*I swim. Two hours! Look: I'm red!* | **Loïc. Il est là, sur la plage.**<br>*Loïc. He's there, on the beach.* |
| **Monsieur Brunel** | **À l'hôtel. Dans ma chambre.**<br>*At the hotel. In my room.* 📌`BRU_HOTEL` | **Je travaille. Je téléphone à Paris.**<br>*I'm working. I'm phoning Paris.* | **Personne. Je suis seul.**<br>*Nobody. I'm alone.* |
| **Maïwenn** | **Dans la cuisine. Je fais les crêpes.**<br>*In the kitchen. I'm making crêpes.* 📌`MAI_CUISINE` | **Je fais les crêpes. Pour ce soir.**<br>*I'm making crêpes. For tonight.* | **Personne. Mais Surcouf parle, parle, parle…**<br>*Nobody. But Surcouf talks and talks and talks…* |
| **Loïc** | **Sur la plage. Je travaille.**<br>*On the beach. I'm working.* | **Je regarde la mer. Et Gaspard nage. De dix-sept heures à dix-neuf heures.**<br>*I watch the sea. And Gaspard swims. From five to seven p.m.* 📌`LOI_GAS` | **Gaspard. Dans l'eau. Deux heures ! Il est fou.**<br>*Gaspard. In the water. Two hours! He's crazy.* |
| **Toto** | **Ici ! Avec Surcouf !**<br>*Here! With Surcouf!* | **Je parle avec Surcouf. Il répète tout !**<br>*I'm talking to Surcouf. He repeats everything!* | **Le monsieur de Paris ! Il revient. Il prend son chapeau.**<br>*The man from Paris! He comes back. He takes his hat.* 📌`TOT_CHAPEAU` |
| **Surcouf** | **Galette ! Galette !**<br>*Galette! Galette!* | **Bonjour ! Zut ! Bonjour !**<br>*Hello! Darn! Hello!* | **Chut ! Parfait ! Chut !**<br>*Shh! Perfect! Shh!* 📌`PARFAIT` |

### Objects (close-ups)

- **le tableau** — `C2-OBJ-TABLEAU` **Isidore Ménard** — **Le tableau de la villa. Marée haute : vingt-deux heures trente.**  
  *The villa's board. High tide: ten thirty p.m.* 📌`TABLEAU`
- **le journal** — `C2-OBJ-JOURNAL` **Isidore Ménard** — **Le journal d'hier. Les marées : haute mer à vingt heures trente.**  
  *Yesterday's newspaper. The tides: high water at eight thirty p.m.* 📌`JOURNAL`
- **le chapeau** — `C2-OBJ-CHAPEAU` **Isidore Ménard** — **Le chapeau de Monsieur Brunel. Hier, à dix-sept heures, il est sur la table.**  
  *Mr Brunel's hat. Yesterday at five p.m., it's on the table.* 📌`CHAPEAU`
- **le châle** — `C2-OBJ-CHALE` **Isidore Ménard** — **Le châle de Madame. Il est mouillé. Pauvre Madame !**  
  *Madame's shawl. It's wet. Poor Madame!*
- **l'horloge** — `C2-OBJ-HORLOGE` **Isidore Ménard** — **L'horloge de la villa. Elle marche bien. Il est dix-sept heures.**  
  *The villa's clock. It works fine. It's five p.m.*

### Montrer (show an object to someone)

- `TABLEAU:KER` → **Vingt-deux heures trente ! C'est écrit !** — *Ten thirty p.m.! It's written there!*
- `TABLEAU:TOT` → **Mais non ! Hier, à dix-sept heures, c'est vingt heures trente ! Je lis bien, moi !** — *No! Yesterday at five p.m., it says eight thirty! I read well, me!* 📌`TOT_LIT`
- `TABLEAU:MAI` → **Le tableau ? Je ne regarde pas le tableau. Je fais les crêpes.** — *The board? I don't look at the board. I make crêpes.*
- `TABLEAU:GAS` → **Zut ! Ce n'est pas moi !** — *Darn! It's not me!*
- `TABLEAU:BRU` → **Le tableau ? Je ne sais pas. Je suis de Paris, moi.** — *The board? I don't know. I'm from Paris, me.*
- `TABLEAU:LOI` → **Vingt-deux heures trente ? Non ! Hier, c'est vingt heures trente !** — *Ten thirty? No! Yesterday it's eight thirty!*
- `JOURNAL:KER` → **Vingt heures trente ? Mais… le tableau dit vingt-deux heures trente !** — *Eight thirty? But… the board says ten thirty!*
- `JOURNAL:LOI` → **Oui. Vingt heures trente. Le journal ne ment pas.** — *Yes. Eight thirty. The newspaper doesn't lie.*
- `CHAPEAU:BRU` → **Mon chapeau ? Euh… oui. Je reviens. Une minute. Pour mon chapeau. C'est tout !** — *My hat? Er… yes. I come back. One minute. For my hat. That's all!* 📌`BRU_REVIENT`
- `CHAPEAU:TOT` → **Le monsieur prend son chapeau. Il dit : « Toto, ta maman est dehors ! » Mais non. Maman n'est pas là !** — *The man takes his hat. He says: 'Toto, your mum is outside!' But no. Mum isn't there!* 📌`TOT_DEHORS`
- `CHAPEAU:KER` → **Un chapeau ? Moi, je suis dans le jardin.** — *A hat? I'm in the garden, me.*
- `PARFAIT:MAI` → **« Parfait » ? Hier matin, Surcouf ne dit pas « parfait ». C'est nouveau !** — *'Perfect'? Yesterday morning Surcouf doesn't say 'perfect'. It's new!*
- `PARFAIT:BRU` → **Un perroquet ? Pff. Un perroquet, ça répète n'importe quoi.** — *A parrot? Pff. A parrot repeats any old thing.*
- `PARFAIT:PER` → **Parfait ! Parfait ! Chut !** — *Perfect! Perfect! Shh!*
- `default` → **Hmm ? Je ne sais pas.** — *Hmm? I don't know.*

### Clues

- `TABLEAU` 🪧 **Le tableau de la villa : « Marée haute : 22 h 30 »** — *The villa's board: 'High tide: 10:30 p.m.'*
- `JOURNAL` 📰 **Le journal : « Haute mer : 20 h 30 »** — *The newspaper: 'High water: 8:30 p.m.'*
- `CHAPEAU` 👒 **Le chapeau de Monsieur Brunel : hier, à dix-sept heures, sur la table.** — *Mr Brunel's hat: yesterday at 5 p.m., on the table.*
- `PARFAIT` 🦜 **Surcouf : « Chut ! Parfait ! Chut ! »** — *Surcouf: 'Shh! Perfect! Shh!'*
- `KER_19H` 👒 **Madame : « À dix-neuf heures, je regarde le tableau : vingt-deux heures trente. »** — *Madame: 'At 7 p.m. I look at the board: 10:30.'*
- `TOT_LIT` 🧢 **Toto : « Hier, à dix-sept heures, c'est vingt heures trente ! »** — *Toto: 'Yesterday at 5 p.m., it says 8:30!'*
- `GAS_MER` 🎾 **Gaspard : « Dans la mer ! Je nage. »** — *Gaspard: 'In the sea! I'm swimming.'*
- `LOI_GAS` 🛟 **Loïc : « Gaspard nage. De dix-sept heures à dix-neuf heures. »** — *Loïc: 'Gaspard swims. From 5 to 7 p.m.'*
- `MAI_CUISINE` 🥞 **Maïwenn : « Dans la cuisine. Je fais les crêpes. »** — *Maïwenn: 'In the kitchen. I'm making crêpes.'*
- `BRU_HOTEL` 💼 **Monsieur Brunel : « À l'hôtel. Dans ma chambre. »** — *Mr Brunel: 'At the hotel. In my room.'*
- `TOT_CHAPEAU` 🧢 **Toto : « Le monsieur de Paris revient. Il prend son chapeau. »** — *Toto: 'The man from Paris comes back. He takes his hat.'*
- `BRU_REVIENT` 💼 **Monsieur Brunel : « Je reviens. Une minute. Pour mon chapeau. »** — *Mr Brunel: 'I come back. One minute. For my hat.'*
- `TOT_DEHORS` 🧢 **Toto : « Le monsieur dit : Toto, ta maman est dehors ! »** — *Toto: 'The man says: Toto, your mum is outside!'*

### Deductions (notebook)

**M1 · Le tableau** — unlocks with: TABLEAU, JOURNAL
- Le journal dit : marée haute à **[vingt heures trente]**.  — options: vingt heures trente / vingt-deux heures trente / neuf heures
- Le tableau dit : marée haute à **[vingt-deux heures trente]**.  — options: vingt heures trente / vingt-deux heures trente / neuf heures
- La mer ne ment pas. Quelqu'un **[change]** le tableau.  — options: change / mange / regarde

**M2 · Quand ?** — unlocks with: TOT_LIT, KER_19H
- À dix-sept heures, le tableau dit **[vingt heures trente]**.  — options: vingt heures trente / vingt-deux heures trente
- À dix-neuf heures, le tableau dit **[vingt-deux heures trente]**.  — options: vingt heures trente / vingt-deux heures trente
- Le tableau change entre dix-sept heures et **[dix-neuf]** heures.  — options: neuf / dix-neuf / vingt-deux

**M3 · Dix-sept heures trente** — unlocks with: LOI_GAS, MAI_CUISINE, BRU_HOTEL
- Gaspard est dans la **[mer]**.  — options: mer / cuisine / chambre
- Maïwenn est dans la **[cuisine]**.  — options: mer / cuisine / chambre
- Monsieur Brunel dit : « Je suis dans ma **[chambre]**. »  — options: mer / cuisine / chambre

**M4 · Le chapeau** — unlocks with: CHAPEAU, TOT_CHAPEAU, BRU_REVIENT
- Hier, le chapeau de Monsieur Brunel est sur la **[table]**.  — options: table / plage / tête
- Toto dit : le monsieur de Paris **[revient]**.  — options: revient / nage / dort
- « Je suis à l'hôtel. » Monsieur Brunel **[ment]**.  — options: ment / nage / chante

**M5 · Surcouf** — unlocks with: PARFAIT, TOT_DEHORS
- Surcouf répète **[tout]**.  — options: tout / rien
- « Parfait ! », c'est le mot de **[Monsieur Brunel]**.  — options: Monsieur Brunel / Gaspard / Maïwenn
- Toto va dehors. Monsieur Brunel est **[seul]** avec le tableau.  — options: seul / triste / dans la mer

**M6 · Pourquoi ?** (bonus) — unlocks with: BRU_REVIENT, GAS_MER
- Après le notaire, la villa est pour **[Maïwenn]**.  — options: Maïwenn / Gaspard / Monsieur Brunel
- Pas de notaire… un jour, la villa est pour **[Gaspard]**.  — options: Maïwenn / Gaspard / Toto
- Et Gaspard vend la villa à **[Monsieur Brunel]**.  — options: Monsieur Brunel / Loïc / Toto

### La réunion

`C2-REU-ISI-01` **Isidore Ménard** — **Mesdames, messieurs… Regardez bien.**  
  *Ladies and gentlemen… Look carefully.*

`C2-REU-Q01` **Isidore Ménard** — **Qui change le tableau ?**  
  *Who changes the board?*  → answer: **Monsieur Brunel**

`C2-REU-Q02` **Isidore Ménard** — **Et pour Madame… le tableau dit quelle heure ?**  
  *And for Madame… what time does the board say?*  → answer: **vingt-deux heures trente**

`C2-REU-ISI-W` **Isidore Ménard** — **Hmm… non. Regardez le carnet.**  
  *Hmm… no. Look at the notebook.*

---


## C2-S10 · La solution — 18h00

> Setting: `villa` · present: Surcouf, Toto, Madame de Kerbriand, Maïwenn, Gaspard, Monsieur Brunel, Le brigadier, Isidore Ménard

- `C2-S10-ISI-01` **Isidore Ménard** — **Le journal dit : vingt heures trente. Le tableau dit : vingt-deux heures trente.**  
  *The newspaper says eight thirty. The board says ten thirty.*
- `C2-S10-ISI-02` **Isidore Ménard** — **La mer ne ment pas. Quelqu'un change le tableau.**  
  *The sea doesn't lie. Someone changes the board.*  [Taps the board with his umbrella.]
- `C2-S10-ISI-03` **Isidore Ménard** — **À dix-sept heures, Toto lit : vingt heures trente. À dix-neuf heures, Madame lit : vingt-deux heures trente.**  
  *At five p.m. Toto reads eight thirty. At seven p.m. Madame reads ten thirty.*
- `C2-S10-ISI-04` **Isidore Ménard** — **Gaspard ? Non. Il nage. Deux heures. Loïc regarde.**  
  *Gaspard? No. He's swimming. Two hours. Loïc is watching.*
- `C2-S10-GAS-01` **Gaspard** — **Merci, inspecteur ! Zut… merci !**  
  *Thank you, inspector! Darn… thank you!*
- `C2-S10-ISI-05` **Isidore Ménard** — **Maïwenn ? Non. Elle fait les crêpes. Et la villa est pour elle !**  
  *Maïwenn? No. She's making crêpes. And the villa is for her!*
- `C2-S10-MAI-01` **Maïwenn** — **Merci, monsieur.**  
  *Thank you, sir.*
- `C2-S10-ISI-06` **Isidore Ménard** — **Monsieur Brunel dit : « Je suis à l'hôtel. » Mais il revient. Pour son chapeau.**  
  *Mr Brunel says: 'I'm at the hotel.' But he comes back. For his hat.*
- `C2-S10-ISI-07` **Isidore Ménard** — **Il dit : « Toto, ta maman est dehors ! » Toto sort. Et Monsieur Brunel est seul… avec le tableau.**  
  *He says: 'Toto, your mum is outside!' Toto goes out. And Mr Brunel is alone… with the board.*
- ⚙️ *scene change: {"pose": {"BRU": "caught"}}*
- `C2-S10-BRU-01` **Monsieur Brunel** — **Non ! Ce n'est pas moi !**  
  *No! It's not me!*
- `C2-S10-PER-01` **Surcouf** — **Chut ! Parfait ! Chut ! Parfait !**  
  *Shh! Perfect! Shh! Perfect!*
- `C2-S10-ISI-08` **Isidore Ménard** — **Surcouf répète tout. Simple. Très simple.**  
  *Surcouf repeats everything. Simple. Very simple.*
- `C2-S10-BRU-02` **Monsieur Brunel** — **Parfait… Non. Pas parfait.**  
  *Perfect… No. Not perfect.*  [The smile is gone.]
- `C2-S10-KER-01` **Madame de Kerbriand** — **Brunel ! Pour votre hôtel ! Ah, non, non et non !**  
  *Brunel! For your hotel! Oh no, no and no!*
- `C2-S10-LEB-01` **Le brigadier** — **Monsieur Brunel… à la gendarmerie !**  
  *Mr Brunel… to the gendarmerie!*
- `C2-S10-ISI-09` **Isidore Ménard** — **Un accident, brigadier ?**  
  *An accident, sergeant?*  [One eyebrow up, very innocent.]
- `C2-S10-LEB-02` **Le brigadier** — **Euh… non. Pas un accident.**  
  *Er… no. Not an accident.*

## C2-S11 · La crêperie — 19h30

> Setting: `plage` · present: Isidore Ménard, Toto, Madame de Kerbriand, Maïwenn

- `C2-S11-KER-01` **Madame de Kerbriand** — **Inspecteur, merci ! Et demain, à neuf heures… le notaire !**  
  *Inspector, thank you! And tomorrow at nine… the notary!*
- `C2-S11-MAI-01` **Maïwenn** — **Une galette, inspecteur ? Une crêpe ?**  
  *A galette, inspector? A crêpe?*
- `C2-S11-ISI-01` **Isidore Ménard** — **Oh oui ! Une galette… et une crêpe !**  
  *Oh yes! A galette… and a crêpe!*
- `C2-S11-TOT-01` **Toto** — **Et moi ! Une crêpe au chocolat !**  
  *Me too! A chocolate crêpe!*
- `C2-S11-ISI-02` **Isidore Ménard** — **Ah… les vacances, enfin !**  
  *Ah… holidays, at last!*
- ⚙️ *scene change: {"rain": true}*
- `C2-S11-ISI-03` **Isidore Ménard** — **Oh ? Il pleut ?**  
  *Oh? Is it raining?*  [A drop lands on his galette.]
- ⚙️ *scene change: {"place": "fin2", "who": ["ISI"], "pose": {}, "rain": false}*
- `C2-S11-ISI-04` **Isidore Ménard** — **Il pleut. Toujours. Ah, la Bretagne !**  
  *It's raining. Always. Ah, Brittany!*  [Opens his umbrella, finally for the rain. Deeply satisfied.]

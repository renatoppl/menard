#!/usr/bin/env python3
"""One-off generator for the first draft of script/case6.json (Le Disque de Shanghai, the French Concession, January 1935).

The JSON it writes is the source of truth from then on: edit script/case6.json directly and do not re-run this
(it would overwrite those edits). Kept for the record of how the draft was assembled.
    python3 tools/make_case6.py --force
Seed: idea O in script/ideas/outremer-brainstorm.md. Design notes (spoilers): script/ideas/disque-de-shanghai.md.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "script/case6.json"

cur = None   # current scene


def scene(sid, title, time, say, render, music=None):
    global cur
    cur = {"id": sid, "title": title, "time": time, "timeSay": say, "render": render, "steps": []}
    if music:
        cur["music"] = music
    return cur


def L(n, who, fr, en, act=None, simple=None):
    st = {"t": "line", "id": f"{cur['id']}-{who}-{n:02d}", "who": who, "fr": fr, "en": en}
    if simple: st["simple"] = simple
    if act: st["act"] = act
    cur["steps"].append(st)


def S(**r):
    cur["steps"].append({"t": "set", "r": r})


def SFX(name, wait=True, vol=None):
    st = {"t": "sfx", "name": name}
    if wait: st["wait"] = True
    if vol: st["vol"] = vol
    cur["steps"].append(st)


def LOOK(n=1, plant=None):
    st = {"t": "look", "id": f"{cur['id']}-LOOK" + ("" if n == 1 else str(n)), "fr": "Regardez bien !", "en": "Look carefully!"}
    if plant: st["plant"] = plant
    cur["steps"].append(st)


def Q(n, fr, en, opts, ans, wfr, wen, who="ISI", plant=None):
    st = {"t": "q", "id": f"{cur['id']}-Q{n:02d}", "who": who, "fr": fr, "en": en, "opts": opts, "ans": ans,
          "wrong": {"id": f"{cur['id']}-{who}-W{n:02d}", "fr": wfr, "en": wen}}
    if plant: st["plant"] = plant
    cur["steps"].append(st)


def o(fr, icon): return {"fr": fr, "icon": icon}


C = lambda f, b: [f, b]  # carillon panel: [phrases, hour strokes]
SCENES, FINALE = [], []

# ======================================================================== S01
SCENES.append(scene("C6-S01", "Le quai de France", "15h00", "Il est trois heures.",
                    {"place": "quai6", "who": ["ISI"], "fog": True}, music="quai6"))
SFX("sirene", wait=False, vol=0.45)
L(1, "ISI", "Bonjour ! C'est moi, l'inspecteur Ménard.", "Hello! It's me, Inspector Ménard.", "Steps off the gangway of the steamer from Marseille, tips his bowler hat.")
L(2, "ISI", "Je suis à Shanghai. En Chine ! Cinq semaines de bateau…", "I'm in Shanghai. In China! Five weeks on a boat…", "Wobbles: his legs still think they are at sea.", "Shanghai… la Chine… le bateau.")
L(3, "ISI", "Shanghai… Le mystère ! Les dragons ! Les bandits !", "Shanghai… Mystery! Dragons! Bandits!", "Peers into the river mist, eyes wide, delighted and a little scared.")
S(who=["ISI", "NGU"])
L(1, "NGU", "Monsieur Ménard ! Bonjour, monsieur le professeur !", "Mr Ménard! Hello, sir, my teacher!", "A young officer in the dark uniform of the Concession police salutes, then can't help a big smile.")
L(4, "ISI", "Nguyen ! Mon petit Nguyen !", "Nguyen! My little Nguyen!", "Moved. Shakes his hand with both of his.")
L(5, "ISI", "En 1920, à Paris, Nguyen est un petit garçon. C'est mon élève.", "In 1920, in Paris, Nguyen is a little boy. He's my pupil.", "To the player, proudly.", "Paris, 1920 : Nguyen, petit garçon, mon élève.")
L(2, "NGU", "Aujourd'hui, je suis brigadier. Dans la police de la Concession française.", "Today I'm a sergeant. In the police of the French Concession.", None, "Aujourd'hui… brigadier. Police française.")
L(6, "ISI", "Brigadier ! Bravo !", "A sergeant! Well done!")
Q(1, "Nguyen, c'est… ?", "Nguyen is… ?", [o("un policier", "👮"), o("un bandit", "🦹"), o("un chanteur", "🎤")], 0,
  "Non… Regardez l'uniforme. Il est brigadier !", "No… Look at the uniform. He's a sergeant!")
L(7, "ISI", "Alors, Nguyen… les bandits ? Les dragons ? Le mystère ?", "So, Nguyen… the bandits? The dragons? The mystery?", "Rubbing his hands.")
L(3, "NGU", "Le mystère ? Monsieur… ici, il y a des tramways, des banques, des cinémas.", "The mystery? Sir… here there are trams, banks, cinemas.", "Patient, amused.", "Ici : tramways, banques, cinémas. Pas de dragons.")
L(4, "NGU", "Et en janvier, il fait froid. Comme à Paris.", "And in January it's cold. Like in Paris.")
L(8, "ISI", "Il fait froid… Il y a du brouillard… Comme à Paris !", "It's cold… There's fog… Like in Paris!", "Deeply disappointed, turns up his collar.")
Q(2, "À Shanghai, en janvier, il fait chaud ou il fait froid ?", "In Shanghai in January, is it hot or cold?", [o("Il fait chaud.", "☀️"), o("Il fait froid.", "🥶")], 1,
  "Non… Nguyen dit : il fait froid. Comme à Paris.", "No… Nguyen says: it's cold. Like in Paris.")
S(carillon=C(4, 3))
SFX("carillon-h3")
L(9, "ISI", "Oh ! Qu'est-ce que c'est ?", "Oh! What's that?", "Looks up, startled, at the bells rolling over the water.")
L(5, "NGU", "C'est l'horloge de la Douane. Là-bas, sur le quai.", "It's the Customs House clock. Over there, on the quay.", "Points along the waterfront to a tall clock tower in the mist.")
S(who=["ISI", "NGU", "AHF"], carillon=None)
L(1, "AHF", "Journal ! Journal ! Le journal en français !", "Paper! Paper! The newspaper in French!", "A small boy runs up with a stack of newspapers under his arm.")
L(2, "AHF", "Monsieur ! C'est le carillon ! Quatre fois… et trois BONG. Il est trois heures !", "Sir! It's the chimes! Four times… and three BONGs. It's three o'clock!")
L(6, "NGU", "C'est Ah-Fu. Il vend le journal. Il connaît tout : les tramways, les rues… et l'horloge !", "This is Ah-Fu. He sells the newspaper. He knows everything: the trams, the streets… and the clock!",
  None, "Ah-Fu vend le journal. Il connaît l'horloge.")
L(3, "AHF", "J'ai dix ans. À la maison, je parle chinois. À l'école, je parle français !", "I'm ten. At home I speak Chinese. At school I speak French!", "Proud.")
L(10, "ISI", "Bonjour, Ah-Fu. Moi, je ne parle pas chinois. Pas un mot !", "Hello, Ah-Fu. Me, I don't speak Chinese. Not a word!", "Rueful.")
S(pose={"AHF": "count"})
L(4, "AHF", "Écoutez, monsieur. C'est un jeu. Le jeu du carillon !", "Listen, sir. It's a game. The chimes game!", "He counts on his fingers like a teacher.")
L(5, "AHF", "La petite musique, une fois : et quart.", "The little tune, once: quarter past.", "One finger.")
L(6, "AHF", "Deux fois : et demie.", "Twice: half past.", "Two fingers.")
L(7, "AHF", "Trois fois : moins le quart.", "Three times: quarter to.", "Three fingers.")
L(8, "AHF", "Quatre fois… et BONG, BONG : c'est l'heure !", "Four times… and BONG, BONG: it's the hour!", "Four fingers, then he swings both arms like a bell.")
L(12, "AHF", "Attention ! Quatre heures moins le quart, c'est avant quatre heures !", "Careful! A quarter to four is before four o'clock!", "Wags a finger at the inspector.")
L(11, "ISI", "Une fois, et quart. Deux fois, et demie. Trois fois, moins le quart. Très bien !", "Once, quarter past. Twice, half past. Three times, quarter to. Very good!",
  "Repeats it slowly, counting on his own long fingers.", "Une fois : et quart. Deux fois : et demie. Trois fois : moins le quart.")
Q(3, "Deux fois, c'est… ?", "Twice is… ?", [o("et quart", "1️⃣"), o("et demie", "2️⃣"), o("moins le quart", "3️⃣")], 1,
  "Non ! Deux fois : et demie !", "No! Twice: half past!", who="AHF")
S(carillon=C(1, 0), pose={})
SFX("carillon-1")
L(9, "AHF", "Écoutez !", "Listen!")
Q(4, "Une fois. Il est… ?", "Once. It's… ?", [o("trois heures et quart", "🕰️"), o("trois heures et demie", "🕰️"), o("quatre heures moins le quart", "🕰️")], 0,
  "Non ! Une fois : et quart. Trois heures et quart !", "No! Once: quarter past. A quarter past three!", who="AHF")
S(carillon=None, watch="15h05", time="15h15")
L(12, "ISI", "Trois heures et quart ? Ma montre dit : trois heures cinq.", "A quarter past three? My watch says: five past three.", "Pulls out an old pocket watch and frowns at it.")
L(10, "AHF", "Votre montre n'est pas à l'heure, monsieur. L'horloge de la Douane, elle, est toujours à l'heure !", "Your watch isn't right, sir. The Customs House clock is always right!")
L(13, "ISI", "Alors, j'écoute l'horloge. Pas ma montre.", "Then I'll listen to the clock. Not my watch.", "Puts the watch away, solemn.")
S(watch=None)
L(7, "NGU", "Aujourd'hui, c'est jeudi. Et ce soir, une surprise : le studio des Disques Étoile !", "Today is Thursday. And tonight, a surprise: the Étoile Records studio!")
L(8, "NGU", "La grande chanteuse Lin Mei fait un disque. Une chanson en français !", "The great singer Lin Mei is making a record. A song in French!")
L(14, "ISI", "Un disque ? Une chanteuse ? Ce n'est pas un mystère, ça.", "A record? A singer? That's not a mystery.", "A little disappointed.")
L(9, "NGU", "Non, monsieur. C'est de la musique.", "No, sir. It's music.", "Smiling.")
L(11, "AHF", "Le studio est près du quai. Le soir, je vends le journal en bas, à la grande porte !", "The studio is near the quay. In the evening I sell the newspaper downstairs, at the main door!")
L(10, "NGU", "Mais d'abord… le tramway ! Et un café russe.", "But first… the tram! And a Russian café.")
L(15, "ISI", "Un café… russe ? À Shanghai ?", "A café… a Russian one? In Shanghai?", "One eyebrow up.")

# ======================================================================== S02
SCENES.append(scene("C6-S02", "Le tramway", "15h20", "Il est trois heures vingt.",
                    {"place": "avenue6", "who": ["ISI", "NGU", "AHF"]}, music="tram6"))
SFX("tram", wait=False, vol=0.5)
L(1, "AHF", "Le tramway ! Ding ding ! Vite, monsieur !", "The tram! Ding ding! Quick, sir!")
L(1, "ISI", "Un tramway ! Comme à Paris !", "A tram! Like in Paris!", "Delighted, at last something he knows.")
L(1, "NGU", "Voilà l'avenue Édouard-VII. Regardez bien.", "Here is Avenue Édouard-VII. Look carefully.")
L(2, "NGU", "À gauche, c'est la Concession française. Ici, je suis policier.", "On the left is the French Concession. Here, I'm a policeman.", "Points left.")
L(3, "NGU", "À droite, c'est la Concession internationale. Là-bas, il y a une autre police.", "On the right is the International Settlement. Over there, there's another police force.", "Points right.")
L(4, "NGU", "Là-bas, je ne suis pas policier.", "Over there, I'm not a policeman.", None, "Ici, oui. Là-bas, non.")
L(2, "ISI", "Deux polices… dans une avenue !", "Two police forces… in one avenue!", "Amazed.")
Q(1, "Nguyen est policier… à gauche ou à droite ?", "Nguyen is a policeman… on the left or on the right?",
  [o("à gauche : la Concession française", "⬅️"), o("à droite : la Concession internationale", "➡️")], 0,
  "Non… Nguyen dit : à gauche, ici, je suis policier.", "No… Nguyen says: on the left, here, I'm a policeman.")
S(carillon=C(2, 0))
SFX("carillon-2")
L(2, "AHF", "Écoutez ! Le carillon ! Combien de fois ?", "Listen! The chimes! How many times?")
Q(2, "Deux fois ! Il est… ?", "Twice! It's… ?", [o("trois heures et quart", "🕰️"), o("trois heures et demie", "🕰️"), o("quatre heures moins le quart", "🕰️")], 1,
  "Non ! Deux fois : et demie !", "No! Twice: half past!", who="AHF")
S(carillon=None, time="15h30")
L(3, "AHF", "Ce tramway va du quai à l'avenue Joffre. Quinze minutes ! Je connais tous les tramways.", "This tram goes from the quay to Avenue Joffre. Fifteen minutes! I know all the trams.")
L(3, "ISI", "Quinze minutes. Merci, Ah-Fu.", "Fifteen minutes. Thank you, Ah-Fu.", "Writes it in his little notebook.")
Q(3, "Le tramway, du quai à l'avenue Joffre : combien de minutes ?", "The tram, from the quay to Avenue Joffre: how many minutes?",
  [o("cinq minutes", "5️⃣"), o("quinze minutes", "🚋"), o("une heure", "🐌")], 1,
  "Non… Ah-Fu dit : quinze minutes.", "No… Ah-Fu says: fifteen minutes.")
L(4, "AHF", "Moi, je descends ici. Au revoir, monsieur ! Ce soir, au studio !", "I get off here. Goodbye, sir! Tonight, at the studio!", "Jumps off the moving tram with his papers.")
L(4, "ISI", "Au revoir, Ah-Fu !", "Goodbye, Ah-Fu!", "Waves, worried, then relieved: the boy lands perfectly.")

# ======================================================================== S03
SCENES.append(scene("C6-S03", "Le café d'Olga", "16h00", "Il est quatre heures.",
                    {"place": "cafe6", "light": "jour", "who": ["ISI", "NGU", "OLG"], "records": 12}, music="lune6"))
L(1, "OLG", "Bonjour, bonjour ! Entrez ! Il fait froid ! Du thé ?", "Hello, hello! Come in! It's cold! Some tea?", "Bustling out from behind the counter and her big brass samovar.")
L(1, "NGU", "Voici l'avenue Joffre. Et voici Madame Olga. Elle est russe. Son café, c'est le café des musiciens.", "Here's Avenue Joffre. And here's Madame Olga. She's Russian. Her café is the musicians' café.", None, "L'avenue Joffre. Madame Olga. Le café des musiciens.")
L(2, "OLG", "À Shanghai, il y a beaucoup de Russes. Moi, je suis de Moscou.", "In Shanghai there are many Russians. Me, I'm from Moscow.", "Pours tea from the samovar.")
L(1, "ISI", "Des Russes, à Shanghai… Encore une surprise !", "Russians, in Shanghai… Another surprise!")
L(3, "OLG", "Du thé, un gâteau… et de la musique ! Regardez mes disques.", "Tea, a cake… and music! Look at my records.", "Waves proudly at a shelf of gramophone records.")
S(shelfZoom=True)
L(4, "OLG", "Douze disques. Douze chansons russes. Je connais toutes les chansons !", "Twelve records. Twelve Russian songs. I know all the songs!")
Q(1, "Madame Olga a combien de disques ?", "How many records does Madame Olga have?", [o("dix", "🔟"), o("douze", "💿"), o("treize", "➕")], 1,
  "Non… Comptez : un, deux, trois… douze.", "No… Count: one, two, three… twelve.")
S(shelfZoom=None, who=["ISI", "NGU", "OLG", "VAS"], pose={"VAS": "violon"})
L(2, "ISI", "Oh… C'est beau. Qui joue ?", "Oh… It's beautiful. Who's playing?", "A violin is playing a slow, tender melody in the corner.")
L(5, "OLG", "C'est Vassiliev. Il joue ici tous les soirs.", "It's Vassiliev. He plays here every evening.")
S(pose={"VAS": "standing"})
L(1, "VAS", "Bonjour, monsieur.", "Good afternoon, sir.", "Lowers his violin, bows slightly. A worn, elegant coat, tired eyes.")
L(2, "NGU", "Monsieur Vassiliev est violoniste. Et il fait la musique des chansons.", "Mr Vassiliev is a violinist. And he makes the music for songs.")
L(3, "ISI", "Cette musique… c'est une chanson ?", "That music… is it a song?")
L(2, "VAS", "Oui. « La Lune de Shanghai ». C'est la chanson de Lin Mei. Ce soir, nous faisons le disque.", "Yes. 'The Moon of Shanghai'. It's Lin Mei's song. Tonight we make the record.",
  None, "« La Lune de Shanghai ». Lin Mei. Le disque : ce soir.")
L(3, "VAS", "Cette musique, c'est ma musique. Le compositeur, c'est moi. Pour Lin Mei.", "This music is my music. The composer is me. For Lin Mei.", "Quietly proud.")
L(6, "OLG", "Vassiliev compose tout ! Mais il ne dit rien. Il est trop gentil.", "Vassiliev composes everything! But he says nothing. He's too kind.")
L(4, "VAS", "Olga… s'il te plaît.", "Olga… please.", "Embarrassed.")
Q(2, "La musique de « La Lune de Shanghai », c'est de qui ?", "Whose is the music of 'The Moon of Shanghai'?", [o("de Vassiliev", "🎻"), o("de Lin Mei", "🎤"), o("d'Olga", "🫖")], 0,
  "Non… Vassiliev dit : c'est ma musique.", "No… Vassiliev says: it's my music.")
L(4, "ISI", "Et vous, monsieur, vous connaissez le studio ?", "And you, sir, do you know the studio?")
L(5, "VAS", "Oui. Je connais tout : le piano, la machine, la cire. Je travaille là-bas tous les jours.", "Yes. I know everything: the piano, the machine, the wax. I work there every day.",
  None, "Le studio ? Je connais tout. Tous les jours.")
L(7, "OLG", "Mangez ! Un gâteau ! Et toi, Vassiliev : au studio ! Six heures !", "Eat! A cake! And you, Vassiliev: to the studio! Six o'clock!", "Pushes plates at everyone, then shoos Vassiliev.")
L(6, "VAS", "Oui, oui. À six heures, au studio.", "Yes, yes. At six o'clock, at the studio.", "Lays his violin in its case.")

# ======================================================================== S04
SCENES.append(scene("C6-S04", "Le studio", "18h00", "Il est six heures.",
                    {"place": "studio6", "light": "soir", "who": ["ISI", "NGU", "BER"], "waxes": 5}, music="studio6"))
S(carillon=C(4, 6))
SFX("carillon-h6")
S(carillon=None)
L(1, "ISI", "Le studio est au deuxième étage. Quarante marches ! Ouf !", "The studio is on the second floor. Forty steps! Phew!", "Arrives at the top of the stairs, out of breath, holding his hat.")
L(1, "BER", "Bienvenue aux Disques Étoile ! Je suis Monsieur Bertin. Le directeur !", "Welcome to Étoile Records! I'm Mr Bertin. The director!", "A round, important man in a fine suit, arms wide.")
L(6, "ISI", "Bonsoir, monsieur. Il fait chaud, ici !", "Good evening, sir. It's hot in here!", "Already unwinding his scarf.")
L(2, "BER", "Ce sont les lampes. Et l'armoire : la cire est toujours chaude.", "It's the lamps. And the cabinet: the wax is always warm.", "Pats a tall metal cabinet with a little heater glowing under it.")
L(3, "BER", "Regardez : les disques de cire. Sans musique. Pour la machine.", "Look: the wax discs. Without music. For the machine.", "Opens the cabinet: blank wax discs, amber and smooth, on the top shelf.")
L(4, "BER", "Un, deux, trois, quatre, cinq. Cinq disques sans musique.", "One, two, three, four, five. Five discs without music.", "Counts them with a fat finger.")
L(16, "BER", "Un disque de cire est épais. Et fragile !", "A wax disc is thick. And fragile!", "Taps the edge of one, very carefully.")
Q(1, "Combien de disques sans musique ?", "How many discs without music?", [o("trois", "3️⃣"), o("cinq", "5️⃣"), o("sept", "7️⃣")], 1,
  "Non… Comptez : un, deux, trois, quatre, cinq.", "No… Count: one, two, three, four, five.")
L(7, "ISI", "Et la fenêtre est ouverte ? En janvier ?", "And the window is open? In January?")
L(5, "BER", "Avec les lampes, il fait trop chaud. La fenêtre est toujours ouverte.", "With the lamps it's too hot. The window is always open.")
S(who=["ISI", "NGU", "BER", "LIN", "VAS"], pose={"VAS": "violon"})
L(1, "LIN", "Bonsoir ! Je suis Lin Mei.", "Good evening! I'm Lin Mei.", "A young star in a long dark-blue qipao and a short fur jacket, simple and warm.")
L(2, "ISI", "Mademoiselle… enchanté !", "Mademoiselle… delighted!", "Bows very low. A fan.")
L(2, "LIN", "Ce soir, je chante « La Lune de Shanghai ». En français !", "Tonight I sing 'The Moon of Shanghai'. In French!")
L(6, "BER", "Silence ! On commence ! Vassiliev, la machine !", "Silence! We're starting! Vassiliev, the machine!", "Claps his hands.")
L(1, "VAS", "La machine est prête.", "The machine is ready.", "Sets the cutting needle on a wax disc, then picks up his violin.")
S(rec=True, waxes=4, pose={"VAS": "violon", "LIN": "sing"})
L(3, "LIN", "La lune… la lune de Shanghai…", "The moon… the moon of Shanghai…", "She sings, eyes closed. The violin answers her.")
S(carillon=C(1, 0))
SFX("carillon-1")
S(rec=False, pose={"VAS": "violon"})
L(7, "BER", "Stop ! Stop ! Le carillon !", "Stop! Stop! The chimes!", "Furious, waving both arms.")
L(8, "BER", "Le carillon est sur le disque ! Une fois !", "The chimes are on the record! Once!")
L(3, "ISI", "Le carillon est sur le disque… Alors, le disque dit l'heure !", "The chimes are on the record… So the record tells the time!", "Fascinated.")
Q(2, "Sur le disque, le carillon : une fois. Il est… ?", "On the record, the chimes: once. It's… ?", [o("six heures et quart", "🕰️"), o("six heures et demie", "🕰️"), o("sept heures moins le quart", "🕰️")], 0,
  "Non… Une fois : et quart. Six heures et quart.", "No… Once: quarter past. A quarter past six.", who="NGU")
S(time="18h15")
L(9, "BER", "Un disque de cire… perdu ! Je le casse.", "One wax disc… wasted! I'll break it.", "Snaps the spoiled disc in two and drops it in the bin.")
L(10, "BER", "La règle : le carillon sonne… et après, on chante. Quinze minutes sans carillon !", "The rule: the chimes ring… and after that, we sing. Fifteen minutes without chimes!",
  None, "Le carillon… et après, on chante !")
L(2, "VAS", "Nous attendons. Six heures et demie.", "We wait. Half past six.", "Calm, tuning his violin.")
S(time="18h30", carillon=C(2, 0))
SFX("carillon-2")
L(11, "BER", "Deux fois ! Six heures et demie. Maintenant… on chante !", "Twice! Half past six. Now… we sing!")
S(carillon=None, rec=True, waxes=3, pose={"VAS": "violon", "LIN": "sing"})
L(4, "LIN", "La lune… la lune de Shanghai… la lune sur le fleuve…", "The moon… the moon of Shanghai… the moon on the river…", "She sings the whole song. Everyone holds their breath.")
S(rec=False, pose={"VAS": "violon"})
L(12, "BER", "Parfait ! C'est le bon !", "Perfect! That's the one!", "Ecstatic.")
L(5, "LIN", "Merci, Vassiliev. Votre violon… c'est la lune !", "Thank you, Vassiliev. Your violin… it's the moon!")
L(3, "VAS", "Merci, Lin Mei.", "Thank you, Lin Mei.", "Moved, very quiet.")
L(13, "BER", "J'écris dans la cire : « Prise 2 ». Et maintenant, dans la boîte !", "I write in the wax: 'Take 2'. And now, into the box!", "Scratches the number into the centre of the wax with a stylus, slides the disc into a flat box.")
S(box=True)
L(14, "BER", "La boîte, dans l'armoire. Et je ferme à clé.", "The box, in the cabinet. And I lock it.", "Turns a little key.")
L(4, "ISI", "La clé de l'armoire… Vous avez la clé ? Vous seul ?", "The cabinet key… You have the key? You alone?")
L(15, "BER", "Moi… et Vassiliev. Il travaille ici tous les jours.", "Me… and Vassiliev. He works here every day.")
Q(3, "Maintenant, combien de disques sans musique ?", "Now, how many discs without music?", [o("trois", "3️⃣"), o("quatre", "4️⃣"), o("cinq", "5️⃣")], 0,
  "Non… Comptez : un, deux, trois. Deux disques ont la chanson.", "No… Count: one, two, three. Two discs have the song.")

# ======================================================================== S05
SCENES.append(scene("C6-S05", "L'étiquette", "18h40", "Il est sept heures moins vingt.",
                    {"place": "studio6", "light": "soir", "who": ["ISI", "NGU", "BER", "LIN", "VAS"], "waxes": 3, "box": True}, music="studio6"))
S(carillon=C(3, 0))
SFX("carillon-3")
Q(1, "Trois fois. Il est… ?", "Three times. It's… ?", [o("sept heures et quart", "🕰️"), o("sept heures et demie", "🕰️"), o("sept heures moins le quart", "🕰️")], 2,
  "Non… Trois fois : moins le quart. Sept heures moins le quart.", "No… Three times: quarter to. A quarter to seven.", who="NGU")
S(carillon=None, time="18h45")
L(1, "BER", "Et voilà l'étiquette du disque ! Regardez !", "And here's the record's label! Look!", "Holds up a round printed paper label, very proud.")
S(label="bertin")
LOOK(plant="The printed label credits the music to L. Bertin.")
L(1, "LIN", "« Musique : L. Bertin » ? Mais… la musique, c'est Vassiliev !", "'Music: L. Bertin'? But… the music is Vassiliev's!", "Shocked.")
L(2, "BER", "Le studio, c'est moi. Le piano, c'est moi. La cire, c'est moi. Alors… la musique, c'est moi !", "The studio is me. The piano is me. The wax is me. So… the music is me!",
  "Pompous logic, finger raised.", "Le studio est à moi. Alors, la musique… aussi !")
L(1, "VAS", "Bien sûr, monsieur le directeur.", "Of course, Director.", "Cold, perfectly controlled. Only his hand tightens on the violin case.")
L(1, "ISI", "Hmm.", "Hmm.", "One eyebrow up. He writes something in his notebook.")
Q(2, "Sur l'étiquette, la musique est de qui ?", "On the label, whose is the music?", [o("Vassiliev", "🎻"), o("Bertin", "💼"), o("Lin Mei", "🎤")], 1,
  "Non… Regardez l'étiquette : « Musique : L. Bertin ».", "No… Look at the label: 'Music: L. Bertin'.")
S(label=None)
L(3, "BER", "Demain, vendredi, à dix heures du matin, l'usine fait les disques. Mille disques !", "Tomorrow, Friday, at ten in the morning, the factory makes the records. A thousand records!", None, "Demain matin, dix heures : l'usine. Mille disques !")
L(2, "LIN", "Moi, je reste ici. Avec Vassiliev, je répète la deuxième chanson. Au piano.", "I'm staying here. With Vassiliev, I'm rehearsing the second song. At the piano.",
  None, "Je reste. Je répète avec Vassiliev.")
L(4, "BER", "Moi, je dîne au Cercle. Bonsoir !", "Me, I'm dining at the Club. Good evening!", "Puts on his hat and coat.")
S(time="19h00", carillon=C(4, 7))
SFX("carillon-h7")
L(1, "NGU", "Sept heures ! On mange ? Chez Madame Olga !", "Seven o'clock! Shall we eat? At Madame Olga's!")
S(carillon=None)
L(2, "ISI", "Bonsoir, mademoiselle. Bonsoir, monsieur Vassiliev.", "Good evening, mademoiselle. Good evening, Mr Vassiliev.")
L(2, "VAS", "Bonsoir.", "Good evening.", "Doesn't look up from the piano.")
S(who=["ISI", "NGU", "AHF", "LIN", "VAS"], pose={"VAS": "standing"})
L(1, "AHF", "Journal ! Le journal du soir !", "Paper! The evening paper!", "Pops his head in at the door.")
L(2, "AHF", "Le soir, je suis en bas, à la grande porte. Jusqu'à huit heures et quart !", "In the evening I'm downstairs, at the main door. Until a quarter past eight!")
L(3, "ISI", "Jusqu'à huit heures et quart… Bon courage, Ah-Fu !", "Until a quarter past eight… Good luck, Ah-Fu!", "Buys a paper.")

# ======================================================================== S06
SCENES.append(scene("C6-S06", "Le soir chez Olga", "20h45", "Il est neuf heures moins le quart.",
                    {"place": "cafe6", "light": "soir", "who": ["ISI", "NGU", "OLG"], "records": 12}, music="cafe6"))
L(1, "OLG", "Du bortsch ! Des pirojki ! Mangez, mangez !", "Borscht! Pirozhki! Eat, eat!", "Plates everywhere. Steam from the samovar.")
L(1, "ISI", "Délicieux, madame !", "Delicious, madame!", "Mouth full.")
S(who=["ISI", "NGU", "OLG", "VAS"], pose={"VAS": "carton"})
L(2, "OLG", "Ah ! Vassiliev ! Neuf heures moins le quart ! Tu es en retard !", "Ah! Vassiliev! A quarter to nine! You're late!", "Points at her wall clock, scolding.")
L(1, "VAS", "En retard ? Je suis parti du studio à huit heures moins le quart. Le tramway est lent.", "Late? I left the studio at a quarter to eight. The tram is slow.",
  "A little too quick. He carries his violin case and a big flat music portfolio.", "Parti à huit heures moins le quart. Le tramway… lent.")
L(2, "ISI", "Huit heures moins le quart…", "A quarter to eight…", "To himself. One eyebrow rises, all alone.")
Q(1, "Vassiliev arrive au café à quelle heure ?", "What time does Vassiliev arrive at the café?",
  [o("huit heures moins le quart", "🕰️"), o("huit heures et demie", "🕰️"), o("neuf heures moins le quart", "🕰️")], 2,
  "Non… Regardez la pendule. Olga dit : neuf heures moins le quart !", "No… Look at the clock. Olga says: a quarter to nine!")
L(5, "OLG", "Et ce grand carton ?", "And this big portfolio?")
L(3, "VAS", "Ma musique, Olga.", "My music, Olga.", "Puts the portfolio down by the record shelf.")
L(2, "VAS", "Olga, je joue ?", "Olga, shall I play?")
L(3, "OLG", "Joue !", "Play!")
S(pose={"VAS": "violon"})
L(1, "NGU", "Monsieur Ménard… la vie à Shanghai, c'est ça : du thé, de la musique, des amis.", "Mr Ménard… life in Shanghai is this: tea, music, friends.", "Warm, raising his tea glass.")
L(3, "ISI", "Et le mystère ?", "And the mystery?")
L(2, "NGU", "Pas de mystère, monsieur. Pas ce soir.", "No mystery, sir. Not tonight.", "Laughs.")
S(time="21h45", records=13, pose={"VAS": "standing"})
L(4, "ISI", "Dix heures moins le quart ! Au lit !", "A quarter to ten! Bedtime!", "Stands, stretches, yawns hugely.")
S(shelfZoom=True)
LOOK(2, plant="Olga's shelf now holds thirteen records (the master is there).")
S(shelfZoom=None)
L(4, "OLG", "Bonne nuit, monsieur l'inspecteur !", "Good night, inspector!")

# ======================================================================== S07
SCENES.append(scene("C6-S07", "Le disque !", "8h00", "Il est huit heures du matin.",
                    {"place": "studio6", "light": "matin", "who": ["ISI", "NGU", "BER"], "waxes": 2, "box": True, "pose": {"BER": "panic"}}, music="drame6"))
S(carillon=C(4, 8))
SFX("carillon-h8")
S(carillon=None)
L(1, "BER", "Inspecteur ! Brigadier ! Le disque ! Le disque de Lin Mei !", "Inspector! Sergeant! The record! Lin Mei's record!", "Hair everywhere, no tie, in a panic.")
L(1, "ISI", "Calmez-vous, monsieur. Qu'est-ce qu'il y a ?", "Calm down, sir. What's the matter?")
L(2, "BER", "Ce matin, vendredi, à sept heures et demie, j'ouvre l'armoire. La boîte est là.", "This morning, Friday, at half past seven, I open the cabinet. The box is there.")
L(3, "BER", "Mais le disque dans la boîte… il n'a pas de numéro ! Pas de « Prise 2 » !", "But the disc in the box… it has no number! No 'Take 2'!")
L(4, "BER", "J'écoute… et c'est un violon ! Ce n'est pas Lin Mei !", "I listen… and it's a violin! It isn't Lin Mei!")
L(2, "ISI", "Alors, le disque de Lin Mei…", "So, Lin Mei's record…")
L(5, "BER", "Volé ! Et à dix heures, l'usine ! Mille disques !", "Stolen! And at ten, the factory! A thousand records!", "Collapses onto the piano stool.")
L(1, "NGU", "Monsieur Bertin, et la grande porte, la nuit ?", "Mr Bertin, and the main door, at night?")
L(6, "BER", "La grande porte ? Le soir, à dix heures, je ferme. La clé de la grande porte : moi seul ! Ce matin, elle est fermée.", "The main door? In the evening, at ten, I lock it. The key to the main door: me alone! This morning it's locked.",
  None, "Dix heures du soir : je ferme. Ma clé. Seulement moi.")
L(3, "ISI", "Huit heures. L'usine, à dix heures. Nous avons deux heures.", "Eight o'clock. The factory, at ten. We have two hours.", "Takes out his notebook. Suddenly very calm.")
S(who=["ISI", "NGU", "BER", "LIN", "VAS", "OLG", "AHF"])
L(1, "LIN", "Mon disque ? Volé ?", "My record? Stolen?", "Arriving, pale.")
L(1, "VAS", "Volé ? … Non.", "Stolen? … No.", "Arriving behind her with his violin case. Very still.")
L(1, "OLG", "Des pirojki pour tout le monde ! … Oh. Qu'est-ce qu'il y a ?", "Pirozhki for everyone! … Oh. What's going on?", "A basket on her arm.")
L(1, "AHF", "Journal ! … Monsieur ? Pourquoi tout le monde est triste ?", "Paper! … Sir? Why is everyone sad?")
L(2, "NGU", "Monsieur Ménard… c'est un mystère. Enfin !", "Mr Ménard… it's a mystery. At last!", "Half a smile.")
L(4, "ISI", "Enfin. Au travail !", "At last. To work!")

# ======================================================================== HUB
HUB_WHO = ["ISI", "NGU", "BER", "LIN", "VAS", "OLG", "AHF"]
INVESTIGATION = {
    "render": {"place": "studio6", "light": "matin", "time": "8h30", "who": HUB_WHO, "waxes": 2, "box": True},
    "intro": {"id": "C6-HUB-ISI-01", "who": "ISI", "fr": "Huit heures et demie. Le disque de Lin Mei… volé. À dix heures, l'usine. Posez des questions. Regardez. Écoutez. Et avec le carnet : pensez !",
              "en": "Half past eight. Lin Mei's record… stolen. At ten, the factory. Ask questions. Look. Listen. And the notebook… think!"},
    "asks": {
        "ou": {"id": "C6-HUB-ISI-OU", "fr": "Hier soir, après sept heures, vous êtes où ?", "en": "Last night, after seven, where are you?", "icon": "📍", "label": "Où ?"},
        "quoi": {"id": "C6-HUB-ISI-QUOI", "fr": "Qu'est-ce que vous faites ?", "en": "What are you doing?", "icon": "✋", "label": "Quoi ?"},
        "qui": {"id": "C6-HUB-ISI-QUI", "fr": "Vous voyez qui ?", "en": "Who do you see?", "icon": "👀", "label": "Qui ?"},
    },
    "people": {
        "LIN": {
            "ou": {"id": "C6-HUB-LIN-OU", "fr": "Ici, au studio. Et à huit heures, je pars. J'entends le carillon : quatre fois, et huit BONG.", "en": "Here, at the studio. And at eight I leave. I hear the chimes: four times, and eight BONGs.", "clue": "LIN_PART"},
            "quoi": {"id": "C6-HUB-LIN-QUOI", "fr": "Je répète la deuxième chanson, avec Vassiliev, au piano. Pas de machine, pas de disque.", "en": "I rehearse the second song, with Vassiliev, at the piano. No machine, no record.", "clue": "LIN_REPETE"},
            "qui": {"id": "C6-HUB-LIN-QUI", "fr": "Vassiliev. À huit heures moins le quart, il dit : « Bonsoir ! » Et il sort du studio. Avant moi.", "en": "Vassiliev. At a quarter to eight, he says: 'Good evening!' And he goes out of the studio. Before me.", "clue": "LIN_VAS"},
        },
        "VAS": {
            "ou": {"id": "C6-HUB-VAS-OU", "fr": "Ici, avec Lin Mei. Et à huit heures moins le quart, je pars.", "en": "Here, with Lin Mei. And at a quarter to eight, I leave.", "clue": "VAS_PART"},
            "quoi": {"id": "C6-HUB-VAS-QUOI", "fr": "Je prends le tramway. Et chez Olga, je joue du violon. Jusqu'à minuit.", "en": "I take the tram. And at Olga's, I play the violin. Until midnight."},
            "qui": {"id": "C6-HUB-VAS-QUI", "fr": "Lin Mei, au piano. Après, la rue, le brouillard… personne. Et chez Olga : vous !", "en": "Lin Mei, at the piano. Then the street, the fog… nobody. And at Olga's: you!"},
        },
        "BER": {
            "ou": {"id": "C6-HUB-BER-OU", "fr": "Au Cercle. Je dîne de sept heures et demie à neuf heures et demie.", "en": "At the Club. I dine from half past seven to half past nine."},
            "quoi": {"id": "C6-HUB-BER-QUOI", "fr": "À dix heures, je reviens ici. Je ferme la grande porte, à clé. Tout est noir. Je ne monte pas au studio.", "en": "At ten I come back here. I lock the main door. Everything is dark. I don't go up to the studio.", "clue": "PORTE_NUIT"},
            "qui": {"id": "C6-HUB-BER-QUI", "fr": "Au Cercle ? Des banquiers. Et mon dîner !", "en": "At the Club? Bankers. And my dinner!"},
        },
        "OLG": {
            "ou": {"id": "C6-HUB-OLG-OU", "fr": "Dans mon café. Toute la soirée. Toute !", "en": "In my café. All evening. All of it!"},
            "quoi": {"id": "C6-HUB-OLG-QUOI", "fr": "Je fais le bortsch. Et Vassiliev arrive à neuf heures moins le quart. Ma pendule ne ment pas !", "en": "I make the borscht. And Vassiliev arrives at a quarter to nine. My clock doesn't lie!", "clue": "VAS_OLGA"},
            "qui": {"id": "C6-HUB-OLG-QUI", "fr": "Vassiliev joue chez moi jusqu'à minuit. Et l'inspecteur, le brigadier… et des musiciens !", "en": "Vassiliev plays at my place until midnight. And the inspector, the sergeant… and musicians!"},
        },
        "AHF": {
            "ou": {"id": "C6-HUB-AHF-OU", "fr": "En bas, à la grande porte. Je vends le journal du soir. Jusqu'à huit heures et quart.", "en": "Downstairs, at the main door. I sell the evening paper. Until a quarter past eight.", "clue": "AHF_PORTE"},
            "quoi": {"id": "C6-HUB-AHF-QUOI", "fr": "À huit heures, Mademoiselle Lin Mei part. Je compte les BONG avec elle : huit ! Et à huit heures et quart, je rentre à la maison.", "en": "At eight, Miss Lin Mei leaves. I count the BONGs with her: eight! And at a quarter past eight I go home."},
            "qui": {"id": "C6-HUB-AHF-QUI", "fr": "Vous et le brigadier, à sept heures. Après, Mademoiselle Lin Mei. Seulement elle. La grande porte, c'est la seule porte ! Et Monsieur Vassiliev ? Je ne le vois pas.", "en": "You and the sergeant, at seven. Then Miss Lin Mei. Only her. The main door is the only door! And Mr Vassiliev? I don't see him.", "clue": "AHF_PAS_VAS"},
        },
    },
    "objects": [
        {"id": "armoire", "word": "armoire", "label": "l'armoire",
         "say": {"id": "C6-HUB-OBJ-ARMOIRE", "fr": "L'armoire. Elle n'est pas cassée. La boîte de « La Lune de Shanghai »… et les disques sans musique. Comptons : un, deux. Deux disques.", "en": "The cabinet. It isn't broken. The box of 'The Moon of Shanghai'… and the discs without music. Let's count: one, two. Two discs."},
         "clue": "CIRE_2"},
        {"id": "disque", "word": "disque", "label": "le disque de la boîte", "listen": "disque-violon",
         "say": {"id": "C6-HUB-OBJ-DISQUE", "fr": "Le disque de la boîte. Pas de numéro. Écoutons…", "en": "The disc from the box. No number. Let's listen…"},
         "clue": "DISQUE_VIOLON"},
        {"id": "etiquette", "word": "etiquette", "label": "l'étiquette",
         "say": {"id": "C6-HUB-OBJ-ETIQ", "fr": "L'étiquette du disque : « Musique : L. Bertin ».", "en": "The record's label: 'Music: L. Bertin'."},
         "clue": "ETIQ_BERTIN"},
        {"id": "carte", "word": "carte", "label": "la carte",
         "say": {"id": "C6-HUB-OBJ-CARTE", "fr": "Par terre, près de l'armoire, une carte : « Disques Lotus. Rue de Nankin. Vendredi, dix heures. »", "en": "On the floor, near the cabinet, a card: 'Lotus Records. Nanking Road. Friday, ten o'clock.'"},
         "clue": "CARTE_LOTUS"},
        {"id": "fenetre", "word": "fenetre", "label": "la fenêtre",
         "say": {"id": "C6-HUB-OBJ-FENETRE", "fr": "La fenêtre est ouverte. Là-bas, dans le brouillard : l'horloge de la Douane.", "en": "The window is open. Over there, in the fog: the Customs House clock."},
         "clue": "FENETRE"},
    ],
    "show": {
        "DISQUE_VIOLON:OLG": {"id": "C6-HUB-SHOW-DISQ-OLG", "fr": "Un disque de cire ? Épais ? … Oh ! Ce matin, chez moi, il y a treize disques. Treize ! Un disque épais. Sans étiquette.", "en": "A wax disc? Thick? … Oh! This morning, at my place, there are thirteen records. Thirteen! A thick record. With no label.", "clue": "OLGA_13"},
        "DISQUE_VIOLON:LIN": {"id": "C6-HUB-SHOW-DISQ-LIN", "fr": "Ce violon… c'est Vassiliev. Personne ne joue comme lui.", "en": "That violin… it's Vassiliev. Nobody plays like him.", "clue": "VIOLON_VAS"},
        "DISQUE_VIOLON:BER": {"id": "C6-HUB-SHOW-DISQ-BER", "fr": "Un violon ! Moi, je ne joue pas du violon. Je joue… un peu de piano.", "en": "A violin! I don't play the violin. I play… a little piano."},
        "DISQUE_VIOLON:VAS": {"id": "C6-HUB-SHOW-DISQ-VAS", "fr": "Un violon. À Shanghai, il y a beaucoup de violons.", "en": "A violin. In Shanghai there are lots of violins."},
        "DISQUE_VIOLON:AHF": {"id": "C6-HUB-SHOW-DISQ-AHF", "fr": "Le carillon est dans le disque ! Écoutez bien, monsieur. Combien de fois ?", "en": "The chimes are in the record! Listen carefully, sir. How many times?"},
        "CARTE_LOTUS:LIN": {"id": "C6-HUB-SHOW-CARTE-LIN", "fr": "Disques Lotus… Oui, j'ai la même carte. Dans mon sac. Regardez. Monsieur Chen, le directeur de Lotus, veut ma voix. C'est un homme honnête. Mais je dis non.", "en": "Lotus Records… Yes, I have the same card. In my bag. Look. Mr Chen, the director of Lotus, wants my voice. He's an honest man. But I say no.", "clue": "LIN_CARTE"},
        "CARTE_LOTUS:BER": {"id": "C6-HUB-SHOW-CARTE-BER2", "fr": "Lotus ! Ils veulent toutes mes chansons ! … Lin Mei, c'est votre carte ?", "en": "Lotus! They want all my songs! … Lin Mei, is this your card?"},
        "CARTE_LOTUS:VAS": {"id": "C6-HUB-SHOW-CARTE-VAS", "fr": "Une carte… Je ne sais pas.", "en": "A card… I don't know."},
        "CARTE_LOTUS:OLG": {"id": "C6-HUB-SHOW-CARTE-OLG", "fr": "La rue de Nankin ? C'est de l'autre côté de l'avenue. La Concession internationale.", "en": "Nanking Road? It's on the other side of the avenue. The International Settlement."},
        "CARTE_LOTUS:AHF": {"id": "C6-HUB-SHOW-CARTE-AHF2", "fr": "Lotus ? Rue de Nankin ? Le tramway, et après, à pied. Je connais !", "en": "Lotus? Nanking Road? The tram, and then on foot. I know it!"},
        "ETIQ_BERTIN:VAS": {"id": "C6-HUB-SHOW-ETIQ-VAS", "fr": "« Musique : L. Bertin »… Dix chansons. Dix ! Et sur les disques, jamais mon nom.", "en": "'Music: L. Bertin'… Ten songs. Ten! And on the records, never my name.", "clue": "VAS_NOM"},
        "ETIQ_BERTIN:LIN": {"id": "C6-HUB-SHOW-ETIQ-LIN", "fr": "Ce n'est pas juste. La musique est de Vassiliev.", "en": "It's not fair. The music is Vassiliev's."},
        "ETIQ_BERTIN:BER": {"id": "C6-HUB-SHOW-ETIQ-BER", "fr": "Le studio paie tout. Alors, mon nom ! C'est normal.", "en": "The studio pays for everything. So, my name! It's normal."},
        "ETIQ_BERTIN:OLG": {"id": "C6-HUB-SHOW-ETIQ-OLG", "fr": "Pauvre Vassiliev. Toujours le nom d'un autre.", "en": "Poor Vassiliev. Always someone else's name."},
        "CIRE_2:BER": {"id": "C6-HUB-SHOW-CIRE-BER", "fr": "Deux disques sans musique ? Mais hier soir : trois ! Et l'armoire est fermée à clé. La clé de l'armoire : moi… et Vassiliev.", "en": "Two discs without music? But last night: three! And the cabinet is locked. The cabinet key: me… and Vassiliev.", "clue": "CLES"},
        "CIRE_2:VAS": {"id": "C6-HUB-SHOW-CIRE-VAS", "fr": "La cire ? Je ne compte pas la cire, moi.", "en": "The wax? I don't count the wax."},
        "AHF_PAS_VAS:VAS": {"id": "C6-HUB-SHOW-AHF-VAS", "fr": "L'enfant ne voit pas bien. Il y a du brouillard !", "en": "The child doesn't see well. There's fog!"},
        "AHF_PAS_VAS:AHF": {"id": "C6-HUB-SHOW-AHF-AHF", "fr": "Je vois très bien ! Je vois tous les tramways !", "en": "I see very well! I see all the trams!"},
        "VAS_OLGA:VAS": {"id": "C6-HUB-SHOW-OLGA-VAS2", "fr": "Neuf heures moins le quart… Oui. Le tramway est lent.", "en": "A quarter to nine… Yes. The tram is slow."},
        "VAS_OLGA:AHF": {"id": "C6-HUB-SHOW-OLGA-AHF", "fr": "Du quai à l'avenue Joffre ? Quinze minutes. Toujours !", "en": "From the quay to Avenue Joffre? Fifteen minutes. Always!", "clue": "TRAM_15"},
        "VAS_PART:AHF": {"id": "C6-HUB-SHOW-PART-AHF", "fr": "Huit heures moins le quart ? Je ne vois pas Monsieur Vassiliev ! Et du quai à l'avenue Joffre, en tramway : quinze minutes.", "en": "A quarter to eight? I don't see Mr Vassiliev! And from the quay to Avenue Joffre, by tram: fifteen minutes.", "clue": "TRAM_15"},
        "VAS_PART:LIN": {"id": "C6-HUB-SHOW-PART-LIN", "fr": "Oui. À huit heures moins le quart, il dit « Bonsoir ! ». Et il sort du studio.", "en": "Yes. At a quarter to eight, he says 'Good evening!'. And he goes out of the studio."},
        "VAS_PART:OLG": {"id": "C6-HUB-SHOW-PART-OLG", "fr": "Huit heures moins le quart ? Mais il arrive chez moi à neuf heures moins le quart !", "en": "A quarter to eight? But he arrives at my place at a quarter to nine!"},
        "VAS_OLGA:OLG": {"id": "C6-HUB-SHOW-OLGA-OLG", "fr": "Neuf heures moins le quart. Et ce matin, mes disques… treize ! Un disque épais, sans étiquette.", "en": "A quarter to nine. And this morning, my records… thirteen! A thick record, with no label.", "clue": "OLGA_13"},
        "CIRE_2:OLG": {"id": "C6-HUB-SHOW-CIRE-OLG", "fr": "Des disques de cire ? Épais ? … Chez moi, ce matin, il y a un disque épais. Treize disques !", "en": "Wax discs? Thick? … At my place this morning there's a thick record. Thirteen records!", "clue": "OLGA_13"},
        "default": {"id": "C6-HUB-SHOW-DEF", "fr": "Hmm ? Je ne sais pas.", "en": "Hmm? I don't know."},
    },
}

CLUES = {
    "LIN_PART": ("🕗", "Lin Mei part du studio à huit heures. Elle entend le carillon : quatre fois, et huit BONG.", "Lin Mei leaves the studio at eight. She hears the chimes: four times, and eight BONGs.", "Lin Mei part", False),
    "LIN_REPETE": ("🎹", "Avant huit heures, Lin Mei et Vassiliev répètent au piano. Pas de machine, pas de disque.", "Before eight, Lin Mei and Vassiliev rehearse at the piano. No machine, no record.", "le piano", False),
    "LIN_VAS": ("👋", "Lin Mei : à huit heures moins le quart, Vassiliev dit « Bonsoir ! » et il sort du studio.", "Lin Mei: at a quarter to eight, Vassiliev says 'Good evening!' and goes out of the studio.", "« Bonsoir ! »", False),
    "VAS_PART": ("🗣️", "Vassiliev dit : « Je pars du studio à huit heures moins le quart. »", "Vassiliev says: 'I leave the studio at a quarter to eight.'", "Vassiliev part", True),
    "VAS_OLGA": ("☕", "Olga : Vassiliev arrive au café, avenue Joffre, à neuf heures moins le quart.", "Olga: Vassiliev arrives at the café, on Avenue Joffre, at a quarter to nine.", "chez Olga", True),
    "TRAM_15": ("🚋", "Ah-Fu : du quai à l'avenue Joffre, en tramway : quinze minutes. Toujours.", "Ah-Fu: from the quay to Avenue Joffre, by tram: fifteen minutes. Always.", "le tramway", False),
    "CLES": ("🔑", "L'armoire est fermée à clé. La clé de l'armoire : Bertin et Vassiliev.", "The cabinet is locked. The cabinet key: Bertin and Vassiliev.", "la clé", False),
    "PORTE_NUIT": ("🚪", "À dix heures du soir, Bertin ferme la grande porte. La clé de la grande porte : lui seul.", "At ten in the evening, Bertin locks the main door. The main door key: only he has it.", "la grande porte", False),
    "AHF_PORTE": ("📰", "Ah-Fu est en bas, à la grande porte, jusqu'à huit heures et quart.", "Ah-Fu is downstairs, at the main door, until a quarter past eight.", "Ah-Fu à la porte", False),
    "AHF_PAS_VAS": ("🚫", "La grande porte, c'est la seule porte. Ah-Fu ne voit pas Vassiliev partir.", "The main door is the only door. Ah-Fu doesn't see Vassiliev leave.", "une seule porte", True),
    "CIRE_2": ("🕯️", "Ce matin, dans l'armoire : deux disques sans musique. Hier soir : trois.", "This morning, in the cabinet: two discs without music. Last night: three.", "la cire", True),
    "DISQUE_VIOLON": ("🎻", "Le disque de la boîte : un violon joue « La Lune de Shanghai ». Et on entend le carillon !", "The disc in the box: a violin plays 'The Moon of Shanghai'. And you can hear the chimes!", "le disque de la boîte", True),
    "ETIQ_BERTIN": ("🏷️", "L'étiquette dit : « Musique : L. Bertin ».", "The label says: 'Music: L. Bertin'.", "l'étiquette", True),
    "CARTE_LOTUS": ("🪷", "Par terre : une carte des Disques Lotus. « Vendredi, dix heures. »", "On the floor: a Lotus Records card. 'Friday, ten o'clock.'", "la carte", True),
    "FENETRE": ("🪟", "La fenêtre du studio est ouverte. On entend le carillon de la Douane.", "The studio window is open. You can hear the Customs House chimes.", "la fenêtre", False),
    "VIOLON_VAS": ("🎻", "Lin Mei : ce violon, c'est Vassiliev. Personne ne joue comme lui.", "Lin Mei: that violin is Vassiliev. Nobody plays like him.", "le violon", False),
    "LIN_CARTE": ("👜", "Lin Mei a sa carte des Disques Lotus dans son sac.", "Lin Mei has her Lotus Records card in her bag.", "le sac", False),
    "VAS_NOM": ("✍️", "Vassiliev : dix chansons, et jamais son nom sur les disques.", "Vassiliev: ten songs, and never his name on the records.", "le nom", False),
    "OLGA_13": ("💿", "Chez Olga, ce matin : treize disques. Un disque épais, sans étiquette.", "At Olga's this morning: thirteen records. A thick record with no label.", "treize disques", False),
}


def ded(did, title, requires, items, **kw):
    d = {"id": did, "title": title, "requires": requires, "items": [
        {"id": f"{did}{chr(97 + i)}", "text": t, "opts": opts, "ans": ans, "hint": hint} for i, (t, opts, ans, hint) in enumerate(items)]}
    d.update(kw)
    return d


DEDUCTIONS = [
    ded("H1", "Le carillon", ["FENETRE", "DISQUE_VIOLON"], [
        ("La fenêtre du studio est ___ : on entend le carillon.", ["ouverte", "fermée"], "ouverte", "FENETRE"),
        ("Une fois, c'est ___.", ["et quart", "et demie", "moins le quart"], "et quart", "SOUVENIR:C6-S01"),
        ("Deux fois, c'est ___.", ["et quart", "et demie", "moins le quart"], "et demie", "SOUVENIR:C6-S02"),
        ("Trois fois, c'est ___.", ["et quart", "et demie", "moins le quart"], "moins le quart", "SOUVENIR:C6-S05"),
        ("Dans le disque de la boîte, le carillon sonne ___.", ["une fois", "deux fois", "trois fois"], "une fois", "DISQUE_VIOLON"),
    ]),
    ded("H2", "Le disque de la boîte", ["CIRE_2", "CLES", "DISQUE_VIOLON", "VIOLON_VAS"], [
        ("Hier soir, après « La Lune de Shanghai » : ___ disques sans musique.", ["trois", "cinq", "deux"], "trois", "SOUVENIR:C6-S04"),
        ("Ce matin, il y a ___ disques sans musique.", ["deux", "trois", "quatre"], "deux", "CIRE_2"),
        ("Alors, hier soir, quelqu'un fait ___.", ["un disque", "deux disques", "trois disques"], "un disque", "CIRE_2"),
        ("L'armoire n'est pas cassée. La clé de l'armoire : Bertin et ___.", ["Vassiliev", "Lin Mei", "Olga"], "Vassiliev", "CLES"),
        ("Dans le disque de la boîte, on entend ___.", ["un violon", "Lin Mei", "un piano"], "un violon", "DISQUE_VIOLON"),
        ("Ce violon, c'est ___.", ["Vassiliev", "Bertin", "Ah-Fu"], "Vassiliev", "VIOLON_VAS"),
    ]),
    ded("H3", "L'heure du disque", ["LIN_REPETE", "LIN_PART", "VAS_OLGA", "PORTE_NUIT", "DISQUE_VIOLON"], [
        ("Avant huit heures, Lin Mei et Vassiliev répètent. Pas de ___.", ["machine", "piano", "musique"], "machine", "LIN_REPETE"),
        ("Lin Mei part à ___.", ["huit heures", "sept heures", "huit heures et demie"], "huit heures", "LIN_PART"),
        ("Vassiliev arrive chez Olga à ___.", ["neuf heures moins le quart", "huit heures et demie", "huit heures moins le quart"], "neuf heures moins le quart", "VAS_OLGA"),
        ("À neuf heures et quart, Vassiliev est ___.", ["chez Olga", "au studio", "au Cercle"], "chez Olga", "SOUVENIR:C6-S06"),
        ("La nuit, après dix heures, la grande porte est ___.", ["fermée", "ouverte"], "fermée", "PORTE_NUIT"),
        ("Le disque de la boîte : le carillon sonne une fois. C'est à ___.", ["sept heures et quart", "huit heures et quart", "neuf heures et quart"], "huit heures et quart", "DISQUE_VIOLON"),
    ]),
    ded("H4", "Huit heures moins le quart", ["VAS_PART", "LIN_VAS", "AHF_PORTE", "AHF_PAS_VAS", "TRAM_15", "VAS_OLGA"], [
        ("Vassiliev dit : « Je pars à ___. »", ["huit heures moins le quart", "huit heures", "huit heures et quart"], "huit heures moins le quart", "VAS_PART"),
        ("Huit heures moins le quart, et quinze minutes de tramway : ___.", ["huit heures", "huit heures et demie", "neuf heures moins le quart"], "huit heures", "TRAM_15"),
        ("Mais Vassiliev arrive chez Olga à ___.", ["neuf heures moins le quart", "huit heures", "huit heures moins le quart"], "neuf heures moins le quart", "VAS_OLGA"),
        ("Ah-Fu est à la porte jusqu'à ___.", ["huit heures et quart", "sept heures", "huit heures moins le quart"], "huit heures et quart", "AHF_PORTE"),
        ("Pour sortir, il y a ___.", ["une porte", "deux portes", "trois portes"], "une porte", "AHF_PAS_VAS"),
        ("Ah-Fu ___ Vassiliev partir.", ["ne voit pas", "voit"], "ne voit pas", "AHF_PAS_VAS"),
        ("Alors, après « Bonsoir ! », Vassiliev reste ___.", ["en haut", "dans la rue", "chez Olga"], "en haut", "LIN_VAS"),
    ]),
    ded("H5", "Pourquoi ?", ["ETIQ_BERTIN", "VAS_NOM", "CARTE_LOTUS", "LIN_CARTE"], [
        ("Sur l'étiquette, la musique est de ___.", ["Bertin", "Vassiliev", "Olga"], "Bertin", "ETIQ_BERTIN"),
        ("Mais le compositeur, c'est ___.", ["Vassiliev", "Bertin", "Olga"], "Vassiliev", "SOUVENIR:C6-S03"),
        ("Vassiliev : dix chansons, et ___ son nom sur les disques.", ["jamais", "toujours"], "jamais", "VAS_NOM"),
        ("La carte par terre : Disques Lotus, vendredi, à ___.", ["dix heures", "huit heures", "midi"], "dix heures", "CARTE_LOTUS"),
        ("Lin Mei a sa carte dans ___.", ["son sac", "la boîte", "l'armoire"], "son sac", "LIN_CARTE"),
    ]),
    ded("H6", "Le café d'Olga", ["OLGA_13", "VAS_OLGA"], [
        ("Jeudi, à quatre heures, Olga a ___ disques.", ["douze", "treize", "dix"], "douze", "SOUVENIR:C6-S03"),
        ("Jeudi, à neuf heures moins le quart, ___ arrive au café.", ["Vassiliev", "Lin Mei", "Bertin"], "Vassiliev", "VAS_OLGA"),
        ("Jeudi soir, à dix heures moins le quart, Olga a ___ disques.", ["treize", "douze", "onze"], "treize", "SOUVENIR:C6-S06"),
        ("Le disque numéro treize est épais. Comme un disque de ___.", ["cire", "papier", "verre"], "cire", "OLGA_13"),
    ]),
    ded("H7", "La montre de l'inspecteur", [], [
        ("Sur le quai, le carillon sonne une fois : il est trois heures ___.", ["et quart", "et demie", "moins le quart"], "et quart", "SOUVENIR:C6-S01"),
        ("La montre de l'inspecteur dit : trois heures ___.", ["cinq", "dix", "vingt"], "cinq", "SOUVENIR:C6-S01"),
        ("La montre a ___ minutes de retard.", ["dix", "cinq", "quinze"], "dix", "SOUVENIR:C6-S01"),
    ], bonus=True),
]

REUNION = {
    "requires": ["H1", "H2", "H3", "H4", "H5", "H6"],
    "intro": {"id": "C6-REU-ISI-01", "who": "ISI", "fr": "Mesdames, messieurs… Il est dix heures moins le quart. Écoutez bien.", "en": "Ladies and gentlemen… It's a quarter to ten. Listen carefully."},
    "qWho": {"id": "C6-REU-Q01", "who": "ISI", "fr": "Hier soir, qui prend le disque de Lin Mei ?", "en": "Last night, who takes Lin Mei's record?", "opts": ["BER", "LIN", "VAS", "OLG", "AHF"], "ans": "VAS"},
    "qWhere": {"id": "C6-REU-Q02", "who": "ISI", "fr": "Et maintenant, le disque de Lin Mei… il est où ?", "en": "And now, Lin Mei's record… where is it?",
               "opts": [o("chez Olga, avec les disques russes", "🫖"), o("chez les Disques Lotus", "🪷"), o("dans l'armoire du studio", "🗄️")], "ans": 0},
    "qMore": [{"id": "C6-REU-Q04", "who": "ISI", "fr": "Et le disque de la boîte : Vassiliev fait ce disque à quelle heure ?", "en": "And the disc in the box: at what time does Vassiliev make it?",
               "opts": [o("à sept heures et quart", "🕰️"), o("à huit heures et quart", "🕰️"), o("à neuf heures et quart", "🕰️")], "ans": 1}],
    "wrong": {"id": "C6-REU-ISI-W", "who": "ISI", "fr": "Hmm… non. Regardez le carnet.", "en": "Hmm… no. Look at the notebook."},
}

# ======================================================================== FINALE
FINALE.append(scene("C6-S08", "La solution", "9h45", "Il est dix heures moins le quart.",
                    {"place": "studio6", "light": "matin", "who": HUB_WHO, "waxes": 2, "box": True}, music="reunion6"))
L(1, "ISI", "Hier soir, à six heures et demie, Lin Mei chante. Le disque est parfait. Il va dans la boîte.", "Last night at half past six, Lin Mei sings. The record is perfect. It goes into the box.")
L(2, "ISI", "Cinq disques sans musique. Deux prises. Il reste trois disques.", "Five discs without music. Two takes. Three discs are left.")
L(3, "ISI", "Ce matin : deux disques. Alors, la nuit, quelqu'un fait un disque. Ici.", "This morning: two discs. So in the night, someone makes a record. Here.")
L(4, "ISI", "Un disque avec un violon. Et un violon comme ça, à Shanghai… c'est Vassiliev.", "A record with a violin. And a violin like that, in Shanghai… is Vassiliev.")
L(1, "VAS", "Un violon, c'est un violon.", "A violin is a violin.", "Cold.")
L(5, "ISI", "Mais ce disque dit l'heure. Le carillon ! Écoutez !", "But this record tells the time. The chimes! Listen!", "Lowers the needle onto the disc from the box.")
S(carillon=[1, 0, 7.1])  # the chime falls about 7 s into the recording (tools/sfx6.py disque_violon chime_at)
SFX("disque-violon")
L(1, "AHF", "Une fois ! Et quart !", "Once! Quarter past!")
S(carillon=None)
L(6, "ISI", "Et quart… Mais quelle heure ?", "Quarter past… But which hour?")
L(7, "ISI", "Avant huit heures, Lin Mei est là. Pas de machine. Pas de disque.", "Before eight, Lin Mei is here. No machine. No record.")
L(1, "LIN", "Nous répétons au piano. C'est tout.", "We rehearse at the piano. That's all.")
L(8, "ISI", "À huit heures, Lin Mei part. Ah-Fu compte les BONG.", "At eight, Lin Mei leaves. Ah-Fu counts the BONGs.")
L(9, "ISI", "Et à neuf heures moins le quart, Vassiliev arrive chez Olga.", "And at a quarter to nine, Vassiliev arrives at Olga's.")
L(1, "OLG", "Neuf heures moins le quart. Ma pendule ne ment pas.", "A quarter to nine. My clock doesn't lie.", "Sadly.")
L(17, "ISI", "Sept heures et quart ? Non : Lin Mei est là. Neuf heures et quart ? Non : Vassiliev est chez Olga.", "A quarter past seven? No: Lin Mei is here. A quarter past nine? No: Vassiliev is at Olga's.")
L(10, "ISI", "Alors, le carillon sonne une fois… à huit heures et quart !", "So the chimes ring once… at a quarter past eight!")
L(11, "ISI", "Monsieur Vassiliev, vous dites : je pars à huit heures moins le quart.", "Mr Vassiliev, you say: I leave at a quarter to eight.")
L(12, "ISI", "Mais Ah-Fu est en bas, à la grande porte. C'est la seule porte. Et Ah-Fu ne vous voit pas.", "But Ah-Fu is downstairs, at the main door. It's the only door. And Ah-Fu doesn't see you.")
L(2, "AHF", "Après sept heures, je vois seulement Mademoiselle Lin Mei !", "After seven, I only see Miss Lin Mei!")
L(13, "ISI", "Vous dites « Bonsoir ! » à Lin Mei… et vous restez en haut. Pas dans la rue.", "You say 'Good evening!' to Lin Mei… and you stay upstairs. Not in the street.")
L(14, "ISI", "À huit heures et quart, vous faites un disque de violon. Pour la boîte.", "At a quarter past eight, you make a violin record. For the box.")
L(15, "ISI", "Et le disque de Lin Mei… dans votre carton. Chez Olga. Avec les disques russes.", "And Lin Mei's record… in your portfolio. To Olga's. With the Russian records.")
L(18, "ISI", "Et la carte de Lotus, par terre… c'est votre carte, monsieur Vassiliev.", "And the Lotus card on the floor… it's your card, Mr Vassiliev.")
L(2, "OLG", "Chez moi ? Le disque épais ! Treize disques !", "At my place? The thick record! Thirteen records!")
L(16, "ISI", "Où cacher un disque ? Avec les disques !", "Where do you hide a record? With the records!", "Very pleased with himself.")
L(2, "VAS", "… Oui. C'est moi.", "… Yes. It's me.", "A long silence. Very quietly.")
L(3, "VAS", "Dix chansons. Dix ! Et sur les disques, jamais mon nom. Toujours « Bertin ».", "Ten songs. Ten! And on the records, never my name. Always 'Bertin'.")
L(4, "VAS", "Monsieur Chen, des Disques Lotus, dit : « Chez nous, votre nom. » Mais il ne sait pas : ce disque est volé.", "Mr Chen, of Lotus Records, says: 'With us, your name.' But he doesn't know: this record is stolen.")
L(5, "VAS", "Le disque de la boîte… c'est ma signature. C'est ma musique.", "The disc in the box… is my signature. It's my music.")
L(1, "BER", "Voleur ! Brigadier, arrêtez-le !", "Thief! Sergeant, arrest him!", "Purple.")
L(6, "VAS", "Pardon, Lin Mei.", "Forgive me, Lin Mei.", "He grabs his violin case and runs out of the door.")
S(who=["ISI", "NGU", "BER", "LIN", "OLG", "AHF"])
L(1, "NGU", "Il part ! Chez Olga ! Vite !", "He's leaving! To Olga's! Quick!")

FINALE.append(scene("C6-S09", "La frontière", "10h00", "Il est dix heures.",
                    {"place": "avenue6", "who": ["ISI", "NGU", "AHF"]}, music="poursuite6"))
SFX("tram", wait=False, vol=0.5)
L(1, "AHF", "Le tramway ! Ding ding ! Vite, monsieur !", "The tram! Ding ding! Quick, sir!")
S(who=["ISI", "NGU", "AHF", "VAS"], pose={"VAS": "disque"}, vasFar=True)
L(1, "NGU", "Là ! Vassiliev ! Avec le disque !", "There! Vassiliev! With the record!", "Across the avenue, a tall figure in a worn coat clutches a thick record in a plain cardboard sleeve.")
S(pose={"VAS": "disque", "NGU": "stop"})
L(2, "NGU", "Il traverse l'avenue Édouard-VII… Je ne peux pas. Là-bas, ce n'est pas ma police.", "He's crossing Avenue Édouard-VII… I can't. Over there, it isn't my police.",
  "Stops dead at the kerb, furious.", "Là-bas : pas ma police. Je ne peux pas.")
L(1, "ISI", "Vous, non. Mais moi… ici, je ne suis pas policier. Je suis… un touriste !", "You can't. But me… here, I'm not a policeman. I'm… a tourist!",
  "Raises his umbrella like a flag and crosses the tram lines with long strides.")
S(carillon=C(4, 10))
SFX("carillon-h10")
L(2, "AHF", "Quatre fois… et dix BONG ! Dix heures !", "Four times… and ten BONGs! Ten o'clock!")
S(carillon=None, vasFar=False)
L(2, "ISI", "Dix heures, monsieur Vassiliev. Monsieur Chen attend. Vous allez chez lui ?", "Ten o'clock, Mr Vassiliev. Mr Chen is waiting. Are you going to him?", "Gently, standing beside him on the far side.")
L(1, "VAS", "Je… je ne sais pas.", "I… I don't know.")
L(3, "ISI", "Votre nom… sur un disque volé ? C'est ça que vous voulez ?", "Your name… on a stolen record? Is that what you want?")
L(2, "VAS", "Non.", "No.", "Looks at the box in his hands for a long time.")
S(who=["ISI", "NGU", "AHF", "VAS", "LIN", "BER"])
L(1, "LIN", "Vassiliev ! Votre musique est belle. Ne volez pas : signez !", "Vassiliev! Your music is beautiful. Don't steal: sign!", "Out of breath, arriving with Bertin.")
L(4, "ISI", "Monsieur Bertin… une nouvelle étiquette, peut-être ?", "Mr Bertin… a new label, perhaps?")
L(1, "BER", "Une nouvelle étiquette ? … Bon. Bon ! « Musique : V. Vassiliev ».", "A new label? … All right. All right! 'Music: V. Vassiliev'.", "Grumbling, then, to his own surprise, sincere.")
L(3, "VAS", "Merci.", "Thank you.", "He walks back across the avenue and gives the record to Lin Mei.")
S(pose={"VAS": "standing"})
L(3, "NGU", "Monsieur Vassiliev, le disque est là. Mais demain : au bureau de police. Et des excuses.", "Mr Vassiliev, the record is here. But tomorrow: the police station. And apologies.", "Firm, but not unkind.")
L(4, "VAS", "Oui, brigadier.", "Yes, sergeant.")
L(5, "ISI", "Et maintenant… vite, à l'usine !", "And now… quick, to the factory!")

FINALE.append(scene("C6-S10", "Une semaine après", "20h00", "Il est huit heures du soir.",
                    {"place": "cafe6", "light": "soir", "who": ["ISI", "NGU", "OLG", "LIN", "VAS", "BER", "AHF"], "records": 12, "label": "vassiliev"}, music="fin6"))
L(1, "OLG", "Silence ! Le disque !", "Silence! The record!", "Winds the café gramophone with great ceremony.")
L(1, "LIN", "« Musique : V. Vassiliev. » Enfin !", "'Music: V. Vassiliev.' At last!", "Reads the label aloud, beaming.")
L(1, "VAS", "Mon nom… sur un disque.", "My name… on a record.", "Holds the record up to the light. His eyes shine.")
S(label=None, place="fin6")
L(1, "BER", "Mille disques ! Toute la Concession danse !", "A thousand records! The whole Concession is dancing!")
L(1, "AHF", "Et moi, je vends le disque avec le journal !", "And I sell the record with the newspaper!")
L(1, "NGU", "Alors, monsieur Ménard… Shanghai, c'est le mystère ?", "So, Mr Ménard… is Shanghai mystery?")
L(1, "ISI", "Non, Nguyen. Shanghai, c'est un tramway, une chanson… et une horloge.", "No, Nguyen. Shanghai is a tram, a song… and a clock.")
L(2, "OLG", "Et maintenant… on danse ! Inspecteur, venez !", "And now… we dance! Inspector, come!", "Grabs Isidore by both hands.")
L(2, "ISI", "Moi ? Danser ? Oh là là…", "Me? Dance? Oh dear…", "He dances. Badly. Happily.")


def main():
    if OUT.exists() and "--force" not in sys.argv:
        sys.exit(f"{OUT.relative_to(ROOT)} exists: it is the source of truth now. Edit it directly (or pass --force to overwrite).")
    case4 = json.loads((ROOT / "script/case4.json").read_text(encoding="utf-8"))
    chars = {"ISI": case4["characters"]["ISI"]}
    chars.update({
        "NGU": {"name": "Brigadier Nguyen", "role": "le policier", "tap": "C'est le brigadier Nguyen. Il est policier. Et c'est mon ancien élève !", "tapEn": "That's Sergeant Nguyen. He's a policeman. And he's my former pupil!", "emoji": "👮", "color": "#2f4f7a", "voice": {"pitch": 1.0, "rate": 0.95, "gender": "m"}},
        "AHF": {"name": "Ah-Fu", "role": "le vendeur de journaux", "tap": "C'est Ah-Fu. Il a dix ans. Il vend le journal.", "tapEn": "That's Ah-Fu. He's ten. He sells the newspaper.", "emoji": "📰", "color": "#c8642a", "voice": {"pitch": 1.7, "rate": 1.05, "gender": "m"}},
        "LIN": {"name": "Lin Mei", "role": "la chanteuse", "tap": "C'est Lin Mei. Elle chante. C'est une vedette !", "tapEn": "That's Lin Mei. She sings. She's a star!", "emoji": "🎤", "color": "#a8283e", "voice": {"pitch": 1.2, "rate": 0.95, "gender": "f"}},
        "VAS": {"name": "Vassiliev", "role": "le violoniste", "tap": "C'est Vassiliev. Il joue du violon. Il est russe.", "tapEn": "That's Vassiliev. He plays the violin. He's Russian.", "emoji": "🎻", "color": "#4a3a5a", "voice": {"pitch": 0.85, "rate": 0.9, "gender": "m"}},
        "BER": {"name": "Monsieur Bertin", "role": "le directeur", "tap": "C'est Monsieur Bertin. Le directeur des Disques Étoile.", "tapEn": "That's Mr Bertin. The director of Étoile Records.", "emoji": "💼", "color": "#7a5a2a", "voice": {"pitch": 0.8, "rate": 0.95, "gender": "m"}},
        "OLG": {"name": "Madame Olga", "role": "la patronne du café", "tap": "C'est Madame Olga. Elle est russe. Son café est le café des musiciens.", "tapEn": "That's Madame Olga. She's Russian. Her café is the musicians' café.", "emoji": "🫖", "color": "#8a2a3a", "voice": {"pitch": 1.0, "rate": 0.95, "gender": "f"}},
    })
    W = lambda fr, en, e: {"fr": fr, "en": en, "emoji": e}
    words = {
        "horloge": W("l'horloge", "the clock", "🕰️"), "carillon": W("le carillon", "the chimes", "🔔"), "douane": W("la Douane", "the Customs House", "🏛️"),
        "quai": W("le quai", "the quay", "⚓"), "fleuve": W("le fleuve", "the river", "🌊"), "bateau": W("le bateau", "the boat", "🚢"),
        "brouillard": W("le brouillard", "the fog", "🌫️"), "journal": W("le journal", "the newspaper", "📰"), "montre": W("la montre", "the watch", "⌚"),
        "tramway": W("le tramway", "the tram", "🚋"), "avenue": W("l'avenue", "the avenue", "🛣️"), "arbre": W("l'arbre", "the tree", "🌳"),
        "frontiere": W("la frontière", "the border", "🚧"), "police": W("la police", "the police", "👮"), "cafe": W("le café", "the café", "☕"),
        "the": W("le thé", "the tea", "🍵"), "samovar": W("le samovar", "the samovar (Russian tea urn)", "🫖"), "gateau": W("le gâteau", "the cake", "🍰"),
        "disque": W("le disque", "the record", "💿"), "pendule": W("la pendule", "the (wall) clock", "⏰"), "violon": W("le violon", "the violin", "🎻"),
        "etui": W("l'étui", "the (violin) case", "🧳"), "studio": W("le studio", "the studio", "🎚️"), "machine": W("la machine", "the (recording) machine", "⚙️"),
        "cire": W("la cire", "the wax", "🕯️"), "armoire": W("l'armoire", "the cabinet", "🗄️"), "boite": W("la boîte", "the box", "📦"),
        "etiquette": W("l'étiquette", "the (record) label", "🏷️"), "piano": W("le piano", "the piano", "🎹"), "micro": W("le micro", "the microphone", "🎙️"),
        "fenetre": W("la fenêtre", "the window", "🪟"), "lampe": W("la lampe", "the lamp", "💡"), "carte": W("la carte", "the (business) card", "🪪"),
        "sac": W("le sac", "the bag", "👜"), "porte": W("la porte", "the door", "🚪"), "cle": W("la clé", "the key", "🔑"),
        "gramophone": W("le gramophone", "the gramophone", "📯"), "chanson": W("la chanson", "the song", "🎵"), "lune": W("la lune", "the moon", "🌙"),
    }
    times = {"15h00": "Il est trois heures.", "15h15": "Il est trois heures et quart.", "15h20": "Il est trois heures vingt.", "15h30": "Il est trois heures et demie.", "16h00": "Il est quatre heures.",
             "18h00": "Il est six heures.", "18h15": "Il est six heures et quart.", "18h30": "Il est six heures et demie.", "18h40": "Il est sept heures moins vingt.", "18h45": "Il est sept heures moins le quart.",
             "19h00": "Il est sept heures.", "20h45": "Il est neuf heures moins le quart.", "21h45": "Il est dix heures moins le quart.", "8h00": "Il est huit heures.",
             "8h30": "Il est huit heures et demie.", "9h45": "Il est dix heures moins le quart.", "10h00": "Il est dix heures.", "20h00": "Il est huit heures."}
    case = {
        "meta": {"series": "Les Enquêtes de l'inspecteur Ménard", "case": 6, "title": "Le Disque de Shanghai", "level": "A1",
                 "setting": "Shanghai, la Concession française, janvier 1935. Il fait froid. Il y a du brouillard sur le fleuve.",
                 "version": "0.1", "saveKey": "disque-de-shanghai-save-v1", "timeIdPrefix": "C6-",
                 "motto": "Une fois : et quart. Deux fois : et demie. Trois fois : moins le quart.",
                 "notes": "Source of truth for case 6 (edit this file directly; drafted once by tools/make_case6.py). Every explicit line ID starts with C6-. Deduction items are H1a…, so their engine IDs (DED-H1a) are unique. Clock times are spoken the everyday way (trois heures et quart), so their audio IDs carry the case prefix (TIME-C6-15h15, meta.timeIdPrefix). The chimes are engine-drawn (render key carillon = [phrases, hour strokes]) and synthesized (tools/sfx6.py). Design notes with the solution: script/ideas/disque-de-shanghai.md."},
        "characters": chars,
        "words": words,
        "placeCues": {"quai6": {"music": "quai6"}, "avenue6": {"music": "tram6"}, "cafe6": {"music": "cafe6"}, "studio6": {"music": "studio6"}, "fin6": {"music": "fin6"}},
        "music": {"title": "titre6", "hub": "enquete6", "hubAmb": None, "reunion": "reunion6", "end": "fin6"},
        "scenes": SCENES,
        "investigation": INVESTIGATION,
        "clues": {k: {"icon": i, "fr": fr, "en": en, "showable": sh, "label": lab} for k, (i, fr, en, lab, sh) in CLUES.items()},
        "deductions": DEDUCTIONS,
        "reunion": REUNION,
        "finale": FINALE,
        "ui": case4["ui"],
        "bonus": {"id": "H7", "done": "★ Bonus : La montre de l'inspecteur ✔", "todo": "★ Bonus : La montre de l'inspecteur ? (Carnet → Déductions)"},
        "times": times,
    }
    OUT.write_text(json.dumps(case, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(1 for s in SCENES + FINALE for st in s["steps"] if st["t"] in ("line", "q", "look"))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(SCENES)} scenes, {len(FINALE)} finale scenes, {n} story steps, {len(CLUES)} clues, {len(DEDUCTIONS)} deduction sets")


if __name__ == "__main__":
    main()

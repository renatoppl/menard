#!/usr/bin/env python3
"""One-off generator for the first draft of script/case4.json (Les Treize Desserts).

The JSON it writes is the source of truth from then on: edit script/case4.json directly and do not re-run this
(it would overwrite those edits). Kept for the record of how the draft was assembled.
    python3 tools/make_case4.py --force
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "script/case4.json"

SC = []      # scenes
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


def LOOK(n=1):
    cur["steps"].append({"t": "look", "id": f"{cur['id']}-LOOK" + ("" if n == 1 else str(n)), "fr": "Regardez bien !", "en": "Look carefully!"})


def Q(n, fr, en, opts, ans, wfr, wen, who="ISI"):
    cur["steps"].append({"t": "q", "id": f"{cur['id']}-Q{n:02d}", "who": who, "fr": fr, "en": en, "opts": opts, "ans": ans,
                         "wrong": {"id": f"{cur['id']}-{who}-W{n:02d}", "fr": wfr, "en": wen}})


def o(fr, icon): return {"fr": fr, "icon": icon}
def w(who): return {"who": who}


HUB_WHO = ["PEP", "CLA", "GTN", "MIR", "TIT", "TOT", "ISI"]
TREE_FULL = {"baubles": 12, "candles": 12, "star": True}

# ---------------------------------------------------------------- S01
scene("C4-S01", "La gare d'Aubagne", "15h00", "Il est quinze heures.",
      {"place": "gare_aubagne", "who": ["ISI"], "sign": "AUBAGNE", "wind": True})
SC.append(cur)
L(1, "ISI", "Bonjour ! C'est moi, l'inspecteur Ménard.", "Hello! It's me, Inspector Ménard.", "Tips his bowler hat, and immediately has to hold it on: a gust of wind.")
L(2, "ISI", "Je suis en Provence. À Aubagne. Et c'est Noël !", "I'm in Provence. In Aubagne. And it's Christmas!", "Arms wide.", "La Provence… Aubagne… Noël !")
L(3, "ISI", "Et regardez : le soleil ! Il ne pleut pas ! Incroyable !", "And look: the sun! It's not raining! Incredible!", "Looks up at the hard blue sky, amazed.")
S(who=["ISI", "TOT"], pose={"TOT": "winter"})
L(1, "TOT", "Inspecteur ! Votre chapeau !", "Inspector! Your hat!", "A huge gust: the bowler takes off. Toto jumps and catches it.")
L(4, "ISI", "Oh là là ! Quel vent ! Merci, Toto.", "Oh my! What a wind! Thank you, Toto.", "Jams the hat back on with both hands.")
L(2, "TOT", "C'est le mistral ! Maman dit : en Provence, il y a le mistral.", "It's the mistral! Mum says: in Provence there's the mistral.")
Q(1, "Il pleut ? Ou il y a du vent ?", "Is it raining? Or is it windy?", [o("Il pleut.", "🌧️"), o("Il y a du vent.", "🌬️")], 1,
  "Non… Regardez : le soleil. Et le vent !", "No… Look: the sun. And the wind!")
L(5, "ISI", "Toto va chez son grand-père. Pour Noël.", "Toto is going to his grandfather's. For Christmas.", "To the player, confidentially.")
L(3, "TOT", "Mon grand-père… Pépé. Je ne connais pas Pépé.", "My grandfather… Pépé. I don't know Pépé.", "Suddenly shy.")
L(6, "ISI", "Moi, je suis professeur. Et aujourd'hui… je suis le taxi de Toto !", "Me, I'm a teacher. And today… I'm Toto's taxi!", "Very pleased with his joke.")
S(who=["ISI", "TOT", "TIT"], pose={"TOT": "winter", "TIT": "lamb"})
L(1, "TIT", "Bonjour ! Je suis Titin. Le berger. Et voilà mon agneau !", "Hello! I'm Titin. The shepherd. And here's my lamb!", "Warm, rough, slow. The lamb bleats.")
L(4, "TOT", "Un agneau ! Bonjour, l'agneau !", "A lamb! Hello, lamb!")
L(2, "TIT", "Ce soir, l'agneau va à la messe de minuit. Pour le petit Jésus.", "Tonight the lamb is going to midnight mass. For the baby Jesus.", None, "Ce soir… l'agneau… la messe… le petit Jésus.")
L(3, "TIT", "Et vous, Toto ? Peuchère ! Pépé vous attend !", "And you, Toto? Goodness! Pépé is waiting for you!")
L(7, "ISI", "Le mas, c'est loin ?", "Is the farmhouse far?")
L(4, "TIT", "Le mas, c'est la maison de Pépé. Par la route : quinze minutes.", "The mas is Pépé's house. By the road: fifteen minutes.", "Points along the white road.")
L(5, "TOT", "Et ce petit chemin ?", "And this little path?", "Points to a narrow path between the olive trees.")
L(5, "TIT", "Le chemin des oliviers ? Plus court : dix minutes.", "The olive-grove path? Shorter: ten minutes.")
Q(2, "Le chemin des oliviers : dix minutes ou quinze minutes ?", "The olive-grove path: ten minutes or fifteen minutes?", [o("dix minutes", "🫒"), o("quinze minutes", "🛣️")], 0,
  "Non… Titin dit : plus court. Dix minutes.", "No… Titin says: shorter. Ten minutes.")
L(6, "TIT", "Mais avec l'agneau… la route ! En route !", "But with the lamb… the road! Let's go!")

# ---------------------------------------------------------------- S02
scene("C4-S02", "Le mas", "16h00", "Il est seize heures.",
      {"place": "mas", "light": "jour", "who": ["PEP", "TOT", "ISI"], "pose": {"TOT": "standing"}, "baubles": 0})
SC.append(cur)
L(1, "PEP", "Toto ? Mon petit Toto !", "Toto? My little Toto!", "Pépé gets up from his armchair, slowly. A silence. Then he opens his arms.")
L(1, "TOT", "…Pépé ?", "…Pépé?", "Shy, then he runs to him.")
L(2, "PEP", "Neuf ans… Neuf ans, je ne parle pas à ta maman. Et maintenant… tu es là.", "Nine years… For nine years I haven't spoken to your mum. And now… you're here.", "Gruff, moved, hiding it.", "Ta maman et moi… fâchés. Neuf ans. Mais toi, tu es là !")
L(3, "PEP", "Regarde ! Pour toi. Un sapin ! Comme dans le Nord !", "Look! For you. A Christmas tree! Like in the North!", "Points at the huge bare tree that reaches the beams.")
L(2, "TOT", "Il est grand ! Très grand !", "It's big! Very big!")
Q(1, "Le sapin est grand ou petit ?", "Is the tree big or small?", [o("grand", "🌲"), o("petit", "🌱")], 0,
  "Petit ? Regardez ! Il touche le plafond !", "Small? Look! It touches the ceiling!")
S(who=["PEP", "CLA", "TOT", "ISI"])
L(1, "CLA", "Un sapin… En Provence, c'est la crèche. Pas le sapin.", "A Christmas tree… In Provence it's the crib. Not the tree.", "Disapproving, but she smiles at Toto.")
L(4, "PEP", "C'est pour Toto ! Zou !", "It's for Toto! Come on!", "Taps his cane on the floor. End of discussion.")
L(5, "PEP", "Voilà ma famille. Clarisse, ma fille. Elle fait tout ici.", "Here's my family. Clarisse, my daughter. She does everything here.")
L(2, "CLA", "Bonjour, monsieur l'inspecteur. Bonjour, Toto.", "Hello, inspector. Hello, Toto.", "Precise, polite.")
S(who=["PEP", "CLA", "GTN", "MIR", "TOT", "ISI"])
L(1, "GTN", "Et moi, c'est Gaston ! Le fils. De Marseille ! Vous aimez le nougat ?", "And I'm Gaston! The son. From Marseille! Do you like nougat?", "Mouth full, offering a piece.")
L(1, "MIR", "Bonjour… Je suis Mireille. La fille de Gaston.", "Hello… I'm Mireille. Gaston's daughter.", "Shy.")
L(6, "PEP", "Et ça, c'est mon coffre. Et voilà ma clé.", "And that's my strongbox. And here's my key.", "Taps the small iron key on a red ribbon round his neck, then the strongbox at the foot of the tree.")
L(7, "PEP", "Ma clé est toujours sur moi. Toujours !", "My key is always on me. Always!")
L(1, "ISI", "Toujours ? La nuit aussi ?", "Always? At night too?", "One eyebrow up.")
L(8, "PEP", "La nuit aussi ! Dans le coffre, il y a mes papiers. Mon testament.", "At night too! In the strongbox there are my papers. My will.")
L(2, "ISI", "Un testament… C'est un papier. Après Pépé, le mas est à… qui ?", "A will… It's a paper. After Pépé, the mas belongs to… whom?", "Teacher's voice, to the player.")
Q(2, "Où est la clé de Pépé ?", "Where is Pépé's key?", [o("sur Pépé", "🧓"), o("sur la table", "🍽️"), o("dans le coffre", "🧰")], 0,
  "Non… Regardez : le ruban rouge. Sur Pépé !", "No… Look: the red ribbon. On Pépé!")

# ---------------------------------------------------------------- S03
scene("C4-S03", "Le sapin", "17h00", "Il est dix-sept heures.",
      {"place": "mas", "light": "jour", "who": ["TOT", "ISI"], "pose": {"TOT": "standing"}, "baubles": 0})
SC.append(cur)
L(1, "ISI", "Toto, on décore le sapin ! Voilà les boules dorées.", "Toto, let's decorate the tree! Here are the gold baubles.", "Opens a box of gold glass baubles on red ribbons.")
S(baubles=3)
L(2, "ISI", "Comptons. Une, deux, trois…", "Let's count. One, two, three…")
S(baubles=7)
L(1, "TOT", "…quatre, cinq, six, sept…", "…four, five, six, seven…", "Hangs each one as he counts.")
S(baubles=12)
L(2, "TOT", "…huit, neuf, dix, onze, douze ! Douze boules !", "…eight, nine, ten, eleven, twelve! Twelve baubles!")
L(3, "ISI", "Douze boules dorées. Très bien.", "Twelve gold baubles. Very good.")
Q(1, "Combien de boules dorées ?", "How many gold baubles?", [o("dix", "🔟"), o("douze", "🎄"), o("treize", "✨")], 1,
  "Non… Comptez encore : une, deux, trois…", "No… Count again: one, two, three…")
S(candles=12)
L(4, "ISI", "Et douze bougies.", "And twelve candles.", "Clips small white wax candles onto the branches.")
L(5, "ISI", "Et l'étoile… en haut !", "And the star… on top!", "Everyone would need a ladder. Isidore simply reaches up and sets the star on the very top.")
S(star=True)
L(3, "TOT", "Inspecteur ! Vous êtes grand comme le sapin !", "Inspector! You're as tall as the tree!", "Delighted.")
L(6, "ISI", "Grand comme le sapin… Merci, Toto.", "As tall as the tree… Thank you, Toto.", "Dry.")
S(who=["CLA", "TOT", "ISI"])
L(1, "CLA", "Toto. Un jeu. Ferme les yeux.", "Toto. A game. Close your eyes.", "She unhooks the little gold thimble from her belt. Light, playful.")
L(4, "TOT", "Ils sont fermés !", "They're closed!", "Hands over his eyes.")
S(thimble=True)
L(2, "CLA", "Où est mon dé ? Cherche !", "Where's my thimble? Look for it!", "She has hung it among the baubles.")
LOOK()
L(5, "TOT", "Là ! Dans le sapin ! Comme une boule !", "There! In the tree! Like a bauble!", "Triumphant.")
S(thimble=False)
L(3, "CLA", "Bravo, Toto !", "Well done, Toto!", "Back to business at once.")
L(4, "CLA", "Les bougies : on les allume ce soir. Pas avant !", "The candles: we light them tonight. Not before!")
S(who=["TOT", "ISI"])
L(6, "TOT", "Je dessine le sapin. Pour maman !", "I'm drawing the tree. For mum!", "Crayons out, tongue between his teeth.")
L(7, "ISI", "Un très beau dessin. Avec douze boules.", "A very nice drawing. With twelve baubles.")

# ---------------------------------------------------------------- S04
scene("C4-S04", "L'atelier de Pépé", "17h30", "Il est dix-sept heures trente.",
      {"place": "atelier4", "who": ["PEP", "TOT", "ISI"], "pose": {"TOT": "standing"}})
SC.append(cur)
L(1, "PEP", "Mon atelier. Ici, je fais les santons.", "My workshop. Here I make the santons.", "Proud, gentle.")
L(1, "ISI", "Les santons… Ce sont les petits personnages de la crèche.", "Santons… They're the little figures of the Christmas crib.", "To the player.")
L(1, "TOT", "Un berger ! Un boulanger ! Un mouton !", "A shepherd! A baker! A sheep!", "Running along the shelves.")
LOOK()
L(2, "TOT", "Et là ? Sous le drap ?", "And there? Under the cloth?", "Points at a tall figure hidden under a white cloth on a high shelf.")
L(2, "PEP", "Ça ? Secret ! C'est pour demain.", "That? Secret! It's for tomorrow.", "A wink.")
L(3, "TOT", "Oh ! Regardez ce santon ! Il est très beau !", "Oh! Look at this santon! It's very beautiful!", "He has found a small figure hidden behind a lump of clay.")
L(3, "PEP", "Ce santon… ce n'est pas moi. Qui fait ce santon ?", "This santon… it isn't mine. Who makes this santon?", "Turns it in his fingers, astonished.")
S(who=["PEP", "MIR", "TOT", "ISI"])
L(1, "MIR", "…C'est moi, Pépé.", "…It's me, Pépé.", "Blushing.")
L(4, "PEP", "Toi, Mireille ? Tu fais des santons ?", "You, Mireille? You make santons?")
L(2, "MIR", "Oui. La nuit. En secret.", "Yes. At night. In secret.")
L(5, "PEP", "Il est beau. Très beau. Tu es une santonnière, Mireille !", "It's beautiful. Very beautiful. You're a santon-maker, Mireille!", "Moved, tears in his eyes.")
Q(1, "Qui fait ce santon ?", "Who makes this santon?", [w("MIR"), w("PEP"), w("TOT")], 0,
  "Non… Écoutez : « C'est moi, Pépé. »", "No… Listen: 'It's me, Pépé.'")
S(who=["PEP", "MIR", "CLA", "GTN", "TOT", "ISI"])
L(1, "CLA", "Bravo, Mireille.", "Well done, Mireille.", "She claps, like everyone.")
L(1, "GTN", "Pépé ! Une lettre de Marseille. Un monsieur veut acheter le mas. Dix mille francs !", "Pépé! A letter from Marseille. A gentleman wants to buy the mas. Ten thousand francs!", "Waving a letter.")
L(6, "PEP", "Vendre le mas ? Jamais !", "Sell the mas? Never!", "Thundering.")
L(2, "GTN", "Bon, bon… Et ta clé, Pépé… tu dors avec ?", "All right, all right… And your key, Pépé… do you sleep with it?", "Joking. But his eyes stay on the key.")
L(7, "PEP", "Oui ! Je dors avec !", "Yes! I sleep with it!")

# ---------------------------------------------------------------- S05
scene("C4-S05", "Le gros souper", "19h00", "Il est dix-neuf heures.",
      {"place": "mas", "light": "soir", "who": ["PEP", "CLA", "GTN", "MIR", "TOT", "ISI"], "pose": {"TOT": "standing"}, **TREE_FULL, "treeLit": True}, music="diner")
SC.append(cur)
S(card=True)
L(1, "CLA", "Le programme de la veillée.", "The programme for Christmas Eve.", "She reads from her handwritten card, very precise.")
L(2, "CLA", "À dix-neuf heures, Pépé et Toto vont porter la bûche.", "At seven p.m., Pépé and Toto are going to carry the Yule log.")
L(1, "TOT", "Moi ?!", "Me?!")
L(3, "CLA", "À dix-neuf heures trente, nous allons manger le gros souper.", "At seven thirty, we're going to eat the big supper.")
L(4, "CLA", "À vingt-trois heures, nous allons partir à la messe.", "At eleven p.m., we're going to leave for mass.")
L(5, "CLA", "Et à minuit… Toto va mettre le petit Jésus dans la crèche.", "And at midnight… Toto is going to put the baby Jesus in the crib.", "Warmly, looking at Toto.")
L(2, "TOT", "Je vais mettre le petit Jésus ! Moi ! Moi !", "I'm going to put the baby Jesus in! Me! Me!", "Jumping.")
Q(1, "Toto va mettre le petit Jésus. C'est maintenant ? Ou c'est à minuit ?", "Toto is going to put the baby Jesus in. Is it now? Or at midnight?", [o("maintenant", "⏱️"), o("à minuit", "🕛")], 1,
  "Non… « Il va mettre » : pas maintenant. Plus tard. À minuit !", "No… 'He's going to put': not now. Later. At midnight!")
L(1, "ISI", "Très bien. « Il va mettre » : pas maintenant. Plus tard.", "Very good. 'He's going to put': not now. Later.")
S(card=False)
L(1, "PEP", "La bûche ! Toto, avec moi. Trois fois autour de la table !", "The log! Toto, with me. Three times round the table!", "The oldest and the youngest carry the olive log three times round the table.")
L(3, "TOT", "Une… deux… trois !", "One… two… three!")
L(6, "CLA", "Le vin cuit. Pour tout le monde.", "The cooked wine. For everyone.", "She pours sweet cooked wine for everyone (a drop for Toto) and hands Pépé his glass like all the others.")
L(2, "PEP", "Et un, et deux, et trois ! Joyeux Noël !", "And one, and two, and three! Merry Christmas!", "He pours a little wine on the log three times, then drinks his glass.")
L(2, "ISI", "Ah ! Du pain ! Un couteau, s'il vous plaît.", "Ah! Bread! A knife, please.", "He takes a knife to cut the round olive-oil bread.")
L(1, "GTN", "Non ! Pas le couteau !", "No! Not the knife!")
L(1, "MIR", "La pompe… avec la main !", "The pompe… by hand!")
L(7, "CLA", "Avec un couteau, vous allez être pauvre. Toute l'année.", "With a knife, you're going to be poor. All year.", None, "Un couteau… pauvre… toute l'année.")
L(3, "ISI", "Je suis professeur. Je suis déjà pauvre.", "I'm a teacher. I'm already poor.", "Puts the knife down very slowly.")
S(dessertsZoom=13)
L(4, "TOT", "Les desserts ! Il y a beaucoup de desserts !", "The desserts! There are lots of desserts!")
L(8, "CLA", "Treize desserts. Comme toujours.", "Thirteen desserts. As always.")
L(4, "ISI", "Comptons. Un, deux, trois… treize !", "Let's count. One, two, three… thirteen!")
Q(2, "Combien de desserts ?", "How many desserts?", [o("douze", "🍽️"), o("treize", "🍯"), o("quatorze", "🍰")], 1,
  "Non… Comptez : un, deux, trois…", "No… Count: one, two, three…")
S(dessertsZoom=None)
L(3, "PEP", "Silence !", "Silence!", "Taps his cane on the table.")
L(4, "PEP", "Demain… je vais lire mon nouveau testament.", "Tomorrow… I'm going to read my new will.", "Slowly. Nobody speaks.")
L(2, "GTN", "…Un nouveau testament ?", "…A new will?", "Stops chewing and looks at the strongbox.")
L(2, "MIR", "Oh !", "Oh!", "Drops her spoon.")
L(9, "CLA", "Encore un peu de pain, Pépé ?", "A little more bread, Pépé?", "Calm. She goes on serving.")
S(time="22h00")
L(10, "CLA", "Pépé, vos gouttes ? Cinq gouttes, comme tous les soirs.", "Pépé, your drops? Five drops, as every evening.", "Holds out the little bottle of sleeping drops.")
L(5, "PEP", "Non ! Pas ce soir ! C'est Noël ! La messe !", "No! Not tonight! It's Christmas! Mass!")
S(pose={"TOT": "standing", "PEP": "asleep"})
L(6, "PEP", "Allez… allez à la messe. Moi… je dors…", "Go… go to mass. Me… I'm sleeping…", "Ten minutes later he is fast asleep in his armchair. Everyone looks at each other: he never misses midnight mass.")
L(5, "TOT", "Pépé dort ?", "Is Pépé asleep?")
L(11, "CLA", "Il est fatigué. Laissez-le.", "He's tired. Leave him.")
S(time="23h00")
L(12, "CLA", "Il fait froid. Mon châle !", "It's cold. My shawl!", "She puts on her thick white wool shawl.")
S(treeLit=False)
L(13, "CLA", "Les bougies du sapin : on les éteint.", "The tree candles: we put them out.", "She blows out the candles one by one.")
LOOK()
L(5, "ISI", "En route. À la messe !", "Off we go. To mass!")

# ---------------------------------------------------------------- S06
scene("C4-S06", "La messe de minuit", "23h10", "Il est vingt-trois heures dix.",
      {"place": "eglise_village", "who": ["CLA", "GTN", "TIT", "MIR", "TOT", "ISI"], "pose": {"TOT": "winter", "MIR": "marie", "TIT": "lamb"}, "jesus": "marie"}, music="reunion")
SC.append(cur)
L(1, "ISI", "L'église du village. Toutes les bougies… C'est beau.", "The village church. All the candles… It's beautiful.", "Whispering.")
L(1, "CLA", "Moi, je reste derrière. Près de la porte.", "Me, I'm staying at the back. Near the door.")
L(1, "MIR", "Moi, je suis Marie. Et j'ai le petit Jésus. À minuit, Toto va le mettre dans la crèche.", "I'm Mary. And I have the baby Jesus. At midnight Toto is going to put him in the crib.", "Proud, in her blue cloak, holding the little clay baby.")
L(1, "GTN", "Oh là là… La messe est longue. Et j'ai faim !", "Oh my… Mass is long. And I'm hungry!", "He slips out of the door.")
S(who=["CLA", "TIT", "MIR", "TOT", "ISI"], time="23h15")
L(1, "TOT", "Tonton Gaston part !", "Uncle Gaston's leaving!")
L(2, "ISI", "Chut, Toto.", "Shh, Toto.")
S(who=["TIT", "MIR", "TOT", "ISI"], time="23h50", shawl=True)
LOOK()
S(time="0h00", bells=True)
L(3, "ISI", "Écoutez ! Les cloches. Minuit !", "Listen! The bells. Midnight!", "Twelve strokes ring out.")
L(2, "TOT", "Un, deux, trois… douze ! Minuit !", "One, two, three… twelve! Midnight!")
S(bells=False)
L(1, "TIT", "Voilà mon agneau, pour le petit Jésus…", "Here's my lamb, for the baby Jesus…", "The shepherds come up the aisle with pipe and drum. Titin carries the lamb.")
S(pose={"TOT": "winter", "MIR": "marie", "TIT": "nolamb"}, lamb="run")
L(2, "TIT", "Oh ! Peuchère ! L'agneau !", "Oh! Goodness! The lamb!", "The lamb wriggles free.")
L(3, "TOT", "L'agneau court ! Je cours aussi !", "The lamb is running! I'm running too!", "Toto runs after the lamb, out towards the door.")
S(who=["GTN", "TIT", "MIR", "ISI"], lamb=None, pose={"MIR": "marie", "TIT": "nolamb", "GTN": "lamb"})
L(3, "GTN", "Mmf ! Un agneau !", "Mmf! A lamb!", "Gaston comes back in through the door, his mouth full: the lamb runs straight into his arms.")
S(who=["GTN", "TIT", "MIR", "TOT", "ISI"])
L(4, "TOT", "Tonton Gaston ! Tu manges ?!", "Uncle Gaston! Are you eating?!")
L(2, "MIR", "Alors… c'est moi.", "Then… it's me.", "Mary, alone at the crib, gently lays the little Jesus in the manger.")
S(pose={"MIR": "marie2", "TIT": "nolamb", "GTN": "lamb", "TOT": "winter"}, jesus="creche")
Q(1, "Qui met le petit Jésus dans la crèche ?", "Who puts the baby Jesus in the crib?", [w("TOT"), w("MIR"), w("TIT")], 1,
  "Non… Regardez la crèche. Et Marie !", "No… Look at the crib. And Mary!")
S(who=["CLA", "GTN", "TIT", "MIR", "TOT", "ISI"], time="0h30", shawl=False)
L(4, "ISI", "Le dernier chant… « Il est né le divin enfant ».", "The last carol… 'He is born, the divine child'.", "Everyone sings. At the back, by the door, Clarisse sings too.")

# ---------------------------------------------------------------- S07
scene("C4-S07", "La route", "0h45", "Il est minuit quarante-cinq.",
      {"place": "oliviers", "who": ["CLA", "GTN", "MIR", "TIT", "ISI"], "pose": {"TIT": "nolamb"}, "wind": True}, music="tension")
SC.append(cur)
L(1, "ISI", "Le mistral ! Mon chapeau !", "The mistral! My hat!", "He holds his hat on with both hands. Nobody can talk in this wind.")
L(1, "MIR", "On ne parle pas ! Le vent !", "We can't talk! The wind!", "Shouting, laughing.")
L(1, "GTN", "Quoi ?", "What?", "He hasn't heard a word.")
L(2, "ISI", "Et Toto dort. Il court beaucoup, ce soir.", "And Toto's asleep. He ran a lot tonight.", "Toto sleeps on Titin's back, the lamb in his arms.")

# ---------------------------------------------------------------- S08
scene("C4-S08", "Ma clé !", "1h00", "Il est une heure du matin.",
      {"place": "mas", "light": "nuit", "who": HUB_WHO, "pose": {"PEP": "asleep", "TOT": "standing"}, **TREE_FULL, "key": True}, music="drame")
SC.append(cur)
L(1, "PEP", "Hmm ? Quoi ?… Ma clé ! Ma clé !", "Hmm? What?… My key! My key!", "Pépé wakes up, feels his neck: the red ribbon is cut. The key is gone.")
S(pose={"PEP": "nokey", "TOT": "standing"})
L(1, "CLA", "Pépé ! Calmez-vous !", "Pépé! Calm down!")
L(2, "PEP", "Le ruban est coupé ! Et le coffre… fermé. Et ma clé… pas là !", "The ribbon is cut! And the strongbox… locked. And my key… not here!")
L(1, "GTN", "Un voleur ! Ici ? À Noël ?", "A thief! Here? At Christmas?")
L(1, "ISI", "Silence ! Personne ne parle. Un par un.", "Silence! Nobody talks. One at a time.", "He raises one hand. Everyone freezes.")
L(2, "ISI", "Pépé, le testament est dans le coffre ?", "Pépé, is the will in the strongbox?")
L(3, "PEP", "Oui ! Mon nouveau testament. Et mon vieux testament.", "Yes! My new will. And my old will.")
L(3, "ISI", "Une heure du matin… Au travail.", "One in the morning… To work.", "Takes out his notebook.")

# ---------------------------------------------------------------- finale
FIN = []
scene("C4-S10", "La solution", "3h00", "Il est trois heures du matin.",
      {"place": "mas", "light": "nuit", "who": HUB_WHO, "pose": {"PEP": "nokey", "TOT": "standing"}, **TREE_FULL, "key": False}, music="solution")
FIN.append(cur)
L(1, "ISI", "Mesdames, messieurs… Les mots ne mentent pas.", "Ladies and gentlemen… Words don't lie.", "Slow, savouring it.")
L(2, "ISI", "Hier soir, Pépé dort. Il ne dort jamais avant la messe. Jamais !", "Last night Pépé sleeps. He never sleeps before mass. Never!")
L(3, "ISI", "Dans la bouteille, il manque dix gouttes. Quelqu'un met les gouttes dans le vin cuit de Pépé.", "Ten drops are missing from the bottle. Someone puts the drops in Pépé's cooked wine.", None, "Dix gouttes… dans le vin cuit de Pépé.")
L(1, "PEP", "Dix gouttes ?!", "Ten drops?!")
L(4, "ISI", "À onze heures et demie, Gaston mange le nougat. Et la clé est sur Pépé.", "At half past eleven, Gaston eats the nougat. And the key is on Pépé.")
L(1, "GTN", "C'est vrai ! Le nougat, c'est moi. Mais la clé… non !", "That's true! The nougat was me. But the key… no!")
L(5, "ISI", "À minuit, les cloches. Pépé sent une main sur son cou. Le ruban est coupé. Avec des ciseaux.", "At midnight, the bells. Pépé feels a hand on his neck. The ribbon is cut. With scissors.")
L(6, "ISI", "Et à minuit, Gaston est à la porte de l'église. Avec un agneau dans les bras !", "And at midnight Gaston is at the church door. With a lamb in his arms!")
L(1, "TIT", "C'est vrai ! Peuchère !", "That's true! Goodness!")
L(7, "ISI", "Et la clé ? Dans le sapin. Comme un dé. Comme une boule dorée.", "And the key? In the tree. Like a thimble. Like a gold bauble.")
L(1, "TOT", "Le jeu de Tante Clarisse…", "Aunt Clarisse's game…", "In a very small voice.")
L(8, "ISI", "Madame Clarisse. À minuit, vous êtes où ?", "Madame Clarisse. At midnight, where are you?")
L(1, "CLA", "À l'église. Je regarde la crèche. Toto met le petit Jésus. C'est très beau.", "In church. I'm looking at the crib. Toto puts the baby Jesus in. It's very beautiful.", "Calm.")
L(9, "ISI", "Toto. À minuit, tu mets le petit Jésus ?", "Toto. At midnight, do you put the baby Jesus in?")
L(2, "TOT", "…Non. Je cours après l'agneau.", "…No. I'm running after the lamb.")
L(1, "MIR", "C'est moi. Je mets le petit Jésus.", "It's me. I put the baby Jesus in.")
L(10, "ISI", "Votre programme dit : « Toto va mettre le petit Jésus. » Mais à minuit… Mireille met le petit Jésus.", "Your programme says: 'Toto is going to put the baby Jesus in.' But at midnight… Mireille puts the baby Jesus in.")
L(11, "ISI", "Vous ne voyez pas l'agneau. Vous ne voyez pas Mireille. Vous voyez… votre programme.", "You don't see the lamb. You don't see Mireille. You see… your programme.")
L(12, "ISI", "Le vieux testament : le mas à Clarisse. Le nouveau testament : le mas à Mireille. Et le nouveau testament… dans le feu.", "The old will: the mas to Clarisse. The new will: the mas to Mireille. And the new will… in the fire.")
S(pose={"PEP": "nokey", "TOT": "standing", "CLA": "sad"})
L(2, "CLA", "…Trente ans.", "…Thirty years.", "A long silence. She unhooks the scissors from her belt and puts them on the table.")
L(3, "CLA", "Trente ans, je fais tout ici. Le pain, le linge, les poules, Pépé… Et le mas ? À Mireille. Elle a dix-sept ans.", "For thirty years I've done everything here. The bread, the washing, the hens, Pépé… And the mas? To Mireille. She's seventeen.", "Tired, very dignified.", "Trente ans… je fais tout. Et le mas ? À Mireille.")
L(2, "MIR", "Tante Clarisse… Moi, je ne veux pas le mas. Je veux faire des santons.", "Aunt Clarisse… I don't want the mas. I want to make santons.")
L(2, "PEP", "…Clarisse. Trente ans. Et moi… je ne dis jamais merci.", "…Clarisse. Thirty years. And I… I never say thank you.", "Ashamed, the tyrant gone quiet.")
L(13, "ISI", "Ce n'est pas une affaire pour la police. C'est une affaire de famille. Et c'est Noël.", "This isn't a case for the police. It's a family matter. And it's Christmas.")

scene("C4-S11", "Noël", "12h00", "Il est midi.",
      {"place": "mas", "light": "jour", "who": HUB_WHO, "pose": {"PEP": "standing", "TOT": "standing"}, **TREE_FULL})
FIN.append(cur)
L(1, "PEP", "Un nouveau testament. Ici, devant tout le monde.", "A new will. Here, in front of everyone.", "Christmas noon. Under the tree, Pépé writes on a sheet of paper, his key back on a new red ribbon.")
L(2, "PEP", "La maison… à Clarisse. L'atelier… à Mireille.", "The house… to Clarisse. The workshop… to Mireille.")
L(1, "CLA", "Pépé… merci.", "Pépé… thank you.", "Her voice breaks a little.")
L(1, "GTN", "Et moi ?", "And me?")
L(3, "PEP", "Toi ? Le nougat !", "You? The nougat!", "Everyone laughs, Gaston loudest.")
L(1, "TOT", "Pépé ! Un cadeau ?", "Pépé! A present?")
L(4, "PEP", "Pour toi, Toto. Regarde.", "For you, Toto. Look.", "A small santon of a boy in a blue cap.")
L(2, "TOT", "C'est moi ! Un santon de moi !", "It's me! A santon of me!")
L(5, "PEP", "Et pour vous, monsieur l'inspecteur… regardez la crèche.", "And for you, inspector… look at the crib.")
S(place="fin4", who=[])
L(1, "ISI", "Moi ? Dans la crèche ? Avec mon chapeau ?", "Me? In the crib? With my hat?", "Bends down to the crib: among the santons, a tall thin clay figure in a bowler hat.")
L(3, "TOT", "Et votre parapluie !", "And your umbrella!")
L(2, "ISI", "Treize desserts… douze. Douze boules… treize. Simple. Très simple.", "Thirteen desserts… twelve. Twelve baubles… thirteen. Simple. Very simple.")
L(3, "ISI", "Joyeux Noël !", "Merry Christmas!", "To the player, raising his glass of cooked wine.")

# ---------------------------------------------------------------- characters, words, hub
CHARS = {
    "ISI": {"name": "Isidore Ménard", "role": "l'inspecteur", "tap": "Moi ? Je suis l'inspecteur Ménard !", "tapEn": "Me? I'm Inspector Ménard!", "emoji": "🎩", "color": "#6f7a82", "voice": {"pitch": 0.85, "rate": 0.82, "gender": "m"}},
    "TOT": {"name": "Toto", "role": "l'enfant", "tap": "C'est Toto. Il a sept ans. Pépé est son grand-père.", "tapEn": "That's Toto. He's seven. Pépé is his grandfather.", "emoji": "🧢", "color": "#3e7cc2", "voice": {"pitch": 1.9, "rate": 1.05, "gender": "m"}},
    "PEP": {"name": "Pépé Fortuné", "role": "le grand-père", "tap": "C'est Pépé. Il fait les santons.", "tapEn": "That's Pépé. He makes the santons.", "emoji": "🧓", "color": "#8a2a22", "voice": {"pitch": 0.75, "rate": 0.85, "gender": "m"}},
    "CLA": {"name": "Tante Clarisse", "role": "la fille de Pépé", "tap": "C'est Clarisse. Elle fait tout, ici.", "tapEn": "That's Clarisse. She does everything here.", "emoji": "🗝️", "color": "#2b2b2b", "voice": {"pitch": 1.0, "rate": 0.92, "gender": "f"}},
    "GTN": {"name": "Oncle Gaston", "role": "le fils de Pépé", "tap": "C'est Gaston. Il est de Marseille. Il a toujours faim.", "tapEn": "That's Gaston. He's from Marseille. He's always hungry.", "emoji": "🍬", "color": "#7a4a22", "voice": {"pitch": 0.9, "rate": 1.0, "gender": "m"}},
    "MIR": {"name": "Mireille", "role": "la fille de Gaston", "tap": "C'est Mireille. Elle a dix-sept ans.", "tapEn": "That's Mireille. She's seventeen.", "emoji": "🏺", "color": "#3a6bb0", "voice": {"pitch": 1.25, "rate": 0.95, "gender": "f"}},
    "TIT": {"name": "Titin", "role": "le berger", "tap": "C'est Titin, le berger. Et son agneau !", "tapEn": "That's Titin, the shepherd. And his lamb!", "emoji": "🐑", "color": "#7a6a4a", "voice": {"pitch": 0.8, "rate": 0.88, "gender": "m"}},
}
WORDS = {
    "sapin": ("le sapin", "the Christmas tree", "🎄"), "boule": ("la boule", "the bauble", "🟡"), "bougie": ("la bougie", "the candle", "🕯️"),
    "etoile": ("l'étoile", "the star", "⭐"), "creche": ("la crèche", "the Christmas crib", "🛖"), "santon": ("le santon", "the santon (clay crib figure)", "🗿"),
    "buche": ("la bûche", "the Yule log", "🪵"), "coffre": ("le coffre", "the strongbox", "🧰"), "cle": ("la clé", "the key", "🔑"),
    "ruban": ("le ruban", "the ribbon", "🎀"), "testament": ("le testament", "the will", "📜"), "cheminee": ("la cheminée", "the fireplace", "🔥"),
    "agneau": ("l'agneau", "the lamb", "🐑"), "eglise": ("l'église", "the church", "⛪"), "nougat": ("le nougat", "the nougat", "🍬"),
    "desserts": ("les desserts", "the desserts", "🍯"), "programme": ("le programme", "the programme", "📋"), "bouteille": ("la bouteille", "the bottle", "💧"),
    "dessin": ("le dessin", "the drawing", "🖍️"), "chale": ("le châle", "the shawl", "🧣"), "banc": ("le banc", "the bench", "🪑"),
    "horloge": ("l'horloge", "the clock", "🕰️"), "table": ("la table", "the table", "🍽️"), "fenetre": ("la fenêtre", "the window", "🪟"),
    "mas": ("le mas", "the farmhouse", "🏡"), "gare": ("la gare", "the station", "🚉"), "oliviers": ("les oliviers", "the olive trees", "🫒"),
    "route": ("la route", "the road", "🛣️"), "cloche": ("la cloche", "the bell", "🔔"), "fauteuil": ("le fauteuil", "the armchair", "🪑"),
    "drap": ("le drap", "the cloth", "⬜"), "atelier": ("l'atelier", "the workshop", "🛠️"), "pompe": ("la pompe", "the olive-oil bread", "🥖"),
    "vincuit": ("le vin cuit", "the cooked wine", "🍷"), "chapeau": ("le chapeau", "the hat", "🎩"), "de": ("le dé", "the thimble", "🪡"),
    "cypres": ("le cyprès", "the cypress", "🌲"), "montagne": ("la montagne", "the mountain", "⛰️"), "porte": ("la porte", "the door", "🚪"),
    "argile": ("l'argile", "the clay", "🟫"), "four": ("le four", "the kiln", "🧱"), "etagere": ("l'étagère", "the shelf", "📚"),
    "papier": ("le papier", "the paper", "📄"), "bougies_eglise": ("les bougies", "the candles", "🕯️"), "panneau": ("le panneau", "the sign", "🪧"),
}
OBJECTS = [
    {"id": "sapin", "word": "sapin", "label": "le sapin", "say": {"id": "C4-HUB-OBJ-SAPIN", "fr": "Le sapin. Comptons les boules : une, deux… onze, douze… treize ? Ce n'est pas une boule. C'est une clé !", "en": "The tree. Let's count the baubles: one, two… eleven, twelve… thirteen? That's not a bauble. It's a key!"}, "clue": "CLE_SAPIN"},
    {"id": "ruban", "word": "ruban", "label": "le ruban", "say": {"id": "C4-HUB-OBJ-RUBAN", "fr": "Le ruban de Pépé. Il est coupé. Avec des ciseaux.", "en": "Pépé's ribbon. It's cut. With scissors."}, "clue": "RUBAN"},
    {"id": "coffre", "word": "coffre", "label": "le coffre", "needs": "CLE_SAPIN",
     "locked": {"id": "C4-HUB-OBJ-COFFRE-L", "fr": "Le coffre est fermé. Et la clé ? Cherchez la clé !", "en": "The strongbox is locked. And the key? Look for the key!"},
     "say": {"id": "C4-HUB-OBJ-COFFRE", "fr": "Avec la clé… Le coffre est ouvert. Le vieux testament est là : « Le mas à Clarisse. » Et le nouveau testament ? Il n'est pas là !", "en": "With the key… The strongbox is open. The old will is here: 'The mas to Clarisse.' And the new will? It isn't here!"}, "clue": "VIEUX_TEST"},
    {"id": "cheminee", "word": "cheminee", "label": "la cheminée", "say": {"id": "C4-HUB-OBJ-CHEM", "fr": "Dans la cheminée, un petit papier brûlé : « … le mas à Mirei… »", "en": "In the fireplace, a small burnt paper: '… the mas to Mirei…'"}, "clue": "PAPIER_FEU"},
    {"id": "desserts", "word": "desserts", "label": "les desserts", "say": {"id": "C4-HUB-OBJ-DESS", "fr": "Les desserts. Un, deux… douze. Hier soir, treize ! Il manque le nougat noir.", "en": "The desserts. One, two… twelve. Last night, thirteen! The black nougat is missing."}, "clue": "DESSERTS_12"},
    {"id": "programme", "word": "programme", "label": "le programme", "say": {"id": "C4-HUB-OBJ-PROG", "fr": "Le programme de Clarisse. « À minuit, Toto va mettre le petit Jésus dans la crèche. »", "en": "Clarisse's programme. 'At midnight, Toto is going to put the baby Jesus in the crib.'"}, "clue": "PROGRAMME"},
    {"id": "bouteille", "word": "bouteille", "label": "la bouteille", "say": {"id": "C4-HUB-OBJ-BOUT", "fr": "Les gouttes de Pépé : « Cinq gouttes, le soir. » Hier, la bouteille est pleine. Maintenant, il manque dix gouttes !", "en": "Pépé's drops: 'Five drops, in the evening.' Yesterday the bottle was full. Now ten drops are missing!"}, "clue": "GOUTTES"},
    {"id": "dessin", "word": "dessin", "label": "le dessin de Toto", "say": {"id": "C4-HUB-OBJ-DESSIN", "fr": "Le dessin de Toto. Le sapin, avec douze boules.", "en": "Toto's drawing. The tree, with twelve baubles."}, "clue": "DESSIN"},
    {"id": "santon", "word": "santon", "label": "l'atelier", "say": {"id": "C4-HUB-OBJ-SANTON", "fr": "Dans l'atelier, sous le drap… un santon très grand. Avec un chapeau melon !", "en": "In the workshop, under the cloth… a very tall santon. With a bowler hat!"}, "clue": "SANTON_DRAP"},
]
PEOPLE = {
    "PEP": {"ou": ("Ici. Dans mon fauteuil.", "Here. In my armchair."),
            "quoi": ("Je dors… Mais j'entends les cloches. Minuit. Et une main… sur mon cou !", "I'm sleeping… But I hear the bells. Midnight. And a hand… on my neck!", "PEPE_DORT"),
            "qui": ("Personne. Je dors, je vous dis ! Moi ! Avant la messe ! Jamais !", "Nobody. I'm asleep, I tell you! Me! Before mass! Never!")},
    "CLA": {"ou": ("À l'église. Derrière, près de la porte.", "In church. At the back, near the door."),
            "quoi": ("Je regarde la crèche. Toto met le petit Jésus. C'est très beau.", "I'm looking at the crib. Toto puts the baby Jesus in. It's very beautiful.", "CLA_MINUIT"),
            "qui": ("Gaston ! Il part à onze heures et quart. Pour manger, bien sûr.", "Gaston! He leaves at quarter past eleven. To eat, of course.", "CLA_GASTON")},
    "GTN": {"ou": ("À l'église ! … Bon. À la porte de l'église.", "In church! … All right. At the church door."),
            "quoi": ("J'ai un agneau dans les bras ! Avec Titin.", "I've got a lamb in my arms! With Titin."),
            "qui": ("Titin. Et l'agneau !", "Titin. And the lamb!")},
    "MIR": {"ou": ("À la crèche. Je suis Marie.", "At the crib. I'm Mary."),
            "quoi": ("Je mets le petit Jésus dans la crèche. Toto court après l'agneau !", "I put the baby Jesus in the crib. Toto is running after the lamb!", "MIR_JESUS"),
            "qui": ("Tout le monde… devant. Derrière, je ne regarde pas.", "Everyone… at the front. At the back, I don't look.")},
    "TIT": {"ou": ("À la porte, avec Gaston. Après minuit, toujours avec Gaston.", "At the door, with Gaston. After midnight, always with Gaston."),
            "quoi": ("Mon agneau court ! Peuchère ! Gaston prend l'agneau.", "My lamb runs! Goodness! Gaston catches the lamb."),
            "qui": ("Gaston. Avec du nougat dans la bouche !", "Gaston. With nougat in his mouth!", "TIT_GASTON")},
    "TOT": {"ou": ("Dans l'église ! Je cours !", "In the church! I'm running!"),
            "quoi": ("Je cours après l'agneau… Je ne mets pas le petit Jésus.", "I'm running after the lamb… I don't put the baby Jesus in.", "TOT_AGNEAU"),
            "qui": ("Tonton Gaston, à la porte ! Avec du nougat !", "Uncle Gaston, at the door! With nougat!")},
}
SHOW = {
    "CLE_SAPIN:TOT": ("Une clé dans le sapin ? Ha ! C'est le jeu de Tante Clarisse !", "A key in the tree? Ha! That's Aunt Clarisse's game!", "TOT_JEU"),
    "CLE_SAPIN:CLA": ("Dans le sapin ? Les enfants… Toto, peut-être ?", "In the tree? Children… Toto, perhaps?"),
    "CLE_SAPIN:GTN": ("Moi, je ne touche pas le sapin. Je touche le nougat !", "I don't touch the tree. I touch the nougat!"),
    "CLE_SAPIN:PEP": ("Ma clé ! Dans le sapin ? Qui fait ça ?", "My key! In the tree? Who does that?"),
    "CLE_SAPIN:MIR": ("Dans le sapin ? Comme une boule… Je ne comprends pas.", "In the tree? Like a bauble… I don't understand."),
    "DESSERTS_12:GTN": ("Bon… À onze heures et demie, je rentre. J'ai faim ! Je mange le nougat noir. Pépé dort. La clé ? Sur Pépé, avec le ruban rouge.", "All right… At half past eleven I go home. I'm hungry! I eat the black nougat. Pépé's asleep. The key? On Pépé, with the red ribbon.", "GAS_NOUGAT"),
    "DESSERTS_12:TOT": ("Treize… douze ! Tonton Gaston ! Il a du nougat à la porte de l'église !", "Thirteen… twelve! Uncle Gaston! He's got nougat at the church door!"),
    "DESSERTS_12:CLA": ("Douze ? Gaston, bien sûr. Toujours Gaston.", "Twelve? Gaston, of course. Always Gaston."),
    "PROGRAMME:MIR": ("« Toto va mettre le petit Jésus » ? Non ! C'est moi ! L'agneau court !", "'Toto is going to put the baby Jesus in'? No! It's me! The lamb runs!"),
    "PROGRAMME:TOT": ("Je vais mettre le petit Jésus… et je cours après l'agneau !", "I'm going to put the baby Jesus in… and I run after the lamb!"),
    "PROGRAMME:CLA": ("Mon programme. Tout est parfait, comme toujours. À minuit, Toto met le petit Jésus. Parfait.", "My programme. Everything is perfect, as always. At midnight Toto puts the baby Jesus in. Perfect."),
    "PAPIER_FEU:MIR": ("Le mas… à Mireille ? À moi ?", "The mas… to Mireille? To me?", "MIR_SURPRISE"),
    "PAPIER_FEU:PEP": ("Mon nouveau testament ! Le mas à Mireille. Elle fait des santons. Comme moi !", "My new will! The mas to Mireille. She makes santons. Like me!"),
    "PAPIER_FEU:CLA": ("Mireille veut le mas ! C'est elle !", "Mireille wants the mas! It's her!"),
    "PAPIER_FEU:GTN": ("À Mireille ? Ma fille ? Ha ! … Et moi ?", "To Mireille? My daughter? Ha! … And me?"),
    "VIEUX_TEST:CLA": ("Trente ans. Je fais tout, ici. Tout !", "Thirty years. I do everything here. Everything!"),
    "VIEUX_TEST:PEP": ("Mon vieux testament. Le mas à Clarisse. Mais le nouveau… où est-il ?", "My old will. The mas to Clarisse. But the new one… where is it?"),
    "VIEUX_TEST:GTN": ("Le mas à Clarisse ? Et moi, toujours rien !", "The mas to Clarisse? And me, still nothing!"),
    "GOUTTES:PEP": ("Cinq gouttes ! Pas dix ! Et hier soir, je ne prends pas mes gouttes. Clarisse, tu es témoin !", "Five drops! Not ten! And last night I don't take my drops. Clarisse, you're my witness!", "PEPE_GOUTTES"),
    "GOUTTES:TOT": ("La petite bouteille ? Elle est dans la cuisine. Avant la bûche.", "The little bottle? It's in the kitchen. Before the log.", "TOT_BOUTEILLE"),
    "GOUTTES:CLA": ("Ses gouttes ? Oui, tous les soirs. Cinq. Mais hier soir, non. Il dit non !", "His drops? Yes, every evening. Five. But last night, no. He says no!"),
    "GOUTTES:GTN": ("Des gouttes ? Moi, je prends du nougat.", "Drops? Me, I take nougat."),
    "RUBAN:CLA": ("Des ciseaux ? Tout le monde a des ciseaux !", "Scissors? Everybody has scissors!"),
    "RUBAN:GTN": ("Coupé ? Moi, j'ai un couteau. Pour le nougat. Pas pour les rubans !", "Cut? I've got a knife. For nougat. Not for ribbons!"),
    "RUBAN:PEP": ("Mon ruban ! Ma clé ! Trouvez ma clé !", "My ribbon! My key! Find my key!"),
    "default": ("Hmm ? Je ne sais pas.", "Hmm? I don't know."),
}
CLUES = {
    "CLE_SAPIN": ("🔑", "Dans le sapin : douze boules… et une clé. La clé du coffre !", "In the tree: twelve baubles… and a key. The strongbox key!", True, "la clé"),
    "RUBAN": ("🎀", "Le ruban rouge de Pépé : coupé. Avec des ciseaux.", "Pépé's red ribbon: cut. With scissors.", True, "le ruban"),
    "VIEUX_TEST": ("📜", "Le vieux testament : « Le mas à Clarisse. » Le nouveau testament n'est pas dans le coffre.", "The old will: 'The mas to Clarisse.' The new will isn't in the strongbox.", True, "le vieux testament"),
    "PAPIER_FEU": ("🔥", "Dans la cheminée, un papier brûlé : « … le mas à Mirei… »", "In the fireplace, a burnt paper: '… the mas to Mirei…'", True, "le papier brûlé"),
    "DESSERTS_12": ("🍯", "Hier soir : treize desserts. Cette nuit : douze. Il manque le nougat noir.", "Last night: thirteen desserts. Tonight: twelve. The black nougat is missing.", True, "les desserts"),
    "PROGRAMME": ("📋", "Le programme : « À minuit, Toto va mettre le petit Jésus dans la crèche. »", "The programme: 'At midnight, Toto is going to put the baby Jesus in the crib.'", True, "le programme"),
    "GOUTTES": ("💧", "La bouteille de Pépé : « Cinq gouttes. » Il manque dix gouttes.", "Pépé's bottle: 'Five drops.' Ten drops are missing.", True, "la bouteille"),
    "DESSIN": ("🖍️", "Le dessin de Toto : le sapin, douze boules.", "Toto's drawing: the tree, twelve baubles.", False, "le dessin"),
    "SANTON_DRAP": ("🎩", "Dans l'atelier, sous le drap : un santon avec un chapeau melon !", "In the workshop, under the cloth: a santon with a bowler hat!", False, "le santon"),
    "PEPE_DORT": ("🔔", "Pépé : « J'entends les cloches. Minuit. Et une main sur mon cou ! »", "Pépé: 'I hear the bells. Midnight. And a hand on my neck!'", False, ""),
    "CLA_MINUIT": ("⛪", "Clarisse : « À minuit, je regarde la crèche. Toto met le petit Jésus. »", "Clarisse: 'At midnight I'm looking at the crib. Toto puts the baby Jesus in.'", False, ""),
    "CLA_GASTON": ("🚪", "Clarisse : « Gaston part à onze heures et quart. »", "Clarisse: 'Gaston leaves at quarter past eleven.'", False, ""),
    "MIR_JESUS": ("👶", "Mireille : « Je mets le petit Jésus. Toto court après l'agneau. »", "Mireille: 'I put the baby Jesus in. Toto runs after the lamb.'", False, ""),
    "TOT_AGNEAU": ("🐑", "Toto : « Je cours après l'agneau. Je ne mets pas le petit Jésus. »", "Toto: 'I run after the lamb. I don't put the baby Jesus in.'", False, ""),
    "TIT_GASTON": ("🧀", "Titin : « Gaston, à la porte, avec du nougat. Après minuit, toujours avec moi. »", "Titin: 'Gaston, at the door, with nougat. After midnight, always with me.'", False, ""),
    "GAS_NOUGAT": ("🍬", "Gaston : « À onze heures et demie, je mange le nougat. Pépé dort. La clé est sur Pépé. »", "Gaston: 'At half past eleven I eat the nougat. Pépé's asleep. The key is on Pépé.'", False, ""),
    "TOT_JEU": ("🎲", "Toto : « Une clé dans le sapin ? C'est le jeu de Tante Clarisse ! »", "Toto: 'A key in the tree? That's Aunt Clarisse's game!'", False, ""),
    "MIR_SURPRISE": ("😮", "Mireille : « Le mas… à moi ? »", "Mireille: 'The mas… to me?'", False, ""),
    "PEPE_GOUTTES": ("🧓", "Pépé : « Hier soir, je ne prends pas mes gouttes ! »", "Pépé: 'Last night I don't take my drops!'", False, ""),
    "TOT_BOUTEILLE": ("🍶", "Toto : « La petite bouteille est dans la cuisine. Avant la bûche. »", "Toto: 'The little bottle is in the kitchen. Before the log.'", False, ""),
}


def item(iid, text, opts, ans, hint): return {"id": iid, "text": text, "opts": opts, "ans": ans, "hint": hint}


DEDS = [
    {"id": "N1", "title": "Le programme", "requires": ["PROGRAMME", "MIR_JESUS"], "items": [
        item("N1a", "Le programme dit : à minuit, Toto ___ le petit Jésus.", ["va mettre", "met", "mange"], "va mettre", "PROGRAMME"),
        item("N1b", "« Toto va mettre », c'est ___.", ["plus tard", "maintenant", "hier"], "plus tard", "SOUVENIR:C4-S05"),
        item("N1c", "Mais à minuit, Toto ___ après l'agneau.", ["court", "dort", "mange"], "court", "SOUVENIR:C4-S06"),
        item("N1d", "À minuit, ___ met le petit Jésus.", ["Mireille", "Toto", "Clarisse"], "Mireille", "MIR_JESUS")]},
    {"id": "N2", "title": "La clé", "requires": ["RUBAN", "CLE_SAPIN", "TOT_JEU"], "items": [
        item("N2a", "Hier soir, la clé est sur ___.", ["Pépé", "le sapin", "la table"], "Pépé", "SOUVENIR:C4-S05"),
        item("N2b", "Cette nuit, le ruban est ___.", ["coupé", "rouge", "long"], "coupé", "RUBAN"),
        item("N2c", "Dans le sapin : douze boules et une ___.", ["clé", "étoile", "bougie"], "clé", "CLE_SAPIN"),
        item("N2d", "Cacher dans le sapin, c'est le jeu de ___.", ["Tante Clarisse", "Gaston", "Mireille"], "Tante Clarisse", "TOT_JEU")]},
    {"id": "N3", "title": "Les cloches", "requires": ["PEPE_DORT", "GAS_NOUGAT", "TIT_GASTON"], "items": [
        item("N3a", "Pépé entend les cloches. La main sur son cou, c'est à ___.", ["minuit", "onze heures", "une heure"], "minuit", "PEPE_DORT"),
        item("N3b", "À onze heures et demie, Gaston mange le ___. La clé est encore sur Pépé.", ["nougat", "pain", "poisson"], "nougat", "GAS_NOUGAT"),
        item("N3c", "À minuit, Gaston est à la porte de l'église, avec l'___.", ["agneau", "âne", "étoile"], "agneau", "TIT_GASTON")]},
    {"id": "N4", "title": "Minuit", "requires": ["MIR_JESUS", "TOT_AGNEAU", "CLA_MINUIT"], "items": [
        item("N4a", "À minuit, Mireille est à la ___.", ["crèche", "porte", "maison"], "crèche", "MIR_JESUS"),
        item("N4b", "À vingt-trois heures cinquante, sur le banc, derrière, il y a le ___ de Clarisse.", ["châle", "chapeau", "dé"], "châle", "SOUVENIR:C4-S06"),
        item("N4c", "Clarisse dit : « Toto met le petit Jésus. » C'est le ___.", ["programme", "souvenir", "testament"], "programme", "CLA_MINUIT"),
        item("N4d", "À minuit, Clarisse n'est pas à l'___.", ["église", "atelier", "école"], "église", "CLA_MINUIT")]},
    {"id": "N5", "title": "Les testaments", "requires": ["VIEUX_TEST", "PAPIER_FEU"], "items": [
        item("N5a", "Le vieux testament : le mas à ___.", ["Clarisse", "Gaston", "Mireille"], "Clarisse", "VIEUX_TEST"),
        item("N5b", "Le nouveau testament : le mas à ___.", ["Mireille", "Clarisse", "Toto"], "Mireille", "PAPIER_FEU"),
        item("N5c", "Le nouveau testament est dans le ___.", ["feu", "coffre", "sapin"], "feu", "PAPIER_FEU")]},
    {"id": "N6", "title": "Le vin cuit", "bonus": True, "requires": ["GOUTTES", "PEPE_GOUTTES", "TOT_BOUTEILLE"], "items": [
        item("N6a", "Pépé prend ___ gouttes, le soir.", ["cinq", "dix", "treize"], "cinq", "GOUTTES"),
        item("N6b", "Cette nuit, il manque ___ gouttes.", ["dix", "cinq", "treize"], "dix", "GOUTTES"),
        item("N6c", "Les gouttes de Pépé, tous les soirs, c'est ___.", ["Clarisse", "Gaston", "Toto"], "Clarisse", "SOUVENIR:C4-S05")]},
    {"id": "N7", "title": "Le santon secret", "bonus": True, "requires": ["SANTON_DRAP"], "items": [
        item("N7a", "Sous le drap, il y a un santon avec un ___.", ["chapeau melon", "agneau", "sapin"], "chapeau melon", "SANTON_DRAP"),
        item("N7b", "Ce santon, c'est ___.", ["l'inspecteur", "Toto", "Pépé"], "l'inspecteur", "SANTON_DRAP")]},
]


def main():
    if OUT.exists() and "--force" not in sys.argv:
        sys.exit(f"{OUT} exists: it is the source of truth now. Pass --force to overwrite it.")
    case2 = json.loads((ROOT / "script/case2.json").read_text(encoding="utf-8"))
    times = {}
    for s in SC + FIN:
        times[s["time"]] = s["timeSay"]
    times.update({"22h00": "Il est vingt-deux heures.", "23h00": "Il est vingt-trois heures.", "23h15": "Il est vingt-trois heures quinze.",
                  "23h50": "Il est vingt-trois heures cinquante.", "0h00": "Il est minuit.", "0h30": "Il est minuit et demi."})
    inv = {
        "render": {"place": "mas", "light": "nuit", "time": "1h00", "who": HUB_WHO, "pose": {"PEP": "nokey", "TOT": "standing"}, **TREE_FULL, "key": True},
        "intro": {"id": "C4-HUB-ISI-01", "who": "ISI", "fr": "Une heure du matin. La clé, le coffre, le testament… Posez des questions. Regardez bien. Et le carnet… pensez !",
                  "en": "One in the morning. The key, the strongbox, the will… Ask questions. Look carefully. And the notebook… think!"},
        "asks": {"ou": {"id": "C4-HUB-ISI-OU", "fr": "À minuit, vous êtes où ?", "en": "At midnight, where are you?", "icon": "📍", "label": "Où ?"},
                 "quoi": {"id": "C4-HUB-ISI-QUOI", "fr": "Qu'est-ce que vous faites ?", "en": "What are you doing?", "icon": "✋", "label": "Quoi ?"},
                 "qui": {"id": "C4-HUB-ISI-QUI", "fr": "Vous voyez qui ?", "en": "Who do you see?", "icon": "👀", "label": "Qui ?"}},
        "people": {}, "objects": OBJECTS, "show": {}}
    for p, d in PEOPLE.items():
        inv["people"][p] = {}
        for k, v in d.items():
            e = {"id": f"C4-HUB-{p}-{k.upper()}", "fr": v[0], "en": v[1]}
            if len(v) > 2: e["clue"] = v[2]
            inv["people"][p][k] = e
    for k, v in SHOW.items():
        a, b = (k.split(":") + [""])[:2]
        sid = "C4-HUB-SHOW-DEFAULT" if k == "default" else f"C4-HUB-SHOW-{a.replace('_', '')[:6]}-{b}"
        e = {"id": sid, "fr": v[0], "en": v[1]}
        if len(v) > 2: e["clue"] = v[2]
        inv["show"][k] = e
    clues = {k: {"icon": v[0], "fr": v[1], "en": v[2], **({"showable": True, "label": v[4]} if v[3] else {})} for k, v in CLUES.items()}
    case = {
        "meta": {"series": "Les Enquêtes de l'inspecteur Ménard", "case": 4, "title": "Les Treize Desserts", "level": "A1+",
                 "setting": "Aubagne, Noël 1934. Il fait froid. Le mistral souffle.", "version": "0.1", "saveKey": "treize-desserts-save-v1",
                 "motto": "Treize desserts… douze. Douze boules… treize.",
                 "notes": "Source of truth for case 4. Every explicit line ID starts with C4- (case 3 belongs to another episode). Deduction items are N1a…, so their engine IDs (DED-N1a) are unique. Design notes: script/ideas/treize-desserts.md."},
        "characters": CHARS,
        "words": {k: {"fr": v[0], "en": v[1], "emoji": v[2]} for k, v in WORDS.items()},
        "placeCues": {"gare_aubagne": {"music": "voyage"}, "mas": {"music": "villa"}, "atelier4": {"music": "villa"},
                      "eglise_village": {"music": "reunion"}, "oliviers": {"music": "tension"}, "fin4": {"music": "fin2"}},
        "music": {"title": "titre2", "hub": "enquete", "hubAmb": None, "reunion": "reunion2", "end": "fin2"},
        "scenes": SC, "investigation": inv, "clues": clues, "deductions": DEDS,
        "reunion": {"requires": ["N1", "N2", "N3", "N4", "N5"],
                    "intro": {"id": "C4-REU-ISI-01", "who": "ISI", "fr": "Mesdames, messieurs… Regardez bien.", "en": "Ladies and gentlemen… Look carefully."},
                    "qWho": {"id": "C4-REU-Q01", "who": "ISI", "fr": "Qui ouvre le coffre ?", "en": "Who opens the strongbox?", "opts": ["CLA", "GTN", "MIR", "TIT", "PEP"], "ans": "CLA"},
                    "qWhere": {"id": "C4-REU-Q02", "who": "ISI", "fr": "Et cette nuit, la clé du coffre… elle est où ?", "en": "And tonight, the strongbox key… where is it?",
                               "opts": [{"fr": "dans le sapin", "icon": "🎄"}, {"fr": "sur Pépé", "icon": "🧓"}, {"fr": "dans la cheminée", "icon": "🔥"}], "ans": 0},
                    "wrong": {"id": "C4-REU-ISI-W", "who": "ISI", "fr": "Hmm… non. Regardez le carnet.", "en": "Hmm… no. Look at the notebook."}},
        "finale": FIN, "ui": case2["ui"],
        "bonus": {"id": "N6", "done": "★ Bonus : Le vin cuit ✔", "todo": "★ Bonus : Le vin cuit ? (Carnet → Déductions)"},
        "times": times,
    }
    OUT.write_text(json.dumps(case, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(1 for s in SC + FIN for st in s["steps"] if st["t"] in ("line", "q"))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(SC)} scenes + {len(FIN)} finale, {n} story lines/questions")


if __name__ == "__main__":
    main()

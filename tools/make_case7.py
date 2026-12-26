#!/usr/bin/env python3
"""One-off generator for the first draft of script/case7.json (Le Passager du brouillard, Chamonix, February 1935, A2).

The JSON it writes is the source of truth from then on: edit script/case7.json directly and do not re-run this
(it would overwrite those edits). Kept for the record of how the draft was assembled.
    python3 tools/make_case7.py --force
Seed: idea T in script/ideas/a2-brainstorm.md. Design notes (spoilers): script/ideas/passager-du-brouillard.md.
Line IDs are numbered automatically per scene and speaker (C7-S04-FEL-03); once the JSON exists they are permanent.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "script/case7.json"

cur = None   # current scene
_n = {}      # per-scene counters: (scene, who) -> n, (scene, 'Q') -> n, (scene, 'LOOK') -> n


def _next(key):
    _n[key] = _n.get(key, 0) + 1
    return _n[key]


def scene(sid, title, time, say, render, music=None):
    global cur
    cur = {"id": sid, "title": title, "time": time, "timeSay": say, "render": render, "steps": []}
    if music:
        cur["music"] = music
    return cur


def L(who, fr, en, act=None, simple=None):
    n = _next((cur["id"], who))
    st = {"t": "line", "id": f"{cur['id']}-{who}-{n:02d}", "who": who, "fr": fr, "en": en}
    if simple: st["simple"] = simple
    if act: st["act"] = act
    cur["steps"].append(st)


def S(**r):
    cur["steps"].append({"t": "set", "r": r})


def SFX(name, wait=False, vol=None):
    st = {"t": "sfx", "name": name}
    if wait: st["wait"] = True
    if vol: st["vol"] = vol
    cur["steps"].append(st)


def LOOK(plant=None):
    n = _next((cur["id"], "LOOK"))
    st = {"t": "look", "id": f"{cur['id']}-LOOK" + ("" if n == 1 else str(n)), "fr": "Regardez bien !", "en": "Look carefully!"}
    if plant: st["plant"] = plant
    cur["steps"].append(st)


def Q(fr, en, opts, ans, wfr, wen, who="ISI", plant=None):
    n = _next((cur["id"], "Q"))
    st = {"t": "q", "id": f"{cur['id']}-Q{n:02d}", "who": who, "fr": fr, "en": en, "opts": opts, "ans": ans,
          "wrong": {"id": f"{cur['id']}-{who}-W{n:02d}", "fr": wfr, "en": wen}}
    if plant: st["plant"] = plant
    cur["steps"].append(st)


def o(fr, icon): return {"fr": fr, "icon": icon}


SCENES, FINALE = [], []
CABIN = ["ISI", "JOL", "FAU", "REY", "DEL", "COL", "MAR", "JOS"]

# ======================================================================== ACT I · Friday
SCENES.append(scene("C7-S01", "La lettre", "16h30", "Il est quatre heures et demie.",
                    {"place": "gare7", "light": "jour", "who": ["ISI"]}, music="chamonix7"))
L("ISI", "Chamonix ! La neige… et là-haut, le mont Blanc !", "Chamonix! The snow… and up there, Mont Blanc!",
  "Steps off the little electric train with his suitcase and umbrella, staring up at the white mountains.")
L("ISI", "Hier soir, j'ai pris le train de nuit à Paris. Ce matin, j'ai changé de train. Et me voilà !",
  "Last night I took the night train in Paris. This morning I changed trains. And here I am!", None,
  "Hier soir : le train de nuit. Ce matin : un autre train. Et me voilà !")
S(who=["ISI", "FAU"])
L("FAU", "Inspecteur Ménard ? Edmond Faure. Merci ! Merci d'être venu !", "Inspector Ménard? Edmond Faure. Thank you! Thank you for coming!",
  "A big man in a huge shaggy grey wolf-fur coat grabs his hand and shakes it hard.")
L("FAU", "Jeudi, j'ai reçu une lettre. Une lettre terrible ! Lisez.", "On Thursday I got a letter. A terrible letter! Read it.",
  "Pulls a folded letter from his coat, glancing over his shoulder.")
S(letter=True)
LOOK(plant="The anonymous letter, engine-drawn: « Si vous montez samedi, vous ne descendrez pas. » No envelope.")
L("ISI", "« Si vous montez samedi, vous ne descendrez pas. »", "'If you go up on Saturday, you won't come down.'", "Reads it aloud, slowly.")
L("ISI", "Pas de nom. Pas de signature. Et l'enveloppe ?", "No name. No signature. And the envelope?")
L("FAU", "L'enveloppe ? Je… je l'ai jetée.", "The envelope? I… I threw it away.", "A little too fast.")
S(letter=None)
L("FAU", "Demain, samedi, je monte au Brévent. Dimanche matin, il y a le conseil de Chamonix, là-haut.",
  "Tomorrow, Saturday, I go up to the Brévent. On Sunday morning there's the Chamonix council, up there.")
L("FAU", "Le conseil choisit un ingénieur pour un nouveau téléphérique. Moi… ou Monsieur Rey, de Lyon. Mon ennemi !",
  "The council chooses an engineer for a new cable car. Me… or Mr Rey, from Lyon. My enemy!", None,
  "Le conseil choisit : moi ou Monsieur Rey.")
L("ISI", "Et vous avez peur.", "And you're afraid.")
L("FAU", "Oui ! Alors, j'ai envoyé un télégramme au célèbre inspecteur Ménard. Protégez-moi, inspecteur !",
  "Yes! So I sent a telegram to the famous Inspector Ménard. Protect me, inspector!")
Q("Qui a peur ?", "Who is afraid?", [o("Monsieur Faure", "🐺"), o("l'inspecteur", "🎩"), o("Monsieur Rey", "📐")], 0,
  "Non… Monsieur Faure a reçu la lettre. Il a peur.", "No… Mr Faure got the letter. He's afraid.")
L("FAU", "Ma sacoche ! Mes plans sont dedans. Mon téléphérique !", "My satchel! My plans are in it. My cable car!", "Clutches a fat leather satchel under his arm.")
L("ISI", "Moi ? Garde du corps ? Je suis inspecteur, pas garde du corps…", "Me? A bodyguard? I'm an inspector, not a bodyguard…", "One eyebrow up.")
L("FAU", "Et regardez : pas de skis ! Je ne skie pas. Je suis ingénieur, pas sportif !",
  "And look: no skis! I don't ski. I'm an engineer, not a sportsman!", "Laughs loudly and slaps his round belly.")
S(who=["ISI", "FAU", "DEL", "COL"])
L("DEL", "Pardon ! Vous êtes l'inspecteur Ménard ? Le célèbre inspecteur !", "Excuse me! Are you Inspector Ménard? The famous inspector!",
  "A young woman in a cloche hat and a smart coat, a camera round her neck.")
L("DEL", "Delphine Arnaud. Je suis journaliste, à Paris.", "Delphine Arnaud. I'm a journalist, in Paris.")
L("COL", "Et moi, c'est Colette ! J'ai huit ans. Je tousse ! Keuf, keuf !", "And I'm Colette! I'm eight. I've got a cough! Cough, cough!",
  "A little girl in a red bonnet and mittens, very proud of her cough.")
L("DEL", "Le docteur a dit : pour la toux, la montagne.", "The doctor said: for a cough, the mountains.")
L("COL", "Maman, tu es journaliste… maintenant ?", "Mummy, you're a journalist… now?", "Puzzled, looking up at her mother.")
L("DEL", "Chut, Colette !", "Shh, Colette!", "Smiles a little too brightly.")
L("ISI", "Hmm.", "Hmm.", "One eyebrow rises, all on its own.")
S(who=["ISI", "FAU", "DEL", "COL", "MAR", "JOS"])
L("JOS", "Bonjour ! Nous sommes en voyage de noces ! Marcel et Josette Pelletier, de Paris.",
  "Hello! We're on our honeymoon! Marcel and Josette Pelletier, from Paris.", "Young and pretty, ice skates over her shoulder, on her husband's arm.")
L("MAR", "Bonjour… Oh. Monsieur Faure.", "Hello… Oh. Mr Faure.", "Sees Faure and goes pale.")
L("FAU", "Pelletier.", "Pelletier.", "Cold as ice.")
Q("Monsieur Faure skie ?", "Does Mr Faure ski?", [o("Oui, très bien.", "🎿"), o("Non. Il dit : je ne skie pas.", "🚫")], 1,
  "Non… Monsieur Faure dit : je ne skie pas. Je suis ingénieur.", "No… Mr Faure says: I don't ski. I'm an engineer.")
L("ISI", "Bon. Au téléphérique !", "Right. To the cable car!")

SCENES.append(scene("C7-S02", "La cabine", "17h00", "Il est cinq heures.",
                    {"place": "cabine7", "light": "soir", "who": ["ISI", "JOL", "FAU", "DEL", "COL", "MAR", "JOS"]}, music="cable7"))
SFX("cable", vol=0.4)
L("JOL", "Bonsoir, mesdames et messieurs ! Je suis Joly, le conducteur de la cabine.", "Good evening, ladies and gentlemen! I'm Joly, the cabin conductor.",
  "A neat man in a navy uniform and cap, a ticket punch on a strap.")
L("JOL", "Je compte : un, deux, trois, quatre, cinq, six… et moi : sept. Sept personnes. Fermez la porte !",
  "I count: one, two, three, four, five, six… and me: seven. Seven people. Close the door!")
L("ISI", "À Planpraz, nous avons changé de cabine. Et maintenant… on monte encore ?", "At Planpraz we changed cabins. And now… we go up again?",
  "Grips his umbrella.")
L("JOL", "Oui, monsieur. De Planpraz au Brévent. Et ici, il n'y a pas de pylône. Pas un !", "Yes, sir. From Planpraz to the Brévent. And here there's no pylon. Not one!")
L("JOL", "Mille trois cent vingt mètres de vide !", "Thirteen hundred and twenty metres of empty air!", "Delighted with the effect.",
  "Pas de pylône. Mille trois cent vingt mètres de vide !")
L("ISI", "Le vide… Ne regardez pas en bas, Ménard. Ne regardez pas en bas…", "Empty air… Don't look down, Ménard. Don't look down…",
  "Shuts his eyes and holds his umbrella in both hands like a lifebelt.")
Q("Entre Planpraz et le Brévent, il y a combien de pylônes ?", "Between Planpraz and the Brévent, how many pylons are there?",
  [o("zéro : pas de pylône", "🕳️"), o("un pylône", "🗼"), o("trois pylônes", "🗼")], 0,
  "Non… Monsieur Joly dit : pas de pylône. Pas un !", "No… Mr Joly says: no pylon. Not one!")
L("COL", "Monsieur ! Et là-haut, au plafond, c'est quoi ?", "Sir! And up there, on the ceiling, what's that?", "Points at a square hatch in the ceiling.")
L("JOL", "C'est la trappe. Pour monter sur le toit de la cabine. Pour réparer le câble.", "It's the hatch. For climbing onto the roof of the cabin. For repairing the cable.")
L("JOL", "Moi seul, je monte sur le toit. Et le verrou est toujours fermé. Toujours !", "Only I go up on the roof. And the bolt is always shut. Always!",
  "Taps the little bolt proudly.")
L("COL", "Je peux monter sur le toit ?", "Can I climb onto the roof?")
L("JOL", "Non, mademoiselle !", "No, miss!", "Laughs.")
L("JOL", "Et voici le téléphone. Avec ce téléphone, on parle à la station, en haut. Il marche toujours, même sans courant.", "And here's the telephone. With this telephone you talk to the station, at the top. It always works, even without current.")
L("JOL", "La lampe marche avec le courant du câble. Pas de courant… pas de lumière !", "The lamp runs on the cable's current. No current… no light!")
Q("La trappe, c'est pour… ?", "The hatch is for… ?", [o("monter sur le toit", "⬆️"), o("regarder le vide", "🕳️"), o("ouvrir la fenêtre", "🪟")], 0,
  "Non… La trappe : pour monter sur le toit. Pour réparer le câble.", "No… The hatch: for climbing onto the roof. For repairing the cable.")
L("COL", "Regardez ! Les nuages sont en dessous !", "Look! The clouds are underneath!")
L("ISI", "Je ne regarde pas, Colette. Je ne regarde pas…", "I'm not looking, Colette. I'm not looking…")

SCENES.append(scene("C7-S03", "Le sommet", "17h30", "Il est cinq heures et demie.",
                    {"place": "sommet7", "light": "soir", "who": ["ISI", "MOL", "FEL"]}, music="sommet7"))
L("MOL", "Bienvenue au Brévent ! Deux mille cinq cents mètres. Je suis Mollard, le mécanicien.", "Welcome to the Brévent! Two thousand five hundred metres. I'm Mollard, the mechanic.",
  "A sturdy man in blue work clothes and a cap, a little stiff.")
L("MOL", "Vos valises ? Je les ai montées. Elles sont dans vos chambres.", "Your suitcases? I've carried them up. They're in your rooms.")
L("ISI", "Merci, monsieur. Vous avez monté ma valise… Et moi, je suis monté dans la cabine. Mes jambes tremblent encore !",
  "Thank you, sir. You carried my suitcase up… And I came up in the cabin. My legs are still shaking!", None,
  "Vous avez monté ma valise. Moi, je suis monté… en tremblant !")
L("MOL", "L'hôtel et la station, c'est la même maison. Ici, tout est sous le même toit.", "The hotel and the station are the same building. Here, everything is under one roof.")
L("FEL", "Et moi, c'est Félix ! J'ai dix ans. J'habite ici, au sommet, avec Papa et Maman !", "And I'm Félix! I'm ten. I live here, at the top, with Papa and Maman!",
  "A boy in a red knitted cap and knickerbockers.")
L("FEL", "Demain, je vous montre ma longue-vue. Avec ma longue-vue, je vois tout !", "Tomorrow I'll show you my telescope. With my telescope I see everything!")
S(who=["ISI", "MOL", "FEL", "HEL", "FAU", "DEL", "COL"])
L("HEL", "Edmond ! Enfin ! … Et voici le célèbre inspecteur.", "Edmond! At last! … And here's the famous inspector.",
  "A tall, elegant woman in a fur-trimmed coat and a violet silk scarf.")
L("FAU", "Ma femme, Hélène. Nous sommes arrivés à midi, de Grenoble.", "My wife, Hélène. We arrived at noon, from Grenoble.")
L("HEL", "Oh, la jolie petite fille !", "Oh, what a pretty little girl!", "Bends down and hugs Colette.")
L("COL", "Ça sent la violette !", "That smells of violets!")
L("HEL", "C'est mon parfum. Toujours la violette.", "It's my perfume. Always violet.")
L("HEL", "Pardon. J'ai une migraine. Je vais dans ma chambre.", "Excuse me. I have a migraine. I'm going to my room.")
Q("Le parfum de Madame Faure, c'est… ?", "Madame Faure's perfume is… ?", [o("la violette", "🪻"), o("la rose", "🌹"), o("le tabac", "🚬")], 0,
  "Non… Colette dit : ça sent la violette !", "No… Colette says: it smells of violets!")
S(who=["ISI", "MOL", "FEL", "REY"])
L("REY", "Faure est arrivé ? Bonsoir, monsieur. Armand Rey, ingénieur, de Lyon.", "Has Faure arrived? Good evening, sir. Armand Rey, engineer, from Lyon.",
  "A thin, precise man with a small moustache and a roll of drawings under his arm.")
L("REY", "Vous êtes son garde du corps ? Bonne chance.", "You're his bodyguard? Good luck.", "Dry.")
S(register=True)
L("MOL", "Inspecteur, le registre de l'hôtel. Votre nom, s'il vous plaît.", "Inspector, the hotel register. Your name, please.")
LOOK(plant="The register, engine-drawn: the Faures (Grenoble), Rey (Lyon), Mme Arnaud and her daughter (Paris), the Pelletiers (Paris, in Chamonix since Monday).")
L("ISI", "Monsieur et Madame Faure, de Grenoble. Monsieur Rey, de Lyon. Madame Arnaud et sa fille, de Paris…",
  "Mr and Mrs Faure, from Grenoble. Mr Rey, from Lyon. Mrs Arnaud and her daughter, from Paris…", "Reads down the page.")
L("ISI", "Et Monsieur et Madame Pelletier, de Paris. À Chamonix depuis lundi.", "And Mr and Mrs Pelletier, from Paris. In Chamonix since Monday.",
  "Signs with a flourish.")
S(register=None)
Q("Monsieur et Madame Faure habitent où ?", "Where do Mr and Mrs Faure live?", [o("à Grenoble", "🏙️"), o("à Lyon", "🏙️"), o("à Paris", "🗼")], 0,
  "Non… Regardez le registre : Monsieur et Madame Faure, de Grenoble.", "No… Look at the register: Mr and Mrs Faure, from Grenoble.")

# ======================================================================== ACT II · Saturday morning
SCENES.append(scene("C7-S04", "Au-dessus des nuages", "9h00", "Il est neuf heures.",
                    {"place": "sommet7", "light": "jour", "who": ["ISI", "FEL"]}, music="sommet7"))
L("ISI", "Oh ! Une mer de nuages ! Et au-dessus… le soleil et le mont Blanc !", "Oh! A sea of clouds! And above it… the sun and Mont Blanc!",
  "Steps out on the terrace, dazzled.")
L("FEL", "Bonjour, inspecteur ! Venez ! Ma longue-vue !", "Good morning, inspector! Come! My telescope!", "At a brass telescope on a tripod.")
L("FEL", "Avec ma longue-vue, je vois tout : les skieurs, les chamois, les cabines…", "With my telescope I see everything: skiers, chamois, cabins…")
L("FEL", "Et ce matin, à sept heures, j'ai vu Monsieur Faure. Il a monté un grand sac dans l'escalier. Un long sac, comme ça !",
  "And this morning, at seven, I saw Mr Faure. He carried a big bag up the stairs. A long bag, like this!", "Spreads his arms wide.",
  "Sept heures : Monsieur Faure. Un grand sac. Dans l'escalier.")
L("ISI", "Un grand sac ? À sept heures du matin ? Hmm.", "A big bag? At seven in the morning? Hmm.", "Notes it, half amused.")
S(who=["ISI", "FEL", "COL"], luge=True)
L("COL", "Félix ! La luge !", "Félix! The sled!", "Runs up with a little wooden sled, coughing and laughing.")
S(pose={"COL": "luge"})
L("COL", "Wouuuh ! Je suis descendue !", "Wheee! I went down!", "Slides down the short slope by the terrace, squealing.")
L("FEL", "Colette est descendue en luge ! Et maintenant… qui a monté la luge ?", "Colette went down on the sled! And now… who carried the sled up?",
  "In his best teacher's voice.")
S(pose={"FEL": "luge"})
L("FEL", "C'est moi ! Félix a monté la luge !", "Me! Félix carried the sled up!", "Drags the sled back up the slope, puffing.")
L("COL", "Encore ! … Je suis descendue ! Et la luge ? Qui a monté la luge ?", "Again! … I went down! And the sled? Who carried the sled up?")
L("FEL", "Félix a monté la luge ! Encore moi !", "Félix carried the sled up! Me again!", "Puffing harder.")
L("COL", "Félix… et la luge, elle est montée toute seule ?", "Félix… and the sled, did it go up all by itself?", "Teasing.")
L("FEL", "Non ! Une luge ne monte pas toute seule ! Moi, j'ai monté la luge !", "No! A sled doesn't go up by itself! Me, I carried the sled up!")
S(pose={})
L("ISI", "Est… ou a. Un petit mot. Une grande différence.", "Est… or a. A little word. A big difference.", "Delighted: the old schoolteacher wakes up.")
L("ISI", "Félix est monté : Félix monte. Félix a monté la luge : la luge monte… avec Félix !",
  "Félix went up: Félix goes up. Félix carried the sled up: the sled goes up… with Félix!", None,
  "Félix est monté : il monte. Félix a monté la luge : il porte la luge.")
Q("Félix a monté la luge. Qui porte la luge ?", "Félix carried the sled up. Who carries the sled?",
  [o("Félix", "👦"), o("la luge, toute seule", "🛷"), o("Colette", "👧")], 0,
  "Non… Une luge ne monte pas toute seule. Félix a monté la luge : il porte la luge.", "No… A sled doesn't go up by itself. Félix carried the sled up: he carries it.")
Q("Colette est descendue en luge. Qui descend ?", "Colette went down on the sled. Who goes down?", [o("Colette", "👧"), o("Félix", "👦"), o("l'inspecteur", "🎩")], 0,
  "Non… Colette est descendue : c'est Colette qui descend.", "No… Colette went down: it's Colette who goes down.")
Q("Monsieur Mollard a monté la valise. Qui porte la valise ?", "Mr Mollard carried the suitcase up. Who carries the suitcase?",
  [o("Monsieur Mollard", "🔧"), o("la valise, toute seule", "🧳")], 0,
  "Non… Monsieur Mollard a monté la valise : il porte la valise.", "No… Mr Mollard carried the suitcase up: he carries it.")

SCENES.append(scene("C7-S05", "La salle des machines", "9h30", "Il est neuf heures et demie.",
                    {"place": "machines7", "who": ["ISI", "MOL", "FEL", "COL"], "lever": "haut"}, music="sommet7"))
L("MOL", "Voici la salle des machines. Le cœur du téléphérique !", "Here's the machine room. The heart of the cable car!", "Proud now, wiping his hands on a rag.")
L("MOL", "La grande roue tire le câble. Et le câble tire la cabine.", "The big wheel pulls the cable. And the cable pulls the cabin.")
L("MOL", "Et ce levier : en haut, tout marche. En bas, on arrête tout. La cabine s'arrête… et la lampe s'éteint.",
  "And this lever: up, everything runs. Down, we stop everything. The cabin stops… and the lamp goes out.", None,
  "Le levier en haut : tout marche. En bas : tout s'arrête.")
L("MOL", "Ne touchez jamais le levier ! Jamais !", "Never touch the lever! Never!", "Very serious, to the children.")
L("FEL", "Moi, je ne touche jamais !", "Me, I never touch it!", "Hands behind his back.")
L("MOL", "Avec ce téléphone, je parle à Joly, dans la cabine.", "With this telephone I talk to Joly, in the cabin.")
L("MOL", "Et ce petit escalier monte à l'hôtel. Pour moi, c'est pratique !", "And this little staircase goes up to the hotel. Handy for me!", "Points at a narrow wooden staircase in the corner.")
L("MOL", "Là-haut, il y a une galerie, au-dessus de la cabine. Pour regarder le toit de la cabine.", "Up there is a walkway, above the cabin. For looking at the cabin's roof.",
  "Points up at a narrow iron walkway under the roof beams.")
L("MOL", "Et voici le tableau des clés : la cave, les skis, la porte… et le grenier.", "And here's the key board: the cellar, the skis, the door… and the attic.")
S(keysZoom=True)
LOOK(plant="The key board, engine-drawn: the GRENIER hook is already empty. Nobody remarks on it.")
S(keysZoom=None)
L("COL", "Un grenier ? Il y a un grenier ?", "An attic? There's an attic?")
L("MOL", "Oui, au-dessus de la galerie. Mais personne ne monte au grenier. Il fait moins vingt !", "Yes, above the walkway. But nobody goes up to the attic. It's minus twenty!")
Q("Le levier en bas : qu'est-ce qui se passe ?", "The lever down: what happens?",
  [o("La cabine s'arrête et la lampe s'éteint.", "🔌"), o("La cabine va plus vite.", "💨"), o("Rien.", "🤷")], 0,
  "Non… Monsieur Mollard dit : en bas, on arrête tout. Et la lampe s'éteint.", "No… Mr Mollard says: down, we stop everything. And the lamp goes out.")
S(who=["ISI", "MOL", "FEL", "COL", "MAT"])
L("MAT", "Mollard ! C'est moi. J'ai… euh… le paquet.", "Mollard! It's me. I've got… er… the parcel.",
  "An old guide with a white moustache appears at the back door, a worn leather sack over his shoulder.")
L("MOL", "Chut ! Pas maintenant, Mathurin ! Ce soir, à cinq heures et demie. À la porte de derrière.", "Shh! Not now, Mathurin! This evening, at half past five. At the back door.", "Glances at the inspector, whispering.")
L("COL", "Ça sent le tabac !", "That smells of tobacco!")
L("MAT", "Bonjour, monsieur. Mathurin, guide. Moi, les téléphériques… pfff ! La montagne, c'est à pied !",
  "Good morning, sir. Mathurin, guide. Me, cable cars… pfff! The mountain is for walking!")
L("ISI", "Hmm.", "Hmm.", "One eyebrow up.")
Q("Le sac de Mathurin sent… ?", "Mathurin's sack smells of… ?", [o("le tabac", "🚬"), o("la violette", "🪻"), o("le fromage", "🧀")], 0,
  "Non… Colette dit : ça sent le tabac !", "No… Colette says: it smells of tobacco!")

SCENES.append(scene("C7-S06", "Les skis de monsieur Rey", "10h00", "Il est dix heures.",
                    {"place": "skis7", "who": ["ISI", "REY"], "skiboard": True}, music="sommet7"))
L("REY", "Mes skis ! On a volé mes skis !", "My skis! Someone has stolen my skis!", "Bursts out of the ski room, furious, waving his arms.")
L("ISI", "Calmez-vous, monsieur Rey. Où étaient vos skis ?", "Calm down, Mr Rey. Where were your skis?")
L("REY", "Ici ! Hier soir, à dix heures, ils étaient là, au numéro quatre. Ce matin, à neuf heures et demie : rien !",
  "Here! Last night, at ten, they were there, at number four. This morning, at half past nine: nothing!", None,
  "Hier soir : ici. Ce matin : rien !")
LOOK(plant="The ski board, engine-drawn: slot 4 « M. Rey » is empty.")
L("ISI", "Hmm… Sur le porte-skis, il y a des poils. Des poils gris.", "Hmm… On the ski rack there are hairs. Grey hairs.",
  "Picks a few grey hairs off the rack with two fingers and holds them up to the light.")
L("REY", "Et le plus drôle : la fixation gauche est cassée ! Qui vole des skis cassés ?", "And the funny part: the left binding is broken! Who steals broken skis?")
L("ISI", "Quelqu'un… qui ne skie pas.", "Someone… who doesn't ski.", "Very quietly. Both eyebrows up.")
S(who=["ISI", "REY", "FEL", "COL", "DEL", "FAU"])
L("ISI", "Qui est venu ici, ce matin ?", "Who came here this morning?")
L("DEL", "Moi ? À sept heures et demie, je cherchais le petit déjeuner. C'est tout.", "Me? At half past seven I was looking for breakfast. That's all.", "Smooth.")
L("COL", "Maman, à sept heures et demie, tu étais dans le couloir. Devant la chambre de Monsieur Faure…",
  "Mummy, at half past seven you were in the corridor. In front of Mr Faure's room…")
L("DEL", "Chut, Colette !", "Shh, Colette!")
L("FEL", "Et à sept heures, Monsieur Faure a monté un grand sac. Je l'ai vu !", "And at seven, Mr Faure carried a big bag up. I saw him!")
L("FAU", "Mes instruments ! Je mesure le vent, sur le toit de la station. Je suis ingénieur !", "My instruments! I measure the wind, on the station roof. I'm an engineer!",
  "Laughs, a bit too loud.")
L("FAU", "Et les skis ? Moi, je ne skie pas. Les skis, pour moi : non merci !", "And skis? Me, I don't ski. Skis, for me: no thank you!")
L("REY", "Bien sûr. Faure ne skie pas. Faure ne fait rien. Faure parle !", "Of course. Faure doesn't ski. Faure doesn't do anything. Faure talks!", "Sour.")
Q("Les skis de Monsieur Rey : la fixation est… ?", "Mr Rey's skis: the binding is… ?", [o("cassée", "🔩"), o("neuve", "✨")], 0,
  "Non… Monsieur Rey dit : la fixation gauche est cassée.", "No… Mr Rey says: the left binding is broken.")
Q("Sur le porte-skis, l'inspecteur trouve… ?", "On the ski rack, the inspector finds… ?", [o("des poils gris", "🐺"), o("du tabac", "🚬"), o("du parfum", "🪻")], 0,
  "Non… Regardez : des poils gris.", "No… Look: grey hairs.")
L("ISI", "Des skis cassés… un grand sac… des poils gris. Pour le moment, c'est un mystère.", "Broken skis… a big bag… grey hairs. For now, it's a mystery.")
L("REY", "Un mystère ? Et mes skis ?", "A mystery? And my skis?")
L("ISI", "Patience, monsieur Rey. Patience.", "Patience, Mr Rey. Patience.")
L("FAU", "Allez ! Tout le monde en bas ! Le déjeuner du maire, à midi et demi ! Hélène reste ici, avec sa migraine.",
  "Come on! Everybody down! The mayor's lunch, at half past twelve! Hélène is staying here, with her migraine.")

SCENES.append(scene("C7-S07", "Le déjeuner du maire", "12h30", "Il est midi et demi.",
                    {"place": "restaurant7", "who": ["ISI", "FAU", "REY", "DEL", "COL"]}, music="dejeuner7"))
L("ISI", "Une truite aux amandes… Délicieux !", "Trout with almonds… Delicious!",
  "A warm Chamonix hotel dining room, Mont Blanc in the window; the mayor at the head of the table.")
L("FAU", "Monsieur le maire ! Mon téléphérique est le meilleur. Le plus moderne !", "Mr Mayor! My cable car is the best. The most modern!", "Stands, glass raised.")
L("REY", "Le plus moderne ? Monsieur Faure, votre câble est trop fin. J'ai fait le calcul.", "The most modern? Mr Faure, your cable is too thin. I've done the calculation.",
  "Unrolls a page of figures on the tablecloth.")
L("FAU", "Mon câble est parfait !", "My cable is perfect!")
L("REY", "Votre téléphérique va tomber, Faure. Et vous avec !", "Your cable car is going to fall, Faure. And you with it!", "Very cold.")
S(who=["ISI", "FAU", "REY", "DEL", "COL", "MAR", "JOS"])
L("JOS", "Oh ! Il a dit : « vous allez tomber » !", "Oh! He said: 'you're going to fall'!", "At the next table, hand over her mouth.")
L("FAU", "Pelletier ! Vous êtes là aussi ?", "Pelletier! You're here too?", "Turns to the honeymooners' table.")
L("FAU", "Dix mille francs, Pelletier. Lundi. Vous avez signé ce papier.", "Ten thousand francs, Pelletier. Monday. You signed this paper.",
  "Waves a small signed paper, then puts it back in the inside pocket of his wolf-fur coat.")
L("MAR", "Lundi… Oui, monsieur Faure.", "Monday… Yes, Mr Faure.", "Very pale.")
L("JOS", "Marcel ? Quel papier ?", "Marcel? What paper?")
L("MAR", "Rien, ma chérie. Rien.", "Nothing, darling. Nothing.")
Q("Le papier de Marcel est où ?", "Where is Marcel's paper?",
  [o("dans le manteau de Monsieur Faure", "🧥"), o("dans la poche de Marcel", "👖"), o("sur la table", "🍽️")], 0,
  "Non… Monsieur Faure met le papier dans son manteau.", "No… Mr Faure puts the paper in his coat.")
L("DEL", "Monsieur Faure, vous avez peur ?", "Mr Faure, are you afraid?", "Notebook open.")
L("FAU", "Peur ? Avec l'inspecteur Ménard ? Non !", "Afraid? With Inspector Ménard here? No!")
L("DEL", "Et vous avez une assurance ? Une assurance pour… un accident ?", "And do you have insurance? Insurance for… an accident?")
L("FAU", "Quelle question ! Vous êtes journaliste… ou quoi ?", "What a question! Are you a journalist… or what?", "Laughs, but his eyes don't.")
L("COL", "Maman pose toujours des questions. C'est son travail. Elle écrit des rapports pour un monsieur, à Paris…",
  "Mummy always asks questions. It's her job. She writes reports for a man in Paris…")
L("DEL", "Chut, Colette ! Mange ta truite.", "Shh, Colette! Eat your trout.")
L("FAU", "Une cigarette, inspecteur ? Du tabac suisse ! Ici, tout le monde fume suisse. La frontière est à côté !",
  "A cigarette, inspector? Swiss tobacco! Here everyone smokes Swiss. The border is next door!", "Offers a silver cigarette case.")
L("ISI", "Non merci. Je ne fume pas.", "No thank you. I don't smoke.")
L("FAU", "Atchoum ! Pardon… La montagne, le froid…", "Atchoo! Sorry… The mountains, the cold…", "Sneezes into a huge handkerchief.")
L("ISI", "À vos souhaits, monsieur Faure.", "Bless you, Mr Faure.")
Q("Monsieur Rey dit : « Votre téléphérique va tomber, Faure. Et… »", "Mr Rey says: 'Your cable car is going to fall, Faure. And…'",
  [o("vous avec !", "🐺"), o("moi avec !", "📐"), o("le maire avec !", "🎖️")], 0,
  "Non… Monsieur Rey dit : et vous avec !", "No… Mr Rey says: and you with it!")

# ======================================================================== ACT IV · Saturday 17:00
SCENES.append(scene("C7-S08", "Planpraz", "17h00", "Il est cinq heures.",
                    {"place": "planpraz7", "light": "soir", "fog": True, "who": CABIN}, music="cable7"))
L("JOS", "Quel brouillard ! On ne voit pas le Brévent !", "What fog! You can't see the Brévent!")
L("JOL", "La dernière cabine ! Montez, s'il vous plaît !", "The last cabin! All aboard, please!")
S(place="cabine7", fog=True, who=CABIN)
L("FAU", "Moi, je m'assois ici, dans le coin. J'ai froid.", "Me, I'll sit here, in the corner. I'm cold.",
  "Settles into the far corner, pulling his huge coat round him.")
L("REY", "Je m'assois à côté de Faure. Pour le surveiller.", "I'll sit next to Faure. To keep an eye on him.", "Dry.")
L("MAR", "Josette et moi, en face.", "Josette and I, opposite.")
L("JOL", "Je compte : un, deux, trois, quatre, cinq, six, sept… et moi : huit. Huit personnes. On part !",
  "I count: one, two, three, four, five, six, seven… and me: eight. Eight people. We're off!")
S(seats=True)
LOOK(plant="The seating plan, engine-drawn: Faure in the far corner under the hatch, Rey beside him, the Pelletiers opposite, Delphine and Colette at the front window, Isidore at the front, Joly by the telephone.")
S(seats=None)
Q("Dans la cabine, il y a combien de personnes ?", "How many people are in the cabin?", [o("sept", "7️⃣"), o("huit", "8️⃣"), o("neuf", "9️⃣")], 1,
  "Non… Monsieur Joly compte : huit. Avec lui.", "No… Mr Joly counts: eight. Including himself.")
Q("Monsieur Faure est assis à côté de qui ?", "Who is Mr Faure sitting next to?",
  [o("Monsieur Rey", "📐"), o("Colette", "👧"), o("Monsieur Joly", "🚡")], 0,
  "Non… Regardez le plan : Monsieur Rey est à côté de Monsieur Faure.", "No… Look at the plan: Mr Rey is next to Mr Faure.")
SFX("cable", vol=0.4)
L("COL", "Le brouillard ! On ne voit rien !", "The fog! You can't see anything!")
L("ISI", "Tant mieux. Je ne vois pas le vide.", "All the better. I can't see the drop.", "Eyes firmly shut.")

SCENES.append(scene("C7-S09", "Le noir", "17h12", "Il est cinq heures douze.",
                    {"place": "cabine7", "fog": True, "who": CABIN}, music="noir7"))
SFX("arret", wait=True)
S(dark=True)
L("JOS", "Oh ! Marcel ! Il fait noir !", "Oh! Marcel! It's dark!", "The cabin jolts to a stop, swinging. The lamp goes out.")
L("JOL", "Ne bougez pas ! Restez assis. C'est le courant.", "Don't move! Stay seated. It's the current.")
L("COL", "Maman… j'ai peur.", "Mummy… I'm scared.")
L("DEL", "Je suis là, Colette. Je te tiens.", "I'm here, Colette. I've got you.")
L("ISI", "Un, deux, trois… Respirez, Ménard. Respirez.", "One, two, three… Breathe, Ménard. Breathe.")
SFX("fenetre", wait=True)
L("REY", "Qui a ouvert la fenêtre ?!", "Who opened the window?!", "A window bangs open; an icy wind blows in.")
L("JOL", "Fermez ! Fermez la fenêtre !", "Shut it! Shut the window!")
SFX("clic", wait=True)
L("COL", "Quelqu'un marche sur le toit !", "Someone's walking on the roof!", "A small 'click' above, then something heavy on the roof.")
L("JOL", "Mais non, mademoiselle. C'est le vent.", "No, no, miss. It's the wind.")
SFX("pas-toit", wait=True)
SFX("cri", wait=True)
L("FAU", "Aaaaah !", "Aaaaah!", "A cry, from above and outside, fading into the fog.")
L("JOS", "Il tombe ! Quelqu'un tombe !", "He's falling! Someone's falling!")
L("REY", "Faure ? Faure ! Répondez !", "Faure? Faure! Answer!")
L("JOL", "Allô ! La station ? Ici Joly. Un passager est tombé !", "Hello! The station? Joly here. A passenger has fallen!", "On the telephone, in the dark.")
L("MOL", "Quoi ?! … Attendez. Je… je remets le courant.", "What?! … Wait. I… I'm putting the current back on.", "On the telephone, far away, out of breath.")
Q("Dans le noir, Colette a entendu… ?", "In the dark, Colette heard… ?", [o("des pas sur le toit", "👣"), o("un train", "🚂"), o("une chanson", "🎵")], 0,
  "Non… Colette dit : quelqu'un marche sur le toit !", "No… Colette says: someone's walking on the roof!")

SCENES.append(scene("C7-S10", "Sept", "17h22", "Il est cinq heures vingt-deux.",
                    {"place": "cabine7", "fog": True, "who": ["ISI", "JOL", "REY", "DEL", "COL", "MAR", "JOS"], "window": "open", "seatEmpty": True}, music="noir7"))
SFX("courant")
L("ISI", "La lumière !", "The light!")
L("REY", "Faure ! Faure n'est plus là !", "Faure! Faure isn't here any more!", "Staring at the empty corner beside him.")
L("JOL", "La fenêtre est ouverte !", "The window is open!", "Slams it shut, white as a sheet.")
S(window=None)
L("JOS", "Il est tombé ! Je l'ai vu ! J'ai vu Monsieur Faure tomber par la fenêtre !", "He fell! I saw it! I saw Mr Faure fall out of the window!", "Sobbing into Marcel's shoulder.")
L("ISI", "Vous l'avez vu, madame ? Dans le noir ?", "You saw it, madame? In the dark?", "Gently.")
L("JOS", "Oui ! Je l'ai vu ! J'en suis sûre !", "Yes! I saw it! I'm sure!")
L("DEL", "Le cri… il venait d'en haut. Pas de la fenêtre.", "The cry… it came from above. Not from the window.", "Quietly, frowning up at the ceiling.")
L("JOL", "Je compte… un, deux, trois, quatre, cinq, six… et moi : sept. Sept !", "I count… one, two, three, four, five, six… and me: seven. Seven!")
LOOK(plant="The empty seat under the hatch; seven people.")
L("ISI", "Huit personnes… et maintenant, sept.", "Eight people… and now, seven.")
L("ISI", "Monsieur Faure a peur. Il appelle l'inspecteur Ménard. Et l'inspecteur Ménard est assis… à trois mètres.",
  "Mr Faure is afraid. He calls for Inspector Ménard. And Inspector Ménard is sitting… three metres away.", "Bitter, to himself.")
Q("Maintenant, dans la cabine, il y a combien de personnes ?", "Now how many people are in the cabin?", [o("huit", "8️⃣"), o("sept", "7️⃣"), o("six", "6️⃣")], 1,
  "Non… Monsieur Joly compte : sept.", "No… Mr Joly counts: seven.")
L("REY", "Sous la cabine, il y a quatre cents mètres de vide…", "Under the cabin there are four hundred metres of empty air…", "Hoarse.")

SCENES.append(scene("C7-S11", "La station", "17h30", "Il est cinq heures et demie.",
                    {"place": "sommet7", "light": "nuit", "storm": True, "who": ["ISI", "MOL", "FEL", "HEL"]}, music="tempete7"))
L("MOL", "Un passager est tombé ! Un passager !", "A passenger has fallen! A passenger!", "Runs out of the machine room as the cabin slides into the station.")
L("HEL", "Edmond ! … Edmond est tombé ! Oh non ! Edmond !", "Edmond! … Edmond has fallen! Oh no! Edmond!",
  "Comes running onto the platform in her coat and violet scarf, before the cabin doors have even opened.")
S(who=["ISI", "MOL", "FEL", "HEL", "REY", "DEL", "COL", "MAR", "JOS", "JOL"])
L("REY", "Madame… je suis désolé. Votre mari…", "Madame… I'm sorry. Your husband…")
L("MOL", "Le courant s'est arrêté… Le levier est descendu. Tout seul ! Je ne comprends pas.", "The current stopped… The lever went down. All by itself! I don't understand.",
  "Doesn't look at his son.")
L("FEL", "Papa… ?", "Papa… ?", "Looks at his father strangely, then says nothing.")
L("MOL", "La tempête arrive. Ce soir, pas de cabine. Personne ne descend !", "The storm's coming. No more cabins tonight. Nobody goes down!")
Q("Ce soir, on peut descendre à Chamonix ?", "Can we go down to Chamonix tonight?", [o("Non : la tempête.", "🌨️"), o("Oui : la dernière cabine.", "🚡")], 0,
  "Non… Monsieur Mollard dit : la tempête arrive. Personne ne descend !", "No… Mr Mollard says: the storm's coming. Nobody goes down!")

# ======================================================================== ACT V · Saturday night
SALON = ["ISI", "HEL", "REY", "DEL", "COL", "MAR", "JOS", "MOL", "FEL"]
SCENES.append(scene("C7-S12", "L'ombre sur le toit", "18h30", "Il est six heures et demie.",
                    {"place": "salon7", "light": "nuit", "storm": True, "who": SALON}, music="tempete7"))
SFX("tempete", vol=0.4)
S(who=SALON + ["MAT"])
L("MAT", "J'ai trouvé ça. Sous le câble, plus bas. Sur la neige.", "I found this. Under the cable, further down. On the snow.",
  "The old guide stumbles in out of the storm, snow on his shoulders, holding a huge wolf-fur coat and a fur hat.")
L("HEL", "Le manteau d'Edmond ! Son chapeau !", "Edmond's coat! His hat!", "Dabs her eyes with a violet handkerchief.")
S(coat=True)
L("MAT", "Et à cinq heures et demie, derrière la station, j'ai vu la cabine arriver. Avec la lumière de la station…", "And at half past five, behind the station, I saw the cabin come in. With the station's light…")
L("MAT", "… sur le toit de la cabine, il y avait une ombre. Un homme !", "… on the roof of the cabin there was a shadow. A man!")
L("REY", "Sur le toit ? Vous avez bu, Mathurin !", "On the roof? You've been drinking, Mathurin!")
L("MAT", "Un petit génépi. Pour le froid.", "A little génépi. For the cold.", "Pats the flask in his pocket.")
L("JOS", "Il a bu ! Une ombre sur le toit ! Ha !", "He's been drinking! A shadow on the roof! Ha!")
L("ISI", "Hmm.", "Hmm.", "He doesn't laugh.")
L("HEL", "Et son portefeuille ? Le portefeuille d'Edmond n'est pas dans le manteau !", "And his wallet? Edmond's wallet isn't in the coat!", "Searching the pockets.")
L("ISI", "Les poches sont vides…", "The pockets are empty…")
L("DEL", "Allô, la poste ? Un télégramme pour Paris, s'il vous plaît : « Colis tombé. Je reste. »", "Hello, the post office? A telegram for Paris, please: 'Parcel fallen. Staying on.'",
  "At the wall telephone, low voice.")
L("COL", "Maman, quel colis ?", "Mummy, what parcel?")
L("DEL", "Chut, Colette !", "Shh, Colette!")
L("ISI", "Une lettre… une cabine… et le vide.", "A letter… a cabin… and empty air.", "Stares into the fire.")
L("ISI", "Demain, le brigadier. Ce soir… tout le monde au lit.", "Tomorrow, the police. Tonight… everybody to bed.")
Q("Mathurin a vu… ?", "Mathurin saw… ?", [o("une ombre sur le toit de la cabine, à la station", "👤"), o("Monsieur Faure dans la neige", "❄️"), o("rien", "🤷")], 0,
  "Non… Mathurin dit : à la station, sur le toit de la cabine, il y avait une ombre.", "No… Mathurin says: at the station, on the roof of the cabin, there was a shadow.")
Q("Dans le manteau, il y a le portefeuille ?", "Is the wallet in the coat?", [o("Non : les poches sont vides.", "🫙"), o("Oui.", "👛")], 0,
  "Non… Madame Faure cherche : pas de portefeuille.", "No… Madame Faure looks: no wallet.")

SCENES.append(scene("C7-S13", "Le fantôme", "2h00", "Il est deux heures du matin.",
                    {"place": "salon7", "light": "nuit", "storm": True, "who": ["COL"]}, music="nuit7"))
L("COL", "J'ai soif… Je descends à la cuisine.", "I'm thirsty… I'll go down to the kitchen.", "In her nightdress, tiptoeing down the dark stairs with a candle.")
S(ghost=True)
L("COL", "Oh ! Un fantôme ! Un fantôme gris… avec un jambon !", "Oh! A ghost! A grey ghost… with a ham!", "A grey shape slips across the corridor, a ham under its arm.")
SFX("atchoum", wait=True)
L("COL", "« Atchoum ! » Le fantôme a éternué !", "'Atchoo!' The ghost sneezed!")
S(ghost=False)
L("COL", "Et là… Maman ? Maman sort de la chambre de Monsieur Faure. Avec une lampe !", "And there… Mummy? Mummy's coming out of Mr Faure's room. With a torch!",
  "Her mother, in a dressing gown, a torch in her hand, slips out of a door down the corridor.")
S(who=["COL", "ISI"])
L("ISI", "Colette ? Qu'est-ce que tu fais ? Au lit !", "Colette? What are you doing? Back to bed!", "In the doorway, sleepy, his coat over his pyjamas, bowler hat on.")
L("COL", "Inspecteur ! Un fantôme ! Avec un jambon ! Et il éternue !", "Inspector! A ghost! With a ham! And it sneezes!")
L("ISI", "Tu rêves, Colette. Les fantômes ne mangent pas de jambon. Au lit !", "You're dreaming, Colette. Ghosts don't eat ham. Bed!", "Yawns enormously.")
Q("Le fantôme… ?", "The ghost… ?", [o("éternue", "🤧"), o("chante", "🎵"), o("tousse", "😷")], 0,
  "Non… Colette dit : le fantôme a éternué. Atchoum !", "No… Colette says: the ghost sneezed. Atchoo!")

# ======================================================================== ACT VI · Sunday
SCENES.append(scene("C7-S14", "Le jambon", "8h00", "Il est huit heures.",
                    {"place": "salon7", "light": "jour", "storm": True, "who": ["ISI", "COL", "FEL", "MOL", "HEL", "DEL"], "coat": True}, music="tempete7"))
L("MOL", "Ma femme est furieuse : « Qui a mangé le jambon ? » La moitié du jambon a disparu !",
  "My wife is furious: 'Who ate the ham?' Half the ham has disappeared!", "Comes in from the kitchen.")
L("COL", "C'est le fantôme !", "It's the ghost!")
L("DEL", "Colette, tu as rêvé.", "Colette, you dreamed it.", "Everyone smiles.")
L("COL", "Keuf, keuf !", "Cough, cough!")
L("ISI", "Tu tousses, Colette.", "You're coughing, Colette.")
L("COL", "Moi, je tousse. Je n'éternue pas ! Le fantôme, lui, il éternue !", "Me, I cough. I don't sneeze! The ghost, he sneezes!")
L("FEL", "Et le plateau de Madame Faure ? Hier soir, Maman a monté un plateau : une soupe, du pain.",
  "And Madame Faure's tray? Last night Maman carried a tray up: soup, bread.")
L("FEL", "Madame Faure a dit : je ne mange pas. Ce matin… le plateau est vide !", "Madame Faure said: I'm not eating. This morning… the tray is empty!")
L("HEL", "J'ai… j'ai eu faim. La nuit. C'est normal.", "I… I got hungry. In the night. It's normal.", "Too quickly.")
Q("Qui tousse ?", "Who coughs?", [o("Colette", "👧"), o("le fantôme", "👻")], 0,
  "Non… Colette dit : moi, je tousse. Le fantôme, lui, il éternue.", "No… Colette says: me, I cough. The ghost, he sneezes.")
Q("Le plateau de Madame Faure, ce matin, est… ?", "Madame Faure's tray, this morning, is… ?", [o("vide", "🫙"), o("plein", "🍲")], 0,
  "Non… Félix dit : le plateau est vide.", "No… Félix says: the tray is empty.")

SCENES.append(scene("C7-S15", "Le brigadier", "10h00", "Il est dix heures.",
                    {"place": "salon7", "light": "jour", "storm": True, "who": ["ISI", "GAI", "REY", "MAR", "JOS", "COL", "DEL"], "coat": True}, music="enquete7"))
L("GAI", "Brigadier Gaillard, gendarmerie de Chamonix ! Le vent s'est arrêté une heure. Je suis monté avec la cabine.",
  "Sergeant Gaillard, Chamonix gendarmerie! The wind dropped for an hour. I came up with the cabin.",
  "A broad gendarme in a dark cape and kepi, snow on his moustache.")
L("GAI", "Un homme est tombé, hein ? Bon. Qui était à côté de la fenêtre ?", "A man fell, eh? Right. Who was next to the window?")
L("REY", "Moi, à côté de Faure. Et en face : Monsieur et Madame Pelletier.", "Me, next to Faure. And opposite: Mr and Mrs Pelletier.")
L("GAI", "Pelletier ! Vos gants !", "Pelletier! Your gloves!", "Snatches Marcel's gloves and peers at them.")
L("GAI", "Des poils gris ! Des poils de loup ! Comme le manteau de Monsieur Faure !", "Grey hairs! Wolf hairs! Like Mr Faure's coat!")
L("GAI", "Et dans votre poche… ce papier : « Je dois dix mille francs à Monsieur Faure. Marcel Pelletier. » Voilà le motif !",
  "And in your pocket… this paper: 'I owe Mr Faure ten thousand francs. Marcel Pelletier.' There's the motive!")
L("JOS", "Marcel… Dans le noir, tu as lâché ma main. Pendant une minute !", "Marcel… In the dark, you let go of my hand. For a minute!", "Horrified.")
L("GAI", "Monsieur Pelletier, je vous arrête !", "Mr Pelletier, I'm arresting you!")
L("ISI", "Un moment, brigadier.", "One moment, sergeant.", "Raises his umbrella like a schoolmaster's pointer.")
Q("Monsieur Faure est tombé par la fenêtre ? Dans le noir, Colette a entendu… ?", "Did Mr Faure fall out of the window? In the dark, Colette heard… ?",
  [o("des pas sur le toit", "👣"), o("un train", "🚂"), o("rien", "🤷")], 0,
  "Non… Souvenez-vous : dans le noir, Colette a dit : quelqu'un marche sur le toit !", "No… Remember: in the dark, Colette said: someone's walking on the roof!")
Q("Et le cri, il venait d'où ?", "And the cry, where did it come from?", [o("d'en haut", "⬆️"), o("de la fenêtre", "🪟"), o("de la porte", "🚪")], 0,
  "Non… Madame Arnaud a dit : le cri venait d'en haut.", "No… Mrs Arnaud said: the cry came from above.")
L("GAI", "Des pas sur le toit ? Un cri en haut ? Bah !", "Steps on the roof? A cry from above? Bah!")
L("MAR", "D'accord ! D'accord ! J'ai pris mon papier. C'est tout !", "All right! All right! I took my paper. That's all!", "Bursts out.")
L("MAR", "Dans le noir, j'ai touché le manteau. Il était sur le banc. Vide ! Personne dedans !", "In the dark, I touched the coat. It was on the bench. Empty! Nobody inside it!")
L("MAR", "J'ai pris mon papier dans la poche. Et puis… le manteau est monté. Tout seul ! Vers le plafond !",
  "I took my paper from the pocket. And then… the coat went up. All by itself! Towards the ceiling!", "Still frightened by the memory.")
L("GAI", "Le manteau est monté tout seul ? Ha ! Et moi, je suis le président de la République !", "The coat went up all by itself? Ha! And I'm the President of the Republic!")
L("ISI", "Un manteau ne monte pas tout seul, brigadier. Est monté… ou… quelqu'un a monté le manteau.",
  "A coat doesn't go up by itself, sergeant. Went up… or… someone carried the coat up.", "Eyebrow.")
Q("Le manteau est monté. Pourquoi ?", "The coat went up. Why?",
  [o("Quelqu'un a monté le manteau.", "🙋"), o("Le manteau est monté tout seul.", "🧥"), o("C'est le vent.", "🌬️")], 0,
  "Non… Une luge ne monte pas toute seule. Un manteau non plus !", "No… A sled doesn't go up by itself. Nor does a coat!")
L("GAI", "Bon. Je ne vous arrête pas, Pelletier… pour le moment. Ne quittez pas l'hôtel. Et ce papier, je le garde.", "All right. I'm not arresting you, Pelletier… for now. Don't leave the hotel. And this paper, I'm keeping it.")
L("JOS", "Marcel… dix mille francs ? Le casino ?", "Marcel… ten thousand francs? The casino?")
L("MAR", "Pardon, Josette.", "I'm sorry, Josette.", "Head down.")
S(who=["ISI", "GAI", "MAT", "COL", "DEL", "REY"])
L("GAI", "Alors, qui ? Le portefeuille de Monsieur Faure a disparu ! Qui a trouvé le manteau ? Vous, Mathurin !",
  "So who? Mr Faure's wallet has disappeared! Who found the coat? You, Mathurin!")
L("GAI", "Un vieux guide. Pas d'argent. Il déteste les téléphériques. Mathurin, votre sac !", "An old guide. No money. He hates cable cars. Mathurin, your sack!")
L("MAT", "Mon sac ? Non !", "My sack? No!", "Clutches his old leather sack.")
S(sac=True)
L("GAI", "Ah ah ! … Du tabac ? Du tabac suisse ?", "Aha! … Tobacco? Swiss tobacco?", "Pulls out packets of cigarettes with foreign labels.")
L("COL", "Ça sent le tabac !", "That smells of tobacco!")
L("MAT", "Bon… oui. Je suis contrebandier. Pas voleur ! Le portefeuille, je ne l'ai jamais vu.", "All right… yes. I'm a smuggler. Not a thief! The wallet, I've never seen it.")
L("MAT", "Et l'ombre sur le toit… je n'ai pas rêvé ! Quand la cabine est arrivée, il y avait un homme sur le toit !", "And the shadow on the roof… I didn't dream it! When the cabin came in, there was a man on the roof!")
Q("Mathurin est… ?", "Mathurin is… ?", [o("contrebandier, pas voleur", "🚬"), o("voleur", "👛"), o("ingénieur", "📐")], 0,
  "Non… Mathurin dit : je suis contrebandier. Pas voleur !", "No… Mathurin says: I'm a smuggler. Not a thief!")
S(sac=None)
L("GAI", "Du tabac ? … Quel tabac ? Je ne vois rien. Aujourd'hui, je cherche un homme. Pas du tabac.",
  "Tobacco? … What tobacco? I don't see anything. Today I'm looking for a man. Not tobacco.", "Pushes the packets back into the sack, looking at the ceiling.")
L("GAI", "Alors, inspecteur ? Qu'est-ce qui s'est passé ?", "So, inspector? What happened?")
L("ISI", "Je ne sais pas encore, brigadier. Mais je vais trouver.", "I don't know yet, sergeant. But I'm going to find out.", "Takes out his notebook.")
L("GAI", "Voici les affaires de Monsieur Faure. Sa sacoche, ses papiers. Cherchez, inspecteur !", "Here are Mr Faure's things. His satchel, his papers. Search, inspector!", "Drops the fat leather satchel on the table.")

# ======================================================================== HUB
HUB_WHO = ["HEL", "REY", "DEL", "MOL", "FEL", "COL", "JOL"]
INVESTIGATION = {
    "render": {"place": "salon7", "light": "jour", "storm": True, "time": "11h00", "who": ["ISI"] + HUB_WHO, "coat": True},
    "intro": {"id": "C7-HUB-ISI-01", "who": "ISI", "fr": "Dimanche, onze heures. Dehors, la tempête. Ici, tout le monde. Posez des questions. Regardez. Et avec le carnet : réfléchissez !",
              "en": "Sunday, eleven o'clock. Outside, the storm. In here, everyone. Ask questions. Look. And with the notebook: think!"},
    "asks": {
        "ou": {"id": "C7-HUB-ISI-OU", "fr": "Hier, à cinq heures, vous étiez où ?", "en": "Yesterday at five, where were you?", "icon": "📍", "label": "Où ?"},
        "quoi": {"id": "C7-HUB-ISI-QUOI", "fr": "Qu'est-ce que vous avez fait ?", "en": "What did you do?", "icon": "✋", "label": "Quoi ?"},
        "qui": {"id": "C7-HUB-ISI-QUI", "fr": "Vous avez vu quoi ? Vous avez entendu quoi ?", "en": "What did you see? What did you hear?", "icon": "👀", "label": "Qui ?"},
    },
    "people": {
        "HEL": {
            "ou": {"id": "C7-HUB-HEL-OU", "fr": "À cinq heures ? Dans ma chambre. Avec ma migraine. Toute la soirée.", "en": "At five? In my room. With my migraine. All evening.", "clue": "HEL_CHAMBRE"},
            "quoi": {"id": "C7-HUB-HEL-QUOI", "fr": "J'ai dormi un peu. Puis j'ai entendu : « Un passager est tombé ! » Et j'ai couru.", "en": "I slept a little. Then I heard: 'A passenger has fallen!' And I ran."},
            "qui": {"id": "C7-HUB-HEL-QUI", "fr": "Personne. J'étais seule.", "en": "Nobody. I was alone."},
        },
        "REY": {
            "ou": {"id": "C7-HUB-REY-OU", "fr": "Dans la cabine. À côté de Faure.", "en": "In the cabin. Next to Faure."},
            "quoi": {"id": "C7-HUB-REY-QUOI", "fr": "Dans le noir, j'ai entendu la fenêtre. Puis le cri. J'ai appelé Faure. Pas de réponse.", "en": "In the dark I heard the window. Then the cry. I called Faure. No answer."},
            "qui": {"id": "C7-HUB-REY-QUI", "fr": "Avant le noir, Faure était nerveux. Il regardait sa montre. Toujours sa montre !", "en": "Before the dark, Faure was nervous. He kept looking at his watch. Always his watch!"},
        },
        "DEL": {
            "ou": {"id": "C7-HUB-DEL-OU", "fr": "Dans la cabine, avec Colette. Devant.", "en": "In the cabin, with Colette. At the front."},
            "quoi": {"id": "C7-HUB-DEL-QUOI", "fr": "Dans le noir, j'ai tenu Colette. Et le cri… il venait d'en haut. Pas de la fenêtre. J'en suis sûre.", "en": "In the dark I held Colette. And the cry… it came from above. Not from the window. I'm sure of it.", "clue": "CRI_HAUT"},
            "qui": {"id": "C7-HUB-DEL-QUI", "fr": "Je n'ai rien vu. Il faisait noir. Mais Colette a dit : « Quelqu'un marche sur le toit ! »", "en": "I didn't see anything. It was dark. But Colette said: 'Someone's walking on the roof!'"},
        },
        "MOL": {
            "ou": {"id": "C7-HUB-MOL-OU", "fr": "Dans la salle des machines. Toute la soirée. Je n'ai pas quitté la salle.", "en": "In the machine room. All evening. I didn't leave the room.", "clue": "MOL_SALLE"},
            "quoi": {"id": "C7-HUB-MOL-QUOI", "fr": "À cinq heures douze, le levier est descendu. Tout seul ! J'ai téléphoné à Joly. Puis j'ai remis le courant.", "en": "At twelve minutes past five, the lever went down. All by itself! I telephoned Joly. Then I put the current back on."},
            "qui": {"id": "C7-HUB-MOL-QUI", "fr": "Personne. Félix était à la longue-vue.", "en": "Nobody. Félix was at the telescope."},
        },
        "FEL": {
            "ou": {"id": "C7-HUB-FEL-OU", "fr": "Dans l'entrée. Puis sur la terrasse, à la longue-vue. Mais avec le brouillard, je n'ai rien vu.", "en": "In the hall. Then on the terrace, at the telescope. But with the fog, I didn't see anything."},
            "quoi": {"id": "C7-HUB-FEL-QUOI", "fr": "À cinq heures dix, dans l'entrée, Papa a monté la malle de Madame Faure. Et Madame Faure, elle, est descendue. Par le petit escalier.", "en": "At ten past five, in the hall, Papa carried Madame Faure's trunk up. And Madame Faure went down. By the little staircase.", "clue": "FEL_MALLE"},
            "qui": {"id": "C7-HUB-FEL-QUI", "fr": "Samedi matin, à sept heures, Monsieur Faure a monté un grand sac. Vers le grenier !", "en": "On Saturday morning, at seven, Mr Faure carried a big bag up. Towards the attic!", "clue": "FEL_SAC"},
        },
        "COL": {
            "ou": {"id": "C7-HUB-COL-OU", "fr": "Dans la cabine, avec Maman.", "en": "In the cabin, with Mummy."},
            "quoi": {"id": "C7-HUB-COL-QUOI", "fr": "Dans le noir, j'ai entendu des pas. Sur le toit ! Toc, toc, toc. Personne ne me croit !", "en": "In the dark I heard footsteps. On the roof! Thump, thump, thump. Nobody believes me!", "clue": "PAS_TOIT"},
            "qui": {"id": "C7-HUB-COL-QUI", "fr": "Cette nuit, j'ai vu le fantôme. Il avait un jambon. Il a éternué ! Et après, Maman est sortie de la chambre de Monsieur Faure. Avec une lampe.",
                    "en": "Last night I saw the ghost. It had a ham. It sneezed! And afterwards Mummy came out of Mr Faure's room. With a torch.", "clue": "COL_NUIT"},
        },
        "JOL": {
            "ou": {"id": "C7-HUB-JOL-OU", "fr": "Dans la cabine, devant, au téléphone.", "en": "In the cabin, at the front, by the telephone."},
            "quoi": {"id": "C7-HUB-JOL-QUOI", "fr": "Dans le noir, j'ai dit : restez assis ! Puis le cri. Alors, j'ai téléphoné à la station.", "en": "In the dark I said: stay seated! Then the cry. So I telephoned the station."},
            "qui": {"id": "C7-HUB-JOL-QUI", "fr": "Personne n'est sorti par la porte. Et la trappe… le verrou est toujours fermé. Toujours !", "en": "Nobody went out by the door. And the hatch… the bolt is always shut. Always!", "clue": "JOL_VERROU"},
        },
    },
    "objects": [
        {"id": "manteau", "word": "manteau", "label": "le manteau",
         "say": {"id": "C7-HUB-OBJ-MANTEAU", "fr": "Le manteau de Monsieur Faure. Un grand manteau de loup. Les poches sont vides : pas de portefeuille. Pas de papier.",
                 "en": "Mr Faure's coat. A big wolf-fur coat. The pockets are empty: no wallet. No paper."}, "clue": "MANTEAU"},
        {"id": "cabine", "word": "cabine", "label": "la cabine",
         "say": {"id": "C7-HUB-OBJ-CABINE", "fr": "La cabine, à la station. La fenêtre s'ouvre de l'intérieur. Une fenêtre ne s'ouvre pas toute seule.",
                 "en": "The cabin, in the station. The window opens from the inside. A window doesn't open by itself."}, "clue": "FENETRE_INT"},
        {"id": "toit", "word": "toit", "label": "le toit de la cabine",
         "say": {"id": "C7-HUB-OBJ-TOIT", "fr": "De la galerie, je regarde le toit de la cabine. Il y a du givre. Et dans le givre… des pas ! Des pas d'homme !",
                 "en": "From the walkway I look at the roof of the cabin. There's frost. And in the frost… footprints! A man's footprints!"}, "clue": "TOIT_PAS"},
        {"id": "levier", "word": "levier", "label": "le levier",
         "say": {"id": "C7-HUB-OBJ-LEVIER", "fr": "Le levier de la salle des machines. En haut, tout marche. En bas, tout s'arrête. Hmm… un parfum ?",
                 "en": "The machine-room lever. Up, everything runs. Down, everything stops. Hmm… a perfume?"}, "clue": "LEVIER"},
        {"id": "cles", "word": "cle", "label": "le tableau des clés",
         "say": {"id": "C7-HUB-OBJ-CLES", "fr": "Le tableau des clés. La cave, les skis, la porte… Et le grenier ? La clé du grenier n'est pas là !",
                 "en": "The key board. The cellar, the skis, the door… And the attic? The attic key isn't there!"}, "clue": "CLE_GRENIER"},
        {"id": "lettre", "word": "lettre", "label": "la lettre et l'enveloppe",
         "say": {"id": "C7-HUB-OBJ-LETTRE", "fr": "La lettre : « Si vous montez samedi, vous ne descendrez pas. » Pas de nom. Et l'enveloppe ?",
                 "en": "The letter: 'If you go up on Saturday, you won't come down.' No name. And the envelope?"}, "clue": "LETTRE",
         "back": {"id": "C7-HUB-OBJ-LETTRE-B", "fr": "L'enveloppe ! Dans la sacoche de Monsieur Faure. Il a dit : « Je l'ai jetée. » Non ! Le tampon de la poste : Grenoble, jeudi, huit heures.",
                  "en": "The envelope! In Mr Faure's satchel. He said: 'I threw it away.' No! The postmark: Grenoble, Thursday, eight o'clock."}, "clueBack": "TAMPON"},
        {"id": "registre", "word": "registre", "label": "le registre",
         "say": {"id": "C7-HUB-OBJ-REGISTRE", "fr": "Le registre de l'hôtel. Monsieur et Madame Faure habitent à Grenoble. Monsieur Rey, à Lyon. Madame Arnaud, à Paris. Les Pelletier, à Paris : à Chamonix depuis lundi.",
                 "en": "The hotel register. Mr and Mrs Faure live in Grenoble. Mr Rey, in Lyon. Mrs Arnaud, in Paris. The Pelletiers, in Paris: in Chamonix since Monday."}, "clue": "REGISTRE"},
        {"id": "skis", "word": "ski", "label": "le tableau des skis",
         "say": {"id": "C7-HUB-OBJ-SKIS", "fr": "Le tableau des skis. Numéro quatre : « M. Rey ». Toujours vide. Les skis de Monsieur Rey… toujours pas là.",
                 "en": "The ski board. Number four: 'M. Rey'. Still empty. Mr Rey's skis… still not there."}, "clue": "SKIS_REY"},
    ],
    # order matters: a reaction can need a clue that an earlier reaction gives (tools/playtest.py shows them in this order)
    "show": {
        "FEL_MALLE:MOL": {"id": "C7-HUB-SHOW-MALLE-MOL", "fr": "Félix… Bon. C'est vrai. Madame Faure m'a demandé : « Montez ma malle, s'il vous plaît. » J'ai monté la malle. Cinq minutes. La salle des machines était vide. Quand je suis revenu, le levier était en bas. J'ai pensé : c'est Félix. Alors, je n'ai rien dit.",
                          "en": "Félix… All right. It's true. Madame Faure asked me: 'Carry my trunk up, please.' I carried the trunk up. Five minutes. The machine room was empty. When I came back, the lever was down. I thought: it's Félix. So I said nothing.", "clue": "MOL_AVOUE"},
        "HEL_CHAMBRE:MOL": {"id": "C7-HUB-SHOW-CHAMBRE-MOL", "fr": "Dans sa chambre ? Non. J'ai monté la malle dans sa chambre, à cinq heures dix. Il n'y avait personne.",
                            "en": "In her room? No. I carried the trunk up to her room at ten past five. There was nobody there.", "clue": "CHAMBRE_VIDE"},
        "LEVIER:COL": {"id": "C7-HUB-SHOW-LEVIER-COL", "fr": "Ça sent la violette ! Comme Madame Faure !", "en": "That smells of violets! Like Madame Faure!", "clue": "LEVIER_VIOLETTE"},
        "TOIT_PAS:JOL": {"id": "C7-HUB-SHOW-TOIT-JOL", "fr": "Des pas sur le toit ? … Le verrou ! Je n'ai pas regardé ! … Oh non. Le verrou de la trappe est ouvert.",
                         "en": "Footprints on the roof? … The bolt! I didn't look! … Oh no. The hatch bolt is open.", "clue": "VERROU_OUVERT"},
        "COL_NUIT:DEL": {"id": "C7-HUB-SHOW-NUIT-DEL", "fr": "Colette… Bon. Inspecteur, je ne suis pas journaliste. Je suis inspectrice. À La Prévoyante, une compagnie d'assurance. Voici ma carte.",
                         "en": "Colette… All right. Inspector, I'm not a journalist. I'm an inspector. At La Prévoyante, an insurance company. Here's my card.", "clue": "DEL_PREVOYANTE"},
        "DEL_PREVOYANTE:DEL": {"id": "C7-HUB-SHOW-PREV-DEL", "fr": "Monsieur Faure a pris une assurance chez nous, en janvier. Cinq cent mille francs ! Pour un accident : le double. Pour un suicide : rien. Et l'argent va à Madame Faure. Alors, je suis venue.",
                               "en": "Mr Faure took out insurance with us, in January. Five hundred thousand francs! For an accident: double. For a suicide: nothing. And the money goes to Madame Faure. So I came.", "clue": "ASSURANCE"},
        "ASSURANCE:REY": {"id": "C7-HUB-SHOW-ASSUR-REY", "fr": "Faure a besoin d'argent ? Bien sûr ! Son câble est trop fin. Trois villes ont payé, et Faure n'a rien construit. Au conseil, avec mon calcul, Faure est fini.",
                          "en": "Faure needs money? Of course! His cable is too thin. Three towns have paid, and Faure has built nothing. At the council, with my calculation, Faure is finished.", "clue": "REY_CALCUL"},
        "MOL_AVOUE:FEL": {"id": "C7-HUB-SHOW-AVOUE-FEL", "fr": "Papa ! Je n'ai pas touché le levier ! Jamais !", "en": "Papa! I didn't touch the lever! Never!"},
        "CLE_GRENIER:MOL": {"id": "C7-HUB-SHOW-CLE-MOL", "fr": "La clé du grenier ? … Elle n'est pas au tableau ? Mais personne ne monte au grenier !", "en": "The attic key? … It isn't on the board? But nobody goes up to the attic!"},
        "FEL_SAC:HEL": {"id": "C7-HUB-SHOW-SAC-HEL", "fr": "Un grand sac ? Les instruments d'Edmond. Il mesure le vent.", "en": "A big bag? Edmond's instruments. He measures the wind."},
        "SKIS_REY:REY": {"id": "C7-HUB-SHOW-SKIS-REY", "fr": "Mes skis… Et avec la fixation cassée ! Un voleur qui ne skie pas…", "en": "My skis… And with the broken binding! A thief who doesn't ski…"},
        "TAMPON:HEL": {"id": "C7-HUB-SHOW-TAMPON-HEL", "fr": "Grenoble ? Nous habitons à Grenoble. Et alors ? Tout le monde peut poster une lettre à Grenoble !", "en": "Grenoble? We live in Grenoble. So what? Anyone can post a letter in Grenoble!"},
        "TAMPON:REY": {"id": "C7-HUB-SHOW-TAMPON-REY", "fr": "Jeudi matin ? J'étais à Lyon. Au bureau, avec dix ingénieurs.", "en": "Thursday morning? I was in Lyon. At the office, with ten engineers."},
        "LEVIER_VIOLETTE:HEL": {"id": "C7-HUB-SHOW-VIOL-HEL", "fr": "La violette ? Beaucoup de dames aiment la violette !", "en": "Violets? Lots of ladies like violets!"},
        "CHAMBRE_VIDE:HEL": {"id": "C7-HUB-SHOW-VIDE-HEL", "fr": "Vide ? J'étais… aux toilettes. Oui. Aux toilettes.", "en": "Empty? I was… in the bathroom. Yes. In the bathroom."},
        "CRI_HAUT:REY": {"id": "C7-HUB-SHOW-CRI-REY", "fr": "D'en haut ? … Oui. C'est vrai. Le cri venait d'en haut.", "en": "From above? … Yes. It's true. The cry came from above."},
        "JOL_VERROU:COL": {"id": "C7-HUB-SHOW-VERROU-COL", "fr": "Le verrou ? Moi, j'ai entendu « clic ». En haut !", "en": "The bolt? Me, I heard 'click'. Up above!"},
        "PAS_TOIT:JOL": {"id": "C7-HUB-SHOW-PAS-JOL", "fr": "Des pas ? C'était le vent, mademoiselle.", "en": "Footsteps? It was the wind, miss."},
        "MANTEAU:HEL": {"id": "C7-HUB-SHOW-MANTEAU-HEL", "fr": "Le manteau d'Edmond… Oh, Edmond !", "en": "Edmond's coat… Oh, Edmond!"},
        "default": {"id": "C7-HUB-SHOW-DEF", "fr": "Hmm ? Je ne sais pas.", "en": "Hmm? I don't know."},
    },
}

CLUES = {  # id: (icon, fr, en, label, showable)
    "HEL_CHAMBRE": ("🛏️", "Madame Faure : « À cinq heures, j'étais dans ma chambre. Toute la soirée. »", "Madame Faure: 'At five I was in my room. All evening.'", "la chambre", True),
    "MOL_SALLE": ("⚙️", "Monsieur Mollard : « Je n'ai pas quitté la salle des machines. »", "Mr Mollard: 'I didn't leave the machine room.'", "la salle des machines", True),
    "FEL_MALLE": ("🧳", "Félix : « À cinq heures dix, Papa a monté la malle de Madame Faure. Et Madame Faure est descendue, par le petit escalier. »", "Félix: 'At ten past five, Papa carried Madame Faure's trunk up. And Madame Faure went down, by the little staircase.'", "la malle", True),
    "FEL_SAC": ("🎒", "Félix : samedi, à sept heures, Monsieur Faure a monté un grand sac vers le grenier.", "Félix: on Saturday at seven, Mr Faure carried a big bag up towards the attic.", "le grand sac", True),
    "PAS_TOIT": ("👣", "Colette : dans le noir, des pas sur le toit de la cabine.", "Colette: in the dark, footsteps on the roof of the cabin.", "des pas", True),
    "COL_NUIT": ("👻", "Colette : la nuit, un fantôme avec un jambon. Il éternue. Et Maman sort de la chambre de Monsieur Faure.", "Colette: in the night, a ghost with a ham. It sneezes. And Mummy comes out of Mr Faure's room.", "le fantôme", True),
    "CRI_HAUT": ("⬆️", "Madame Arnaud : le cri venait d'en haut. Pas de la fenêtre.", "Mrs Arnaud: the cry came from above. Not from the window.", "le cri", True),
    "JOL_VERROU": ("🔒", "Monsieur Joly : « Le verrou de la trappe est toujours fermé. »", "Mr Joly: 'The hatch bolt is always shut.'", "le verrou", True),
    "MANTEAU": ("🧥", "Le manteau de Monsieur Faure : les poches sont vides. Pas de portefeuille, pas de papier.", "Mr Faure's coat: the pockets are empty. No wallet, no paper.", "le manteau", True),
    "FENETRE_INT": ("🪟", "La fenêtre de la cabine s'ouvre de l'intérieur.", "The cabin window opens from the inside.", "la fenêtre", False),
    "TOIT_PAS": ("🧊", "Sur le toit de la cabine, dans le givre : des pas d'homme.", "On the roof of the cabin, in the frost: a man's footprints.", "le toit", True),
    "LEVIER": ("🕹️", "Le levier de la salle des machines. Un parfum ?", "The machine-room lever. A perfume?", "le levier", True),
    "CLE_GRENIER": ("🔑", "La clé du grenier n'est pas au tableau.", "The attic key isn't on the board.", "la clé du grenier", True),
    "LETTRE": ("✉️", "La lettre : « Si vous montez samedi, vous ne descendrez pas. »", "The letter: 'If you go up on Saturday, you won't come down.'", "la lettre", False),
    "TAMPON": ("📮", "L'enveloppe est dans la sacoche de Monsieur Faure. Le tampon : Grenoble, jeudi, huit heures.", "The envelope is in Mr Faure's satchel. The postmark: Grenoble, Thursday, eight o'clock.", "le tampon", True),
    "REGISTRE": ("📖", "Le registre : Monsieur et Madame Faure habitent à Grenoble.", "The register: Mr and Mrs Faure live in Grenoble.", "le registre", False),
    "SKIS_REY": ("🎿", "Les skis de Monsieur Rey : toujours pas là.", "Mr Rey's skis: still not there.", "les skis", True),
    "MOL_AVOUE": ("🔧", "Monsieur Mollard a monté la malle de Madame Faure. Cinq minutes, la salle des machines était vide. Après, le levier était en bas.", "Mr Mollard carried Madame Faure's trunk up. For five minutes the machine room was empty. Afterwards, the lever was down.", "Mollard avoue", True),
    "CHAMBRE_VIDE": ("🚪", "À cinq heures dix, dans la chambre de Madame Faure, il n'y avait personne.", "At ten past five there was nobody in Madame Faure's room.", "la chambre vide", True),
    "LEVIER_VIOLETTE": ("🪻", "Colette : le levier sent la violette.", "Colette: the lever smells of violets.", "la violette", True),
    "VERROU_OUVERT": ("🔓", "Le verrou de la trappe est ouvert.", "The hatch bolt is open.", "le verrou ouvert", False),
    "DEL_PREVOYANTE": ("🪪", "Madame Arnaud n'est pas journaliste : elle est inspectrice à La Prévoyante, une compagnie d'assurance.", "Mrs Arnaud isn't a journalist: she's an inspector at La Prévoyante, an insurance company.", "La Prévoyante", True),
    "ASSURANCE": ("📑", "En janvier, Monsieur Faure a pris une assurance : cinq cent mille francs, le double pour un accident, rien pour un suicide. L'argent va à Madame Faure.", "In January Mr Faure took out insurance: five hundred thousand francs, double for an accident, nothing for a suicide. The money goes to Madame Faure.", "l'assurance", True),
    "REY_CALCUL": ("📐", "Monsieur Rey : le câble de Monsieur Faure est trop fin. Trois villes ont payé, et Faure n'a rien construit.", "Mr Rey: Mr Faure's cable is too thin. Three towns have paid, and Faure has built nothing.", "le calcul", False),
}


def ded(did, title, requires, items, **kw):
    d = {"id": did, "title": title, "requires": requires, "items": [
        {"id": f"{did}{chr(97 + i)}", "text": t, "opts": opts, "ans": ans, "hint": hint} for i, (t, opts, ans, hint) in enumerate(items)]}
    d.update(kw)
    return d


DEDUCTIONS = [  # the stems state facts; every conclusion sits in a blank
    ded("K1", "Le cri", ["PAS_TOIT", "CRI_HAUT", "VERROU_OUVERT", "TOIT_PAS", "FENETRE_INT"], [
        ("Entre Planpraz et le Brévent, sous la cabine, il y a ___.", ["le vide", "un pylône", "une gare"], "le vide", "SOUVENIR:C7-S02"),
        ("Dans le noir, Colette a entendu des pas sur le ___.", ["toit", "banc", "quai"], "toit", "PAS_TOIT"),
        ("Le cri venait d'en ___.", ["haut", "bas"], "haut", "CRI_HAUT"),
        ("Monsieur Joly dit : le verrou est toujours fermé. Mais ce matin, le verrou est ___.", ["ouvert", "fermé"], "ouvert", "VERROU_OUVERT"),
        ("Sur le toit de la cabine, dans le givre, il y a des ___.", ["pas d'homme", "skis", "poils gris"], "pas d'homme", "TOIT_PAS"),
        ("Dans le noir, Monsieur Faure ___.", ["est monté sur le toit", "est tombé par la fenêtre", "est sorti par la porte"], "est monté sur le toit", "TOIT_PAS"),
    ]),
    ded("K2", "Le manteau", ["MANTEAU"], [
        ("Dans le noir, Marcel a pris ___ dans le manteau.", ["son papier", "le portefeuille", "la lettre"], "son papier", "SOUVENIR:C7-S15"),
        ("Le manteau était sur le banc. Il était ___.", ["vide", "lourd", "mouillé"], "vide", "SOUVENIR:C7-S15"),
        ("Puis le manteau est parti vers le ___.", ["plafond", "sol", "quai"], "plafond", "SOUVENIR:C7-S15"),
        ("Un manteau ne monte pas tout seul. ___ a monté le manteau.", ["Monsieur Faure", "Marcel", "Le vent"], "Monsieur Faure", "MANTEAU"),
        ("Le portefeuille n'est pas dans le manteau. Il est ___.", ["avec Monsieur Faure", "dans le sac de Mathurin", "dans la neige"], "avec Monsieur Faure", "MANTEAU"),
    ]),
    ded("K3", "Le levier", ["FEL_MALLE", "MOL_AVOUE", "HEL_CHAMBRE", "CHAMBRE_VIDE", "LEVIER_VIOLETTE"], [
        ("À cinq heures dix, Monsieur Mollard a monté ___.", ["la malle de Madame Faure", "la luge", "un plateau"], "la malle de Madame Faure", "FEL_MALLE"),
        ("Pendant cinq minutes, la salle des machines était ___.", ["vide", "pleine"], "vide", "MOL_AVOUE"),
        ("À cinq heures dix, Madame Faure est descendue par ___.", ["le petit escalier", "la fenêtre", "la cabine"], "le petit escalier", "FEL_MALLE"),
        ("Le petit escalier va de l'hôtel à ___.", ["la salle des machines", "la terrasse", "la cuisine"], "la salle des machines", "SOUVENIR:C7-S05"),
        ("Madame Faure dit : « J'étais dans ma chambre. » Mais sa chambre était ___.", ["vide", "fermée", "chaude"], "vide", "CHAMBRE_VIDE"),
        ("Un levier ne descend pas tout seul. ___ a descendu le levier.", ["Quelqu'un", "Le vent", "Le froid"], "Quelqu'un", "MOL_AVOUE"),
        ("Le levier sent la ___.", ["violette", "tabac", "fondue"], "violette", "LEVIER_VIOLETTE"),
        ("La violette, c'est le parfum de ___.", ["Madame Faure", "Madame Arnaud", "Josette"], "Madame Faure", "SOUVENIR:C7-S03"),
    ]),
    ded("K4", "La lettre", ["LETTRE", "TAMPON", "REGISTRE"], [
        ("Monsieur Faure dit : « L'enveloppe ? Je l'ai ___. »", ["jetée", "gardée", "mangée"], "jetée", "SOUVENIR:C7-S01"),
        ("Mais l'enveloppe est dans sa ___.", ["sacoche", "poche", "malle"], "sacoche", "TAMPON"),
        ("Le tampon de la poste : ___, jeudi, huit heures.", ["Grenoble", "Lyon", "Paris"], "Grenoble", "TAMPON"),
        ("Monsieur et Madame Faure habitent à ___.", ["Grenoble", "Lyon", "Paris"], "Grenoble", "REGISTRE"),
        ("Alors, qui a écrit la lettre ? ___.", ["Monsieur Faure", "Monsieur Rey", "Marcel"], "Monsieur Faure", "TAMPON"),
    ]),
    ded("K5", "Les skis volés", ["SKIS_REY", "FEL_SAC", "CLE_GRENIER"], [
        ("Les skis de Monsieur Rey ont une fixation ___.", ["cassée", "neuve"], "cassée", "SOUVENIR:C7-S06"),
        ("Samedi, à sept heures, Monsieur Faure a monté un grand sac vers le ___.", ["grenier", "quai", "restaurant"], "grenier", "FEL_SAC"),
        ("Un grand sac, long comme ça… Dans le sac, il y a ___.", ["des skis", "des instruments", "un jambon"], "des skis", "FEL_SAC"),
        ("La clé du grenier n'est pas au ___.", ["tableau", "restaurant", "train"], "tableau", "CLE_GRENIER"),
    ]),
    ded("K6", "La nuit", ["COL_NUIT"], [
        ("La nuit, le fantôme a mangé du ___.", ["jambon", "fromage", "chocolat"], "jambon", "COL_NUIT"),
        ("Colette tousse. Le fantôme, lui, ___.", ["éternue", "chante", "tousse"], "éternue", "COL_NUIT"),
        ("Le plateau de Madame Faure, ce matin, est ___.", ["vide", "plein"], "vide", "SOUVENIR:C7-S14"),
        ("Un fantôme ne mange pas de jambon. Le fantôme, c'est ___.", ["un homme", "un rêve", "un chat"], "un homme", "COL_NUIT"),
    ]),
    ded("K7", "Pourquoi ?", ["DEL_PREVOYANTE", "ASSURANCE", "REY_CALCUL"], [
        ("Madame Arnaud travaille pour ___.", ["une compagnie d'assurance", "un journal", "la gendarmerie"], "une compagnie d'assurance", "DEL_PREVOYANTE"),
        ("En janvier, Monsieur Faure a pris une assurance : ___ francs.", ["cinq cent mille", "dix mille", "cent"], "cinq cent mille", "ASSURANCE"),
        ("Pour un accident, l'assurance paie le ___. Pour un suicide : rien.", ["double", "quart"], "double", "ASSURANCE"),
        ("L'argent de l'assurance va à ___.", ["Madame Faure", "Monsieur Rey", "Madame Arnaud"], "Madame Faure", "ASSURANCE"),
        ("Monsieur Rey dit : le câble de Monsieur Faure est trop ___.", ["fin", "long", "lourd"], "fin", "REY_CALCUL"),
    ], hideUntilReady=True),
    ded("K8", "Les petits mensonges", ["MOL_AVOUE", "DEL_PREVOYANTE"], [
        ("Marcel a menti : dans le noir, il a pris ___.", ["son papier", "le portefeuille"], "son papier", "SOUVENIR:C7-S15"),
        ("Mathurin a menti : dans son sac, il y a du ___.", ["tabac", "jambon"], "tabac", "SOUVENIR:C7-S15"),
        ("Monsieur Mollard a menti : il a quitté ___.", ["la salle des machines", "la cabine"], "la salle des machines", "MOL_AVOUE"),
        ("Madame Arnaud a menti : elle n'est pas ___.", ["journaliste", "inspectrice"], "journaliste", "DEL_PREVOYANTE"),
        ("Ils ont menti… pour un petit ___. Pas pour un crime.", ["secret", "voyage"], "secret", "SOUVENIR:C7-S15"),
    ], bonus=True, hideUntilReady=True),
]

REUNION = {
    "requires": ["K1", "K2", "K3", "K4", "K5", "K6"],  # K7 (the motive) and the bonus K8 show once these are solved
    "intro": {"id": "C7-REU-ISI-01", "who": "ISI", "fr": "Mesdames, messieurs… Il est six heures. Dehors, la tempête. Ici… la vérité.", "en": "Ladies and gentlemen… It's six o'clock. Outside, the storm. In here… the truth."},
    "qWho": {"id": "C7-REU-Q01", "who": "ISI", "fr": "Samedi, à cinq heures douze, qui a mis le levier en bas ?", "en": "On Saturday at twelve minutes past five, who put the lever down?",
             "opts": ["MOL", "FEL", "HEL", "DEL", "REY", "MAT"], "ans": "HEL"},
    "qWhere": {"id": "C7-REU-Q02", "who": "ISI", "fr": "Et Monsieur Faure… il est où, maintenant ?", "en": "And Mr Faure… where is he now?",
               "opts": [o("sous la neige, au fond du vide", "❄️"), o("en Suisse, avec les contrebandiers", "⛰️"), o("ici, au grenier, au-dessus de nous", "🏚️")], "ans": 2},
    "qMore": [
        {"id": "C7-REU-Q03", "who": "ISI", "fr": "Dans le noir, Monsieur Faure… ?", "en": "In the dark, Mr Faure… ?",
         "opts": [o("est tombé par la fenêtre", "🪟"), o("est monté sur le toit de la cabine", "⬆️"), o("est descendu par la porte", "🚪")], "ans": 1},
        {"id": "C7-REU-Q04", "who": "ISI", "fr": "Et la lettre de menace ? Qui a écrit la lettre ?", "en": "And the threatening letter? Who wrote the letter?",
         "opts": ["REY", "MAR", "FAU", "DEL"], "ans": "FAU"},
        {"id": "C7-REU-Q05", "who": "ISI", "fr": "Pourquoi ?", "en": "Why?",
         "opts": [o("pour l'argent de l'assurance", "💰"), o("pour les skis de Monsieur Rey", "🎿"), o("pour le jambon", "🍖")], "ans": 0},
    ],
    "wrong": {"id": "C7-REU-ISI-W", "who": "ISI", "fr": "Hmm… non. Regardez le carnet.", "en": "Hmm… no. Look at the notebook."},
}

# ======================================================================== FINALE
EVERYONE = ["ISI", "GAI", "HEL", "REY", "DEL", "COL", "MAR", "JOS", "MAT", "MOL", "FEL", "JOL"]
FINALE.append(scene("C7-S16", "La vérité", "18h00", "Il est six heures.",
                    {"place": "salon7", "light": "nuit", "storm": True, "who": EVERYONE, "coat": True}, music="reunion7"))
L("ISI", "Samedi, à cinq heures, huit personnes montent dans la cabine. Et Monsieur Faure s'assoit… sous la trappe.",
  "On Saturday at five, eight people get into the cabin. And Mr Faure sits down… under the hatch.")
L("ISI", "À cinq heures douze, la cabine s'arrête. Le levier est en bas. Qui a mis le levier en bas ?", "At twelve minutes past five, the cabin stops. The lever is down. Who put the lever down?")
L("ISI", "Monsieur Mollard ? Non. Il a monté une malle. La malle de Madame Faure.", "Mr Mollard? No. He carried a trunk up. Madame Faure's trunk.")
L("ISI", "Et pendant ce temps, Madame Faure est descendue. Par le petit escalier. À la salle des machines.", "And meanwhile, Madame Faure went down. By the little staircase. To the machine room.")
L("MOL", "C'est vrai. Et pardon, Félix. J'ai pensé : c'est toi.", "It's true. And I'm sorry, Félix. I thought: it's you.", "Puts a big hand on his son's head.")
L("FEL", "Moi, je ne touche jamais le levier !", "Me, I never touch the lever!")
L("ISI", "Le levier n'est pas descendu tout seul. Madame Faure a descendu le levier. Il sent la violette.",
  "The lever didn't go down by itself. Madame Faure pulled the lever down. It smells of violets.")
L("HEL", "C'est ridicule !", "This is ridiculous!", "Violet handkerchief in hand, but her voice is hard now.")
L("ISI", "Dans le noir, Monsieur Faure ouvre la fenêtre. Bang ! Tout le monde regarde la fenêtre.", "In the dark, Mr Faure opens the window. Bang! Everyone looks at the window.")
L("ISI", "Il pose son manteau sur le banc. Il ouvre le verrou. Clic ! Et il monte sur le toit. Avec son manteau.",
  "He puts his coat down on the bench. He opens the bolt. Click! And he climbs onto the roof. With his coat.")
L("MAR", "Le manteau est monté… avec lui !", "The coat went up… with him!")
L("ISI", "Colette entend des pas sur le toit. Et à la station, Mathurin voit une ombre sur la cabine. Personne ne les croit.", "Colette hears footsteps on the roof. And at the station, Mathurin sees a shadow on the cabin. Nobody believes them.")
L("MAT", "Je n'avais pas bu ! Enfin… pas beaucoup.", "I hadn't been drinking! Well… not much.")
L("ISI", "Sur le toit, Monsieur Faure jette son manteau et son chapeau dans le vide. Et il crie : « Aaaah ! »", "On the roof, Mr Faure throws his coat and his hat into the void. And he cries out: 'Aaaah!'")
L("ISI", "Tout le monde pense : il est tombé. Mais Monsieur Faure n'est pas tombé. Il est monté.", "Everyone thinks: he fell. But Mr Faure didn't fall. He went up.")
L("REY", "Mais… et après ? Il est où ?", "But… and then? Where is he?")
L("ISI", "Il est resté sur le toit, dans le brouillard, jusqu'à la station. Le passager du brouillard !", "He stayed on the roof, in the fog, all the way to the station. The passenger in the fog!")
L("ISI", "Ici, il est passé dans la galerie. Et il est monté au grenier. Avec la clé du tableau.", "Here, he crossed onto the walkway. And he went up to the attic. With the key from the board.")
L("ISI", "Au grenier, il a caché un grand sac. Samedi matin. Et dans le sac… les skis de Monsieur Rey !", "In the attic he had hidden a big bag. On Saturday morning. And in the bag… Mr Rey's skis!")
L("REY", "Mes skis !", "My skis!")
L("ISI", "Pour partir lundi matin, par l'autre côté de la montagne. « Je ne skie pas », dit Monsieur Faure… Il skie. Un peu.", "To leave on Monday morning, down the other side of the mountain. 'I don't ski,' says Mr Faure… He skis. A little.")
L("ISI", "La lettre ? C'est Monsieur Faure. L'enveloppe vient de Grenoble, jeudi. Et il ne l'a pas jetée.", "The letter? It's Mr Faure. The envelope comes from Grenoble, Thursday. And he didn't throw it away.")
L("ISI", "Une lettre de menace, et puis un homme tombe : ce n'est pas un suicide. C'est un crime, ou un accident. Et l'assurance paie !", "A threatening letter, and then a man falls: it isn't suicide. It's a crime, or an accident. And the insurance pays!")
L("ISI", "Pourquoi ? Son câble est trop fin. Il n'a plus d'argent. Et il a une assurance : cinq cent mille francs. Le double pour un accident !",
  "Why? His cable is too thin. He has no money left. And he has insurance: five hundred thousand francs. Double for an accident!")
L("DEL", "Et La Prévoyante ne paie pas.", "And La Prévoyante isn't paying.", "Snaps her notebook shut.")
L("ISI", "Un homme tombe dans le vide. Huit témoins. Et un célèbre inspecteur ! Monsieur Faure n'a pas besoin d'un garde du corps. Il a besoin d'un témoin.",
  "A man falls into the void. Eight witnesses. And a famous inspector! Mr Faure doesn't need a bodyguard. He needs a witness.")
SFX("atchoum", wait=True)
L("COL", "« Atchoum ! » Le fantôme !", "'Atchoo!' The ghost!", "Points at the ceiling: a sneeze came from the trapdoor above.")
L("ISI", "À vos souhaits, monsieur Faure.", "Bless you, Mr Faure.", "Looking up at the ceiling, very politely.")
L("HEL", "… Bravo, inspecteur. Bravo.", "… Well done, inspector. Well done.", "Folds her violet handkerchief. Very cold now.")
L("GAI", "Au grenier ! Vite !", "To the attic! Quick!")

FINALE.append(scene("C7-S17", "Le grenier", "18h15", "Il est six heures et quart.",
                    {"place": "grenier7", "who": ["ISI", "GAI", "MOL", "FAU", "MAT"]}, music="grenier7"))
L("GAI", "Gendarmerie ! Ne bougez pas !", "Gendarmerie! Don't move!", "Climbs up the ladder, kepi first.")
L("FAU", "Restez là ! Je pars !", "Stay back! I'm leaving!",
  "In shirtsleeves and Rey's ski cap, half a ham on a crate behind him, he snaps on Rey's skis by the open snow door.")
SFX("tempete", vol=0.5)
L("ISI", "Monsieur Faure ! Les skis de Monsieur Rey… la fixation est cassée !", "Mr Faure! Mr Rey's skis… the binding is broken!")
L("FAU", "Quoi ?", "What?", "Pushes off into the storm through the snow door.")
SFX("craque", wait=True)
L("FAU", "Aaaah !", "Aaaah!", "The binding snaps. He goes head first into a huge snowdrift. Only his legs stick out.")
L("MAT", "Je vous aide, monsieur. La montagne, c'est à pied !", "Let me help you, sir. The mountain is for walking!", "Pulls him out by the boots.")
L("FAU", "Atchoum !", "Atchoo!", "Covered in snow, sneezing.")
L("ISI", "Monsieur Faure, vous n'êtes pas tombé. Vous êtes monté. Et maintenant… vous descendez. Avec le brigadier.",
  "Mr Faure, you didn't fall. You went up. And now… you're going down. With the sergeant.")
L("GAI", "Edmond Faure, je vous arrête. Et Madame Faure aussi.", "Edmond Faure, I'm arresting you. And Madame Faure too.")
L("FAU", "Hélène… pardon.", "Hélène… I'm sorry.", "Hangs his head.")

FINALE.append(scene("C7-S18", "Lundi", "10h00", "Il est dix heures.",
                    {"place": "sommet7", "light": "jour", "who": ["ISI", "REY", "DEL", "COL", "FEL", "MAR", "JOS", "MAT", "GAI"]}, music="sommet7"))
L("REY", "Le conseil a choisi : mon téléphérique ! Avec un câble… très épais.", "The council has chosen: my cable car! With a very… thick cable.", "Beaming, his skis mended under his arm.")
L("MAR", "Inspecteur… Je vais payer ma dette. Petit à petit. Avec mon travail.", "Inspector… I'm going to pay my debt. Little by little. With my work.")
L("JOS", "Et le casino ? Plus jamais !", "And the casino? Never again!", "Her arm firmly through his.")
L("ISI", "Bravo, Marcel. Dire la vérité, c'est le plus difficile.", "Well done, Marcel. Telling the truth is the hardest thing.")
L("GAI", "Le tabac de Mathurin ? Quel tabac ? Je ne vois rien.", "Mathurin's tobacco? What tobacco? I don't see anything.", "Winks.")
L("MAT", "Merci, brigadier.", "Thank you, sergeant.")
L("DEL", "Inspecteur, à La Prévoyante, nous cherchons des inspecteurs. Vous voulez travailler avec moi ?", "Inspector, at La Prévoyante we're looking for inspectors. Would you like to work with me?")
L("ISI", "Non merci, madame. Je suis professeur.", "No thank you, madame. I'm a teacher.")
L("DEL", "Dommage. Alors… à la prochaine fois, inspecteur.", "Pity. Well then… until next time, inspector.", "A smile: a rival, and maybe a friend.")
L("COL", "Inspecteur ! La luge ! Venez !", "Inspector! The sled! Come on!")
S(pose={"ISI": "luge"}, luge=True)
SFX("luge", wait=True)
L("FEL", "L'inspecteur est descendu en luge !", "The inspector went down on the sled!", "Isidore shoots down the little slope, bowler hat on, umbrella up, yelling.")
L("COL", "Et qui a monté la luge ?", "And who carried the sled up?")
L("ISI", "L'inspecteur… a monté la luge. Ouf !", "The inspector… carried the sled up. Phew!", "Drags the sled back up, puffing, very happy.")
S(pose={})
L("ISI", "Une petite fille, un vieux guide, un petit garçon… Ils avaient raison. Il faut écouter tout le monde.",
  "A little girl, an old guide, a little boy… They were right. You have to listen to everyone.")

FINALE.append(scene("C7-S19", "La fondue", "19h00", "Il est sept heures.",
                    {"place": "fin7", "who": ["ISI", "COL", "FEL", "MOL", "DEL", "REY", "MAT", "MAR", "JOS"]}, music="fin7"))
L("MOL", "Ce soir, une fondue ! Le fromage de la montagne !", "Tonight, a fondue! Mountain cheese!", "The Mollards' kitchen table, a big pot of melted cheese in the middle.")
L("ISI", "Une fondue… Comment ça marche ?", "A fondue… How does it work?")
L("FEL", "Un morceau de pain, sur la fourchette. Dans le fromage. Et on tourne !", "A piece of bread, on the fork. Into the cheese. And you stir!")
L("ISI", "Je tourne… je tourne… Oh ! Le fromage monte… et descend… et monte !", "I stir… I stir… Oh! The cheese goes up… and down… and up!", "A string of cheese a metre long.")
L("COL", "Le fromage est monté tout seul ?", "Did the cheese go up all by itself?")
L("ISI", "Non, Colette. J'ai monté le fromage. Avec ma fourchette !", "No, Colette. I lifted the cheese up. With my fork!", "Triumphant, cheese everywhere.")
L("MAT", "À l'inspecteur !", "To the inspector!", "Raises a little glass.")
L("ISI", "Délicieux. La montagne, c'est à pied… mais la fondue, c'est assis !", "Delicious. The mountain is for walking… but fondue is for sitting!")


def main():
    if OUT.exists() and "--force" not in sys.argv:
        sys.exit(f"{OUT.relative_to(ROOT)} exists: it is the source of truth now. Edit it directly (or pass --force to overwrite).")
    case6 = json.loads((ROOT / "script/case6.json").read_text(encoding="utf-8"))
    chars = {"ISI": case6["characters"]["ISI"]}
    C = lambda name, role, tap, tapEn, emoji, color, pitch, rate, g: {
        "name": name, "role": role, "tap": tap, "tapEn": tapEn, "emoji": emoji, "color": color, "voice": {"pitch": pitch, "rate": rate, "gender": g}}
    chars.update({
        "COL": C("Colette", "la petite fille", "C'est Colette. Elle a huit ans. Elle tousse.", "That's Colette. She's eight. She has a cough.", "👧", "#c0587a", 1.8, 1.05, "f"),
        "FEL": C("Félix", "le fils du mécanicien", "C'est Félix. Il a dix ans. Il habite au sommet du Brévent.", "That's Félix. He's ten. He lives at the top of the Brévent.", "🔭", "#b8432a", 1.6, 1.05, "m"),
        "MOL": C("Monsieur Mollard", "le mécanicien", "C'est Monsieur Mollard, le mécanicien de la station. C'est le papa de Félix.", "That's Mr Mollard, the station mechanic. He's Félix's dad.", "🔧", "#2f5a8a", 0.85, 0.95, "m"),
        "JOL": C("Monsieur Joly", "le conducteur de la cabine", "C'est Monsieur Joly. Il conduit la cabine.", "That's Mr Joly. He runs the cabin.", "🚡", "#3a4a5a", 1.0, 1.0, "m"),
        "FAU": C("Monsieur Faure", "l'ingénieur", "C'est Monsieur Faure. Il est ingénieur. Il fait des téléphériques.", "That's Mr Faure. He's an engineer. He builds cable cars.", "🐺", "#6a6a6a", 0.75, 0.95, "m"),
        "HEL": C("Madame Faure", "la femme de Monsieur Faure", "C'est Madame Faure. Elle aime la violette.", "That's Madame Faure. She loves violets.", "💜", "#6a3a7a", 1.05, 0.95, "f"),
        "REY": C("Monsieur Rey", "l'autre ingénieur", "C'est Monsieur Rey. Il est ingénieur, comme Monsieur Faure. Il est de Lyon.", "That's Mr Rey. He's an engineer, like Mr Faure. He's from Lyon.", "📐", "#3a5a3a", 0.95, 1.0, "m"),
        "DEL": C("Delphine Arnaud", "la journaliste", "C'est Delphine Arnaud. Elle pose beaucoup de questions.", "That's Delphine Arnaud. She asks a lot of questions.", "📝", "#2a3a6a", 1.15, 1.0, "f"),
        "MAR": C("Marcel Pelletier", "le jeune marié", "C'est Marcel. Il est en voyage de noces.", "That's Marcel. He's on his honeymoon.", "💍", "#7a5a3a", 1.05, 1.0, "m"),
        "JOS": C("Josette Pelletier", "la jeune mariée", "C'est Josette. Elle est en voyage de noces avec Marcel.", "That's Josette. She's on her honeymoon with Marcel.", "💐", "#c88a3a", 1.3, 1.05, "f"),
        "MAT": C("Père Mathurin", "le vieux guide", "C'est le père Mathurin. Il est guide. Il n'aime pas les téléphériques.", "That's old Mathurin. He's a mountain guide. He doesn't like cable cars.", "🏔️", "#5a4a2a", 0.7, 0.9, "m"),
        "GAI": C("Brigadier Gaillard", "le gendarme", "C'est le brigadier Gaillard. Il est gendarme à Chamonix.", "That's Sergeant Gaillard. He's a gendarme in Chamonix.", "👮", "#1f2f4f", 0.9, 1.0, "m"),
    })
    W = lambda fr, en, e: {"fr": fr, "en": en, "emoji": e}
    words = {
        "cable": W("le câble", "the cable", "🪢"), "cabine": W("la cabine", "the (cable car) cabin", "🚡"), "pylone": W("le pylône", "the pylon", "🗼"),
        "vide": W("le vide", "the void, the empty drop", "🕳️"), "trappe": W("la trappe", "the hatch", "🔲"), "verrou": W("le verrou", "the bolt", "🔒"),
        "toit": W("le toit", "the roof", "🏠"), "levier": W("le levier", "the lever", "🕹️"), "courant": W("le courant", "the (electric) current", "⚡"),
        "grenier": W("le grenier", "the attic", "🏚️"), "malle": W("la malle", "the trunk (luggage)", "🧳"), "luge": W("la luge", "the sled", "🛷"),
        "longue-vue": W("la longue-vue", "the telescope", "🔭"), "brouillard": W("le brouillard", "the fog", "🌫️"), "tempete": W("la tempête", "the storm", "🌨️"),
        "ski": W("le ski", "the ski", "🎿"), "fixation": W("la fixation", "the (ski) binding", "🔩"), "jambon": W("le jambon", "the ham", "🍖"),
        "tabac": W("le tabac", "the tobacco", "🚬"), "papier": W("le papier", "the paper", "📄"), "assurance": W("l'assurance", "the insurance", "📑"),
        "lettre": W("la lettre", "the letter", "✉️"), "enveloppe": W("l'enveloppe", "the envelope", "📨"), "tampon": W("le tampon", "the postmark", "📮"),
        "registre": W("le registre", "the (hotel) register", "📖"), "manteau": W("le manteau", "the coat", "🧥"), "chapeau": W("le chapeau", "the hat", "🎩"),
        "parfum": W("le parfum", "the perfume", "🌸"), "violette": W("la violette", "the violet (flower)", "🪻"), "fenetre": W("la fenêtre", "the window", "🪟"),
        "telephone": W("le téléphone", "the telephone", "☎️"), "lampe": W("la lampe", "the lamp", "💡"), "cle": W("la clé", "the key", "🔑"),
        "tableau": W("le tableau", "the board", "📋"), "plateau": W("le plateau", "the tray", "🍽️"), "neige": W("la neige", "the snow", "❄️"),
        "montagne": W("la montagne", "the mountain", "⛰️"), "fondue": W("la fondue", "the fondue (melted cheese)", "🫕"), "portefeuille": W("le portefeuille", "the wallet", "👛"),
        "sac": W("le sac", "the bag, the sack", "🎒"), "roue": W("la roue", "the wheel", "⚙️"), "galerie": W("la galerie", "the walkway", "🪜"),
        "givre": W("le givre", "the frost", "🧊"), "valise": W("la valise", "the suitcase", "💼"), "gants": W("les gants", "the gloves", "🧤"),
    }
    times = {"16h30": "Il est quatre heures et demie.", "17h00": "Il est cinq heures.", "17h30": "Il est cinq heures et demie.", "9h00": "Il est neuf heures.",
             "9h30": "Il est neuf heures et demie.", "10h00": "Il est dix heures.", "12h30": "Il est midi et demi.", "17h12": "Il est cinq heures douze.",
             "17h22": "Il est cinq heures vingt-deux.", "18h30": "Il est six heures et demie.", "2h00": "Il est deux heures du matin.", "8h00": "Il est huit heures.",
             "11h00": "Il est onze heures.", "18h00": "Il est six heures.", "18h15": "Il est six heures et quart.", "19h00": "Il est sept heures."}
    case = {
        "meta": {"series": "Les Enquêtes de l'inspecteur Ménard", "case": 7, "title": "Le Passager du brouillard", "level": "A2",
                 "setting": "Chamonix, février 1935. Le téléphérique du Brévent. Au-dessus des nuages, le soleil. En dessous, le brouillard.",
                 "version": "0.1", "saveKey": "passager-du-brouillard-save-v1", "timeIdPrefix": "C7-",
                 "motto": "Est… ou a. Un petit mot. Une grande différence.",
                 "notes": "Source of truth for case 7 (edit this file directly; drafted once by tools/make_case7.py). Every explicit line ID starts with C7-. Deduction items are K1a…, so their engine IDs (DED-K1a) are unique. The evidence is the passé composé with être or avoir (il est monté / il a monté). Clue-critical drawing (the letter and its postmark, the register, the key and ski boards, the seating plan, the dark cabin, the roof prints, the lever) is in game/src/art7.js. Design notes with the solution: script/ideas/passager-du-brouillard.md."},
        "characters": chars,
        "words": words,
        "placeCues": {"gare7": {"music": "chamonix7"}, "cabine7": {"music": "cable7"}, "planpraz7": {"music": "cable7"}, "sommet7": {"music": "sommet7"},
                      "machines7": {"music": "sommet7"}, "skis7": {"music": "sommet7"}, "restaurant7": {"music": "dejeuner7"}, "salon7": {"music": "tempete7"},
                      "grenier7": {"music": "grenier7"}, "fin7": {"music": "fin7"}},
        "music": {"title": "titre7", "hub": "enquete7", "hubAmb": None, "reunion": "reunion7", "end": "fin7"},
        "scenes": SCENES,
        "investigation": INVESTIGATION,
        "clues": {k: {"icon": i, "fr": fr, "en": en, "showable": sh, "label": lab} for k, (i, fr, en, lab, sh) in CLUES.items()},
        "deductions": DEDUCTIONS,
        "reunion": REUNION,
        "finale": FINALE,
        "ui": case6["ui"],
        "bonus": {"id": "K8", "done": "★ Bonus : Les petits mensonges ✔", "todo": "★ Bonus : Les petits mensonges ? (Carnet → Déductions)"},
        "times": times,
    }
    OUT.write_text(json.dumps(case, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(1 for s in SCENES + FINALE for st in s["steps"] if st["t"] in ("line", "q", "look"))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(SCENES)} scenes, {len(FINALE)} finale scenes, {n} story steps, {len(CLUES)} clues, {len(DEDUCTIONS)} deduction sets")


if __name__ == "__main__":
    main()

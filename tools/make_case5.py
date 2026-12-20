#!/usr/bin/env python3
"""One-off generator for the first draft of script/case5.json (L'Affaire du Diable rouge, Martinique, carnival 1935).

The JSON it writes is the source of truth from then on: edit script/case5.json directly and do not re-run this
(it would overwrite those edits). Kept for the record of how the draft was assembled.
    python3 tools/make_case5.py --force

SPOILERS: this file holds the whole solution. Design notes: script/ideas/diable-rouge.md.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "script/case5.json"

SC, FIN = [], []
cur = None


def scene(sid, title, time, say, render, music=None, into=SC):
    global cur
    cur = {"id": sid, "title": title, "time": time, "timeSay": say, "render": render, "steps": []}
    if music:
        cur["music"] = music
    into.append(cur)
    return cur


def L(n, who, fr, en, act=None, simple=None, plant=None):
    st = {"t": "line", "id": f"{cur['id']}-{who}-{n:02d}", "who": who, "fr": fr, "en": en}
    if simple: st["simple"] = simple
    if act: st["act"] = act
    if plant: st["plant"] = plant
    cur["steps"].append(st)


def S(**r):
    cur["steps"].append({"t": "set", "r": r})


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
def w(who): return {"who": who}


JOURS = [o("lundi", "👰"), o("mardi", "😈"), o("mercredi", "🖤")]

# ================================================================ S01 · Sunday, the harbour
scene("C5-S01", "Dimanche · Le port", "10h00", "Il est dix heures.",
      {"place": "port5", "who": ["ISI"], "pose": {"ISI": "umbrella"}, "rain": True})
L(1, "ISI", "Bonjour ! C'est moi, l'inspecteur Ménard.", "Hello! It's me, Inspector Ménard.", "Steps off the gangway of the steamer, in his long grey coat, bowler and scarf.")
L(2, "ISI", "Je suis à la Martinique. À Fort-de-France !", "I'm in Martinique. In Fort-de-France!", "Amazed: palm trees, a turquoise bay, tin roofs.", "La Martinique… Fort-de-France !")
L(3, "ISI", "Aujourd'hui, c'est dimanche. Et c'est le carnaval !", "Today is Sunday. And it's carnival!")
L(4, "ISI", "Il pleut… et il fait chaud ? Impossible !", "It's raining… and it's hot? Impossible!", "A warm tropical shower. He opens his umbrella, sweating under it.")
S(who=["ISI", "ROS"])
L(1, "ROS", "Bonjou, monsieur ! Je suis Rosette. J'ai neuf ans.", "Hello, sir! I'm Rosette. I'm nine.", "A girl in a yellow madras dress runs up, barefoot in the warm rain, laughing.")
L(2, "ROS", "Ici, la pluie est chaude. Ce n'est pas grave !", "Here the rain is warm. It doesn't matter!", "She holds her palms up to the rain.")
L(5, "ISI", "Bonjour, Rosette. Tu es mon guide ?", "Hello, Rosette. Are you my guide?")
L(3, "ROS", "Oui ! Je suis votre guide. Pour le carnaval !", "Yes! I'm your guide. For the carnival!")
S(pose={}, rain=False)
L(4, "ROS", "Vous avez chaud ? Avec ce manteau ?", "Are you hot? With that coat?", "The rain stops as suddenly as it began. The sun blazes.")
L(6, "ISI", "Un Parisien garde son manteau. Toujours.", "A Parisian keeps his coat on. Always.", "With dignity. A drop of sweat runs down his nose.")
Q(1, "Il fait chaud ou il fait froid ?", "Is it hot or is it cold?", [o("Il fait chaud.", "☀️"), o("Il fait froid.", "❄️")], 0,
  "Non… Regardez : le soleil. Il fait chaud !", "No… Look: the sun. It's hot!")
L(5, "ROS", "Écoutez ma chanson ! La chanson du carnaval !", "Listen to my song! The carnival song!", "She skips on the spot, clapping the rhythm.")
L(6, "ROS", "Dimanche : toutes les couleurs !", "Sunday: all the colours!", "Sung, a skipping rhyme.", plant="The days and their colours (the evidence of the case).")
L(7, "ROS", "Lundi : les mariages ! Blanc, blanc, blanc !", "Monday: the weddings! White, white, white!", "Sung.")
L(8, "ROS", "Mardi : rouge, rouge, rouge ! Les diables !", "Tuesday: red, red, red! The devils!", "Sung, pulling a devil face.")
L(9, "ROS", "Mercredi : noir et blanc… et Vaval brûle !", "Wednesday: black and white… and Vaval burns!", "Sung, then a big laugh.")
L(7, "ISI", "Vaval ? Qui est Vaval ?", "Vaval? Who is Vaval?")
L(10, "ROS", "Le roi du carnaval ! Il est grand, très grand. Mercredi soir, il brûle !", "The king of the carnival! He's big, very big. On Wednesday evening, he burns!",
  None, "Vaval : le roi du carnaval. Mercredi soir, il brûle.")
Q(2, "Mardi, c'est quelle couleur ?", "Tuesday is which colour?", [o("rouge", "🔴"), o("blanc", "⚪"), o("noir et blanc", "🖤")], 0,
  "Non… Écoutez : « Mardi : rouge, rouge, rouge ! »", "No… Listen: 'Tuesday: red, red, red!'")
Q(3, "Et les mariages, c'est quel jour ?", "And the weddings are on which day?", JOURS, 0,
  "Non… Écoutez : « Lundi : les mariages ! »", "No… Listen: 'Monday: the weddings!'")
L(8, "ISI", "Et ce tableau ? « Dimanche : bateau du Havre. » C'est mon bateau !", "And this board? 'Sunday: boat from Le Havre.' That's my boat!",
  "Reads the harbour's chalkboard of arrivals, delighted to read French in the sun.", plant="The harbour board: the Guadeloupe schooner comes on Monday.")
L(11, "ROS", "Et lundi : la goélette de la Guadeloupe. Elle est belle, la goélette !", "And Monday: the schooner from Guadeloupe. She's beautiful, the schooner!")
S(who=["ISI", "ROS", "LAR"])
L(1, "LAR", "Inspecteur Ménard ! Bienvenue à Fort-de-France ! Je suis Monsieur Larcher.", "Inspector Ménard! Welcome to Fort-de-France! I'm Monsieur Larcher.",
  "A portly man in a spotless white linen suit, a gold watch chain across his waistcoat, mops his brow and bows.")
L(2, "LAR", "Je suis le trésorier du comité du carnaval : je garde l'argent. Et vous… vous êtes notre juge !", "I'm the treasurer of the carnival committee: I keep the money. And you… you're our judge!",
  None, "Moi : le trésorier. Vous : le juge !")
L(9, "ISI", "Le juge ? Moi ?", "The judge? Me?")
L(3, "LAR", "Le juge de Paris ! Mercredi soir, vous donnez le prix du carnaval.", "The judge from Paris! On Wednesday evening, you give the carnival prize.")
L(4, "LAR", "Le prix : mille francs ! Pour le plus beau groupe.", "The prize: a thousand francs! For the finest group.")
L(10, "ISI", "Mille francs ! Oh là là.", "A thousand francs! Oh my.")
Q(4, "Le prix du carnaval, c'est combien ?", "How much is the carnival prize?", [o("cent francs", "💵"), o("mille francs", "💰"), o("dix francs", "🪙")], 1,
  "Non… Écoutez : « Mille francs ! »", "No… Listen: 'A thousand francs!'")
L(5, "LAR", "Et mercredi, mon neveu arrive. Alcide. Par la goélette de la Guadeloupe.", "And on Wednesday my nephew arrives. Alcide. On the schooner from Guadeloupe.", "Proudly.")
L(11, "ISI", "Et vous ? Vous êtes {prêt} ? Le carnaval commence !", "And you? Are you ready? The carnival is starting!", "To the player, with a wink.")
L(12, "ROS", "Venez, monsieur l'inspecteur ! Au marché !", "Come on, Inspector! To the market!", "Pulls him by the sleeve.")

# ================================================================ S02 · Sunday, the market
scene("C5-S02", "Dimanche · Le marché", "11h30", "Il est onze heures et demie.",
      {"place": "marche5", "who": ["MLU", "ROS", "ISI"], "robe": "etal"})
L(1, "MLU", "Des capes ! Des capes rouges ! Pour mardi !", "Capes! Red capes! For Tuesday!", "A market woman in an orange madras dress and head tie, needle in hand, calling out from her stall hung with red capes.")
L(1, "ROS", "C'est Man Lucie. Ma grand-mère !", "That's Man Lucie. My grandmother!")
L(2, "ROS", "« Man », c'est « madame ». Man Lucie !", "'Man' means 'madame'. Man Lucie!", "Proud to teach the Parisian.")
L(1, "ISI", "Bonjour, Man Lucie.", "Hello, Man Lucie.", "Lifts his bowler.")
L(2, "MLU", "Bonjou, le Parisien ! Vous avez chaud, hein ?", "Hello, Parisian! You're hot, eh?", "Laughing at his coat.")
L(2, "ISI", "Non. … Un peu.", "No. … A little.")
L(3, "MLU", "Je couds les capes des diables. Et les robes. Regardez : la robe de mariée de Monsieur Larcher !", "I sew the devils' capes. And the dresses. Look: Monsieur Larcher's wedding dress!",
  "Shows a huge white wedding dress with a veil, hanging at the back of her stall.", "Je couds les capes… les robes… Et voilà : la robe de Monsieur Larcher !")
L(3, "ISI", "Une robe de mariée ? Pour Monsieur Larcher ?", "A wedding dress? For Monsieur Larcher?")
L(4, "MLU", "Pour lundi ! Lundi, les messieurs portent une robe de mariée. C'est le carnaval !", "For Monday! On Monday the gentlemen wear a wedding dress. It's carnival!")
L(5, "MLU", "Et Monsieur Larcher veut une grande poche. Il dit : « C'est pour mon mouchoir ! »", "And Monsieur Larcher wants a big pocket. He says: 'It's for my handkerchief!'",
  "Shrugs, amused.", plant="The big pocket in the wedding dress.")
L(4, "ISI", "Une mariée avec une poche… Très moderne.", "A bride with a pocket… Very modern.")
Q(1, "La robe de mariée, c'est pour qui ?", "Who is the wedding dress for?", [w("LAR"), w("ISI"), w("ROS")], 0,
  "Non… Écoutez : « la robe de mariée de Monsieur Larcher ».", "No… Listen: 'Monsieur Larcher's wedding dress'.")
S(who=["MLU", "ROS", "SIM", "ISI"])
L(1, "SIM", "Man Lucie ! Mon masque, il est prêt ?", "Man Lucie! My mask, is it ready?", "A lean young man in a straw hat, white shirt and black waistcoat, a clarinet under his arm.")
L(2, "SIM", "Bonjour, monsieur. Je suis Siméon. Je joue de la clarinette.", "Hello, sir. I'm Siméon. I play the clarinet.", "Plays three quick notes of a biguine.")
L(6, "MLU", "Voilà ton masque, Siméon. Avec des miroirs !", "Here's your mask, Siméon. With mirrors!", "Holds up a big red devil mask with cow horns, studded with little round mirrors.")
S(masque=7)
L(3, "ROS", "On compte les miroirs ! Un, deux, trois, quatre, cinq, six, sept !", "Let's count the mirrors! One, two, three, four, five, six, seven!", plant="Siméon's mask has seven mirrors.")
Q(2, "Combien de miroirs ?", "How many mirrors?", [o("six", "6️⃣"), o("sept", "7️⃣"), o("huit", "8️⃣")], 1,
  "Non… Comptez : un, deux, trois…", "No… Count: one, two, three…")
L(7, "MLU", "Sept miroirs. Ce masque est unique !", "Seven mirrors. This mask is unique!", plant="The seven-mirror mask is the only one.")
S(masque=0)
L(3, "SIM", "Mais avec le masque, je ne peux pas jouer. Le masque est trop grand !", "But with the mask on, I can't play. The mask is too big!", "Tries: the clarinet bumps into the mask's chin. Everyone laughs.",
  "Avec le masque… pas de clarinette !")
L(4, "ROS", "Moi, je porte ton masque ! Mardi soir ! S'il te plaît, Siméon !", "I'll wear your mask! On Tuesday evening! Please, Siméon!", "Jumping.")
L(4, "SIM", "D'accord, Rosette. Mardi soir, tu portes mon masque.", "All right, Rosette. On Tuesday evening, you wear my mask.", plant="Rosette will wear Siméon's mask on Tuesday.")
Q(3, "Mardi soir, qui porte le masque de Siméon ?", "On Tuesday evening, who wears Siméon's mask?", [w("ROS"), w("SIM"), w("MLU")], 0,
  "Non… Écoutez : « Rosette, tu portes mon masque. »", "No… Listen: 'Rosette, you wear my mask.'")
L(5, "SIM", "Mardi soir, mon orchestre joue pour le comité. Sous la fenêtre de Monsieur Larcher.", "On Tuesday evening my band plays for the committee. Under Monsieur Larcher's window.")
L(6, "SIM", "L'année dernière, Monsieur Larcher ne paie pas. Il dit : « Demain ! Demain ! »", "Last year Monsieur Larcher doesn't pay. He says: 'Tomorrow! Tomorrow!'",
  "Light, but bitter underneath.", "L'année dernière… pas d'argent. « Demain ! »", plant="Larcher does not pay the musicians.")
L(5, "ROS", "Demain, c'est lundi !", "Tomorrow is Monday!", "Laughing, she hasn't understood.")
L(8, "MLU", "Rosette ! Chut !", "Rosette! Hush!")

# ================================================================ S03 · Sunday, the committee office
scene("C5-S03", "Dimanche · Le bureau", "17h00", "Il est dix-sept heures.",
      {"place": "bureau5", "light": "jour", "who": ["LAR", "ROS", "ISI"], "coffre": "ferme"})
L(1, "LAR", "Voilà mon bureau. Le bureau du comité. En bas, c'est mon magasin de rhum.", "Here's my office. The committee office. Downstairs is my rum warehouse.",
  "An upstairs office: ledgers, a ceiling fan, an iron strongbox, a tall window with a balcony over the street.")
L(1, "ISI", "Du rhum… Ça sent bon !", "Rum… It smells good!", "Sniffs.")
L(2, "LAR", "Et voilà le prix du carnaval : la bourse !", "And here's the carnival prize: the purse!", "Takes a little gold-embroidered purse from his desk.")
S(bourse=True)
L(1, "ROS", "Un petit sac doré ! Il est beau !", "A little golden bag! It's beautiful!")
L(3, "LAR", "Mille francs. Dans le coffre !", "A thousand francs. Into the strongbox!", "Puts the purse in the strongbox and locks it.", plant="Sunday: the purse is in the strongbox.")
S(bourse=False)
L(4, "LAR", "Et la clé… sur ma montre. Toujours !", "And the key… on my watch. Always!", "The small key hangs on his gold watch chain.")
L(2, "ISI", "Toujours ?", "Always?", "One eyebrow up.")
L(5, "LAR", "Toujours ! Ma montre en or et ma clé. Toujours sur moi.", "Always! My gold watch and my key. Always on me.", plant="The only key hangs on Larcher's gold watch.")
Q(1, "Où est la clé du coffre ?", "Where is the strongbox key?", [o("sur la montre", "⌚"), o("dans le coffre", "🧰"), o("sur la table", "🪑")], 0,
  "Non… Regardez : la montre de Monsieur Larcher.", "No… Look: Monsieur Larcher's watch.")
L(6, "LAR", "Et regardez la fenêtre ! Mardi soir, le défilé passe ici. Sous ma fenêtre !", "And look at the window! On Tuesday evening the parade goes by here. Under my window!", "Opens the tall shutters onto the street.")
L(2, "ROS", "Les diables rouges ! Et Siméon, avec son masque ! Sept miroirs !", "The red devils! And Siméon, with his mask! Seven mirrors!", plant="Larcher hears about the seven mirrors.")
L(3, "ISI", "Et le rhum, Monsieur Larcher ? Ça marche ?", "And the rum, Monsieur Larcher? Is business good?", "Polite small talk.")
L(7, "LAR", "Le rhum ? Très bien ! Très, très bien ! Et le carnaval, c'est le carnaval !", "The rum? Very good! Very, very good! And carnival is carnival!",
  "Beaming.", plant="Larcher says the rum trade is doing very well (Alcide will say the opposite).")
L(3, "ROS", "Et lundi, Monsieur Larcher, vous êtes la mariée !", "And on Monday, Monsieur Larcher, you're the bride!", "Giggling.")
L(8, "LAR", "Oui ! La plus belle mariée de Fort-de-France ! Ha ha !", "Yes! The most beautiful bride in Fort-de-France! Ha ha!")
Q(2, "Lundi, Monsieur Larcher porte quoi ?", "On Monday, what does Monsieur Larcher wear?", [o("une robe de mariée", "👰"), o("une cape rouge", "😈"), o("un manteau gris", "🧥")], 0,
  "Non… Lundi, c'est les mariages !", "No… Monday is the weddings!")

# ================================================================ S04 · Monday, the weddings
scene("C5-S04", "Lundi · Les mariages", "10h00", "Il est dix heures.",
      {"place": "rue5", "light": "jour", "crowd": "mariees", "who": ["ISI", "ROS", "LAR", "SIM", "MLU"], "pose": {"LAR": "mariee"}}, music="carnaval")
L(1, "ROS", "Lundi : les mariages ! Regardez, inspecteur !", "Monday: the weddings! Look, Inspector!", "The street is full of men in white wedding dresses and veils, arm in arm with women dressed as grooms.")
L(1, "ISI", "Des messieurs… en robe de mariée ?", "Gentlemen… in wedding dresses?", "Both eyebrows up.")
L(2, "ROS", "Oui ! Les messieurs sont les mariées. C'est drôle !", "Yes! The gentlemen are the brides. It's funny!")
L(1, "LAR", "Bonjour, monsieur le juge ! Je suis la mariée du comité !", "Hello, Mister Judge! I'm the committee's bride!", "Twirls in the white dress Man Lucie made, veil and all; his gold watch chain still shines across the lace.")
L(2, "ISI", "Monsieur Larcher… Une mariée avec une montre en or ?", "Monsieur Larcher… A bride with a gold watch?", plant="The bride wears a gold watch.")
L(2, "LAR", "Une mariée moderne ! Et ma clé est toujours sur ma montre. Ha ha !", "A modern bride! And my key is always on my watch. Ha ha!")
L(1, "MLU", "Regardez ! Le monsieur en gris ! Quel costume !", "Look! The gentleman in grey! What a costume!", "Points at the inspector. The crowd turns.")
L(1, "SIM", "Lundi, le plus beau costume : le Parisien !", "Monday's best costume: the Parisian!", "Plays a fanfare on his clarinet. The crowd applauds.")
L(3, "ISI", "Ce n'est pas un costume. C'est mon manteau.", "It isn't a costume. It's my coat.", "Offended… then he bows a little, all the same.")
Q(1, "Le manteau gris de l'inspecteur… c'est un costume ?", "The inspector's grey coat… is it a costume?", [o("Oui, c'est un costume.", "🎭"), o("Non, c'est son manteau.", "🧥")], 1,
  "Non ! C'est mon manteau. Toujours !", "No! It's my coat. Always!")
L(3, "ROS", "Inspecteur, je joue à cache-cache ! Je me cache… dans l'escalier du magasin !", "Inspector, I'm playing hide-and-seek! I'm hiding… on the warehouse stairs!",
  "Runs off through the open door of the rum warehouse.", plant="Rosette hides on the warehouse stairs.")
S(who=["ISI", "LAR", "SIM", "MLU"])
L(3, "LAR", "Ouf ! La mariée a chaud… Un verre d'eau !", "Phew! The bride is hot… A glass of water!", "Fans himself with his veil and goes into the warehouse.", plant="The bride goes into the warehouse.")
S(who=["ISI", "SIM", "MLU"])
L(2, "SIM", "Musique ! Inspecteur, vous dansez ?", "Music! Inspector, will you dance?", "Strikes up a biguine.")
L(4, "ISI", "Moi ? Danser ? Non. … Bon. Un peu.", "Me? Dance? No. … All right. A little.", "Dances a few very stiff steps, coat buttoned, bowler on.")
L(2, "MLU", "Bravo, le Parisien ! Encore !", "Bravo, Parisian! More!", "Clapping, laughing.")
S(who=["ISI", "SIM", "MLU", "LAR"])
L(4, "LAR", "Me voilà ! Ça va mieux !", "Here I am! That's better!", "Back from the warehouse, cheerful.")
S(who=["ISI", "SIM", "MLU", "LAR", "ROS"])
L(4, "ROS", "Personne ne me trouve ! Je gagne !", "Nobody finds me! I win!", "Comes back, delighted.")
Q(2, "Aujourd'hui, tout est blanc : les mariées ! C'est quel jour ?", "Today everything is white: the brides! Which day is it?", JOURS, 0,
  "Non… Écoutez la chanson : « Lundi : les mariages ! »", "No… Listen to the song: 'Monday: the weddings!'")
L(5, "ISI", "Lundi. Le jour blanc.", "Monday. The white day.")

# ================================================================ S05 · Tuesday night, the red devils
scene("C5-S05", "Mardi · Les diables rouges", "21h00", "Il est vingt et une heures.",
      {"place": "rue5", "light": "nuit", "crowd": "diables", "dancer": True, "who": ["ISI", "MLU", "SIM", "ROS"], "pose": {"SIM": "clarinette", "ROS": "masque"}}, music="diables")
L(1, "ISI", "Mardi soir. Mardi gras ! Rouge, rouge, rouge !", "Tuesday evening. Mardi gras! Red, red, red!", "The street is a river of red devils with horned masks; drums, a conch, torches.")
L(1, "ROS", "Inspecteur ! C'est moi, Rosette ! Avec le masque de Siméon !", "Inspector! It's me, Rosette! With Siméon's mask!", "The big horned mask sits on top of her head; it's almost as big as she is.")
L(1, "SIM", "Avec le masque, je ne peux pas jouer. Alors ce soir, Rosette porte mon masque !", "With the mask on I can't play. So tonight Rosette wears my mask!", "On the band cart, in a red devil suit, no mask, clarinet in hand.")
L(1, "MLU", "Des capes ! Des capes rouges ! Pas chères !", "Capes! Red capes! Cheap!", "Selling at her little table in front of the rum warehouse.")
LOOK(plant="The parade: every mask has its own number of mirrors; Rosette wears the seven; a devil in black-and-white shoes dances under the window.")
Q(1, "Le masque sur la tête de Rosette : combien de miroirs ?", "The mask on Rosette's head: how many mirrors?", [o("cinq", "5️⃣"), o("sept", "7️⃣"), o("douze", "🔟")], 1,
  "Non… Comptez les miroirs : un, deux, trois…", "No… Count the mirrors: one, two, three…")
L(2, "ISI", "Sept miroirs. Le masque de Siméon.", "Seven mirrors. Siméon's mask.")
L(3, "ISI", "Tous les diables sont rouges. Mais ce diable… il a des chaussures noires et blanches. Et trois miroirs.", "All the devils are red. But this devil… he has black-and-white shoes. And three mirrors.",
  "One eyebrow up: a devil dancing wildly right under Larcher's window wears two-tone dandy shoes.", "Les diables : rouges. Mais ces chaussures : noires et blanches !")
L(2, "ROS", "Il danse bien, ce diable !", "He dances well, that devil!")
Q(2, "Le diable sous la fenêtre a des chaussures de quelle couleur ?", "The devil under the window has shoes of which colour?",
  [o("rouges", "🔴"), o("noires et blanches", "🖤"), o("jaunes", "🟡")], 1, "Non… Regardez ses chaussures !", "No… Look at his shoes!")
S(time="21h30")
L(2, "SIM", "Neuf heures et demie ! Encore une biguine !", "Half past nine! One more biguine!", "The band strikes up again.")
L(1, "LAR", "Au voleur ! Au voleur !", "Stop, thief! Stop, thief!", "A shout from the office window above the warehouse. Larcher is not in the picture.")
L(4, "ISI", "La fenêtre de Monsieur Larcher !", "Monsieur Larcher's window!", "Already running for the stairs.")

# ================================================================ S06 · Tuesday night, the office
scene("C5-S06", "Mardi · Au voleur !", "21h35", "Il est vingt et une heures trente-cinq.",
      {"place": "bureau5", "light": "nuit", "who": ["LAR", "ISI", "SIM", "ROS", "MLU"], "pose": {"SIM": "clarinette", "ROS": "masque"}, "coffre": "ouvert", "robe": "mur"}, music="drame5")
L(1, "LAR", "La bourse ! La bourse du carnaval ! Elle n'est plus là !", "The purse! The carnival purse! It's gone!", "Points at the open, empty strongbox. The white wedding dress hangs on the wall behind him.")
L(2, "LAR", "Un diable rouge entre. Il prend la bourse. Et il saute par la fenêtre !", "A red devil comes in. He takes the purse. And he jumps out of the window!", None,
  "Un diable… la bourse… la fenêtre !")
L(1, "ISI", "Monsieur Larcher. Ce soir, la bourse est dans le coffre ?", "Monsieur Larcher. This evening, the purse is in the strongbox?")
L(3, "LAR", "Oui ! À neuf heures et demie, je regarde la bourse. Elle est là, dans le coffre !", "Yes! At half past nine I look at the purse. It's there, in the strongbox!")
L(2, "ISI", "Un diable rouge… un mardi gras… dans une rue pleine de diables rouges.", "A red devil… on Mardi gras… in a street full of red devils.", "At the window, looking down at hundreds of red devils dancing. Weary.")
L(4, "LAR", "Un grand diable ! Avec sept miroirs ! Le masque de Siméon !", "A tall devil! With seven mirrors! Siméon's mask!", "Points at Siméon.")
L(1, "SIM", "Moi ? Je joue de la clarinette ! Toute la soirée !", "Me? I'm playing the clarinet! All evening!")
L(1, "MLU", "Siméon n'est pas un voleur, Larcher !", "Siméon is not a thief, Larcher!", "Arms crossed.")
Q(1, "Monsieur Larcher dit : le diable a combien de miroirs ?", "Monsieur Larcher says: the devil has how many mirrors?", [o("trois", "3️⃣"), o("sept", "7️⃣"), o("douze", "🔟")], 1,
  "Non… Écoutez : « Avec sept miroirs ! »", "No… Listen: 'With seven mirrors!'")
L(5, "LAR", "Inspecteur ! Vous êtes le juge. Trouvez la bourse ! Demain soir, Vaval brûle. Et demain soir, on donne le prix !", "Inspector! You're the judge. Find the purse! Tomorrow evening Vaval burns. And tomorrow evening we give the prize!",
  None, "Trouvez la bourse ! Demain soir : Vaval… et le prix !")
L(3, "ISI", "Demain, c'est mercredi. Bon. Je cherche.", "Tomorrow is Wednesday. Right. I'll look.")
Q(2, "On donne le prix quand ?", "When do we give the prize?", [o("mercredi soir", "🔥"), o("mardi soir", "😈"), o("lundi matin", "👰")], 0,
  "Non… « Demain soir. » Et demain, c'est mercredi !", "No… 'Tomorrow evening.' And tomorrow is Wednesday!")

# ================================================================ S07 · Wednesday morning, the harbour
scene("C5-S07", "Mercredi · Noir et blanc", "8h00", "Il est huit heures.",
      {"place": "port5", "who": ["ISI", "ROS", "LAR"], "pose": {"ROS": "noirblanc"}})
L(1, "ROS", "Mercredi : noir et blanc ! Regardez ma robe, inspecteur !", "Wednesday: black and white! Look at my dress, Inspector!", "Rosette twirls in a black-and-white dress.")
L(1, "ISI", "Noir et blanc… Et moi, en gris. Comme toujours.", "Black and white… And me, in grey. As always.")
L(1, "LAR", "Inspecteur ! Mon neveu arrive ! Alcide !", "Inspector! My nephew is arriving! Alcide!", "Waving towards the quay.")
S(who=["ISI", "ROS", "LAR", "ALC"])
L(1, "ALC", "Mon oncle ! Bonjour ! J'arrive de la Guadeloupe !", "Uncle! Hello! I've arrived from Guadeloupe!", "A young dandy in a white suit and boater strolls up from the quay, all smiles.")
L(2, "ALC", "J'arrive ce matin. Mercredi matin, par la goélette !", "I arrived this morning. Wednesday morning, on the schooner!", plant="Alcide says he arrived on Wednesday.")
L(2, "ISI", "Bonjour, monsieur. Belles chaussures !", "Good morning, sir. Nice shoes!", "Looks down at his black-and-white two-tone shoes.")
L(3, "ALC", "Merci ! Noir et blanc. Pour mercredi !", "Thank you! Black and white. For Wednesday!")
L(2, "LAR", "Alcide, c'est une catastrophe ! Hier soir, un diable rouge prend la bourse du carnaval !", "Alcide, a disaster! Last night a red devil took the carnival purse!")
L(4, "ALC", "Un diable rouge ? Hier soir ? … Ah bon.", "A red devil? Last night? … Really.", "Suddenly uneasy.")
L(3, "ISI", "Ce soir, à six heures, Vaval brûle. Et je donne le prix. Mais la bourse… où est la bourse ?", "This evening at six Vaval burns. And I give the prize. But the purse… where is the purse?")
Q(1, "Aujourd'hui, c'est quel jour ?", "Which day is it today?", JOURS, 2, "Non… Regardez : noir et blanc !", "No… Look: black and white!")
L(2, "ROS", "Au travail, inspecteur !", "To work, Inspector!", "Pulls him by the sleeve again.")

# ================================================================ FINALE
scene("C5-F01", "Mercredi · La poche", "17h00", "Il est dix-sept heures.",
      {"place": "bureau5", "light": "jour", "who": ["LAR", "ALC", "SIM", "MLU", "ROS", "ISI"], "pose": {"ROS": "noirblanc", "MLU": "noirblanc"}, "coffre": "ouvert", "robe": "mur"},
      music="solution5", into=FIN)
L(1, "ISI", "Mesdames, messieurs… Les mots ne mentent pas. Et les couleurs non plus !", "Ladies and gentlemen… Words don't lie. And neither do colours!", "Slow, savouring it.")
L(2, "ISI", "Mardi soir, Monsieur Larcher dit : un diable entre, avec sept miroirs.", "On Tuesday evening, Monsieur Larcher says: a devil comes in, with seven mirrors.")
L(3, "ISI", "Mais le masque aux sept miroirs est sur la tête de Rosette. Toute la soirée.", "But the seven-mirror mask is on Rosette's head. All evening.")
L(1, "ROS", "C'est vrai ! Il est lourd !", "That's true! It's heavy!")
L(4, "ISI", "Et sous la fenêtre, un diable danse. Avec des chaussures noires et blanches…", "And under the window a devil is dancing. In black-and-white shoes…", "Looks down at Alcide's shoes.")
L(1, "ALC", "…C'est moi. J'arrive lundi, pas mercredi. Mardi soir, je danse ! Mon oncle déteste le carnaval…", "…It's me. I arrived on Monday, not Wednesday. On Tuesday evening I dance! My uncle hates the carnival…", "Ashamed, then proud.")
L(2, "ALC", "Et personne ne saute par la fenêtre. Personne !", "And nobody jumps out of the window. Nobody!")
L(1, "MLU", "Moi aussi, je regarde la fenêtre. Personne !", "I'm watching the window too. Nobody!")
L(5, "ISI", "Alors, mardi soir, il n'y a pas de diable. Et la bourse n'est pas dans le coffre.", "So on Tuesday evening there is no devil. And the purse is not in the strongbox.")
L(6, "ISI", "La bourse sort du coffre lundi. Le jour des mariages. Le jour blanc.", "The purse leaves the strongbox on Monday. The day of the weddings. The white day.")
L(2, "ROS", "Lundi, je la vois ! Une mariée, dans l'escalier, avec le sac doré. Et une montre en or !", "On Monday I see it! A bride, on the stairs, with the golden bag. And a gold watch!")
L(7, "ISI", "Une mariée avec une montre en or. Et sur la montre… la clé du coffre.", "A bride with a gold watch. And on the watch… the strongbox key.")
S(pose={"ROS": "noirblanc", "MLU": "noirblanc", "LAR": "honte"})
L(1, "LAR", "… Oui. C'est moi.", "… Yes. It's me.", "A long silence. He sits down heavily. All the pomp has gone out of him.")
L(2, "LAR", "Personne n'achète mon rhum. Jeudi, je paie la banque. Et je n'ai pas d'argent.", "Nobody buys my rum. On Thursday I pay the bank. And I have no money.", "Quietly.",
  "Pas d'argent… Et jeudi, la banque.")
L(3, "LAR", "Un Larcher ne demande pas d'argent. Alors… je prends la bourse. Pardon. Pardon, Siméon.", "A Larcher doesn't ask for money. So… I take the purse. I'm sorry. I'm sorry, Siméon.")
L(5, "LAR", "Lundi, tout le monde est dans la rue. Personne au bureau. Et mardi, tout le monde est un diable rouge…", "On Monday everyone is out in the street. Nobody in the office. And on Tuesday everyone is a red devil…", "Quietly.")
L(8, "ISI", "Et la bourse est… dans la poche de la mariée.", "And the purse is… in the bride's pocket.", "Points at the white dress on the wall.")
L(2, "MLU", "Ma poche ! Cousue ! Mes ciseaux… Voilà !", "My pocket! Sewn up! My scissors… There!", "Snips the clumsy stitches. Something gold drops into her hand.")
S(bourse=True)
L(3, "ROS", "Le petit sac doré !", "The little golden bag!")
L(1, "SIM", "Monsieur Larcher… Ici, on demande. Et on aide.", "Monsieur Larcher… Here, people ask. And people help.", "Not angry. Tired, and kind.")
L(3, "MLU", "Le carnaval, c'est pour tout le monde. Même pour toi, Larcher.", "Carnival is for everyone. Even for you, Larcher.")
L(3, "ALC", "Mon oncle, je vends ton rhum. À la Guadeloupe ! Je vends très bien !", "Uncle, I'll sell your rum. In Guadeloupe! I sell very well!")
L(4, "LAR", "Toi ? Tu danses… et tu vends ?", "You? You dance… and you sell?", "A tiny smile, at last.")
L(4, "ROS", "Il danse très bien !", "He dances very well!")

scene("C5-F02", "Mercredi · Vaval", "18h00", "Il est dix-huit heures.",
      {"place": "savane5", "crowd": "noirblanc", "who": ["ISI", "ROS", "SIM", "MLU", "LAR", "ALC"], "pose": {"ROS": "noirblanc", "MLU": "noirblanc"}, "bourse": False},
      music="vaval", into=FIN)
L(1, "ROS", "Six heures ! Le soleil se couche ! Vaval brûle !", "Six o'clock! The sun is setting! Vaval is burning!", "On the Savane, the giant papier-mâché king goes up in flames against the sunset. The crowd is all in black and white.")
L(4, "MLU", "Vaval, pa kité nou !", "Vaval, don't leave us! (Creole)", "The whole crowd takes up the cry, laughing and wailing.")
L(1, "ISI", "Mesdames, messieurs ! Le prix du carnaval… mille francs…", "Ladies and gentlemen! The carnival prize… a thousand francs…", "Holding up the golden purse.")
L(2, "ISI", "… pour l'orchestre de Siméon ! Et pour les capes de Man Lucie !", "… for Siméon's band! And for Man Lucie's capes!")
L(1, "SIM", "Pour nous ? Merci, monsieur le juge !", "For us? Thank you, Mister Judge!")
L(1, "MLU", "Merci, le Parisien !", "Thank you, Parisian!")
L(1, "LAR", "Et ma robe de mariée… pour Vaval !", "And my wedding dress… for Vaval!", "Throws the white dress onto the fire. The crowd cheers.")
L(3, "ISI", "Au revoir, la mariée.", "Goodbye, bride.")
L(1, "ALC", "Mon oncle ! On danse ?", "Uncle! Shall we dance?", "Holds out a hand to Larcher, who hesitates… then takes it.")
L(2, "ROS", "Inspecteur ! Mercredi : noir et blanc ! Et vous ? Gris !", "Inspector! Wednesday: black and white! And you? Grey!", "Hands on her hips.")
L(4, "ISI", "Un Parisien garde son manteau. Toujours. Mais un juge… non !", "A Parisian keeps his coat on. Always. But a judge… no!",
  "At last he takes off the grey coat: underneath, a white shirt and a black waistcoat, and his black bowler. Black and white!")
S(pose={"ROS": "noirblanc", "MLU": "noirblanc", "ISI": "noirblanc"})
L(3, "ROS", "Noir et blanc ! Bravo, inspecteur !", "Black and white! Well done, Inspector!", "Claps.")
L(5, "ISI", "Mercredi : noir et blanc. Je suis prêt !", "Wednesday: black and white. I'm ready!", "Delighted with himself.")

scene("C5-F03", "Mercredi · La chanson", "18h30", "Il est dix-huit heures trente.",
      {"place": "fin5", "who": []}, music="fin5", into=FIN)
L(1, "ROS", "Dimanche : toutes les couleurs !", "Sunday: all the colours!", "Everyone sings the carnival rhyme round the fire, dancing.")
L(1, "SIM", "Lundi : les mariages !", "Monday: the weddings!")
L(1, "MLU", "Mardi : rouge, rouge, rouge !", "Tuesday: red, red, red!")
L(1, "LAR", "Mercredi : noir et blanc…", "Wednesday: black and white…")
L(1, "ALC", "… et Vaval brûle !", "… and Vaval burns!")
L(1, "ISI", "Et jeudi ?", "And Thursday?", "Out of breath from dancing.")
L(2, "ROS", "Jeudi ? Jeudi… on dort !", "Thursday? Thursday… we sleep!")
L(2, "ISI", "Enfin !", "At last!", "Collapses happily onto a bench, fanning himself with his bowler.")

scene("C5-F04", "Jeudi · Les accras", "8h30", "Il est huit heures et demie.", {"place": "fin5b", "who": []}, music="port5", into=FIN)
# added 2026-12-19 at the owner's request (every case ends with the inspector eating); the lines live in script/case5.json

# ================================================================ cast, words, investigation
CHARS = {
    "ISI": {"name": "Isidore Ménard", "role": "l'inspecteur", "tap": "Moi ? Je suis l'inspecteur Ménard !", "tapEn": "Me? I'm Inspector Ménard!", "emoji": "🎩", "color": "#6f7a82", "voice": {"pitch": 0.85, "rate": 0.82, "gender": "m"}},
    "ROS": {"name": "Rosette", "role": "la petite guide", "tap": "C'est Rosette. Elle a neuf ans.", "tapEn": "That's Rosette. She's nine.", "emoji": "🎀", "color": "#e0a81a", "voice": {"pitch": 1.7, "rate": 1.05, "gender": "f"}},
    "SIM": {"name": "Siméon", "role": "le clarinettiste", "tap": "C'est Siméon. Il joue de la clarinette.", "tapEn": "That's Siméon. He plays the clarinet.", "emoji": "🎷", "color": "#2a5a8a", "voice": {"pitch": 1.0, "rate": 0.95, "gender": "m"}},
    "MLU": {"name": "Man Lucie", "role": "la couturière", "tap": "C'est Man Lucie. Elle fait les capes.", "tapEn": "That's Man Lucie. She makes the capes.", "emoji": "🧵", "color": "#d0602a", "voice": {"pitch": 0.95, "rate": 0.92, "gender": "f"}},
    "LAR": {"name": "Monsieur Larcher", "role": "le trésorier", "tap": "C'est Monsieur Larcher. Le trésorier du carnaval.", "tapEn": "That's Monsieur Larcher. The carnival treasurer.", "emoji": "🥃", "color": "#8a6a2a", "voice": {"pitch": 0.8, "rate": 0.9, "gender": "m"}},
    "ALC": {"name": "Alcide", "role": "le neveu", "tap": "C'est Alcide. Le neveu de Monsieur Larcher.", "tapEn": "That's Alcide. Monsieur Larcher's nephew.", "emoji": "👞", "color": "#3a3a3a", "voice": {"pitch": 1.1, "rate": 1.0, "gender": "m"}},
}
WORDS = {
    "port": ("le port", "the harbour", "⚓"), "bateau": ("le bateau", "the boat", "🚢"), "goelette": ("la goélette", "the schooner", "⛵"),
    "tableau": ("le tableau", "the board", "🪧"), "mer": ("la mer", "the sea", "🌊"), "palmier": ("le palmier", "the palm tree", "🌴"),
    "pluie": ("la pluie", "the rain", "🌧️"), "parapluie": ("le parapluie", "the umbrella", "☂️"), "soleil": ("le soleil", "the sun", "☀️"),
    "marche": ("le marché", "the market", "🧺"), "cape": ("la cape", "the cape", "🧣"), "tissu": ("le tissu", "the fabric", "🧵"),
    "robe_mariee": ("la robe de mariée", "the wedding dress", "👰"), "poche": ("la poche", "the pocket", "👝"), "masque": ("le masque", "the mask", "👹"),
    "miroir": ("le miroir", "the mirror", "🪞"), "clarinette": ("la clarinette", "the clarinet", "🎷"), "tambour": ("le tambour", "the drum", "🥁"),
    "bureau": ("le bureau", "the office", "🗄️"), "coffre": ("le coffre", "the strongbox", "🧰"), "bourse": ("la bourse", "the purse", "💰"),
    "cle": ("la clé", "the key", "🔑"), "montre": ("la montre", "the watch", "⌚"), "fenetre": ("la fenêtre", "the window", "🪟"),
    "rhum": ("le rhum", "the rum", "🥃"), "tonneau": ("le tonneau", "the barrel", "🛢️"), "escalier": ("l'escalier", "the stairs", "🪜"),
    "rue": ("la rue", "the street", "🛣️"), "balcon": ("le balcon", "the balcony", "🏠"), "diable": ("le diable", "the devil", "😈"),
    "mariee": ("la mariée", "the bride", "👰"), "char": ("le char", "the carnival float", "🛒"), "vaval": ("Vaval", "Vaval, the carnival king", "👑"),
    "feu": ("le feu", "the fire", "🔥"), "programme": ("le programme", "the programme", "📋"), "chaussures": ("les chaussures", "the shoes", "👞"),
    "lanterne": ("la lanterne", "the lantern", "🏮"), "pleureuse": ("la pleureuse", "the mourner (in black and white)", "🖤"), "horloge": ("l'horloge", "the clock", "🕰️"),
    "porte": ("la porte", "the door", "🚪"), "ventilateur": ("le ventilateur", "the fan", "🌀"), "registre": ("le registre", "the ledger", "📒"),
    "madras": ("le madras", "the madras (checked cotton)", "🟨"), "savane": ("la Savane", "the Savane (the big park)", "🌳"), "chapeau": ("le chapeau", "the hat", "🎩"),
}
OBJECTS = [
    {"id": "coffre", "word": "coffre", "label": "le coffre",
     "say": {"id": "C5-HUB-OBJ-COFFRE", "fr": "Le coffre est ouvert. Il est vide. Dimanche, la bourse dorée est ici.", "en": "The strongbox is open. It's empty. On Sunday the golden purse is here."}, "clue": "BOURSE_VIDE",
     "back": {"id": "C5-HUB-OBJ-SERRURE", "fr": "Le coffre n'est pas cassé. On ouvre ce coffre avec la clé.", "en": "The strongbox isn't broken. You open this strongbox with the key."}, "clueBack": "SERRURE_OK"},
    {"id": "montre", "word": "montre", "label": "la montre",
     "say": {"id": "C5-HUB-OBJ-MONTRE", "fr": "La montre de Monsieur Larcher. En or. Et sur la chaîne… la clé du coffre.", "en": "Monsieur Larcher's watch. Gold. And on the chain… the strongbox key."}, "clue": "CLE_MONTRE"},
    {"id": "fenetre", "word": "fenetre", "label": "la fenêtre",
     "say": {"id": "C5-HUB-OBJ-FENETRE", "fr": "La fenêtre. C'est haut : quatre mètres ! En bas, la rue.", "en": "The window. It's high up: four metres! Below, the street."}, "clue": "FENETRE_HAUTE"},
    {"id": "robe", "word": "robe_mariee", "label": "la robe de mariée",
     "say": {"id": "C5-HUB-OBJ-ROBE", "fr": "La robe de mariée de Monsieur Larcher. La grande poche… elle est cousue. Mal cousue ! Et elle est lourde.", "en": "Monsieur Larcher's wedding dress. The big pocket… it's sewn shut. Badly sewn! And it's heavy."}, "clue": "ROBE_POCHE"},
    {"id": "masque", "word": "masque", "label": "le masque",
     "say": {"id": "C5-HUB-OBJ-MASQUE", "fr": "Le masque de Siméon. On compte : un, deux, trois, quatre, cinq, six, sept. Sept miroirs.", "en": "Siméon's mask. Let's count: one, two, three, four, five, six, seven. Seven mirrors."}, "clue": "MASQUE_SEPT"},
    {"id": "tableau", "word": "tableau", "label": "le tableau du port",
     "say": {"id": "C5-HUB-OBJ-TABLEAU", "fr": "Le tableau du port. Lundi : la goélette de la Guadeloupe. Mercredi : rien. Pas de bateau !", "en": "The harbour board. Monday: the schooner from Guadeloupe. Wednesday: nothing. No boat!"}, "clue": "TABLEAU_PORT"},
    {"id": "programme", "word": "programme", "label": "le programme",
     "say": {"id": "C5-HUB-OBJ-PROG", "fr": "Le programme du carnaval. Dimanche : toutes les couleurs. Lundi : blanc. Mardi : rouge. Mercredi : noir et blanc.", "en": "The carnival programme. Sunday: all the colours. Monday: white. Tuesday: red. Wednesday: black and white."}, "clue": "PROGRAMME_JOURS"},
]
PEOPLE = {
    "LAR": {"ou": ("Ici. Dans mon bureau.", "Here. In my office."),
            "quoi": ("Je regarde la bourse, dans le coffre. Et un diable rouge entre ! Il prend la bourse. Il saute par la fenêtre !", "I'm looking at the purse, in the strongbox. And a red devil comes in! He takes the purse. He jumps out of the window!", "LAR_HISTOIRE"),
            "qui": ("Un grand diable rouge. Avec sept miroirs. Le masque de Siméon !", "A tall red devil. With seven mirrors. Siméon's mask!", "LAR_SEPT")},
    "SIM": {"ou": ("Sur le char de l'orchestre. Sous la fenêtre.", "On the band's float. Under the window."),
            "quoi": ("Je joue de la clarinette. Toute la soirée. Sans masque.", "I'm playing the clarinet. All evening. Without a mask.", "SIM_JOUE"),
            "qui": ("Rosette, avec mon masque. Et un diable qui danse. Il danse bien !", "Rosette, with my mask. And a devil dancing. He dances well!")},
    "MLU": {"ou": ("Dans la rue. Devant le magasin de rhum.", "In the street. In front of the rum warehouse."),
            "quoi": ("Je vends mes capes. Et je regarde la fenêtre de Larcher. Il ne paie pas mes capes !", "I'm selling my capes. And I'm watching Larcher's window. He doesn't pay for my capes!"),
            "qui": ("Larcher, à la fenêtre. Il crie : « Au voleur ! » Mais un diable qui saute ? Non. Personne ne saute. Et rien ne tombe.", "Larcher, at the window. He shouts: 'Stop, thief!' But a devil jumping? No. Nobody jumps. And nothing falls.", "MLU_FENETRE")},
    "ROS": {"ou": ("Sur le char ! Avec Siméon !", "On the float! With Siméon!"),
            "quoi": ("Je porte le masque de Siméon ! Toute la soirée. Il est lourd !", "I'm wearing Siméon's mask! All evening. It's heavy!", "ROS_MASQUE"),
            "qui": ("Siméon. Il joue, il joue, il joue !", "Siméon. He plays, and plays, and plays!")},
    "ALC": {"ou": ("Mardi soir ? Sur la goélette. En mer.", "Tuesday evening? On the schooner. At sea."),
            "quoi": ("Je dors. J'arrive mercredi matin !", "I'm asleep. I arrive on Wednesday morning!", "ALC_MERCREDI"),
            "qui": ("Personne. La mer… la nuit…", "Nobody. The sea… the night…")},
}
SHOW = {
    # the empty strongbox (the golden purse)
    "BOURSE_VIDE:ROS": ("Le petit sac doré ? Je le vois le jour des mariages ! Une mariée, dans l'escalier, avec le sac doré. Et une montre en or !",
                   "The little golden bag? I see it on the day of the weddings! A bride, on the stairs, with the golden bag. And a gold watch!", "ROS_MARIEE"),
    "BOURSE_VIDE:LAR": ("Ma pauvre bourse ! Ce diable… ce diable rouge !", "My poor purse! That devil… that red devil!"),
    "BOURSE_VIDE:SIM": ("Je ne touche pas l'argent du comité. Jamais.", "I don't touch the committee's money. Never."),
    "BOURSE_VIDE:MLU": ("Mille francs… pour le carnaval. Et le coffre est vide. Pauvre carnaval !", "A thousand francs… for the carnival. And the strongbox is empty. Poor carnival!"),
    "BOURSE_VIDE:ALC": ("Mille francs ? Mon oncle n'a pas d'argent. Personne n'achète son rhum. Et jeudi… la banque !", "A thousand francs? My uncle has no money. Nobody buys his rum. And on Thursday… the bank!", "ALC_ONCLE"),
    # the gold watch with the key
    "CLE_MONTRE:LAR": ("Ma clé est toujours sur ma montre. Toujours ! … Euh… Le diable est très fort.", "My key is always on my watch. Always! … Er… The devil is very clever."),
    "CLE_MONTRE:ROS": ("La montre en or ! La mariée a une montre en or !", "The gold watch! The bride has a gold watch!", "ROS_MARIEE"),
    "CLE_MONTRE:SIM": ("Une montre en or… et il ne paie pas les musiciens. L'année dernière : « Demain, demain ! »", "A gold watch… and he doesn't pay the musicians. Last year: 'Tomorrow, tomorrow!'", "SIM_ARGENT"),
    "CLE_MONTRE:MLU": ("Larcher et sa montre ! Toujours sur lui. Même en robe de mariée !", "Larcher and his watch! Always on him. Even in a wedding dress!"),
    "CLE_MONTRE:ALC": ("La montre de mon oncle. Il l'aime beaucoup.", "My uncle's watch. He loves it very much."),
    # the wedding dress, its pocket sewn shut
    "ROBE_POCHE:MLU": ("Ma robe ! Dimanche, au marché, la poche est ouverte. Aujourd'hui, elle est cousue. Et mal cousue ! Ce n'est pas moi !", "My dress! On Sunday, at the market, the pocket is open. Today it's sewn shut. And badly sewn! That's not me!", "MLU_POCHE"),
    "ROBE_POCHE:LAR": ("Ma robe de lundi ? Lundi, c'est fini. Laissez cette robe !", "My Monday dress? Monday is over. Leave that dress alone!"),
    "ROBE_POCHE:ROS": ("La robe de la mariée ! Lundi, elle est belle !", "The bride's dress! On Monday it's beautiful!"),
    "ROBE_POCHE:SIM": ("Monsieur Larcher en mariée… Ha ! Tout Fort-de-France rit.", "Monsieur Larcher as a bride… Ha! All Fort-de-France laughs."),
    "ROBE_POCHE:ALC": ("Mon oncle… en robe de mariée ?!", "My uncle… in a wedding dress?!"),
    # Siméon's mask, seven mirrors
    "MASQUE_SEPT:ROS": ("Le masque de Siméon ! Mardi soir, il est sur ma tête. Toute la soirée !", "Siméon's mask! On Tuesday evening it's on my head. All evening!", "ROS_MASQUE"),
    "MASQUE_SEPT:SIM": ("Mon masque. Avec le masque, je ne peux pas jouer. Mardi soir, Rosette le porte.", "My mask. With the mask on I can't play. On Tuesday evening Rosette wears it.", "ROS_MASQUE"),
    "MASQUE_SEPT:LAR": ("Sept miroirs ! Voilà ! C'est le diable !", "Seven mirrors! There! That's the devil!"),
    "MASQUE_SEPT:MLU": ("Ce masque ? C'est mon travail ! Sept miroirs. Ce masque est unique.", "This mask? It's my work! Seven mirrors. This mask is unique."),
    "MASQUE_SEPT:ALC": ("Mon masque a trois miroirs. … Euh… Je n'ai pas de masque !", "My mask has three mirrors. … Er… I don't have a mask!"),
    # the harbour board
    "TABLEAU_PORT:ALC": ("Bon… J'arrive lundi. Pas mercredi. Mon oncle déteste le carnaval, alors je dis : mercredi. Mardi soir, je suis un diable rouge ! Je danse sous sa fenêtre. Et personne ne saute. Personne !",
                    "All right… I arrived on Monday. Not Wednesday. My uncle hates the carnival, so I say: Wednesday. On Tuesday evening I'm a red devil! I'm dancing under his window. And nobody jumps. Nobody!", "ALC_DIABLE"),
    "TABLEAU_PORT:LAR": ("La goélette arrive lundi ? Mais Alcide arrive mercredi…", "The schooner arrives on Monday? But Alcide arrives on Wednesday…"),
    "TABLEAU_PORT:ROS": ("Lundi, la goélette ! Elle est blanche. Très belle !", "Monday, the schooner! She's white. Very beautiful!"),
    "TABLEAU_PORT:SIM": ("Le bateau du Havre part jeudi. Au revoir, le Parisien !", "The boat to Le Havre leaves on Thursday. Goodbye, Parisian!"),
    "TABLEAU_PORT:MLU": ("Lundi, la goélette apporte du tissu. Pour mes capes.", "On Monday the schooner brings fabric. For my capes."),
    # the window
    "FENETRE_HAUTE:SIM": ("Quatre mètres ? Un diable qui saute… il se casse les jambes !", "Four metres? A devil who jumps… he breaks his legs!"),
    "FENETRE_HAUTE:LAR": ("Il saute ! Comme un chat ! C'est un diable !", "He jumps! Like a cat! He's a devil!"),
    "FENETRE_HAUTE:ROS": ("C'est haut ! Moi, je ne saute pas !", "It's high! I don't jump!"),
    "FENETRE_HAUTE:MLU": ("Je regarde cette fenêtre toute la soirée. Personne ne saute.", "I'm watching that window all evening. Nobody jumps.", "MLU_FENETRE"),
    "FENETRE_HAUTE:ALC": ("Une fenêtre… Je… je ne sais pas.", "A window… I… I don't know."),
    "default": ("Hmm ? Je ne sais pas.", "Hmm? I don't know."),
}
CLUES = {
    "BOURSE_VIDE": ("🧰", "Le coffre est vide. Dimanche, la bourse dorée est dans le coffre.", "The strongbox is empty. On Sunday the golden purse is in the strongbox.", True, "la bourse dorée"),
    "SERRURE_OK": ("🔒", "Le coffre n'est pas cassé. On ouvre le coffre avec la clé.", "The strongbox isn't broken. You open it with the key.", False, ""),
    "CLE_MONTRE": ("⌚", "La clé du coffre est sur la montre en or de Monsieur Larcher.", "The strongbox key is on Monsieur Larcher's gold watch.", True, "la montre en or"),
    "FENETRE_HAUTE": ("🪟", "De la fenêtre à la rue : quatre mètres.", "From the window to the street: four metres.", True, "la fenêtre"),
    "ROBE_POCHE": ("👰", "La robe de mariée de Monsieur Larcher : la poche est cousue. Mal cousue. Et elle est lourde.", "Monsieur Larcher's wedding dress: the pocket is sewn shut. Badly sewn. And it's heavy.", True, "la robe de mariée"),
    "MASQUE_SEPT": ("👹", "Le masque de Siméon : sept miroirs.", "Siméon's mask: seven mirrors.", True, "le masque"),
    "TABLEAU_PORT": ("🪧", "Le tableau du port : lundi, la goélette de la Guadeloupe. Mercredi, pas de bateau.", "The harbour board: Monday, the schooner from Guadeloupe. Wednesday, no boat.", True, "le tableau du port"),
    "PROGRAMME_JOURS": ("📋", "Dimanche : toutes les couleurs. Lundi : blanc. Mardi : rouge. Mercredi : noir et blanc.", "Sunday: all colours. Monday: white. Tuesday: red. Wednesday: black and white.", False, ""),
    "LAR_HISTOIRE": ("🥃", "Monsieur Larcher : « Mardi soir, je regarde la bourse. Un diable entre. Il saute par la fenêtre. »", "Monsieur Larcher: 'On Tuesday evening I look at the purse. A devil comes in. He jumps out of the window.'", False, ""),
    "LAR_SEPT": ("😈", "Monsieur Larcher : « Le diable a sept miroirs. Le masque de Siméon ! »", "Monsieur Larcher: 'The devil has seven mirrors. Siméon's mask!'", False, ""),
    "SIM_JOUE": ("🎷", "Siméon : « Mardi soir, je joue de la clarinette. Toute la soirée. Sans masque. »", "Siméon: 'On Tuesday evening I play the clarinet. All evening. Without a mask.'", False, ""),
    "ROS_MASQUE": ("🎀", "Rosette : « Mardi soir, le masque de Siméon est sur ma tête. Toute la soirée. »", "Rosette: 'On Tuesday evening Siméon's mask is on my head. All evening.'", False, ""),
    "MLU_FENETRE": ("🧵", "Man Lucie : « Je regarde la fenêtre. Personne ne saute. Rien ne tombe. »", "Man Lucie: 'I'm watching the window. Nobody jumps. Nothing falls.'", False, ""),
    "ALC_MERCREDI": ("⛵", "Alcide : « J'arrive mercredi matin, par la goélette. »", "Alcide: 'I arrive on Wednesday morning, on the schooner.'", False, ""),
    "ALC_DIABLE": ("👞", "Alcide : « J'arrive lundi. Mardi soir, je danse sous la fenêtre. Personne ne saute. »", "Alcide: 'I arrived on Monday. On Tuesday evening I'm dancing under the window. Nobody jumps.'", False, ""),
    "ROS_MARIEE": ("👰", "Rosette : « Le jour des mariages, une mariée dans l'escalier, avec le sac doré. Et une montre en or. »", "Rosette: 'On the day of the weddings, a bride on the stairs, with the golden bag. And a gold watch.'", False, ""),
    "MLU_POCHE": ("✂️", "Man Lucie : « Dimanche, au marché, la poche est ouverte. Je ne couds pas la poche. »", "Man Lucie: 'On Sunday, at the market, the pocket is open. I don't sew the pocket shut.'", False, ""),
    "SIM_ARGENT": ("💸", "Siméon : « Monsieur Larcher ne paie pas les musiciens. »", "Siméon: 'Monsieur Larcher doesn't pay the musicians.'", False, ""),
    "ALC_ONCLE": ("🏦", "Alcide : « Mon oncle n'a pas d'argent. Personne n'achète son rhum. Jeudi, la banque. »", "Alcide: 'My uncle has no money. Nobody buys his rum. Thursday, the bank.'", False, ""),
}


def item(iid, text, opts, ans, hint): return {"id": iid, "text": text, "opts": opts, "ans": ans, "hint": hint}


J3 = ["lundi", "mardi", "mercredi"]
DEDS = [
    {"id": "R1", "title": "Les jours et les couleurs", "requires": ["PROGRAMME_JOURS"], "items": [
        item("R1a", "Les mariées en blanc, c'est ___.", J3, "lundi", "PROGRAMME_JOURS"),
        item("R1b", "Les diables rouges, c'est ___.", J3, "mardi", "PROGRAMME_JOURS"),
        item("R1c", "Aujourd'hui, tout est noir et blanc. Aujourd'hui, c'est ___.", J3, "mercredi", "PROGRAMME_JOURS")]},
    {"id": "R2", "title": "Le masque aux sept miroirs", "requires": ["LAR_SEPT", "MASQUE_SEPT", "ROS_MASQUE", "SIM_JOUE"], "items": [
        item("R2a", "Monsieur Larcher dit : le diable a ___ miroirs.", ["sept", "trois", "douze"], "sept", "LAR_SEPT"),
        item("R2b", "Sept miroirs, c'est le masque de ___.", ["Siméon", "Alcide", "Man Lucie"], "Siméon", "MASQUE_SEPT"),
        item("R2c", "Mardi soir, ce masque est sur la tête de ___.", ["Rosette", "Siméon", "Monsieur Larcher"], "Rosette", "ROS_MASQUE"),
        item("R2d", "Mardi soir, Siméon ___ toute la soirée, sans masque.", ["joue", "danse", "dort"], "joue", "SIM_JOUE")]},
    {"id": "R3", "title": "La fenêtre", "requires": ["LAR_HISTOIRE", "FENETRE_HAUTE", "MLU_FENETRE", "ALC_DIABLE"], "items": [
        item("R3a", "Monsieur Larcher dit : le diable saute par la ___.", ["fenêtre", "porte", "poche"], "fenêtre", "LAR_HISTOIRE"),
        item("R3b", "De la fenêtre à la rue : ___ mètres.", ["quatre", "deux", "sept"], "quatre", "FENETRE_HAUTE"),
        item("R3c", "Sous la fenêtre, le diable qui danse avec des chaussures noires et blanches, c'est ___.", ["Alcide", "Siméon", "Rosette"], "Alcide", "ALC_DIABLE"),
        item("R3d", "Alcide et Man Lucie regardent la fenêtre. Qui saute par la fenêtre ? ___ !", ["Personne", "Un diable", "Siméon"], "Personne", "MLU_FENETRE")]},
    {"id": "R4", "title": "La goélette", "requires": ["ALC_MERCREDI", "TABLEAU_PORT", "ALC_DIABLE"], "items": [
        item("R4a", "Mercredi, au port, Alcide dit : j'arrive ___ matin.", J3, "mercredi", "ALC_MERCREDI"),
        item("R4b", "Le tableau du port : la goélette de la Guadeloupe arrive ___.", J3, "lundi", "TABLEAU_PORT"),
        item("R4c", "Alors, mardi soir, Alcide est un diable ___.", ["rouge", "blanc", "gris"], "rouge", "ALC_DIABLE")]},
    {"id": "R5", "title": "La bourse dorée", "requires": ["BOURSE_VIDE", "SERRURE_OK", "ROS_MARIEE", "CLE_MONTRE", "ROBE_POCHE", "MLU_POCHE"], "items": [
        item("R5a", "Dimanche, la bourse est dans le ___.", ["coffre", "marché", "port"], "coffre", "BOURSE_VIDE"),
        item("R5e", "Le coffre n'est pas cassé. On ouvre le coffre avec la ___.", ["clé", "main", "cape"], "clé", "SERRURE_OK"),
        item("R5b", "Rosette voit la bourse avec une mariée, le jour des mariages. C'est ___.", J3, "lundi", "ROS_MARIEE"),
        item("R5c", "La mariée a une montre en or. La mariée, c'est ___.", ["Monsieur Larcher", "Alcide", "Siméon"], "Monsieur Larcher", "SOUVENIR:C5-S04"),
        item("R5d", "Dimanche, la poche est ___. Aujourd'hui, elle est cousue.", ["ouverte", "rouge", "petite"], "ouverte", "MLU_POCHE")]},
    {"id": "R6", "title": "Le rhum", "bonus": True, "requires": ["SIM_ARGENT", "ALC_ONCLE"], "items": [
        item("R6a", "L'année dernière, Monsieur Larcher ne ___ pas les musiciens.", ["paie", "voit", "aime"], "paie", "SIM_ARGENT"),
        item("R6b", "Personne n'achète le ___ de Monsieur Larcher.", ["rhum", "masque", "char"], "rhum", "ALC_ONCLE"),
        item("R6c", "Jeudi, Monsieur Larcher paie la ___.", ["banque", "goélette", "cape"], "banque", "ALC_ONCLE")]},
]

HUB_WHO = ["LAR", "ALC", "SIM", "MLU", "ROS", "ISI"]


def main():
    if OUT.exists() and "--force" not in sys.argv:
        sys.exit(f"{OUT} exists: it is the source of truth now. Pass --force to overwrite it.")
    case4 = json.loads((ROOT / "script/case4.json").read_text(encoding="utf-8"))
    times = {}
    for s in SC + FIN:
        times[s["time"]] = s["timeSay"]
    times.update({"9h00": "Il est neuf heures.", "21h30": "Il est vingt et une heures trente."})
    inv = {
        "render": {"place": "bureau5", "light": "jour", "time": "9h00", "who": HUB_WHO, "pose": {"ROS": "noirblanc", "MLU": "noirblanc"}, "coffre": "ouvert", "robe": "mur"},
        "intro": {"id": "C5-HUB-ISI-01", "who": "ISI", "fr": "Mercredi matin. Ce soir, Vaval brûle. Posez des questions. Regardez bien. Et le carnet… pensez !",
                  "en": "Wednesday morning. Tonight Vaval burns. Ask questions. Look carefully. And the notebook… think!"},
        "asks": {"ou": {"id": "C5-HUB-ISI-OU", "fr": "Mardi soir, vous êtes où ?", "en": "On Tuesday evening, where are you?", "icon": "📍", "label": "Où ?"},
                 "quoi": {"id": "C5-HUB-ISI-QUOI", "fr": "Qu'est-ce que vous faites ?", "en": "What are you doing?", "icon": "✋", "label": "Quoi ?"},
                 "qui": {"id": "C5-HUB-ISI-QUI", "fr": "Vous voyez qui ?", "en": "Who do you see?", "icon": "👀", "label": "Qui ?"}},
        "people": {}, "objects": OBJECTS, "show": {}}
    for p, d in PEOPLE.items():
        inv["people"][p] = {}
        for k, v in d.items():
            e = {"id": f"C5-HUB-{p}-{k.upper()}", "fr": v[0], "en": v[1]}
            if len(v) > 2: e["clue"] = v[2]
            inv["people"][p][k] = e
    for k, v in SHOW.items():
        a, b = (k.split(":") + [""])[:2]
        sid = "C5-HUB-SHOW-DEF" if k == "default" else f"C5-HUB-SHOW-{a.replace('_', '')[:6]}-{b}"
        e = {"id": sid, "fr": v[0], "en": v[1]}
        if len(v) > 2: e["clue"] = v[2]
        inv["show"][k] = e
    clues = {k: {"icon": v[0], "fr": v[1], "en": v[2], **({"showable": True, "label": v[4]} if v[3] else {})} for k, v in CLUES.items()}
    case = {
        "meta": {"series": "Les Enquêtes de l'inspecteur Ménard", "case": 5, "title": "L'Affaire du Diable rouge", "level": "A1",
                 "setting": "Fort-de-France, Martinique, mars 1935. C'est le carnaval. Il fait chaud.", "version": "0.1", "saveKey": "diable-rouge-save-v1",
                 "motto": "Lundi : blanc. Mardi : rouge. Mercredi : noir et blanc.",
                 "notes": "Source of truth for case 5 (edit this file directly; drafted once by tools/make_case5.py). Every explicit line ID starts with C5-. Deduction items are R1a…, so their engine IDs (DED-R1a) are unique. Design notes and the solution: script/ideas/diable-rouge.md."},
        "characters": CHARS,
        "words": {k: {"fr": v[0], "en": v[1], "emoji": v[2]} for k, v in WORDS.items()},
        "placeCues": {"port5": {"music": "port5", "amb": "mer"}, "marche5": {"music": "port5"}, "bureau5": {"music": "enquete5"},
                      "rue5": {"music": "carnaval"}, "savane5": {"music": "vaval"}, "fin5": {"music": "fin5"}},
        "music": {"title": "titre5", "hub": "enquete5", "hubAmb": None, "reunion": "reunion5", "end": "fin5"},
        "scenes": SC, "investigation": inv, "clues": clues, "deductions": DEDS,
        "reunion": {"requires": ["R1", "R2", "R3", "R4", "R5"],
                    "intro": {"id": "C5-REU-ISI-01", "who": "ISI", "fr": "Mesdames, messieurs… Regardez bien.", "en": "Ladies and gentlemen… Look carefully."},
                    "qWho": {"id": "C5-REU-Q01", "who": "ISI", "fr": "Qui prend la bourse ?", "en": "Who takes the purse?", "opts": ["SIM", "ALC", "LAR", "MLU", "ROS"], "ans": "LAR"},
                    "qWhere": {"id": "C5-REU-Q02", "who": "ISI", "fr": "Et maintenant, la bourse… elle est où ?", "en": "And now, the purse… where is it?",
                               "opts": [{"fr": "dans la robe de mariée", "icon": "👰"}, {"fr": "dans Vaval", "icon": "👑"}, {"fr": "sur la goélette", "icon": "⛵"}], "ans": 0},
                    "qMore": [{"id": "C5-REU-Q03", "who": "ISI", "fr": "Et la bourse sort du coffre… quel jour ?", "en": "And the purse leaves the strongbox… on which day?",
                               "opts": [{"fr": "lundi", "icon": "👰"}, {"fr": "mardi", "icon": "😈"}, {"fr": "mercredi", "icon": "🖤"}], "ans": 0}],
                    "wrong": {"id": "C5-REU-ISI-W", "who": "ISI", "fr": "Hmm… non. Regardez le carnet.", "en": "Hmm… no. Look at the notebook."}},
        "finale": FIN, "ui": case4["ui"],
        "bonus": {"id": "R6", "done": "★ Bonus : Le rhum ✔", "todo": "★ Bonus : Le rhum ? (Carnet → Déductions)"},
        "times": times,
    }
    OUT.write_text(json.dumps(case, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(1 for s in SC + FIN for st in s["steps"] if st["t"] in ("line", "q"))
    print(f"wrote {OUT.relative_to(ROOT)}: {len(SC)} scenes + {len(FIN)} finale, {n} story lines/questions")


if __name__ == "__main__":
    main()

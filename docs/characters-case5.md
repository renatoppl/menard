# Character bible — Affaire n° 5 : L'Affaire du Diable rouge

Fort-de-France, Martinique, carnival week, 3–6 March 1935: Sunday (every colour), Monday (burlesque weddings in white), Tuesday (Mardi gras: red devils), Wednesday (black and white; at sunset the carnival king, Vaval, is burned on the Savane). Visual specs are **locked**: they are the text used in every image prompt (`tools/art_jobs5.py`). Change them here first.

This file has looks and voices only. What each character knows or hides lives in `script/case5.json`.

**Dignity rule** (`docs/art-bible.md` rule 9): every face gets the same simplification as Isidore's; natural, individual features; researched 1935 clothing; no caricature, no exotic cliché. Every Martinican character is a full person and an expert of their own town.

Isidore keeps his case 1 spec (`docs/characters.md`). His gag: he refuses to take off his long grey coat in 30 °C (*« Un Parisien garde son manteau. Toujours. »*), uses his umbrella as a parasol in the warm rain (pose `ISI-umbrella`, from case 1), and on Monday the crowd applauds his coat as the best costume of the day. New pose `ISI-noirblanc` (the finale): coat and scarf off, a white shirt, a black waistcoat, dark trousers and his black bowler: black and white at last.

IDs never collide with other cases (`LUC` is case 2's Lucien, so Man Lucie is `MLU`).

The carnival's colours: on Tuesday everyone is a **red devil** (a red suit, a red cape, a long red tail, a small wooden fork, and a red mask with real cow horns, studded with little round mirrors). **The mirrors are drawn by the engine, never in the art**: every mask in the art is mirrorless. On Wednesday the crowd wears black and white (the *pleureuses*, mourners, cry for Vaval).

---

## Rosette (ROS)
**Who:** 9, Man Lucie's granddaughter, the inspector's guide. She sings the carnival rhyme of the days and their colours, plays hide-and-seek everywhere, and tells the truth.
**Visual spec:**
- **Build and face:** a small, wiry Martinican girl with dark brown skin, a round lively face, **natural almond-shaped eyes with lids** (never round white-ringed eyes), a natural smile (lips mostly closed or a small open smile; one missing milk tooth only as a small detail). Neat short black braids.
- **Clothes (Sunday–Tuesday):** a knee-length dress of **yellow madras** (yellow-and-orange checked cotton) with puffed short sleeves and a white collar; a matching yellow madras **headband tied with a small flat knot at the side** (no big bow on top); simple brown sandals.
- **Pose `masque`:** the same yellow dress, and on top of her head, pushed up like a hat so her whole face shows, a **big red devil mask with cow horns** (Siméon's), almost too big for her; no mirrors on it (the engine adds them).
- **Pose `noirblanc` (Wednesday):** a white dress with a black sash and a black hem, a black-and-white checked madras headband knotted at the side.

**Voice:** quick, bright, giggly, a nine-year-old who sings everything.

## Siméon (SIM)
**Who:** about 28, clarinettist, leader of a small biguine band. Proud, quiet, poor, honest.
**Visual spec:**
- **Build and face:** lean and long-limbed (a head shorter than the inspector), dark brown skin, a calm long face, clean-shaven, short black hair.
- **Clothes:** a battered **straw hat** (a wide-brimmed panama with a black band), a white collarless shirt with the sleeves rolled up, a **black waistcoat**, black trousers, black shoes.
- **Prop:** a black wooden **clarinet** with silver keys, always with him.
- **Pose `clarinette` (Tuesday):** a red devil costume (red suit, red cape, red gloves) but **no mask** and no hat: playing his clarinet, eyes half closed, swaying.

**Voice:** low, warm, unhurried; a musician's rhythm.

## Man Lucie (MLU)
**Who:** about 60, seamstress and market seller ("Man" is Creole for *Madame*). She sews half the town's devil capes and every costume worth wearing. She misses nothing.
**Visual spec:**
- **Build and face:** a solid, upright Martinican woman, dark skin, a broad strong face with laugh lines, small gold creole hoop earrings, grey hair hidden under her head tie.
- **Clothes:** a traditional **tête en madras** (orange, red and yellow checks): a stiff, starched madras scarf wrapped smoothly round the head, its folded ends standing up as two or three neat pointed tips on top, to one side, pinned with a small gold brooch; **never a bow knot, never floppy 'ears'**. A long Creole dress of orange-and-red madras over a white lace-edged petticoat, a white blouse with lace at the collar; a red pincushion on her wrist, a needle and thread.
- **Pose `noirblanc` (Wednesday):** the same cut of dress in black with a white lace blouse (**no apron**), and the same *tête en madras* in black-and-white checked madras; still the pincushion.

**Voice:** strong, warm, amused, a market voice that carries.

## Monsieur Larcher (LAR)
**Who:** about 55, rum merchant (his warehouse and office are on the street of the parade) and treasurer of the carnival committee. Pompous, generous with words, very proud of his name and of his gold watch.
**Visual spec:**
- **Build and face:** portly, light-brown skin, a round face, small eyes, a **neat black moustache**, short greying black hair; always mopping his brow with a white handkerchief.
- **Clothes:** a spotless **white linen three-piece suit**, a black tie, black shoes; across the waistcoat a **gold watch chain** from which hangs, next to the watch, one small iron key.
- **Pose `mariee` (Monday):** a huge white **wedding dress** with lace and a long veil, worn over his clothes for the burlesque wedding: his moustache, his black shoes and his gold watch chain (pinned across the bodice) still show. Delighted, twirling.
- **Pose `honte`:** the white suit, shoulders sagging, head bowed, the handkerchief crumpled in his hands.

**Voice:** booming, self-important, a little breathless; small and quiet when ashamed.

## Alcide (ALC)
**Who:** about 24, Larcher's nephew from Guadeloupe. A charming young dandy who loves to dance and to sell.
**Visual spec:**
- **Build and face:** slim and elegant, light-brown skin, a narrow face, a thin pencil moustache, a big easy smile, hair slicked back.
- **Clothes:** a cream-white linen suit with wide trousers, a black bow tie, a straw **boater** with a black band, and conspicuous **black-and-white two-tone shoes** (spectator shoes). No watch.
- **Pose `diable`:** a red devil costume (red suit, red cape, red gloves) with the horned devil mask over his face (mirrorless), dancing wildly on one leg, and on his feet the **black-and-white two-tone shoes**. In the game this figure is part of the crowd: it is never named.

**Voice:** smooth, bright, quick, a salesman's charm; nervous when caught.

## The crowd (cut-outs placed by the engine)
- **`PROP-diable5`:** an adult red devil dancing (as above, red shoes, mirrorless mask). Reused for the whole Tuesday crowd, flipped for variety; the engine gives each mask its own number of mirrors.
- **`PROP-mariee5`:** a tall, lean, clean-shaven man (clearly not Larcher's build or moustache) in a white wedding dress and veil, a bouquet in his hand, beaming (Monday).
- **`PROP-pleureuse5`:** a woman in carnival mourning, black dress, a black-and-white *tête en madras* (no bow knot), a white handkerchief, wailing theatrically for Vaval (Wednesday).

## Voices (Gemini TTS, `audio/cast.json`)
| ID | Voice | Style |
|---|---|---|
| ROS | Laomedeia | a bright, giggly nine-year-old girl who sings everything |
| SIM | Iapetus | low, warm and unhurried, a musician's rhythm |
| MLU | Callirrhoe | strong, warm and amused, a market voice that carries |
| LAR | Alnilam | booming, self-important and a little breathless |
| ALC | Fenrir | smooth, bright and quick, a charming young salesman |

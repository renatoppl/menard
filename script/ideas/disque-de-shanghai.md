# Le Disque de Shanghai — design notes (SPOILERS)

Case 6, A1. Seed: idea O of `script/ideas/outremer-brainstorm.md` (2026-12-17). Source of truth: `script/case6.json`; readable script: `script/disque-de-shanghai.md`.

## Setting (checked)
- The French Concession of Shanghai, January 1935: a French-run district with its own police, trams and schools. **Avenue Édouard-VII** (the filled-in Yangjingbang creek, named in 1916, today Yan'an Road) was its border with the International Settlement, which had its own police. The Concession police recruited Vietnamese officers, so Brigadier Nguyen is plausible.
- The **Customs House clock** on the Bund (1927, bells modelled on Big Ben) chimed the **Westminster quarters**: one phrase at quarter past, two at half past, three at quarter to, four plus the strokes on the hour. That rule is the case's grammar: *et quart, et demie, moins le quart*.
- Avenue Joffre was the heart of Russian émigré life (cafés, shops, musicians).
- Labels are fictional: **Disques Étoile** (Bertin) and its rival **Disques Lotus** (M. Chen, rue de Nankin, across the border). In 1935 records were cut on warm **wax masters**, so the studio keeps them in a heated cabinet and opens the window against the heat.
- Names: the Vietnamese name is written *Nguyen* without diacritics, as French papers of the time did (and the tap-a-word tokenizer needs it).

## Solution
**Vassiliev** composed « La Lune de Shanghai » (and ten other songs), but the label credits « Musique : L. Bertin ». Disques Lotus offered to print his name. On Thursday night:
- **7:45** he says « Bonsoir ! » to Lin Mei and leaves the room, but not the building (the studio has one door; Ah-Fu sells papers there until 8:15 and never sees him go).
- **8:00** Lin Mei leaves (Ah-Fu counts the eight BONGs with her).
- He cuts a **decoy**: the melody on his violin alone, on one of the three blank wax discs left (5 at 18:00, 4 after take 1, 3 after take 2, **2** in the morning). The window is always open, so the Customs House chimes **once** in the take: **8:15**. It is also his signature: the music is his.
- He swaps the decoy into the box marked « Prise 2 » (the decoy has no number scratched in its wax), carries the master in his music portfolio and arrives at Olga's at **8:30**, telling her he left the studio at 7:45 (a quarter-hour tram ride, says Ah-Fu). He slips the master among Olga's records: **12** on the shelf in the afternoon, **13** by 21:45 (the 13th thick and unlabelled).
- **22:00** Bertin locks the main door (only he has the key), so nobody records later in the night.
- He means to sell the master to Lotus at **10:00 on Friday**, the same hour the factory is due to press it.

How the player pins the time: the decoy rings once (et quart); before 8:00 Lin Mei was rehearsing with him at the piano with no machine running; at 8:30 he is at Olga's; so the only « et quart » he can have cut it is **huit heures et quart**, a quarter of an hour after the time he gave.

## Red herrings and secrets
- **Lin Mei** has a Lotus card in her bag (Chen wants her voice; she said no). The card found on the studio floor is therefore someone else's.
- **Bertin** has the motive of the stolen credit turned the other way, and the only key to the main door, but he doesn't play the violin and was at the Club until ten.
- **Olga** loves Vassiliev like a son and keeps his secret badly; her clock gives his real arrival time.

## Ending
The reunion asks who, where (chez Olga, among the Russian records), and at what time the violin disc was cut (8:15). Vassiliev confesses and runs for the border with the master. Nguyen must stop at Avenue Édouard-VII; Isidore crosses as « un touriste ». The ten o'clock strokes ring; Vassiliev can't sell a stolen record under his own name, and Lin Mei asks him to sign it instead. Bertin gives in: « Musique : V. Vassiliev ». A week later the record plays in Olga's café and everyone dances, Isidore badly.

## Bonus
*La montre de l'inspecteur*: on the quay the chime says 3:15 while his watch says 3:05, so it is ten minutes slow.

## Engine additions made for this case
- `{"t":"sfx","name":…,"wait":true}`: the story holds while the sound plays (▶ skips it).
- An investigation object can carry `"listen": "<sfx name>"`: the recording plays after Isidore's line and again on 🔊 (even with music off).
- `meta.timeIdPrefix`: the clock times are said the everyday way (*trois heures et quart*), so their audio IDs carry the case prefix (`TIME-C6-15h15`).
- Render keys drawn by `game/src/art6.js`: `carillon` [phrases, strokes] (panel lit in time with the synthesized chimes of `tools/sfx6.py`), `waxes`, `box`, `rec`, `records`, `label`, `watch`, `fog`, `vasFar`.

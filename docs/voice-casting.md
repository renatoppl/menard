# Voice casting & audio spec

**The working guide is now [`audio/VOICES-AND-MUSIC.md`](../audio/VOICES-AND-MUSIC.md).** Casting and acting notes live in `audio/cast.json`; music prompts live in `audio/music-cues.json`.

## Audio rules (unchanged)
- **Two takes per story line:** normal (`audio/voice/<id>.m4a`) and a genuinely slower performance (`<id>.slow.m4a`), not time-stretched.
- **Gendered lines** (`{prêt}`, `{anglais}`) get one take per player gender: `<id>.m` / `<id>.f`.
- **Native-speaker QA** on every file: names (*Ménard, Grosjean, Bastin*), liaisons (*vous‿êtes*), numbers, and *Bruges / Gand* said the French way.
- **Format:** mono, 150 ms of silence at each end, loudness-matched (`tools/voices.py` does this). No music under the dialogue files; the engine mixes and ducks the music live.
- **Never speak stage directions.** The `direction` column is for acting notes only.
- Any file format the browser plays works (`.m4a`, `.mp3`, `.ogg`, `.wav`). Run `python3 tools/build.py` after adding files; there's no flag to flip.

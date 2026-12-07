# Messages to send to the Nano Banana Pro session

Nano Banana Pro works in its own session on this folder. It only writes to `art/generated/`. Claude, in the main session, reviews each batch, copies the chosen variant to `art/refs/`, and puts it in the game. Send these in order, one message per batch, and wait for each batch to be reviewed before sending the next.

---

### 0 · Opening message (once)
```text
You are the illustrator for this project. First read art/NANO-BANANA.md (the rules), then docs/art-bible.md and docs/characters.md. Your job list is art/NANO-BANANA-JOBS.md: each job has the full prompt, the reference images to attach (files in this folder), the aspect ratio and the file name to save.

Rules for this session:
- Write files ONLY to art/generated/, named <JOB-ID>_v<n>.png. Never overwrite; use the next free number.
- Never write to art/refs/, art/final/ or anywhere else. Another session reviews and approves the art and copies approved images into art/refs/.
- Use the prompt text from the job exactly. Attach the listed images; if a listed art/refs/ file doesn't exist yet, stop and tell me.
- After each batch, list the files you created, then stop and wait.

Reply "ready" when you have read the files.
```

### 1 · Style anchor
```text
Do job STYLE-01. Make 3 variants: art/generated/STYLE-01_v1.png to _v3.png.
```
→ *Then tell Claude: "review STYLE-01".*

### 2 · Isidore
```text
STYLE-01 is approved: art/refs/STYLE-01.png. Do job CHAR-ISI, 3 variants.
```

### 3 · The compartment (most of the game happens here)
```text
CHAR-ISI is approved. Do job BG-compartiment, 2 variants. Attach both listed files: the style anchor and the layout guide art/layout/BG-compartiment.png. Keep the guide's layout exactly.
```
After approval:
```text
BG-compartiment is approved: art/refs/BG-compartiment.png. Starting from that image, do the three edit jobs in order: BG-compartiment-closed, BG-compartiment-station, then BG-compartiment-closed-station (that one starts from the approved station version). Change only what each job says; everything else must stay identical.
```

### 4 · Isidore in the game
```text
Do job POSE-ISI-seated, 3 variants. Flat magenta #FF00FF background, as the job says.
```

### 5 · The passengers' model sheets
```text
Do the model sheets CHAR-GER, CHAR-BAS, CHAR-ODE, CHAR-MOR and CHAR-TOT, 2 variants each. Attach art/refs/CHAR-ISI.png to each for scale and line style.
```

### 6 · The passengers on the bench
```text
Model sheets are approved in art/refs/. Do these pose jobs, 2 variants each: POSE-GER-seated, POSE-GER-cold, POSE-BAS-seated, POSE-BAS-asleep, POSE-ODE-seated, POSE-MOR-seated, POSE-TOT-seated, POSE-TOT-asleep.
```

### 7 · Props
```text
Do PROP-case-red first (3 variants) and stop.
```
After approval:
```text
PROP-case-red is approved. Do every other job in section 6 (Props) of art/NANO-BANANA-JOBS.md, 1 variant each, from PROP-case-red-open-dress to PROP-book-hollow. For the open red suitcases, attach art/refs/PROP-case-red.png.
```

### 8 · Platform cast
```text
Do the model sheets CHAR-CON, CHAR-POR and CHAR-JUL (2 variants each). Then stop.
```
After approval:
```text
Do these pose jobs, 2 variants each: POSE-ISI-standing, POSE-ISI-umbrella, POSE-BAS-standing, POSE-ODE-standing, POSE-GER-standing, POSE-CON-standing, POSE-POR-standing, POSE-POR-lift, POSE-JUL-standing, POSE-JUL-shock.
```

### 9 · The other places
```text
Do BG-quai-ostende, BG-quai-bruxelles and BG-restaurant, 2 variants each, each with its layout guide from art/layout/.
```

### 10 · Portraits
```text
Do all PORTRAIT-* jobs (section 5), 1 variant each.
```

### 11 · Cover (last)
```text
Do KEY-COVER, 3 variants.
```

---

### When Claude asks for a fix
Claude's review gives a one-line edit. Send it like this, in the same Nano Banana chat as the image:
```text
Edit art/generated/<JOB-ID>_v<n>.png: same image, change only this: <Claude's instruction>. Save it as the next version of <JOB-ID>.
```

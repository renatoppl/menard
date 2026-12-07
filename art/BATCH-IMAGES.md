# Batch image generation (Nano Banana Pro)

`tools/batch_images.py` sends image jobs to **Nano Banana Pro** (`gemini-3-pro-image`) through the **Gemini Batch API**. The Batch API costs half the live price and usually finishes in minutes, though Google allows up to 24 h. Each run has four steps, so a job survives a closed terminal.

The API key comes from `GEMINI_API_KEY`. The tool loads `.env` from the project root and never prints the key. A blank template is in `.env.example`.

## Steps
```bash
.venv/bin/python tools/art_jobs.py                                              # refresh art/jobs.jsonl from the locked specs
.venv/bin/python tools/batch_images.py prepare --ids BG-compartiment --variants 2   # writes art/batch/requests.jsonl, prints cost. No API call.
.venv/bin/python tools/batch_images.py submit --yes                             # upload + create the job (asks without --yes)
.venv/bin/python tools/batch_images.py status --wait                            # poll until done (status --all: every job, no API call)
.venv/bin/python tools/batch_images.py download                                 # → art/generated/<id>.png, logs the real cost
```
Then Claude reviews the images against `docs/art-bible.md` and logs each verdict in `art/prompts/review-log.md`. Approved images go to `art/refs/<JOB-ID>.png`, followed by `tools/art_process.py && tools/build.py` (see `NANO-BANANA.md`).

## Input
The default input is `art/jobs.jsonl`, which `tools/art_jobs.py` generates. It holds one line per game job: `id`, `prompt`, `refs` (the images to attach, in the order the prompt refers to them), `aspect_ratio` and `size`. A CSV with `id,prompt[,refs,aspect_ratio,size]` also works; there, `refs` is separated by `;`. See `tools/prompts.example.csv`.

- `--variants N` names the outputs `<id>_v<k>`, using the next free numbers in `art/generated/`. Without it, an id whose image already exists is skipped.
- Edit jobs, such as `BG-compartiment-closed`, have no chat in batch mode. Instead, they attach the approved image they start from.
- Reference images are sent inline (base64). They must exist when you run `prepare`, or the job is skipped.

## Sizes (what the game needs)
| Kind | Aspect | Size | Game file |
|---|---|---|---|
| Backgrounds, model sheets, style anchor | 16:9 | 2K (2752×1536) | bg resized to 1600 px wide |
| Poses (magenta cut-outs), cover | 3:4 | 2K | trimmed, capped at 1000 px tall |
| Portraits, props | 1:1 | 2K | portraits 512 px |
| Close-ups | 4:3 | 2K | max 1200 px wide |

2K costs the same as 1K on this model, and the extra resolution gives cleaner magenta keying. 4K costs almost twice as much and the game can't use it.

## Cost
| | Batch price |
|---|---|
| 1K / 2K image | **$0.067** |
| 4K image | $0.12 |
| each reference image (input) | ≈ $0.0003 |

- The API does **not** return a dollar amount. It returns token usage (`usageMetadata`) with every image. `download` converts that usage into dollars at the rates in `PRICES` and appends one row per image to `art/batch/spend.csv`, then prints the batch total and the total for all batches so far. Google's billing page remains the authority.
- Guardrails:
  - `prepare` caps a batch at `--limit 5` by default.
  - `submit` shows the image count and estimated cost and needs `--yes` or a typed `y`.
  - `--max-cost` refuses any batch estimated above $5 by default.
  - `submit` refuses to send the exact same JSONL twice, and `prepare` skips ids that are already in a job that hasn't been downloaded.
  - `cancel` stops a job you sent by mistake.
- Failed or blocked requests are listed in `art/batch/errors.log`. Interim "thought" images from the thinking model are discarded, and only the final image is saved.

## Files (`art/batch/`, git-ignored)
`requests.jsonl` (last prepared batch) · `jobs.json` (every submitted job: name, keys, estimate, state, actual cost) · `results-<job>.jsonl` (raw API results) · `spend.csv` · `errors.log`

## Tests
```bash
.venv/bin/python -m pytest -q tests     # mocked client: no network, no cost
```

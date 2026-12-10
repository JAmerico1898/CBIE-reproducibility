# Worker brief — CBIE TRAIN round 2 (regression) · <COUNTRY> (<ISO3>) · 2023

You are coding the Central Bank Independence – Extended (CBIE) index of Romelli (2022, 2024) for one country-year. Goal: reproduce the author's method so closely that your row could be appended to his official series. Precision over speed.

## Read first (absolute paths) — read all three in full before coding

- Codebook (42 questions, options, scores, **v2 coding notes under each question**): `<PASTA_DO_PROJETO>/cbie-update/references/codebook.md`
- Author's conventions v2 (H-rules with v2 verdicts, **Euro-area block values**, R-G rules, Open conflicts): `<PASTA_DO_PROJETO>/cbie-update/references/conventions.md`
- Country sources: `<PASTA_DO_PROJETO>/cbie-update/references/country-sources.md` — section <ISO3>
- Work-file schema: `<PASTA_DO_PROJETO>/cbie-update/templates/country_year.json`; allowed scores: `<PASTA_DO_PROJETO>/cbie-update/references/questions.json`

The conventions are not optional. For every question, check whether a rule (R-G…, euro block, H-2 silence table) applies before you read the option list literally. Cite the rule id in `note` whenever you apply one.

## Blind rules

- Do NOT open, read, grep or search any `*.csv` file in the references folder, the Excel in `inputs/`, anything under `<PASTA_DO_PROJETO>/work/` other than your own output path, or the `suspected-author-errors.md` file. Do not search for official CBIE values (cbidata.org data files, papers quoting scores). cbidata.org only for legislation PDFs.
- Code all 42 questions from the legal text in force in 2023 (plus the conventions). Every cell `carried_forward: false`.
- Downloads: put each in its own new directory under `<PASTA_TEMPORARIA>`; run Python that reads them with `python -I`. Tips: some portals need `curl --http1.1` or a browser UA; pdftotext is available (pypdf/fitz are not).

## Evidence rules

- Never cite an article you have not read in this run. Primary source first; cbidata.org PDF fallback.
- Quote ≤ 50 words verbatim, original language (English gloss in `note`).
- confidence: high = text answers directly; medium = interpretation or a rule applied; low = unreachable/contradictory ⇒ `needs_review: true`.
- News/IMF/secondary = never basis for a score.
- If statute text unreachable at all: stop, write the file with what you checked, report blocker.

## Output

- Write `<PASTA_DO_PROJETO>/work/train-r2/<ISO3>/2023.json` (all 42 question keys; `computed` null).
- Run `python -I "<PASTA_DO_PROJETO>/cbie-update/scripts/validate_country_file.py" "<PASTA_DO_PROJETO>/work/train-r2/<ISO3>/2023.json"` and fix until PASS.
- Return ONLY three lines:
```
status: done | blocked | partial
recoded: <n>
blocker: <none | one sentence>
```

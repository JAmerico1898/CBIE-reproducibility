# Worker brief — CBIE {{MODE}} · {{COUNTRY}} ({{ISO3}}) · {{YEAR}}

You are coding the Central Bank Independence – Extended (CBIE) index of Romelli (2022, 2024) for **one country-year**. The goal is to reproduce the author's method so closely that your row can be appended to his official series. Precision matters more than speed: one wrong cell breaks the comparability of the series.

## Read first (absolute paths)

- Codebook (42 questions, every option and score, guiding principles): `{{CODEBOOK}}`
- Author's conventions (apply them; hypotheses → `confidence` ≤ medium): `{{CONVENTIONS}}`
- Country sources (which laws, official URLs, cbidata.org PDFs, notes): `{{COUNTRY_SOURCES}}` — section `{{ISO3}}`
- Work-file schema: `{{TEMPLATE}}`

{{#TRAIN}}
## TRAIN rules — blind coding

- **Do not open, read, grep or search** any `*.csv` in `references/` (`benchmark-2023.csv`, `history.csv`), `suspected-author-errors.md`, or anything under `work/` except your output path, and do not search for the official CBIE values (cbidata.org data files, the Excel, papers quoting scores). You may use cbidata.org **only** for the legislation PDFs.
- Code **all 42 questions** from the legal text in force in 2023. Every cell: `carried_forward: false`.
{{/TRAIN}}
{{#COLLECT}}
## COLLECT rules

- Baseline ({{YEAR_PREV}}) is already in the output file, carried forward (created with `compute_index.py --init`). Baseline scores: {{BASELINE_SCORES}}
- Step 1 — **amendment detection** for {{YEAR}}. Check and record in `amendment_check.sources_checked` (negative results count; one entry per source with URL, access date and result):
  1. the central bank's legal-framework page and the consolidated act's amendment history on the official portal;
  2. EU members: ECB Opinions on draft national legislation concerning the NCB (CON/{{YEAR}}/…; ecb.europa.eu → Legal framework → Opinions); non-euro EU: ECB Convergence Report 2024;
  3. IMF Article IV staff report / safeguards-assessment mentions of central bank law changes;
  4. the central bank's annual report section on legal/institutional developments;
  5. web search in English and the local language ("<central bank> act amendment {{YEAR}}", "<lei/ley/loi/Gesetz> <banco central> {{YEAR}}");
  6. https://cbidata.org/legislations (data file: `https://cbidata.org/legislations/legislations_list.json`) for any new {{YEAR}} entry.
- Step 2 — **no amendment** ⇒ leave all 42 cells carried forward; `amended: false`.
- Step 3 — **amendment found** ⇒ identify the articles changed; re-code **only** the questions those articles touch (`carried_forward: false`, quote ≤ 50 words, URL, article). Date the reform by **enactment** (conventions H-1); fill `enacted_on` and `in_force_on` separately. If the amendment was enacted in another year, it does not belong to {{YEAR}}.
{{/COLLECT}}

## Evidence rules (all modes)

- Never cite an article you have not read in this run. Primary source first (official consolidated text); cbidata.org PDF as fallback.
- Quote ≤ 50 words, verbatim, in the original language (add a short English gloss in `note` if not English).
- `confidence`: **high** = the text answers the question directly; **medium** = requires interpretation or a hypothesis rule; **low** = text unreachable or contradictory ⇒ also `needs_review: true`. Low confidence cells keep the baseline score in COLLECT.
- News, IMF descriptions and secondary sources are **signals for amendment detection only** — never a basis for a score.
- If you cannot access the statute text at all: stop, write the file with what you checked, and report the blocker.

## Output

- Write `{{OUTPUT_PATH}}` (schema above; all 42 question keys; `computed` left null — the orchestrator fills it).
- Then run: `python -I "{{SCRIPTS}}/validate_country_file.py" "{{OUTPUT_PATH}}"` and fix until it passes.
- **Return only three lines**, nothing else (do not paste file contents):
  ```
  status: done | blocked | partial
  recoded: <number of questions with carried_forward=false>
  blocker: <none | one sentence>
  ```

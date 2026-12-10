---
name: cbie-update
version: 2.0.0
description: Extends Davide Romelli's Central Bank Independence – Extended (CBIE) index (cbidata.org; Romelli 2022 Economic Policy, 2024 BAFFI CAREFIN WP 217) to 2024 and 2025 for a fixed 43-country sample, reproducing the author's 42-question coding so new rows append to the official 1923–2023 series. Two modes — TRAIN (blind re-coding of 2023 vs the official values, to learn the author's conventions) and COLLECT (amendment detection and re-coding for 2024/2025, with an audit trail). Use whenever the user mentions CBIE, the central bank independence index, Romelli, cbidata, "update the CBI index for 2024/2025", "train the CBIE skill on 2023", coding central bank statutes, or in Portuguese "índice de independência do banco central", "atualizar o CBIE", "índice de Romelli" — even if they only ask to check whether a central bank law changed for this index.
---

# cbie-update

## Purpose

Romelli's CBIE dataset stops in 2023 and the author confirmed no newer vintage exists. This skill produces the 2024 and 2025 rows for 42 of his countries (+ Hong Kong SAR, coded from scratch) so that they can be **appended to the official file and used as one series**. That requirement drives everything: code exactly as the author would, keep his values where unsure, and leave an audit trail a referee can follow.

Most 2024/2025 rows will be carry-forwards (statute reforms are rare: ~25 reforms in these countries since 2010). The value is in (i) never missing an amendment and (ii) coding the few amended clauses exactly as the author would.

## When to use

- "Update / extend the CBIE index to 2024 (2025)", "run COLLECT for Brazil", "continue the CBIE run".
- "Train the CBIE skill on 2023", "run TRAIN", "package v2".
- "Did <country>'s central bank law change in 2024?" in the context of this index.

## Inputs and folders

Skill folder (read-only at run time):

| Path | What | Who reads it |
|---|---|---|
| `references/codebook.md` | §1.1 principles, 42 questions with every option/score (verbatim, checked vs PDF), column mapping, data notes | workers, adjudicator |
| `references/questions.json` | machine version of the 42 questions (allowed scores) | scripts |
| `references/aggregation.md` | formulas, rounding, `_ref` rule, tolerances | orchestrator |
| `references/conventions.md` | author's conventions (v1: hypotheses H-1…H-5, H-Q1, H-Q7) | workers |
| `references/country-sources.md` | per country: laws the author lists on cbidata.org (★ = in force 2023), official consolidated URLs, notes | workers |
| `references/suspected-author-errors.md` | cells where the author looks wrong (value kept) | adjudicator |
| `references/benchmark-2023.csv` | official 2023 row, 42 countries, 64 columns — **never shown to TRAIN workers** | orchestrator, scripts |
| `references/history.csv` | official rows, all years — **never shown to TRAIN workers** | orchestrator, adjudicator |
| `templates/country_year.json`, `templates/state.json`, `templates/worker_brief.md` | schemas and the worker brief | orchestrator |

Work folder (written at run time): `<PASTA_DO_PROJETO>/work\` in Claude Code / desktop (any project folder works; call it `WORK`). Layout: `WORK/state.json`, `WORK/<ISO3>/<year>.json` (COLLECT), `WORK/train/<ISO3>/2023.json` (TRAIN), `WORK/output/` (deliverables). In claude.ai chat there is no shared folder: produce the files as downloads and ask the user to drop them into `work\`.

## Start of every run

1. Read `WORK/state.json`; if absent, copy `templates/state.json` there. Never redo a cell marked `done`.
2. Tell the user in one line which mode, which country-years are pending, and what this segment will do.
3. Pick the next batch (≤ `batch_size` = 5 pending country-years; COLLECT does 2024 before 2025 for each country, since 2025 starts from the 2024 result).

## Mode TRAIN (2023) — produces v2

Goal: learn how the author resolved ambiguity by re-coding 2023 blind and comparing.

1. **Blind re-coding.** For each of the 42 countries, one worker codes all 42 questions for 2023 from the legislation, using only `codebook.md`, `country-sources.md`, `conventions.md`. Fill the brief with mode TRAIN; **never** put author values, `benchmark-2023.csv` or `history.csv` paths into a TRAIN brief. Output `WORK/train/<ISO3>/2023.json`.
2. **Validate** each file: `python -I scripts/validate_country_file.py WORK/train/<ISO3>/2023.json`.
3. **Compare:** `python -I scripts/compare_benchmark.py --train-dir WORK/train` → `WORK/train/diff-report.md` (agreement overall / by question / dimension / country; mismatch list sorted by question).
4. **Adjudicate** every mismatch (re-read the article; you may now look at `history.csv` to see when the author's value last changed). Put each in exactly one bin and log it in `WORK/train/training-log.md` (country, question, author, skill, article, bin, action):
   - **(a) skill misread the law** → add a *Coding note* under that question in `codebook.md`;
   - **(b) author's judgment on an ambiguous clause** → add a rule to `conventions.md` (format: question · situation pattern · author's choice · example country/article · rule to apply), or mark an H-rule confirmed / rejected / refined;
   - **(c) suspected author error** → row in `suspected-author-errors.md`. The author's value is kept in all outputs.
5. **Gate.** Re-code blind a regression subset of ≥ 10 countries with the updated files — cover the euro area (e.g., DEU, FRA, ITA, ESP, LVA), dual-law systems (BRA, GBR, IND, MEX) and recent reformers (SWE, IDN, HUN, CHL). Put the subset in `state.json → train.regression_subset`, write to `WORK/train-r2/<ISO3>/2023.json`, then
   `python -I scripts/compare_benchmark.py --train-dir WORK/train-r2 --countries <list> --gate 0.95`.
   The skill is trained when agreement ≥ 95 % **and** every remaining mismatch has a bin in `training-log.md`. Below 95 %: iterate steps 4–5.
6. **Package v2** (the user can do this alone):
   1. Copy the updated `codebook.md`, `conventions.md`, `suspected-author-errors.md` into `cbie-update/references/` (if edited in place, nothing to copy).
   2. In this file's front-matter set `version: 2.0.0`; add a line under "Decisions taken at build time" → "v2 trained on <date>, gate <x> %".
   3. Re-zip: `python -I -c "import shutil; shutil.make_archive('cbie-update-v2','zip','<PASTA_DO_PROJETO>/','cbie-update')"`.
   4. Re-install in the three routes (see "Install / re-install").

## Mode COLLECT (2024, 2025)

Per country-year, in this order:

1. **Baseline.** `python -I scripts/compute_index.py --init <ISO3> <YEAR> --out WORK/<ISO3>/<YEAR>.json` — copies the previous year's 42 scores (2023 from `benchmark-2023.csv`; for 2025 add `--prev WORK/<ISO3>/2024.json`) as carried-forward cells. Hong Kong: no baseline — the worker codes all 42 (see below).
2. **Worker** (brief = `templates/worker_brief.md`, mode COLLECT) does the amendment detection and any re-coding. Minimum sources, each recorded in `amendment_check.sources_checked` — negative evidence counts:
   - central bank legal-framework page and the consolidated act's amendment history on the official portal (`country-sources.md`);
   - EU members (22 of the 43): ECB Opinions on draft legislation concerning the NCB (CON/2024/…, CON/2025/…); non-euro EU members: ECB Convergence Report (June 2024);
   - IMF Article IV staff reports / safeguards assessments;
   - the central bank's annual report section on legal/institutional developments;
   - web search in English and local language;
   - cbidata.org/legislations (data file `legislations_list.json`) for a new 2024/2025 entry.
3. **No amendment** → all 42 carried forward, `amended: false`, all `_ref = 0`.
4. **Amendment found** → re-code only the questions the amended articles touch (`codebook.md` + `conventions.md`, dating rule H-1); quote ≤ 50 words + URL; `enacted_on` and `in_force_on` separately.
5. **Orchestrator:** `validate_country_file.py`, then `compute_index.py WORK/<ISO3>/<YEAR>.json` (fills dimensions, index, `_ref` vs previous year), set the cell `done` in `state.json`, append to `runs`, report one line per country.
6. When all cells are done: `python -I scripts/build_output.py --work WORK` (use `--allow-partial` for an interim build).

**Hong Kong SAR** (not in Romelli): code 2023, 2024, 2025 from scratch (Exchange Fund Ordinance Cap. 66; Banking Ordinance Cap. 155; Linked Exchange Rate System documents). Every cell `carried_forward: false` in 2023; answer with the option matching the legal text and document the fit problem in `note`; `not_in_romelli: true`; HK 2023 `_ref` stay null.

**Leads — candidates to verify, not facts** (confirm or discard each from primary sources): Argentina (DNU 70/2023 and the 2024 legislative package); Australia (Monetary Policy Board amendment to the Reserve Bank Act, around 2024–2025); Hungary (MNB Act amendments 2024–2025; author lists a 2024-01 reprint); Indonesia (P2SK Law implementation); Mexico; Chile; Turkey; Russia (86-FZ is amended several times a year); Saudi Arabia (2020 Saudi Central Bank Law and later amendments); China (2020 draft revision of the PBC Law); Latvia (2021 Law on Latvijas Banka — see conventions H-1 counter-signal).

## Subagent protocol

- **Agent tool available (Claude Code, desktop/Cowork):** take up to 5 pending country-years and launch **5 workers in one message**, one country-year each. Fill `templates/worker_brief.md`: country, ISO3, year, mode, absolute paths of `codebook.md`, `conventions.md`, `country-sources.md`, the template, the scripts folder, the output path, and — COLLECT only, never TRAIN — the baseline scores. Workers write the JSON and return **three lines** (status, number re-coded, blocker). Do not ask them for file contents.
- **The orchestrator never reads legislation.** It validates, computes, updates `state.json`, reports progress, and launches the next batch. One batch of 5 per run segment; the user says "continue" for the next.
- **No Agent tool (claude.ai chat):** run the same brief inline, **one country-year per conversation**; hand back the work JSON (and `state.json`) as downloads.
- A worker that cannot reach the statute text stops and reports the blocker; it does not infer scores from news or IMF descriptions (those are amendment-detection signals only). The orchestrator marks the cell `blocked` in `state.json` with the reason.

## Evidence rules

- **No citation without reading:** every `basis` names an article the worker read in this run.
- **Quotes ≤ 50 words**, verbatim, original language; English gloss in `note` if needed.
- **Confidence:** high = text answers directly; medium = interpretation or a hypothesis rule applied; low = unreachable/contradictory ⇒ `needs_review: true` (COLLECT keeps the baseline score).
- **Negative evidence counts:** each source checked with no change is recorded with URL, date, result.
- Primary source first; cbidata.org PDFs are the fallback and the catalog of which law the author used.
- Euro-area countries: code the national law (conventions H-4). Dual-law systems: read every act listed in `country-sources.md`.

## Scripts and how to run them

All Python 3, standard library + `openpyxl` (only `build_output.py`), run with `python -I`; each has `--help` and exits non-zero on failure.

| Script | Run | Does |
|---|---|---|
| `compute_index.py` | `--selftest` · `FILE.json [--prev P]` · `--init ISO3 YEAR --out PATH [--prev P]` | formula test vs official 2023; fill `computed`; create carried-forward baseline file |
| `validate_country_file.py` | `FILE.json [...]` | schema + allowed scores + evidence fields |
| `compare_benchmark.py` | `--train-dir DIR [--countries ...] [--gate 0.95]` | TRAIN diff report |
| `build_output.py` | `--work WORK [--allow-partial]` | xlsx (4 sheets) + csv + report.md |

## Decisions taken at build time

- **Legislation catalog source:** cbidata.org/legislations loads its table from `https://cbidata.org/legislations/legislations_list.json`; that file (2,247 entries, 999 for our 42 countries) was used instead of a browser. ★ in `country-sources.md` = most recent non-constitution entry dated ≤ 2023-12; ⚑ = entry dated after 2023 (only Hungary 2024-01).
- **Codebook check:** options were verified string-by-string against the PDF text (42 questions, 151 options, 0 mismatches).
- **Scores outside the printed codebook:** the author's data use 0.33 (not the printed 0.30) for II.1 "only advises", and a five-level scale (adds 0.75, 0.25) for IV.7. `questions.json → observed_variants` lists them; the validator accepts them with a warning; meaning of IV.7 0.75/0.25 is hypothesis H-Q7.
- **Rounding:** dimensions and index stored at 4 decimals from unrounded means. The author stores mostly 3 decimals; max deviation 0.0003 over all 2,476 official rows (17,332 comparisons). The `_ref` rule matches all 17,038 official dummies.
- **`compute_index.py --init`** added (not in the spec's script list as a separate tool) so workers start from an exact carried-forward file instead of typing 42 cells.
- **openpyxl under `python -I`:** `-I` hides the user site-packages where openpyxl is installed on the build machine; `build_output.py` appends the user site path only if the import fails. Other scripts need only the standard library.
- **Cell agreement** in TRAIN = |skill − author| < 0.005.
- **`state.json`** holds both COLLECT cells (incl. HKG 2023) and a `train` block; statuses: `pending | in_progress | done | blocked`.
- **Official-URL checks:** done from the build machine; several portals block scripts (403) or time out but open in a browser — noted per country.
- **v2 trained on 2026-10-29, gate 97.6 %** (15-country blind regression: DEU, FRA, ITA, ESP, LVA, NLD, BRA, GBR, IND, MEX, SWE, IDN, HUN, CHL, ROU; 15/630 mismatches, all binned). Round 1 (42 countries) was 69.7 %; 535 mismatches adjudicated into 87 conventions rules (incl. euro-area block values for 31 questions), codebook coding notes, 26 suspected author errors. Log: `work/train/training-log.md`.

## Install / re-install in the three routes

- **Claude Code:** copy the folder to `%USERPROFILE%\.claude\skills\cbie-update\` (personal) or `<project>\.claude\skills\cbie-update\`. Restart the session; check with "what skills do you have?".
- **Claude desktop / Cowork and claude.ai chat:** Settings → Capabilities → Skills → Upload skill → choose `cbie-update-v1.zip` (zip of the folder; v2 → `cbie-update-v2.zip`). Remove the old version first when re-installing.
- The skill reads and writes files relative to `WORK`; in chat, the user uploads `state.json` and the previous year's work file at the start of each conversation.

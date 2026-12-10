# Adjudication brief — CBIE TRAIN round 1 (2023)

You adjudicate the mismatches between a blind re-coding of 2023 (the "skill") and Romelli's official CBIE 2023 values (the "author") for **one group of questions**, across all 42 countries. Goal: learn how the author resolves ambiguity, so the next blind round reaches ≥ 95 % cell agreement. The author's values are kept in all outputs; we are learning his method, not correcting him.

## Inputs (absolute paths)

- Mismatch list: `<PASTA_DO_PROJETO>/work/train/diff-report.md` — section "Mismatches (sorted by question)"; take only rows for your questions. Also look at the "By question" table.
- Skill's coding per country: `<PASTA_DO_PROJETO>/work/train/<ISO3>/2023.json` — each question has score, basis, quote, url, note, confidence. Read the cells for your questions in **all 42 files** (matches too: they show what reasoning works).
- Codebook: `<PASTA_DO_PROJETO>/cbie-update/references/codebook.md` (questions, options, scores, principles).
- Conventions: `<PASTA_DO_PROJETO>/cbie-update/references/conventions.md` (H-rules).
- Suspected author errors: `<PASTA_DO_PROJETO>/cbie-update/references/suspected-author-errors.md`.
- Country sources: `<PASTA_DO_PROJETO>/cbie-update/references/country-sources.md`.
- **Allowed now** (not during blind coding): `<PASTA_DO_PROJETO>/cbie-update/references/history.csv` (official rows, all years; columns `country,year,iso_a3,...,cbie_board_q1,...`) and `benchmark-2023.csv`. Use history to see **when** the author's value last changed and which law/reform year that matches — the strongest clue to which provision he read. Also compare the author's value pattern across countries (e.g., all euro-area NCBs get the same value ⇒ a convention, not a reading).
- Statute texts: re-read the article when needed (official portal or cbidata.org legislation PDFs, catalog `https://cbidata.org/legislations/legislations_list.json`). Downloads go into a new directory under `<PASTA_TEMPORARIA>`; read them with `python -I`; pdftotext is available.

## Method

1. For each question in your group, first look **across countries**: which systematic gap explains most mismatches (e.g., skill reads "appointed by the head of state on proposal of government" as government appointment but author scores it differently; skill counts statutory vs. constitutional provisions differently; author ignores a secondary act; author treats an absent provision as X)? Write the pattern as a rule.
2. Then classify **every** mismatch row into exactly one bin:
   - **(a) skill misread the law** → a *Coding note* for that question in the codebook (what to look for / how to read the option wording);
   - **(b) author's judgment on an ambiguous clause** → a conventions rule (format: `question · situation pattern · author's choice · example country/article · rule to apply`), or confirm / reject / refine an existing H-rule;
   - **(c) suspected author error** → only when the text is unambiguous, the author's value contradicts it, and no consistent pattern across countries explains it. Use sparingly.
3. A rule must generalize: check it against the **matching** countries too (a rule that fixes 5 mismatches but breaks 3 matches is wrong). State how many of your mismatches each rule resolves and that it breaks no current match.

## Output — write ONE file, do not edit any reference file

`<PASTA_DO_PROJETO>/work/train/adjudication/<GROUP>.md` with these sections:

```
# Adjudication <GROUP>
## Summary
<questions, mismatches, counts per bin, expected agreement after rules>
## Proposed codebook coding notes
### <question id, e.g. I.1 (cbie_board_q1)>
- Coding note: ...
## Proposed conventions rules
- R-<GROUP>-1 · <question> · <situation pattern> · author's choice: <score> · examples: <ISO3 art.> · rule: ...
## H-rule verdicts (if any)
- H-x: confirmed | rejected | refined — evidence
## Suspected author errors
| ISO3 | question | author | text says | why error, not convention |
## Training-log rows
| country | question | author | skill | article | bin | action (rule id / note) |
```

One training-log row per mismatch in your group — no row missing.

## Return

Only 4 lines: `status`, `mismatches: <n> (a=<n>, b=<n>, c=<n>)`, `rules: <n>`, `blocker: <none | sentence>`.

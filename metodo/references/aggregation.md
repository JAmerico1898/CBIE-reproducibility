# Aggregation, rounding, reform dummies, validation tolerance

## Formulas

- **Question score** `q` ∈ allowed set of that question (`questions.json` → `options[].score`, plus `observed_variants` for `cbie_policy_q1` and `cbie_lending_q7` — see the data notes in `codebook.md`).
- **Dimension** `cbie_<dim>` = simple mean of its question scores, computed from the **unrounded** question scores:
  - `cbie_board` = mean(q1…q14) · `cbie_policy` = mean(q1…q5) · `cbie_obj` = the single score · `cbie_lending` = mean(q1…q8) · `cbie_finindep` = mean(q1…q12) · `cbie_report` = mean(q1…q2).
- **Index** `cbie_index` = simple mean of the six **unrounded** dimensions (equal weight per dimension, not per question).
- **Storage**: dimensions and index rounded to **4 decimals**.

## Reform dummies

- `cbie_<dim>_ref` = 1 if any question of that dimension differs from the previous year, else 0.
- `cbie_index_ref` = 1 if any of the 42 questions differs, else 0.
- The dummy compares **question scores**, not dimension values: a change in two questions that cancels out in the mean still sets `_ref = 1`.
- Previous year for 2024 = official 2023 row (`benchmark-2023.csv`); for 2025 = the skill's 2024 work file.
- Hong Kong SAR 2023: no previous year ⇒ all `_ref` empty (null).

## Evidence that these rules are the author's (build-time checks, 2026-10-29)

| Check | Rows / cells | Result |
|---|---|---|
| `compute_index.py --selftest` on `benchmark-2023.csv` (dims + index from official question scores) | 42 rows, 294 comparisons | max abs diff 0.0003 — PASS (tolerance 0.001) |
| Same test on `history.csv` (all years 1923–2023) | 2,476 rows, 17,332 comparisons | max abs diff 0.0003 — PASS |
| `_ref` rule (any question changed vs t-1) vs official dummies | 17,038 cells | 100 % match |

**Rounding observation.** The official file stores most dimensions and the index at 3 decimals (e.g., Brazil 2023 `cbie_board` = 0.393 for an exact mean of 0.392857), sometimes 4 (e.g., 0.5655). Values are stored as float32 in the Excel (0.33000001…); the CSVs in this folder were cleaned to 4 decimals. Because the official values are not consistently rounded, the skill rounds to 4 decimals and accepts any deviation ≤ 0.001 as identical. Do **not** try to replicate the author's 3-decimal truncation.

## Validation tolerance

- Formula test (selftest): |computed − official| ≤ **0.001** for every `cbie_<dim>` and `cbie_index`.
- Cell agreement in TRAIN (`compare_benchmark.py`): a question cell agrees when |skill − author| < 0.005 (scores are two-decimal discrete values, so this is equality).
- TRAIN gate: ≥ 95 % cell agreement on the regression subset (see `SKILL.md`, Mode TRAIN).

## Out of scope

`cbie_gmt`, `cbie_cwn_lvau`, `cbie_cwn_lvaw`, `cbie_cwne` (legacy indices recomputed by the author with other weights) and `cbie_cbiconstitution` are left **empty** in the 2024/2025 output.

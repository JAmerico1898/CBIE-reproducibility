# CBIE-reproducibility

Supplementary material for the extension of the Central Bank Independence – Extended (CBIE) index of Romelli (2022, 2024) to the year 2024, for the 42 countries of the official series. The official series ends in 2023 ([cbidata.org](https://cbidata.org)). The 2024 values were coded from the central bank laws in force in 2024, with the author's 42-question codebook, and are used in a paper as a control variable.

The coding was done by a large language model (Claude Opus 5.5, Anthropic, run through Claude Code in October 2026) under written instructions, after a calibration on 2023 against the official values. One of the authors reviewed the six scores that changed in 2024 and the four cells flagged for review against the official legal texts. This repository holds everything needed to check each 2024 score against its legal source, to recompute the index, and to repeat the calibration and the coding with another coder.

## Contents

| Folder | What it holds |
|---|---|
| `nota_metodologica/` | Methodological note (Portuguese; .md and .docx) |
| `metodo/` | Coding instructions (`SKILL.md`), annotated codebook, 87 coding conventions, 26 suspected author errors, sources by country, aggregation rules, templates and Python scripts |
| `dados_2024/` | One file per country with the 42 scores for 2024 and, for each score, its legal provision, verbatim quote, URL, access date, enactment and entry-into-force dates; `cbie_2024.csv` with all 42 countries |
| `calibracao_2023/` | Blind 2023 codings of the two calibration rounds (42 countries, then 15), with the classification of every disagreement |

## Results in brief

- Calibration on 2023: 69.7% cell agreement in round 1 (1,764 cells), 97.6% in round 2 (630 cells, 15 countries). Mean absolute difference in the aggregate index in round 2: 0.023 (maximum 0.125). This is in-sample agreement: no official 2024 values exist to validate against.
- 2024: ten countries amended their central bank law; scores changed in three (Australia, Denmark, Turkey), six cells in total.

## Reproduce

Romelli's data are not redistributed. Download `CBIData_Romelli_2025.xlsx` from cbidata.org, then, inside `metodo/scripts/` (Python 3; `openpyxl` for step 1):

```
python -I extrair_referencias.py CBIData_Romelli_2025.xlsx                 # build reference series
python -I compute_index.py --selftest                                     # formulas vs official 2023: max diff 0.0003
python -I compare_benchmark.py --train-dir ../../calibracao_2023/rodada2  # agreement 0.9762
python -I compute_index.py ../../dados_2024/BRA/2024.json                 # recompute a 2024 row
```

Step-by-step instructions, in Portuguese, are in [LEIAME.md](LEIAME.md).

## References

Romelli, D. (2022). The political economy of reforms in central bank design: evidence from a new dataset. *Economic Policy*, 37(112), 641–688.

Romelli, D. (2024). Trends in central bank independence: a de-jure perspective. BAFFI CAREFIN Centre Research Paper n. 217.

# TRAIN diff report — blind 2023 re-coding vs official CBIE 2023

Countries compared: **15** (subset) · cells: **630** · agreement: **97.6%** (615/630) · mismatches: **15**

Gate 95%: **PASS**

## By dimension

| Dimension | Agreement | Cells |
|---|---|---|
| `cbie_board` | 97.1% | 210 |
| `cbie_policy` | 98.7% | 75 |
| `cbie_obj` | 86.7% | 15 |
| `cbie_lending` | 99.2% | 120 |
| `cbie_finindep` | 97.2% | 180 |
| `cbie_report` | 100.0% | 30 |

## By question (worst first)

| Question | Item | Agreement | Mismatches |
|---|---|---|---|
| `cbie_obj` | III.1 | 86.7% | 2 |
| `cbie_finindep_q5` | V.5 | 86.7% | 2 |
| `cbie_board_q3` | I.3 | 93.3% | 1 |
| `cbie_board_q4` | I.4 | 93.3% | 1 |
| `cbie_board_q9` | I.9 | 93.3% | 1 |
| `cbie_board_q10` | I.10 | 93.3% | 1 |
| `cbie_board_q11` | I.11 | 93.3% | 1 |
| `cbie_board_q13` | I.13 | 93.3% | 1 |
| `cbie_policy_q1` | II.1 | 93.3% | 1 |
| `cbie_lending_q3` | IV.3 | 93.3% | 1 |
| `cbie_finindep_q4` | V.4 | 93.3% | 1 |
| `cbie_finindep_q6` | V.6 | 93.3% | 1 |
| `cbie_finindep_q7` | V.7 | 93.3% | 1 |
| `cbie_board_q1` | I.1 | 100.0% | 0 |
| `cbie_board_q2` | I.2 | 100.0% | 0 |
| `cbie_board_q5` | I.5 | 100.0% | 0 |
| `cbie_board_q6` | I.6 | 100.0% | 0 |
| `cbie_board_q7` | I.7 | 100.0% | 0 |
| `cbie_board_q8` | I.8 | 100.0% | 0 |
| `cbie_board_q12` | I.12 | 100.0% | 0 |
| `cbie_board_q14` | I.14 | 100.0% | 0 |
| `cbie_policy_q2` | II.2 | 100.0% | 0 |
| `cbie_policy_q3` | II.3 | 100.0% | 0 |
| `cbie_policy_q4` | II.4 | 100.0% | 0 |
| `cbie_policy_q5` | II.5 | 100.0% | 0 |
| `cbie_lending_q1` | IV.1 | 100.0% | 0 |
| `cbie_lending_q2` | IV.2 | 100.0% | 0 |
| `cbie_lending_q4` | IV.4 | 100.0% | 0 |
| `cbie_lending_q5` | IV.5 | 100.0% | 0 |
| `cbie_lending_q6` | IV.6 | 100.0% | 0 |
| `cbie_lending_q7` | IV.7 | 100.0% | 0 |
| `cbie_lending_q8` | IV.8 | 100.0% | 0 |
| `cbie_finindep_q1` | V.1 | 100.0% | 0 |
| `cbie_finindep_q2` | V.2 | 100.0% | 0 |
| `cbie_finindep_q3` | V.3 | 100.0% | 0 |
| `cbie_finindep_q8` | V.8 | 100.0% | 0 |
| `cbie_finindep_q9` | V.9 | 100.0% | 0 |
| `cbie_finindep_q10` | V.10 | 100.0% | 0 |
| `cbie_finindep_q11` | V.11 | 100.0% | 0 |
| `cbie_finindep_q12` | V.12 | 100.0% | 0 |
| `cbie_report_q1` | VI.1 | 100.0% | 0 |
| `cbie_report_q2` | VI.2 | 100.0% | 0 |

## By country (worst first)

| ISO3 | Agreement | Mismatches |
|---|---|---|
| IND | 88.1% | 5 |
| IDN | 90.5% | 4 |
| CHL | 95.2% | 2 |
| SWE | 95.2% | 2 |
| BRA | 97.6% | 1 |
| HUN | 97.6% | 1 |
| DEU | 100.0% | 0 |
| ESP | 100.0% | 0 |
| FRA | 100.0% | 0 |
| GBR | 100.0% | 0 |
| ITA | 100.0% | 0 |
| LVA | 100.0% | 0 |
| MEX | 100.0% | 0 |
| NLD | 100.0% | 0 |
| ROU | 100.0% | 0 |

## Mismatches (sorted by question) — adjudicate each into bin (a) misread, (b) author convention, (c) suspected author error

| Question | ISO3 | Author | Skill | Skill basis | Conf. | Bin |
|---|---|---|---|---|---|---|
| `cbie_board_q3` | IDN | 0 | 0.5 | Art. 41(9) | high | |
| `cbie_board_q4` | IND | 0.83 | 0 | RBI Act 1934 (reprint as amended by Finance Act 2022) s.11(1) | medium | |
| `cbie_board_q9` | SWE | 0 | 0.5 | Lag 2022:1568 7 kap. 7 § andra stycket | high | |
| `cbie_board_q10` | IND | 0.83 | 0 | RBI Act 1934 (reprint as amended by Finance Act 2022) s.11(1) | medium | |
| `cbie_board_q11` | CHL | 0 | 1 | LOC art. 14 inc. 2 applies to all councillors; exception only when a law requires membership of a body (inc. 4) | high | |
| `cbie_board_q13` | IND | 1 | 0 | RBI Act 1934 (reprint as amended by Finance Act 2022) s.8(4), s.12(5); no provision for standing rotation of board terms | medium | |
| `cbie_policy_q1` | IND | 0 | 0.33 | RBI Act 1934 (reprint as amended by Finance Act 2022) s.7(1); s.45ZB(3); Preamble (Finance Act 2016) | medium | |
| `cbie_obj` | BRA | 1 | 0.25 | LC 179/2021 art. 1 | medium | |
| `cbie_obj` | SWE | 1 | 0.25 | Lag 2022:1568 2 kap. 1 §; 3 kap. 1 § | medium | |
| `cbie_lending_q3` | IND | 0.33 | 0.67 | RBI Act 1934 (reprint as amended by Finance Act 2022) s.17(5) | medium | |
| `cbie_finindep_q4` | CHL | 0 | 1 | LOC art. 5 inc. 3: capital-contribution mechanism triggered by the Bank's reasoned request to the Finance Minister | medium | |
| `cbie_finindep_q5` | HUN | 0 | 1 | Act CXXXIX/2013 art. 166(3): transfer from the central budget triggered by a statutory criterion (equity below subscribe | medium | |
| `cbie_finindep_q5` | IDN | 0 | 1 | Art. 62(3) | medium | |
| `cbie_finindep_q6` | IDN | 0 | 1 | Art. 60(2), (4)-(6) and elucidation | medium | |
| `cbie_finindep_q7` | IDN | 0 | 1 | Art. 58(8)-(11) | high | |

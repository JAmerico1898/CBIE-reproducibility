# Author's coding conventions — v2 (TRAIN round 1)

Version: **v2 (TRAIN round 1, 2026-10-29)**. v1 listed build-time hypotheses (H-rules). TRAIN round 1 adjudicated 535 mismatches of the blind 2023 re-coding (42 countries × 42 questions; 69.7 % agreement). Each H-rule now carries a **v2 verdict**. The 87 rules learned in TRAIN (ids `R-Gn-k`) are under "Learned in TRAIN (v2)".

Workers read this file before coding. How to apply it:

1. Country-specific freezes and carry-forward rules come first (e.g., R-G7-13 SAU, R-G5-16 legacy coding, suspected author errors in `suspected-author-errors.md`).
2. Euro-area NCBs: apply the **Euro-area block values** below; do not code the national text on blocked questions.
3. Lending dimension (IV): decide first whether the prohibition cascade (R-G5-4) or the zero cascade (R-G5-7) applies; only then code items one by one.
4. Apply the question's R-rules and the coding notes in `codebook.md`.
5. If the law is silent, use the H-2 silence table.
6. A rule marked confirmed/refined, or an R-rule, may support `confidence: high`. A rule marked single-country, low-confidence or an Open conflict caps the cell at `medium` and needs `needs_review: true`. Cite the rule id in `note`.

## Rule format

Each rule has: **ID** · **Question(s)** · **Situation pattern** · **Author's choice** · **Example (country / article)** · **Rule to apply** · **Status**.

## Euro-area block values

- **Scope:** AUT, CYP, DEU, EST, FIN, FRA, GRC, IRL, ITA, LVA, LTU, LUX, MLT, NLD, PRT, SVK, SVN, ESP.
- **Accession years** (block values apply from this year on; before it, code the national law): founders (AUT, DEU, ESP, FIN, FRA, IRL, ITA, LUX, NLD, PRT) 1998 · GRC 2001 · SVN 2007 · CYP, MLT 2008 · SVK 2009 · EST 2011 · LVA 2014 · LTU 2015.
- **LVA year resolved: 2014.** G1–G6 use 2014; G7 cites 2013. In `history.csv`, LVA's board items, II.3, V.4 and VI.2 switch in 2014; only V.8 switches in 2013, the year of the euro adaptation law. 2014 is the block year; the V.8 move in 2013 is a one-item early switch.
- **Rule:** on a blocked question, write the block value, cite the source rule in `basis`, and put the national article in `note` only.
- The values follow the ECB/ESCB template (ESCB Statute arts. 11, 14.2, 27, 28–29; TFEU arts. 123, 283(2)), not the national acts.

| Question | Column | Block value | Source rule |
|---|---|---|---|
| I.1 | `cbie_board_q1` | 1.00 | R-G1-1 |
| I.2 | `cbie_board_q2` | 0.75 | R-G1-1 |
| I.3 | `cbie_board_q3` | 1.00 | R-G1-1 |
| I.4 | `cbie_board_q4` | 0.83 | R-G1-1 |
| I.5 | `cbie_board_q5` | 1.00 | R-G2-1 |
| I.6 | `cbie_board_q6` | 1.00 | R-G2-1 |
| I.7 | `cbie_board_q7` | 1.00 | R-G2-1 |
| I.8 | `cbie_board_q8` | 0.75 | R-G2-1 |
| I.9 | `cbie_board_q9` | 1.00 | R-G2-1 |
| I.10 | `cbie_board_q10` | 0.83 | R-G3-1 |
| I.11 | `cbie_board_q11` | 1.00 | R-G3-1 |
| I.12 | `cbie_board_q12` | 1.00 | R-G3-1 |
| I.13 | `cbie_board_q13` | 1.00 | R-G3-1 |
| I.14 | `cbie_board_q14` | 1.00 | R-G3-1 |
| II.1 | `cbie_policy_q1` | 1.00 | H-4 v2 verdict (G4: the Eurosystem counts as "central bank alone") |
| IV.1 | `cbie_lending_q1` | 1.00 | R-G5-4 (Treaty art. 123 prohibition; G5 H-4 verdict) |
| IV.2 | `cbie_lending_q2` | 1.00 | R-G5-4 |
| IV.3 | `cbie_lending_q3` | 1.00 | R-G5-4 |
| IV.4 | `cbie_lending_q4` | 1.00 | R-G5-4 |
| IV.5 | `cbie_lending_q5` | 1.00 | R-G5-4 |
| IV.6 | `cbie_lending_q6` | 1.00 | R-G5-4 |
| IV.7 | `cbie_lending_q7` | 1.00 | R-G5-4, R-G5-15 |
| IV.8 | `cbie_lending_q8` | 1.00 | R-G5-4 |
| V.3 | `cbie_finindep_q3` | 0.00 | R-G6-4 |
| V.4 | `cbie_finindep_q4` | 1.00 | R-G6-4 |
| V.5 | `cbie_finindep_q5` | 0.00 | R-G6-4 |
| V.7 | `cbie_finindep_q7` | 1.00 | R-G7-1 |
| V.8 | `cbie_finindep_q8` | 1.00 | R-G7-1 |
| V.9 | `cbie_finindep_q9` | 1.00 | R-G7-1 |
| V.10 | `cbie_finindep_q10` | 1.00 | R-G7-1 |
| VI.2 | `cbie_report_q2` | 1.00 | R-G4-14 |

31 questions are blocked.

**Not blocked — code from the national law** (11 questions):

- II.2 `cbie_policy_q2`: national law.
- II.3 `cbie_policy_q3`: national law under R-G4-3 (0.00 if the NCB is the national banking supervisor, 0.50 if a separate agency is; carry euro-entry values forward).
- II.4 `cbie_policy_q4`: national law under R-G4-5.
- II.5 `cbie_policy_q5`: national law under R-G4-6 to R-G4-8.
- III.1 `cbie_obj`: national law; support of EU policies (ESCB art. 2) does not lower the score (R-G4-11).
- V.1, V.2 `cbie_finindep_q1`, `q2`: national law; the NCB's subscription to ECB capital, by national cross-reference, counts as a capital clause (R-G6-2).
- V.6 `cbie_finindep_q6`: national law under R-G6-8/R-G6-9.
- V.11, V.12 `cbie_finindep_q11`, `q12`: national law under R-G7-11/R-G7-12.
- VI.1 `cbie_report_q1`: national law under R-G4-12.
- Check: in 2023 the 18 NCBs had identical author values on every non-blocked item except II.3. If your reading of one NCB differs from the other NCBs on such an item, set `needs_review: true`.

---

## H-1 Dating rule

- **Questions:** all (`_ref` dummies and the year a new score first appears).
- **Situation:** a statute is enacted/published in year t but enters into force in t+1 (or later).
- **Author's choice (hypothesis):** the reform is dated by **enactment / publication**, not entry into force.
- **Examples in the data:** Sweden — new Riksbank Act (SFS 2022:1568) coded as a 2022 reform though in force 1 Jan 2023; Brazil — LC 179 (24 Feb 2021) → 2021; Indonesia — P2SK Law (UU 4/2023, 12 Jan 2023) → 2023.
- **Rule to apply:** record `enacted_on` and `in_force_on` separately; put the new scores in the year of `enacted_on`.
- **How TRAIN tests it:** for every country with `cbie_index_ref = 1` since 2010 (Argentina 2012; Brazil 2019, 2021; Chile 2019; Estonia 2011, 2014; Finland 2014; Hungary 2012, 2013; India 2013, 2016; Indonesia 2013, 2023; Ireland 2011; Latvia 2013, 2014; Lithuania 2011, 2015; Luxembourg 2014; Malta 2014; Mexico 2010; Russia 2013; Saudi Arabia 2020; Sweden 2022; Turkey 2018; United Kingdom 2012) compare the reform year in `history.csv` with the enactment and entry-into-force dates of the amending act.
- **Counter-signal to watch:** Latvia — new Law on Latvijas Banka (23 Sep 2021; supervision merged into the bank from 1 Jan 2023) shows **no** reform in 2021–2023 in the author's data; the author's latest catalog entry is a 2021-10 reprint of the 1992 law. Either the author did not code the new law yet, or the coded features did not change. Resolve in TRAIN.
- **Status:** hypothesis — confirm in TRAIN.

**v2 verdict:** partly tested.
- Enactment vs entry into force was not tested by any group; keep the dating rule as a hypothesis (medium confidence).
- Confirmed as a clue: `history.csv` break years match reform and euro-accession years (SVK 2009, LVA 2014 with V.8 in 2013, LTU 2015) (G7).
- Refined: a new law does not mean the author re-coded every item. Values often stay frozen across a reform: SAU 2020 (finindep, II.1, VI.2), CHE 2004 (V.9), SGP 2007 (V.9), JPN 1998 (II.5, III.1, IV.4), RUS 2002 (IV block), IND 2016 (II.1). In COLLECT, re-code an item only when its own article is amended.
- Latvia counter-signal resolved: the 2021 Law on Latvijas Banka was **not re-coded**; II.3 stays at its euro-entry value (G4, R-G4-3).

## H-2 Silence in the law

- **Questions:** all, especially those without an explicit "not mentioned" option.
- **Situation:** the statute says nothing on the point.
- **Author's choice (hypothesis):**
  - where the codebook names silence, use that option: I.2/I.8 → 0.00 ("not mentioned"); IV.6 → 0.00 ("No mention of maturity"); IV.7 → 0.50 ("not specified in law");
  - I.4/I.10 silent on dismissal → 1.00 ("No provision for dismissal");
  - I.3/I.9 silent on reappointment → 0.00 ("Yes") is likely only if reappointment is not excluded; to test;
  - I.5/I.11, I.6/I.12, I.13 silent → the "no" option (0.00);
  - IV.1 when the law neither permits nor prohibits advances → to test (0.00 "No legal limits" vs 1.00);
  - V.1–V.12 silent → the "no/absent" option, except V.11 and V.12 where "No" scores 1.00 — test whether silence is read as "No" (1.00) or as "not prohibited" (0.00).
- **Rule to apply:** cite the absence explicitly in `basis` ("no provision in Act X; checked arts. …"), apply the option above, `confidence: medium`.
- **Status:** hypothesis — confirm in TRAIN (Denmark's 1936 Act is the best test case: very short act).

**v2 verdict:** refined, question by question. Blocked euro-area items never use this table. Where a cascade (IV) applies, the cascade wins.

| Question | Silence score | Conditions / exceptions | Source |
|---|---|---|---|
| I.1 | n/a | The law always names an appointer. | — |
| I.2 | 0.00 | A term set only in a decree or regulation counts as silence (TUR). | G1, H-3 |
| I.3 | 0.00 ("Yes") | Not tested directly; by analogy with I.9. Medium confidence. | G1, G2 |
| I.4 | 1.00 | Only with a fixed statutory term. No term and appointment at the appointer's pleasure → 0.00 (SAU). Disqualification/automatic-vacation clauses with no removal power are still silence → 1.00 (ZAF). | G1 |
| I.5 | 0.00 | Confirmed (BRA, CHN, DNK, SGP). | G2 |
| I.6 | 0.00 | Confirmed (10 countries). | G2 |
| I.7 | n/a | The law always names an appointer. | — |
| I.8 | 0.00 | Codebook option "not mentioned". | codebook |
| I.9 | 0.00 ("Yes") | Confirmed (RUS). | G2 |
| I.10 | 1.00 | Only if the governor's clause does not reach the other members. If it does, I.10 = I.4 (R-G3-2). Bank under commercial law with a shareholders' General Assembly → 0.67 (TUR, R-G3-4). | G3 |
| I.11 | 0.00 | Confirmed. | G3 |
| I.12 | 0.00 | Confirmed. | G3 |
| I.13 | 0.00 | Confirmed; transitional staggering is still silence (R-G3-11). | G3 |
| I.14 | 1.00 | No government member or mandatory participant → 1.00 (CAN Governing Council, R-G3-6). Exception: a government-dominated policy council outside the board → 0.00 (R-G3-7). | G3 |
| II.1 | n/a | Code who formulates policy (R-G4-1, R-G4-2). | — |
| II.2 | no evidence | Use the codebook "no" option; medium confidence. | — |
| II.3 | n/a | Code who supervises banks (R-G4-3, R-G4-4). | — |
| II.4 | 0.00 | No active role, opinion or advice only → 0.00; never 0.50 (R-G4-5). | G4 |
| II.5 | 1.00 | No conflict clause and the bank has exclusive competence over its objective → 1.00 (R-G4-7). | G4 |
| III.1 | n/a | Code the bank's objectives article (R-G4-9 to R-G4-11). | — |
| IV.1 | depends | Silence + unrestricted general lending power → 0.00 (AUS, GBR; zero cascade R-G5-7). Silence + secured-only lending → 1.00 without cascade (DNK, R-G5-5). Silence + enumerated powers that exclude government lending → 1.00 with cascade (USA, DEU). | G5 |
| IV.2 | follows IV.1 | Prohibition cascade → 1.00 (USA without a ban clause → 0.50). Zero cascade → 0.00. Otherwise R-G5-6. | G5 |
| IV.3 | follows IV.1 | Cascade values; otherwise code who decides (R-G5-9). | G5 |
| IV.4 | follows IV.1 | Cascade values; otherwise R-G5-10/R-G5-11. | G5 |
| IV.5 | 0.00 | No limit in the CB statute → 0.00 (R-G5-1). Cascade → 1.00. | G5 |
| IV.6 | 0.00 | Only if no general maturity cap on the bank's credit operations exists; otherwise apply that cap (R-G5-14). Cascade → 1.00. | G5 |
| IV.7 | 0.25 | Not the printed 0.50 (v1 H-2 rejected). Cascade → 1.00; zero cascade → 0.00 (R-G5-15). | G5 |
| IV.8 | 0.00 ("No") | Not tested; medium confidence. Cascade → 1.00. GBR's 1.00 is legacy (R-G5-16). | G5 |
| V.1 | 0.00 | Only when the bank has no capital clause at all (KOR, BRA, MEX, SAU). A later act that omits the clause keeps the earlier value (R-G6-2). | G6 |
| V.2 | 0.00 | As V.1 (R-G6-2, R-G6-3). | G6 |
| V.3 | 0.00 | Not 0.33 (R-G6-5). ROU 0.33 is a carve-out; do not extend it. | G6 |
| V.4 | 0.00 | Confirmed outside the euro area. | G6 |
| V.5 | 0.00 | Confirmed outside the euro area. | G6 |
| V.6 | carry forward | Not uniform (CAN 1; CHE, DNK 0). Re-code only if an amendment adds a budget clause (R-G6-9; Open conflict OC-4). | G6 |
| V.7 | 1.00 | No external approval stated → 1.00 (CHN, USA). | G7 |
| V.8 | no evidence | Code who audits under the CB statute (V.8 coding note, R-G7-4). | G7 |
| V.9 | 0.00 | Silence = government discretion (R-G7-10). | G7 |
| V.10 | 0.00 | Silence = government discretion (GBR, IND; R-G7-10). | G7 |
| V.11 | 1.00 ("No") | 0.00 only on the express estimate-based partial-payment pattern (R-G7-11). | G7 |
| V.12 | 1.00 ("No") | 0.00 only on express inclusion of unrealised gains (R-G7-12). | G7 |
| VI.1 | n/a | Any statutory annual report → 1.00 (R-G4-12). | G4 |
| VI.2 | no evidence | Score by who certifies the statements (R-G4-13 to R-G4-15). | G4 |

SAU's finindep block (V.1–V.12) is frozen and overrides this table (R-G7-13).

## H-3 Level of legislation

- **Questions:** all.
- **Situation:** a feature is set by a decree, regulation, central bank by-law/statute approved by government, or by the constitution, rather than by an act of parliament.
- **Author's choice (hypothesis):** the author codes the central bank "statute" in a broad sense: the central bank act **plus** the bank's own statutes/by-laws where the act delegates to them (catalog evidence: "Statute of Eesti Pank 2007", "Statuto della Banca d'Italia", "Statute of Banque de France"), **plus** constitutional provisions on the central bank (the catalog lists constitutions for many countries). Ordinary government decrees that are not the bank's statute are not coded.
- **Rule to apply:** read act + bank statute + constitution; where they conflict, the higher norm wins; note any decree-level provision in `note` without scoring it.
- **Status:** hypothesis — confirm in TRAIN.

**v2 verdict:** confirmed, with scoped exceptions.
- Coded: the CB act, the bank's own statute where the act delegates to it, earlier instruments still in force for a clause the current act omits (ESP Decreto-ley 18/1962 for capital, R-G6-2), and constitutional provisions on the bank. The constitution prevails over the act (MEX CPEUM art. 28 for I.1; BRA Const. art. 164 for IV; ZAF Const. s.224 for III.1; SAU Basic Law art. 78 for V.6).
- Not coded: government decrees (TUR presidential decree on the governor's term, I.2); budget laws, Fiscal Acts and ceilings voted outside the CB statute (R-G5-1); bank regulations that need government approval, for V.6 (CHE); state-audit powers in the constitution or in general audit acts, for V.8 (AUT B-VG 126b, JPN Board of Audit Act, USA 31 USC 714).
- Exception: for I.14 the composition of the monetary-policy body counts even when a State Council regulation sets it (CHN), and a separate government policy council counts (BRA CMN) (R-G3-7).

## H-4 Euro area

- **Questions:** all, for AUT, CYP, DEU, EST, FIN, FRA, GRC, IRL, ITA, LVA, LTU, LUX, MLT, NLD, PRT, SVK, SVN, ESP.
- **Situation:** the national act refers to the Treaty / ESCB Statute.
- **Author's choice (hypothesis):** code the **national** central bank law (euro-area countries' scores differ from one another); the TFEU art. 123 prohibition and ESCB Statute art. 14.2 (dismissal) are used **only where the national law delegates explicitly** ("in accordance with Article 123 TFEU…").
- **Rule to apply:** in `basis`, cite the national article; if the national article only cross-refers, cite both.
- **Status:** hypothesis — confirm in TRAIN.

**v2 verdict:** rejected as stated (the author does not code each euro-area national law). Per dimension:
- **I. Board (I.1–I.14):** blocked at the ECB template values (R-G1-1, R-G2-1, R-G3-1).
- **II. Policy:** II.1 blocked at 1.00 (Eurosystem formulates policy). II.3 is national under R-G4-3 (SSM supervision counts as central-bank supervision). II.2, II.4, II.5 are national.
- **III. Objectives:** national; support of EU policies (ESCB art. 2) keeps 1.00 (R-G4-11).
- **IV. Lending:** all eight items 1.00 via the Treaty art. 123 prohibition cascade (R-G5-4). DNK, a non-euro EU member without a transposed ban, is not cascaded.
- **V. Financial independence:** V.3 = 0, V.4 = 1, V.5 = 0 (R-G6-4) and V.7–V.10 = 1 (R-G7-1) are blocked. V.1/V.2 are national, and the ECB-capital subscription counts as a capital clause (R-G6-2). V.6, V.11, V.12 are national.
- **VI. Reporting:** VI.2 blocked at 1.00 (ESCB art. 27.1 external audit, R-G4-14). VI.1 is national.
- See the "Euro-area block values" table for values and accession years.

## H-5 Quasi-fiscal operations (V.3) and strict vs loose limits (IV.1)

- **V.3:** where does "The central bank conducts quasi-fiscal operations" (0.00) start? Hypothesis: only when the law **mandates** operations on behalf of government (subsidised credit, development lending, covering fiscal losses); a mere permission to act as fiscal agent is not quasi-fiscal.
- **IV.1:** hypothesis: "strict" = a quantified cap ≤ 15 % of government revenue (or an equivalent absolute amount) plus short maturity; caps defined on expenditure or without quantification are "loose".
- **Status:** hypothesis — confirm in TRAIN.

**v2 verdict:**
- **V.3 part: rejected.** 0.00 is the author's default for silence and for the euro area. It does not mark mandated quasi-fiscal operations (R-G6-5, R-G6-4).
- **IV.1 part: refined.** Strict vs loose depends on the cap's magnitude (about ≤ 15 % of government revenue), not on its base (MEX 1.5 % of expenditure → 0.67, R-G5-3). Unquantified or externally voted caps are 0.00, not 0.33 (R-G5-1).

## H-Q7 Five-level scale for IV.7 (interest rates on advances)

- **Situation:** the data use 1, 0.75, 0.5, 0.25, 0 although the codebook prints 1, 0.5, 0.
- **Hypothesis:** inherited from Cukierman et al. (1992): 1 = at market rates (or above a floor); 0.75 = "at or above minimum rates" / close to market; 0.5 = below a maximum / partly specified; 0.25 = interest rate not mentioned; 0 = no interest / below market. Under this reading, **silence = 0.25**, not the printed 0.50 — which contradicts H-2.
- **Rule to apply until confirmed:** carry forward the author's value; if an amendment touches the interest clause, code with the printed options and set `needs_review: true`.
- **Status:** hypothesis — confirm in TRAIN.

**v2 verdict:** confirmed and refined (G5). The five-level scale is the author's: 1.00 market rates required in the government-lending article or prohibition cascade; 0.75 rate tied to a published minimum/bank rate (CAN s.21); 0.50 rate set by a named bank organ (KOR art. 75(3)); **0.25 silence on interest** (7 of 7 cases); 0.00 zero cascade or below-market rates. Apply R-G5-15. The v1 "carry forward / never pick 0.75 or 0.25" instruction is lifted, and the `codebook.md` data note for IV.7 is updated accordingly.

## H-Q1 II.1 "Central bank only advises government" = 0.33

- **Situation:** the codebook prints 0.30; the data never contain 0.30 and contain 0.33 in 578 cells.
- **Rule to apply:** score this option as **0.33**.
- **Status:** confirmed by data at build time (no TRAIN needed for the value; TRAIN still checks *when* the author picks it).

**v2 verdict:** confirmed (G4). The author uses 0.33 for government directive or approval powers over monetary policy (AUS, CAN, CHN, ARG; R-G4-1).

---

## Learned in TRAIN (v2)

Rules from TRAIN round 1 (2026-10-29), bin (b) of the adjudication. Format: id · question(s) · situation pattern · author's choice · examples · rule (with mismatches resolved / matches broken). "Coding note" refers to the question's block in `codebook.md`.

### I. Governor and board (`cbie_board`) — G1 (I.1–I.4), G2 (I.5–I.9), G3 (I.10–I.14)

- R-G1-1 · I.1, I.2, I.3, I.4 · euro-area NCB (from its euro-accession year) · author's choice: I.1 = 1.00, I.2 = 0.75, I.3 = 1.00, I.4 = 0.83 · examples: AUT, CYP, DEU, ESP, EST, FIN, FRA, GRC, IRL, ITA, LTU, LUX, LVA, MLT, NLD, PRT, SVK, SVN (all 18, no exception). The national texts often differ: PRT art. 27(2) Council-of-Ministers appointment and 5-year renewable term; DEU BBankG silent on dismissal; FIN s.13(3) two terms. · rule: for a euro-area member, do not code I.1–I.4 from the national law. Apply the block values from the accession year: founders 1998, GRC 2001, SVN 2007, CYP/MLT 2008, SVK 2009, EST 2011, LVA 2014, LTU 2015. This matches the ECB-President template (8-year non-renewable term, dismissal only on ESCB Statute grounds). · resolves 40 mismatches (q1 18, q2 5, q3 16, q4 1); breaks 0 matches (all euro cells that already matched have these values).
- R-G1-2 · I.1 · executive appoints and the legislature confirms, approves, consents or holds a hearing · author's choice: the executive score (0.00 for a person; 0.25 for a collective/institutional executive) · examples: BRA LC 179 art. 4; MEX CPEUM art. 28; USA FRA s.10(2); IDN UU 23/1999 art. 41; ARG Ley 24.144 art. 7 ("Poder Ejecutivo Nacional con acuerdo del Senado" → 0.25); KOR art. 33(1) · rule: ignore legislative confirmation. Score 0.50 only when the legislature itself appoints or decides (RUS Duma, ROU Parliament, CHN NPC: all match at 0.50). For MEX, the constitution names "el Presidente de la República", which prevails over LBM "Ejecutivo Federal" (H-3) → 0.00. · resolves 6 (ARG, BRA, IDN, KOR, MEX, USA); breaks 0 (JPN 0.25 and RUS/ROU/CHN 0.50 still match).
- R-G1-3 · I.1 · board/directors appoint, with executive approval · author's choice: 1.00 · example: CAN s.6(1) ("appointed by the directors with the approval of the Governor in Council") · rule: executive approval of a board appointment does not turn it into the joint 0.75 option. Score 1.00. The 0.75 option needs all three branches to take part in the decision. · resolves 1; breaks 0 (SWE 1.00 matches).
- R-G1-4 · I.1 · monarch appoints (King, Crown, Yang di-Pertuan Agong, royal order) · author's choice: 0.00 · examples: GBR BoE Act s.1(2); DNK Act §6(1); MYS Act 701 s.15(1); SAU SCB Law art. 13 · rule: a monarch acting on government advice counts as one member of the executive (0.00). The codebook's "(congress, King)" under 0.50 is **not** applied. Historical check: NLD pre-1998 royal decree = 0, ESP 1980 = 0. · resolves 4; breaks 0.
- R-G1-5 · I.1 · non-executive President of the Republic **elected by parliament** appoints (usually on the PM's or government's proposal) · author's choice: 0.50 (counted as legislative) · example: HUN Act CXXXIX/2013 art. 10(2). Historical checks: SVK 1993 = 0.5, MLT 1994 = 0.5, DEU 1957 = 0.75 (Federal President + government + bank council) · rule: a parliament-elected head of state counts as the legislative branch. A directly elected or executive president (AUT 1955, IRL 1942, FIN 1966, CYP 1963, KOR, BRA, USA) counts as the executive (0.00). · resolves 1; breaks 0.
- R-G1-6 · I.4 · dismissal is possible only on a reasoned request of the CB board (councillors), even if the President acts with Senate consent and on policy-type grounds · author's choice: 0.67 ("at the discretion of the central bank board") · example: CHL LOC art. 16 · rule: when the board's initiative is a necessary condition and the grounds are policy-related, score 0.67. When the grounds are non-policy (CHE NBG art. 45, Bank Council proposal), 0.83 still applies. · resolves 1; breaks 0.
- R-G1-7 · I.4 · removal "for cause" with no statutory list or definition of causes · author's choice: 0.00 · example: USA FRA s.10(2) (12 USC 242) · rule: undefined "for cause" is read as executive discretion. When a closed list of causes is given (MEX LBM art. 43 "causa grave" + list; IRL s.21), score 0.83. · resolves 1; breaks 0.

- R-G2-1 · I.5–I.9 (and I.1–I.4; see R-G1-1) · euro-area NCB · author's choice: I.5 = 1, I.6 = 1, I.7 = 1, I.8 = 0.75, I.9 = 1 from the year of euro accession · examples: AUT/DEU/FRA/ITA/NLD/… 1998, GRC 2001, SVN 2007, CYP/MLT 2008, SVK 2009, EST 2011, LVA 2014, LTU 2015 (`history.csv` break years) · rule: for the 18 euro-area countries, do not code the national act for the board block. Copy the ECB Executive Board profile (ESCB Statute art. 11, TFEU art. 283(2)), and only revisit it if the ESCB Statute changes. Resolves **54** mismatches (q5 6, q6 7, q7 16, q8 7, q9 18). Breaks no match: every euro-area cell for I.5–I.9 that already matched has these values.
- R-G2-2 · I.5 · general incompatibility / full-time clause with exceptions the executive can approve · author's choice: 1.00 · examples: IND RBI Act s.8(2); MYS Act 701 s.15(8); TUR Law 1211 art. 27 (Presidential-Decree exception added 2018, author still 1); ZAF SARB Act s.5(4) (author moved from 0.5 to 1 with the 1989 Act, which already had the proviso) · rule: any general bar or full-time duty → 1.00; the executive exception does not lower it. Resolves **4**. Breaks no match: the 0.00 countries (BRA, CHN, DNK, SGP) have only sector-specific bans, and the full-time-only cases (AUS, USA, SAU) are already 1.
- R-G2-3 · I.6 · qualification set for the appointed board members but not for the governor by name · author's choice: 1.00 · examples: JPN BoJ Act art. 23(2) (1 since 1998), KOR BOK Act art. 13(3), SAU SCB Law art. 9 (0→1 with the 2020 law) · rule: as in the I.6 coding note. Resolves **3**. Breaks no match. Caveat: GBR (author 0) has a "relevant knowledge or experience" test for external MPC members (BoE Act s.13(3)), but the board the author codes for GBR is the Court, which has no such test. Apply the rule only to the board coded in I.7–I.14.
- R-G2-4 · I.7 (and I.1) · head of state appoints acting on ministerial or Cabinet advice (Crown; President on Cabinet recommendation) · author's choice: 0.00 · examples: GBR BoE Act s.1(2) "appointed by Her Majesty"; SGP MASA s.7(3)(a), s.8(1) · rule: a formal appointment by the head of state on government advice = "one member of the executive" (0.00). The codebook's "(congress, King)" under 0.50 is not applied to a constitutional monarch acting on advice. Resolves **2**. Breaks no match (I.1 GBR = 0 and SGP = 0 also).
- R-G2-5 · I.7 · other members appointed by the same procedure as the governor · author's choice: same score as I.1 · examples: CAN s.6(1) (Senior Deputy Governor appointed by the directors → 1), ARG art. 7 (0.25 = I.1) · rule: when the deputy governors share the governor's procedure, I.7 = I.1. Resolves **1** directly (CAN) and backs the 6 bin-a cells. Breaks no match.
- R-G2-6 · I.7 · mixed board: some members appointed by the executive, others elected by private shareholders or nominated mostly by non-government bodies · author's choice: 0.75 (ZAF: 7 by the President, 7 elected by shareholders; also DEU 1957, GRC 1998), 1.00 (KOR: President appoints on recommendation of the Governor, KCCI, the Korea Federation of Banks, the FSC and the Minister, with most nominators non-government) · rule: credit the non-government component. Code 0.75 when it is about half, and 1.00 when non-government bodies (including the governor) nominate most members. Resolves **2**. Breaks no match.
- R-G2-7 · I.7 · legislature appoints on the governor's proposal (executive only "agrees" with the proposal) · author's choice: 0.50 · example: RUS 86-FZ art. 15(3) · rule: 0.75 requires a formal executive appointment plus a legislative and a CB role (IDN deputies: proposed by the Governor, approved by DPR, appointed by the President → 0.75). An appointment made by the legislature is 0.50. Resolves **1**. Breaks no match.
- R-G2-8 · I.7 · board elected by a shareholders' General Assembly where the State holds the controlling share class · author's choice: 0.50 · example: TUR Law 1211 arts. 8, 19 (0.5 since 1970) · rule: carry forward 0.50. This is a single-country convention, so do not apply it elsewhere without new evidence. Resolves **1**.
- R-G2-9 · I.8 · term written as a cap or "or shorter" · author's choice: 0.00 · example: GBR Sch.1 para 1(2) · rule: as in the I.8 coding note. Resolves **1**. Breaks no match (SGP "not exceeding 3 years" = 0 already).
- R-G2-10 · I.8 (and I.2) · term written as a range · author's choice: upper bound · example: SWE 7 kap. 7 § "fem eller sex år" → 0.75 · rule: code the maximum of the range. Resolves **1**. Breaks no match.
- R-G2-11 · I.9 · board components with different reappointment rules · author's choice: GBR 0.50 (Deputy Governors limited to two appointments; NEDs unlimited), set in 2009 · rule: carry forward the author's value. No general rule, because KOR (Senior Deputy Governor renewable once, MPC members unlimited) is coded 0, so the author does not always pick the more restrictive component. Flag mixed cases `needs_review`. Resolves **1**.

- R-G3-1 · I.10–I.14 · euro-area NCB (AUT, CYP, DEU, EST, FIN, FRA, GRC, IRL, ITA, LVA, LTU, LUX, MLT, NLD, PRT, SVK, SVN, ESP) · author's choice: I.10 = 0.83, I.11 = 1, I.12 = 1, I.13 = 1, I.14 = 1 · examples: DEU BBankG (silent on I.10/11/13, still 0.83/1/1 since 1998); IRL CBA s.25(3)(b) open-ended removal → 0.83, SG Finance ex officio → I.14 1; LUX silent on I.12/13 → 1 since 1998; I.13 switches to 1 in the euro-adoption year for SVN 2007, MLT 2008, SVK 2009, EST 2011, LVA 2014, LTU 2015 · rule: assign these fixed values to every euro-area NCB from its ESCB/euro date and do not score the national text on these five items (put the national article in `note` only). Resolves 34 (q10: DEU, IRL; q11: DEU, ESP, ITA, LVA, NLD; q12: AUT, ITA, LTU, LUX, SVN; q13: 15; q14: AUT, ESP, FRA, GRC, IRL, LUX, SVN). Breaks 0 (all 18 euro-area matches already hold these values).
- R-G3-2 · I.10 · no dismissal regime of their own for the other board members (same clause as the governor, or only a procedure with no grounds) · author's choice: = I.4 · examples: RUS 86-FZ art. 15 pt 4 vs art. 14 (0.83); IND RBI Act s.11 (0.83 = I.4) · rule: copy I.4; set I.10 apart only where distinct grounds or a distinct removing body exist. In 2023, I.10 = I.4 in 37/42 countries; the 5 exceptions (CHL, DNK, SAU, USA, TUR) all have a distinct regime. Resolves 2, breaks 0.
- R-G3-3 · I.10 · only disqualification or automatic-termination events, no authority that removes · author's choice: 1.00 · example: ZAF SARB Act s4(4)-(5) (ZAF I.4 = 1 too) · rule: code "No provision for dismissal". Resolves 1, breaks 0 (SAU 0.83 has a removal request to the King; LUX 0.83 has a revocation clause for directors).
- R-G3-4 · I.10 · act silent on removing elected board members, but the bank is subject to commercial law and the shareholders' General Assembly elects the board · author's choice: 0.67 · example: TUR Law 1211 arts. 1, 20 (0.67 since 1970) · rule: treat the General Assembly as a central-bank body → "At the discretion of the central bank board". Resolves 1, breaks 0.
- R-G3-5 · I.10 · removal on policy grounds by the head of state with the Senate's mere "consent" · author's choice: 0.17 · example: CHL LOC art. 17 · rule: the branch that decides is the executive → "For policy reasons at the executive branch's discretion". Contrast BRA LC 179 art. 5 §1 (0.50): the CMN proposes, and an absolute-majority Senate vote is a condition of the removal. Low confidence (1 case). Resolves 1, breaks 0.
- R-G3-6 · I.10–I.14 · the author's "rest of the board" is the policy body, even a non-statutory one · author's choice: CAN since 1994 = Governing Council (no statute) → I.11 0, I.12 0, I.13 0, I.14 1 · example: CAN history 1994 (q11 1→0, q12 1→0, q13 1→0, q14 0.5→1; the Governing Council was created in 1994) · rule: for CAN apply silence (H-2) to the Governing Council; the Deputy Minister of Finance's non-voting seat on the Board of Directors (s.10) does not count. Resolves 3 (CAN q11, q13, q14), breaks 0 (CAN q12 = 0 already matches).
- R-G3-7 · I.14 · monetary policy is formulated by a government-dominated council outside the bank's board · author's choice: 0.00 · examples: BRA Lei 4.595 CMN (0 since 1964, unchanged by LC 179/2021 although the 2021 reform was recoded on I.13); CHN PBC Law art. 12 + State Council MPC regulation · rule: code 0. This partly overrides H-3: the decree-level composition of the policy body is counted. Resolves 2, breaks 0.
- R-G3-8 · I.11 · government officials hold board seats by statute (ex officio or reserved) · author's choice: ≤ 0.50 (AUS 0.5, IND 0.5, MYS 0) · examples: AUS RBA Act s14(1)(c); IND s.8(1)(d) with the s.10(1)(a) bar; MYS Act 701 s.16(1) / s.17(2)(a) · rule: carry forward the author's value. For a new case, code 0.50 if the other members are barred from government office and 0.00 otherwise. Resolves 3, breaks 0 (ZAF's "government representatives" are not government employees, s4(4)(i) → 1 stays).
- R-G3-9 · I.11 · general prohibition with exceptions only "by special law or Presidential Decree", or for deputies only while non-executive directors are flatly barred · author's choice: 1.00 · examples: TUR art. 19 ¶2 (kept 1 when recoded in 2018 after KHK-703); ZAF s4(4)(bA),(i) · rule: code "Prohibited by law". Resolves 2, breaks 0.
- R-G3-10 · I.12 · experience requirement for a single seat, or a sectoral-representation rule · author's choice: 0.00 · example: USA FRA s.10(1) (0 since 1951; the 2015 community-bank seat was not picked up) · rule: the requirement must cover all or most rest-of-board members. Resolves 1, breaks 0 (JPN, MEX still 1).
- R-G3-11 · I.13 · non-euro staggering that is only transitional, first-appointment or term-continuity · author's choice: 0.00 · examples: ARG art. 58 (0 since 1973); JPN Supplementary art. 7(5) (0 after the 1998 recode); KOR art. 15(2) + Addendum Act 15427 · rule: only a standing rotation rule counts. Resolves 3 (ARG, JPN, KOR), breaks 0 (the matches GRC, IRL rest on transitional clauses, but both are euro area, so R-G3-1 covers them).
- R-G3-12 · I.14 · minister or official **may** attend without vote and is not a member · author's choice: 1.00 · examples: ARG art. 12, CHL art. 19, DNK Reglement §25(2), IDN art. 43, JPN art. 19, KOR art. 91, MEX art. 45, ROU art. 33(10), TUR art. 22/A · rule: optional attendance is not "mandatory participation". Resolves 9, breaks 0 (IND 0.5 is a member without vote; AUS and ZAF 0 are voting members).
- R-G3-13 · I.14 · official "shall participate" in board meetings with a consultative vote · author's choice: 0.00 · example: RUS 86-FZ art. 21 pt 2 (0 since 1995) · rule: compulsory participation → 0, not 0.5. Resolves 1, breaks 0.
- R-G3-14 · I.14 · the statute permits (does not mandate) a government official as a voting director · author's choice: 0.00 · example: MYS Act 701 s.16(1), s.17(2)(a) (Treasury Secretary General) · rule: a permitted voting government seat counts as participation. Resolves 1, breaks 0.

### II. Monetary policy and conflicts (`cbie_policy`) — G4

- R-G4-1 · II.1 · the government may give binding directives on monetary policy (CAN s.14), decides through a determination procedure (AUS s.11), must approve key monetary decisions (CHN art. 5), or the bank pursues its aims "within the framework of the policies established by the national government" (ARG art. 3) · author's choice: **0.33** · examples: AUS RBA Act s.11; CAN BoC Act s.14; CHN PBC Law art. 5; ARG Carta Orgánica art. 3 · rule: score 0.33 unless the act **expressly** vests formulation of monetary policy in the bank (then R-G4-2 applies). The skill coded the override only in II.5; the author counts it in II.1 too. Resolves 2 mismatches (AUS, CHN); matches ARG and CAN; breaks none.
- R-G4-2 · II.1 · the act vests monetary policy in a central-bank body, but the government holds a **procedural lever** inside the decision process. Levers: a suspensive veto (CHL art. 19); a right to request postponement of a vote (JPN art. 19) or reconsideration (KOR art. 92); policy developed "in interaction with the Government", with ministers attending in an advisory capacity (RUS arts. 4, 18); a non-voting Treasury representative plus reserve directive powers (GBR ss.14, 19); a Cabinet override procedure (MYS s.72) · author's choice: **0.67** · history check: DEU went 0.67→1 in 1997, when the federal government's 2-week suspension right ended · rule: score 0.67. Mere attendance of ministers with a voice but no lever does **not** lower the score (IDN, MEX stay 1). Resolves 6 (CHL, GBR, JPN, KOR, MYS, RUS); breaks no match.
- R-G4-3 · II.3 · euro-area NCB · author's choice: two cases.
  - **0.00** when the NCB is the national banking supervisor. SSM sharing with the ECB, subnational prudential powers (ESP Autonomous Communities) and a ministerial committee's "alta vigilanza" (ITA CICR) are ignored.
  - **0.50** when a separate national agency is the supervisor, because the ECB/SSM counts as central-bank supervision.
  - Values set at euro entry are carried forward and later national mergers are not re-coded. LTU and LVA have been 0.50 since 2014/2015, although LB absorbed the FCMC in 2023 (law of 2021).
  - · examples: ESP Ley 13/1994 art. 7.6; ITA TUB art. 2; LUX (CSSF); MLT (MFSA); LTU art. 42; LVA s.5 · rule: apply as stated; for LTU and LVA carry the author's value forward. Resolves 6 (ESP, ITA, LUX, LTU, LVA, MLT); consistent with every euro-area match (AUT, DEU, EST, FIN, FRA = 0.5; CYP, GRC, IRL, NLD, PRT, SVK, SVN = 0).
- R-G4-4 · II.3 · the CB act itself gives the bank a general on-site examination power over banks, while another agency holds the licensing/supervision powers under a separate law · author's choice: **0.00** · example: JPN BoJ Act art. 44 (value changed 0.5→0 with the 1998 Act) · rule: the author reads the CB act. A general examination power in that act counts as supervision entrusted to the bank. Resolves 1 (JPN); CHN and MEX inspection powers are compliance-only (coding note), so no match breaks.
- R-G4-5 · II.4 · the bank gives an opinion, advises, is consulted on draft laws or debt issuance, acts as debt agent, or houses a fiscal council · author's choice: **0.00**. The bank formally takes part in setting the budget parameters (ROU art. 3(3)), or the governor sits on a body whose consent is required for the budget (HUN Fundamental Law art. 44) · author's choice: **1.00** · rule: never use 0.50, because the author's 1923–2023 data contain no 0.50 for II.4. Resolves 7 (CYP, EST, IDN, MEX, RUS → 0; HUN, ROU → 1); breaks none.
- R-G4-6 · II.5 · the government may issue directives / take over policy, with safeguards limited to consultation, publication, laying before parliament, or time limits · author's choice: **0.00** (CAN s.14; GBR s.19; IND s.7). Use **0.20** only where the statute sets a disagreement procedure in which the board formally submits its dissent before the executive decides (AUS s.11, MYS s.72, KOR art. 92). Objectives pursued "within the framework of government policies" with no shield on the objective → **0.00** (ARG art. 3) · rule: as stated. Resolves 4 (ARG, CAN, GBR, IND); matches AUS, KOR, MYS.
- R-G4-7 · II.5 · there is no conflict clause; the bank has exclusive competence over its statutory objective; the government prevails only on matters that are not the bank's objective (MEX Comisión de Cambios on FX; USA FRA s.10(6) Treasury powers; BRA CMN appeals) · author's choice: **1.00** · rule: score 1 and ignore government priority on non-objective matters. Resolves 3 (BRA, MEX, USA); refines H-2.
- R-G4-8 · II.5 · the bank acts "under the leadership of" the government, and there is no explicit override procedure · author's choice: **0.80** · example: CHN PBC Law arts. 2, 7 · rule: score 0.8. Resolves 1 (CHN).

### III. Objectives (`cbie_obj`) — G4

- R-G4-9 · III.1 · financial-system goals are listed as **objectives/purposes of the bank**. Examples of such goals: financial stability, sound development of the financial system, normal functioning of payments, regulating money and credit. The 0.50 applies even when price stability is "primary/priority" for monetary policy in another article · author's choice: **0.50** · examples: MEX LBM art. 2; MYS s.5(1); RUS art. 3; CHL art. 3; DNK §1; SAU art. 3 (also IDN 2023) · rule: read the objectives/purposes article of the bank, not only the monetary-policy clause. A consideration inside the monetary-policy mandate ("pay attention to financial stability", KOR art. 1(2)) does not lower the score. If growth is listed only as "supporting", after financial stability, keep 0.50 (SAU). Resolves 6 (CHL, DNK, MEX, MYS, RUS, SAU).
- R-G4-10 (refined in round 2) · III.1 · growth/employment or the government's economic policy is named in the objective clause · author's choice: depends on primacy. **1.00** when the clause makes price stability the primary, fundamental or overriding objective and the other goals are expressly subordinate ("without prejudice to", "subject to", "primary objective"): BRA LC 179/2021 art. 1, SWE Lag 2022:1568 2 kap. 1 §, TUR art. 4, IND (2016). **0.25** when growth or government policy stands next to price stability without an express primacy clause. GBR s.11 and ZAF Const. s.224 are scored 0.25 by the author despite subordinate wording; treat them as author exceptions and do not generalise from them. In COLLECT, change III.1 only when the objective article itself is amended; otherwise carry the value forward. Round 1 resolved GBR, ZAF; round 2 showed the 0.25 reading broke BRA and SWE, hence the refinement.
- R-G4-11 · III.1 · price stability plus a goal phrased as non-conflicting: growth as a consequence ("currency stability and thereby promote growth", CHN art. 3), or "support the general economic policy [of the national government] without prejudice" (ROU art. 2(3)) · author's choice: **0.75** · rule: score 0.75. Financial-stability duties listed among the bank's **functions**, not its objectives (CHN art. 2), are ignored. For euro-area NCBs, support of EU policies (ESCB art. 2) stays 1. Resolves 2 (CHN, ROU).

### IV. Lending to government (`cbie_lending`) — G5

- R-G5-1 · IV.1, IV.2, IV.5, IV.6 · The limit, amount or maturity of credit to government is set **outside the central bank statute** (annual budget law, Fiscal Act, a ceiling voted by the legislature) or only qualitatively · author's choice: the lowest option (IV.1 0.00; IV.5 0.00; IV.6 0.00; IV.2 0.00 where direct subscription is allowed) · examples: JPN BoJ Act art. 34 + Fiscal Act arts. 5, 7; KOR BOK Act art. 75(2); SGP MASA s23(4) · rule: code only quantities written in the central bank statute; a reference to an externally voted amount counts as "no limit". Confirms H-3 for this dimension. Resolves 6 (JPN q1, q5, q6; KOR q1, q5; SGP q1); no match broken (IND q1 0, ARG/CAN q1 0.33 stay).
- R-G5-2 · IV.1 · The central bank statute prohibits credit to finance the deficit, except "where the federal budget law provides" · author's choice: 1.00 · example: RUS 86-FZ art. 22(1) · rule: a default prohibition in the statute whose only exception needs a separate future law is coded "prohibited"; the remaining IV items are then coded on the exception regime (no cascade, see R-G5-4). Resolves 1; consistent with RUS q8 = 0 (R-G5-8).
- R-G5-3 · IV.1 · Cap defined on expenditure (or another base) but small in magnitude · author's choice: 0.67 · example: MEX LBM art. 12 (1.5 % of budgeted expenditure) · rule: strict vs loose depends on **magnitude** (≈ ≤ 15 % of revenue), not on the base. Refines H-5. Resolves 1; MYS (12.5 % of receipts, 0.67) and ARG/CAN (> 15 %, 0.33) still match.
- R-G5-4 · IV.2–IV.8 · **Prohibition cascade:** the statute (or an explicit Treaty art. 123 cross-reference) prohibits advances/credit to government outright, with only intraday, IMF or public-credit-institution-as-bank exceptions · author's choice: IV.1 = IV.3 = IV.4 = IV.5 = IV.6 = IV.7 = 1.00; IV.2 = 1.00 when direct/primary acquisition is expressly banned, whatever the secondary-market powers; IV.8 = 1.00 · examples: NLD art. 8; CHN art. 29; BRA Const. art. 164; CHE NBG art. 11(2); DEU BBankG §20; ESP Ley 13/1994 art. 14.2; PRT art. 18(2); SWE 1 kap. 6 §; TUR art. 56; IDN art. 55(4); CHL art. 27; USA (IV.3–IV.8) · rule: once IV.1 = 1 by an outright ban, set the dependent items to 1 without reading the subsidiary clauses. Exception: IV.2 = 0.50 for USA, which has no prohibition clause, only an "open market" power. Resolves 16 (q2: BRA, CHE, CHL, CHN, DEU, ESP, IDN, NLD, PRT, SWE, TUR; q3 NLD; q4 CHN, USA; q5 NLD; q7 NLD); in history every outright-ban country has all 1s.
- R-G5-5 · IV.1 · The statute is silent on government but lets the bank lend **only against adequate security**, for at most 6 months · author's choice: 1.00 · example: DNK Nationalbank Act §15(2) · rule: a general "secured lending only" rule excludes unsecured advances, so advances are coded as prohibited. This does not trigger the R-G5-4 cascade (DNK IV.2, IV.4, IV.5, IV.8 stay low). Resolves 1; DNK q3 = 1 and q6 = 1 (6-month rule) match.
- R-G5-6 · IV.2 · (i) General power to buy/sell government securities with no primary-market ban and no underwriting clause → 0.25 ("approved by the central bank"); (ii) express permission to subscribe or underwrite directly, without a quantified cap in the central bank statute → 0.00 · examples: (i) CAN s.18(c), DNK §15(1), IND s.17(8); (ii) AUS s8(i), JPN art. 34(iii), RUS art. 22(1) budget-law exception, SGP s23(6) · rule: as stated. KOR (direct underwriting under a ceiling written into the BOK Act art. 75(2)) and MEX (rollover cap) stay at 0.25. Resolves 6 (CAN, DNK, IND, JPN, RUS, SGP); AUS 0, KOR 0.25 and MEX 0.25 still match.
- R-G5-7 · IV.2–IV.7 · **Zero cascade:** the statute lets the bank lend to government (unsecured) under a general lending power, with no prohibition and no limit on loans/advances · author's choice: 0.00 on every item, ignoring partial provisions (e.g. a cap on holdings of directly subscribed stock) · examples: ZAF SARB Act s10(1)(f), s13(f); AUS RBA Act s8(c); GBR (silent) · rule: if IV.1 = 0 because unsecured credit is unrestricted and there is no dedicated government-lending article with its own terms, code IV.2–IV.7 at 0. Countries with a dedicated article (IND s.17(5), JPN art. 34, KOR art. 75, SGP s23) are coded item by item. Resolves 7 (q2 ZAF; q3 AUS, ZAF; q5 ZAF; q7 AUS, GBR, ZAF); AUS/GBR/ZAF are already 0 elsewhere.
- R-G5-8 · IV.8 · A primary-market ban with exceptions **for the bank's own monetary-policy / market-development / reserves operations** · author's choice: 1.00 (Yes) · example: SGP MASA s23(5)–(6) (coded 1 from 2007) · rule: policy-purpose exceptions keep "Yes". An exception at fiscal discretion (budget law) is "No" (RUS art. 22, 0, matches). Resolves 1; IDN (short-term monetary-control exception, 1) matches.
- R-G5-9 · IV.3 · The statute fixes caps/maturity but **vests the lending decision in the bank's board** ("the Board may extend…", Junta resolves, "no authority may order the Bank to grant financing") · author's choice: 1.00 · examples: MYS s.71(1); MEX LBM art. 46 IV + CPEUM art. 28 · rule: when an organ of the bank expressly decides whether and on what terms to lend, code 1.00. A generic "the Bank may" with statutory caps stays 0.67 (CAN). Resolves 2; KOR (MPC sets conditions, 1) and SGP (1) match.
- R-G5-10 · IV.4 · The bank may also lend to **public financial bodies** (deposit insurer, development/refinance corporations) or make emergency loans "on special occasions" · author's choice: does not lower IV.4 · examples: MEX LBM art. 7 II (IPAB) → 1.00; IND RBI Act s.17(4A)–(4E), s.18 → 0.67 (Central + State governments + local authorities) · rule: count only general government, local governments and non-financial public enterprises; treat financial public bodies like banks. Resolves 2; no match changes.
- R-G5-11 · IV.4 · The statute allows credit to **government agencies/corporations or to any borrower on a government guarantee**, or financing of government-owned bodies or special funds · author's choice: 0.00 · examples: KOR BOK Act art. 77; MYS CBMA 2009 ss.48–49 · rule: such powers open lending to the wider public and private sector, so code 0.00, not 0.33. Resolves 2; CAN 0.67 and ARG 1 match.
- R-G5-12 · IV.5 · Several limits on different bases apply to advances (CB liabilities and government revenue) · author's choice: the government-revenue base (0.33) · example: ARG Carta Orgánica art. 20 (12 % of the monetary base + 10 % of cash revenue) · rule: when limits are mixed, code the revenue-based (fiscal) limit. Resolves 1; MYS (receipts, 0.33) matches.
- R-G5-13 · IV.6 · Repayment due by the end of the fiscal year (or shortly after it, e.g. end of the next quarter) · author's choice: 0.67 · examples: CAN s.18(j); MYS s.71(2) · rule: a repayment deadline tied to the fiscal year counts as "within 1 year", even if the maximum span is about 15 months. Resolves 1; MYS matches.
- R-G5-14 · IV.6 · The government-credit clause is silent on maturity, but the statute caps the maturity of all the bank's credit operations · author's choice: the general cap (RUS 1 year → 0.67; KOR 1 year → 0.67; DNK 6 months → 1.00) · examples: RUS 86-FZ art. 46; KOR BOK Act general credit-term provision (art. 64); DNK §15(2) · rule: apply the general maturity cap before falling back to 0.00 for silence. Resolves 2; DNK matches.
- R-G5-15 · IV.7 · **Five-level scale** · author's choice: 1.00 = market rates required in the government-lending article (MYS s.71(1)) or prohibition cascade (R-G5-4); 0.75 = lending rate tied to a published minimum/bank rate (CAN s.21); 0.50 = rate for government credit set by a named bank organ (KOR art. 75(3) MPC); **0.25 = no rule on interest for government advances** (ARG, DNK, IND, JPN, RUS, SGP, and MEX, whose market clause is general, LBM art. 8); 0.00 = zero cascade (R-G5-7) or below-market rates · rule: as listed. Resolves 12; KOR 0.5, MYS 1 and USA 1 match.
- R-G5-16 · any IV item · **Legacy coding:** the author's IV values have not changed since before the statute in force today · author's choice: keep the value derived from the earlier law · examples: GBR IV.8 = 1 since 1993, though the BoE Acts are silent; JPN IV.4 = 0 (unchanged since 1949, BoJ Act 1997 art. 34 covers only the State); RUS IV.4 = 0 (unchanged since 1995, 86-FZ art. 22(2) bars regional lending) · rule: in TRAIN, do not count these as misreadings; in COLLECT, carry forward unless the lending article itself is amended in 2024/25. Resolves 3.
- R-G5-17 · IV.2 · Purchases of government securities fall under a **quantified statutory cap on government financing**, or own-account subscription is barred and advances carry quantified caps · author's choice: 0.75 ("secondary market with restricted limits") · examples: MYS s.71(3) (12.5 % of receipts, securities included); ARG arts. 20, 22 · rule: a quantified aggregate cap makes the limits "restricted". Without a cap or a ban (USA) the score is 0.50. Resolves 2; USA 0.5 matches.

### V. Financial independence (`cbie_finindep`) — G6 (V.1–V.6), G7 (V.7–V.12)

- R-G6-1 · V.1 · statute contains a capital clause (amount, state ownership, or source of capital) but no payment schedule · author's choice: 1.00 · examples: CHN art.8 ("all capital invested by the State"), ARG art.5 (capital per initial balance sheet), GBR 1946 s.1 (stock vested in Treasury), IND s.4, RUS art.10, LVA s.20, MLT art.19(1) · rule: score 1.00 whenever the act sets up the bank's capital. Score 0.00 when the bank has no capital clause: KOR "without capital", BRA patrimony only, MEX, SAU 2020. **Exception for privately held share capital:** 1.00 requires that payment of the shares is described (USA s.2/s.5 subscription, CHE "vollständig liberiert", GRC "fully paid up by NBG", JPN "contributed"). Where only the amount and shares are stated (ZAF s21: "liability limited to amount unpaid") → 0.00. Resolves 17 q1 mismatches; breaks no match (ZAF, BRA, KOR, MEX, SAU stay 0).
- R-G6-2 · V.1, V.2 · the current act has no capital clause of its own · author's choice: 1.00 for both · examples: ESP (Ley 13/1994 silent; author 1 since Decreto-ley 18/1962), FIN (Act 214/1998 s.8 "primary capital", no amount; author 1 since the 1925 Act, never reset in 1998), SVK (NBS Act §39(1) share in ECB capital; author 0→1 in 2009, the euro adoption year) · rule: a later act that omits the capital clause does not reset V.1/V.2. Keep the value from the earlier capital instrument. For a euro-area NCB, its subscription to ECB capital (ESCB Statute arts. 28–29, by national cross-reference) counts as a capital clause. Resolves q1 ESP, SVK and q2 ESP, FIN, SVK (5); breaks no match.
- R-G6-3 · V.2 · capital defined as a fixed sum carried over from a named predecessor statute · author's choice: 1.00 · example: AUS RBA Act s28(a) (capital = capital of the former Commonwealth Bank under the 1945 Act) · rule: a sum fixed by reference to a named prior statute counts as quantified. A capital "as shown in a future balance sheet" (ARG art.5) or a formula (USA 6 % of member capital) does not (both stay 0). Resolves 1; breaks no match.
- R-G6-4 · V.3, V.4, V.5 · euro-area national central bank · author's choice: V.3 = 0.00, V.4 = 1.00, V.5 = 0.00 from the year of euro adoption · examples: CYP V.3 0.67→0 and V.4 0→1 in 2008; SVN V.3 1→0, V.4 0→1, V.5 1→0 in 2007; SVK V.4 2009; EST 2011; LVA 2014; LTU 2015; GRC 2001; the other 11 in 1998 · rule: for all 18 euro-area countries, apply these three values regardless of national capital or loss clauses (CYP s.56(2), IRL s.9, LTU art.20, LUX/PRT art.4, NLD Statuten art.5, SVN ZBS-1 art.51). Resolves 18 q3 + 17 q4 + 8 q5 = 43; breaks no match (every euro-area country already has 0/1/0 in the official data).
- R-G6-5 · V.3 · non-euro bank, statute silent on government capitalisation or loss coverage · author's choice: 0.00 (not 0.33) · examples: ARG, CHE, DNK, GBR, JPN, MEX, RUS, SAU, USA · rule: silence → 0.00. Use 0.67 or 1.00 only per the V.3 coding notes. A capital-restoration *request to parliament* (SWE 8 kap. 15 §) scores on V.4/V.5, not V.3 → V.3 = 0.00. Carve-out: ROU (Law 312/2004 art.38(2) capital from own reserves; art.44 loss waterfall from own sources) keeps the author's 0.33. It is the only 0.33 in the sample; do not extend it. Resolves 10 (9 silence + SWE); breaks no match given the ROU carve-out.
- R-G6-6 · V.4 · statute provides a capital-restoration mechanism triggered by an equity threshold or by the bank's request · author's choice: 1.00, **even if the government must obtain parliamentary approval** · examples: IDN art.62(3) (capital < Rp 2 tn → Government covers after DPR approval), SWE 8 kap. 15 § (bank's request to the Riksdag), BRA L.13.820 art.6 · rule: score 1.00 for a capital-contribution mechanism. A general budget duty to make up **losses** with no capital-restoration step scores 0.00 on V.4 (CHN art.39(2), HUN art.166(3), KOR art.100); it is credited on V.3 instead. Resolves 4 (IDN, SWE, CHN, HUN); breaks no match (KOR stays 0, BRA stays 1).
- R-G6-7 · V.5 · treasury transfer triggered by a statutory criterion or initiated by the bank's own request · author's choice: 1.00 ("technical criteria"), even if the money comes through a budget law or a parliamentary decision · examples: CHL art.5 inc.3 (Council requests Finance Minister, charged to Budget Law), SWE 8 kap. 15 §, BRA L.13.820, CHN art.39(2) · rule: 1.00 when the law sets the trigger (threshold or bank request); 0.50 when payment is at government discretion (MYS s.6(2), SGP s5); 0.00 when there is no treasury-to-bank mechanism. Resolves 2 (CHL, SWE); breaks no match.
- R-G6-6/R-G6-7 caution (round 2) · V.4 vs V.5 · one capital/transfer clause may be credited on V.4, on V.5, or on both. The author credits both for recent reforms (SWE 2023, BRA 2019) but only one for older clauses: IDN art. 62(3) → V.4 = 1, V.5 = 0; CHL LOC art. 5 inc. 3 → V.4 = 0, V.5 = 1. These two cells are logged as suspected author inconsistencies. For a clause amended in 2024/2025, apply R-G6-6 and R-G6-7 as written (credit both where each test is met).
- R-G6-8 · V.6 · bank's own body adopts the budget, which is then forwarded to parliament, the President or the central budget · author's choice: 1.00 · examples: ESP art.4.2 (Consejo de Gobierno approves, then Cortes; author 1 since 1998), SGP MASA s166 (presented to the President, Art.22B), CHN art.38(2) (verified by MoF, incorporated in central budget), ARG art.15(e) (board drafts and sends "for approval", authority vetoed out) · rule: 1.00 if a bank organ adopts the budget. 0.00 only when a government body decides the budget or must authorise it before it takes effect (JPN art.51 MoF authorisation, BRA CMN). 0.50 for partial prior ministerial approval (KOR). Resolves 4; breaks no match (JPN, BRA stay 0).
- R-G6-9 · V.6 · act silent on the budget, or budget adoption only in by-laws or regulations that the government approves · author's choice: not uniform (CAN 1; CHE 0; DNK 0) → **carry the author's value forward**. Re-code only if an amendment adds an explicit budget clause. Bank by-laws such as the SNB Organisation Regulations (approved by the Federal Council) do not count for V.6. A constitutional rule subjecting public-authority budgets to the state budget (SAU Basic Law art.78) prevails over the act's "Board endorses the budget" (SCB Law art.10(1)(e)) → SAU 0 (H-3). Resolves 3 (CAN, CHE, SAU); breaks no match.

- R-G7-1 · V.7, V.8, V.9, V.10 · euro-area NCB whose national text gives the government or a state shareholder a role (government approval of accounts, state audit court, ministerial approval of profit or reserve allocation) · author's choice: **1.00** · examples: ESP Ley 13/1994 art. 4.2 (government approves accounts; Tribunal de Cuentas), PRT art. 54(1), NLD Bankwet art. 16(2), LUX art. 31, IRL s.32H(2) · rule: for euro-area members, from the year of the euro/ESCB adaptation law, score V.7–V.10 at 1.00 and record the national clause in `note`. Resolves 30 mismatches (q7 4, q8 11, q9 5, q10 9). No match broken: all 18 euro-area members are 1.00 on all four questions.
- R-G7-2 · V.7 · accounts adopted by parliament, not by the executive · author's choice: 1.00 · example: SWE Riksbank Act 2022 8 kap. 6 § (history 0 → 1 in 2022) · rule: the legislature is not "government". Resolves 1.
- R-G7-3 · V.7 · accounts adopted by a general meeting in which the state is the majority or sole shareholder (non-euro) · author's choice: 0.00 · examples: TUR Law 1211 art. 15(2) with art. 8; GBR (Treasury holds all Bank stock; value unchanged since 1946) · rule: score 0.00. Resolves 2. Breaks no match: GRC (state ≤35 %) stays 1; euro-area cases are covered by R-G7-1.
- R-G7-4 · V.8 · state audit agency has only a supplementary, ad-hoc, on-request, non-core or general-law audit power · author's choice: ignore it and score by who audits the accounts · examples: GBR s.7D (C&AG VFM), ROU art. 47(2), RUS art. 5/25 (Accounts Chamber on Duma decision), TUR art. 42 (President "may" audit), USA 31 USC 714 (outside the FRA) · rule: as in the V.8 coding note. Resolves 5. Breaks no match (CHE, CHL, ZAF stay 1; AUS, BRA, CHN, IDN, MYS, SGP, SWE stay 0).
- R-G7-5 · V.8 · regular auditors appointed by the executive, possibly alongside a state-audit power · author's choice: 0.50 · examples: ARG art. 36/40, IND s.50–51, JPN art. 23(3) (Board of Audit Act ignored), KOR art. 95 + Presidential-appointed Auditor · rule: score 0.50. Resolves 4. Consistent with DNK, MEX, HUN (0.50). One exception: CAN (see (c)).
- R-G7-6 · V.9 · statutory waterfall in which the CB (or a minister acting on the CB's recommendation) fixes the amounts · author's choice: 1.00 · examples: SGP MASA s6(3), MYS s7 · rule: as in the V.9 coding note. Resolves 1 (SGP). Breaks no match.
- R-G7-7 · V.9 · residual to government after open-ended "provisions usually made by bankers" · author's choice: 0.67 · example: IND RBI Act s.47 · rule: score 0.67. Resolves 1.
- R-G7-8 · V.9, V.10 · allocation or its procedure approved by a joint council with government members · author's choice: 0.33 · examples: RUS 86-FZ art. 13 item 12 (NFC) + art. 26; BRA Lei 13.820/2019 (CMN; V.9) · rule: score 0.33 (negotiation/consultation). Resolves 3 (RUS q9, RUS q10, BRA q9). Exception: BRA V.10 (R-G7-8b).
- R-G7-8b · V.10 · statutory reserve formula whose calculation is set by a joint CB-MoF act · author's choice: 0.67 · example: BRA Lei 13.820/2019 art. 3 §§1–2 · rule: the author seems to read the reserve formula as CB-run, with the joint BCB-MoF act limited to calculation; treat as a specific value (Open conflict OC-5). Resolves 1.
- R-G7-9 · V.10 · mandatory statutory allocation with an objective threshold or criterion; the CB computes the amount · author's choice: 1.00 · examples: ARG art. 38, CHE NBG art. 30, SGP s6(4) · rule: score 1.00; 0.67 only when the allocation is optional (CHL "si el Consejo lo acuerda"). Resolves 3. Breaks no match (CHL, ROU 0.67 kept).
- R-G7-10 · V.9, V.10 · statute silent on reserve allocation or profit allocation · author's choice: 0.00 · examples: GBR, IND (V.10), SAU · rule: silence = government discretion. Resolves 2 (GBR, IND on V.10); SAU is covered by R-G7-13.
- R-G7-11 · V.11 · anything short of an express estimate-based partial payment to government · author's choice: 1.00 · examples: CHL, ESP, IND (silence); IRL s.32H(1); NLD Statuten art. 22(3); ROU art. 43(2); USA FRA s.7(a)(3)(B) · rule: score 0.00 only on the JPN art. 53(6) pattern. Resolves 7. Breaks no match.
- R-G7-12 · V.12 · no express statutory inclusion of unrealised gains in distributable profit (silence, market valuation, revaluation accounts) · author's choice: 1.00 · examples: 21 countries incl. DNK §17, ZAF s28, MEX art. 55 · rule: default 1.00. Resolves 21. Breaks no match.
- R-G7-13 · V.1–V.12 · SAU · author's choice: 0.00 on all finindep questions 1957–2023, unchanged by the SCB Law 2020 · rule: carry the author values forward; re-code only if a 2024/25 amendment touches a finindep provision, and then flag `needs_review`. Resolves 6 (q7–q12).

### VI. Reporting and disclosure (`cbie_report`) — G4

- R-G4-12 · VI.1 · the statute requires at least an annual report to the government and/or the legislature (or its publication) · author's choice: **1.00** · examples: CAN s.30; DNK §17(9); IND s.53(2); LUX art. 11; NLD Statuten art. 19; ROU art. 35; RUS art. 25; ZAF s.31 · rule: score 1. The author does not grade by recipient: in the 2023 data VI.1 is 1 for 41/42 countries, and SAU (2020 law, report to the King) is the sole 0.75. Resolves 8.
- R-G4-13 · VI.2 · the law lets the bank deviate from accounting standards (GBR BoE Act s.7(3)-(4); SGP MASA s.168(3)) · author's choice: clause ignored; score by auditor: GBR **1.00** (auditors appointed by the bank), SGP **0.75** (Auditor-General) · rule: do not apply the 0.00 "deviate from international accounting standards" option because of such a clause. Resolves 2.
- R-G4-14 · VI.2 · euro-area NCB whose national law names a state auditor (IRL C&AG, CBA 1942 s.32J) · author's choice: **1.00** · rule: for euro-area NCBs, independent external audit under ESCB Statute art. 27.1 → 1 (refines H-4). Outside the euro area, a state audit office alone → 0.75 (SGP, AUS). Resolves 1 (IRL).
- R-G4-15 · VI.2 · the law mandates periodic publication (at least quarterly) of detailed balance sheets with notes, plus state external control · author's choice: **1.00** · example: BRA LC 101/2000 art. 7 §3 (value 0→1 in 2000, the LRF year) · rule: score 1. Resolves 1 (BRA).

## Cross-group conflicts resolved

- **C-1 · LVA accession year:** 2014 (see Euro-area block values). G7's 2013 is the V.8-only switch.
- **C-2 · Lending cascades vs H-2 silence:** the cascade wins. Order: (1) prohibition cascade (R-G5-4) → all IV items 1.00, except IV.2 = 0.50 where there is no ban clause, only an "open market" power (USA); (2) zero cascade (R-G5-7) → IV.2–IV.7 = 0.00; (3) otherwise item by item, with silence per the H-2 table (IV.6 0.00 after R-G5-14; IV.7 0.25).
- **C-3 · What triggers the prohibition cascade:** an outright ban (or a Treaty art. 123 cross-reference) with only intraday, IMF or public-bank-as-bank exceptions, or enumerated powers that exclude government lending (USA, DEU). Not a trigger: IV.1 = 1.00 from a secured-lending-only rule (DNK, R-G5-5), or a ban whose only exception is a future budget law (RUS, R-G5-2); those keep item-by-item coding.
- **C-4 · H-4 verdicts differ by group** (G1–G3 reject, G5 confirm, G4/G6/G7 refine): consolidated per dimension in the H-4 v2 verdict and the euro block table.
- **C-5 · H-3 vs R-G3-7:** decrees and regulations are not coded (G1 TUR I.2; G5 budget/Fiscal Acts; G6 V.6 CHE). The only exception is I.14, where the composition of the monetary-policy body counts even if a regulation sets it (CHN) (R-G3-7).
- **C-6 · Directive powers in II.1:** R-G4-1 (CAN directive → 0.33) and R-G4-2 (GBR reserve directive → 0.67) are compatible. Test: if the act expressly vests monetary-policy formulation in a bank body, a government lever gives 0.67 (R-G4-2); if not, a directive/approval power gives 0.33 (R-G4-1). In both cases II.5 < 1 caps II.1 below 1.00.
- **C-7 · Head of state as appointer (I.1, I.7):** a monarch or president acting on government advice = one member of the executive, 0.00 (R-G1-4, R-G2-4). Only a president elected by parliament counts as the legislature, 0.50 (R-G1-5). A directly elected or executive president is 0.00.
- **C-8 · CAN "rest of the board":** G2 read I.7–I.9 on the directors/Senior Deputy Governor; G3 read I.10–I.14 on the Governing Council. Resolved: use the Governing Council for I.7–I.14. I.7 = 1.00 (deputies appointed by the directors, as the Governor); I.8 = 0.00 (deputy governors' terms are not in the statute); I.9 stays a suspected author error.
- **C-9 · I.10 = I.4 (R-G3-2) when I.4 is a suspected author error (IND):** I.10 copies whatever I.4 is coded. In COLLECT both carry the author's values forward.
- **C-10 · Loss coverage vs capital restoration (V.3–V.5):** a general duty of the budget to cover losses scores V.3 = 1.00 and V.4 = 0.00 (R-G6-6). A criterion-triggered transfer scores V.5 = 1.00 (R-G6-7). HUN V.5 = 0 is a suspected author error, not a counter-rule.
- **C-11 · SAU finindep:** R-G7-13 (frozen at 0 for V.1–V.12) takes precedence over R-G6-1, R-G6-5 and R-G6-9, which give the same values.
- **C-12 · v1 H-2 "V.1–V.12 silent → no/absent option":** replaced by the H-2 table (V.7, V.11, V.12 silence = 1.00; V.6 carry forward).

## Open conflicts

Evidence in the G files does not settle these. Apply the interim rule, set `confidence: medium` and `needs_review: true`, and cite the OC id.

- **OC-1 · I.2 / I.8 · term written as a ceiling.** G1 codes "not exceeding five years" at the maximum (IND s.8(4) → 0.50, value unchanged since 1934). G2 codes "not exceeding N years or such shorter period as may be specified in the appointment" as discretion (GBR NEDs → 0.00, actively re-coded in 1998). **Interim:** a bare ceiling → statutory maximum; a ceiling plus an express "or shorter period fixed in the appointment" → 0.00.
- **OC-2 · III.1 · RESOLVED in round 2** by the refined R-G4-10: express primacy of price stability → 1.00; GBR and ZAF (0.25) are author exceptions.
- **OC-3 · I.9 · board components with different reappointment rules.** GBR → 0.50 (deputies capped); KOR → 0.00 (MPC unlimited). The author does not always pick the more restrictive component (R-G2-11). **Interim:** carry forward; for a new mixed case, code the component you use as "rest of the board" in I.7 and flag it.
- **OC-4 · V.6 · act silent on the budget.** CAN 1.00; CHE, DNK 0.00 (R-G6-9). **Interim:** carry forward; re-code only if an amendment adds an explicit budget clause.
- **OC-5 · V.9 vs V.10 under one joint CB-MoF act (BRA Lei 13.820/2019).** The joint-council rule gives 0.33 (R-G7-8), applied to BRA V.9, but BRA V.10 is 0.67 (R-G7-8b). **Interim:** apply R-G7-8 to new cases; keep BRA V.10 at 0.67.

# CBIE codebook (transcribed from Romelli, *Notes on the CBIE index and associated data*, 2024 update)

Source: `CBIData_Romelli_2024_Codebook.pdf` (in this folder). §1.1 and §1.2 are verbatim; options and scores were checked string-by-string against the PDF text at build time (42 questions, 151 options, 0 mismatches). Lines marked **Coding note** are additions learned in TRAIN and are not part of the author's text.

## Contents

1. Aggregation rule
2. Column mapping
3. §1.1 Main guidelines (guiding principle of each dimension)
4. §1.2 Coding rules — the 42 questions
5. §2 Variable codebook

## 1. Aggregation rule

Each question is scored in [0, 1] using only the discrete options below. A dimension is the **simple mean** of its questions; the index is the **simple mean of the six dimensions** (equal weight per dimension). Details, rounding and tolerance: `aggregation.md`.

## 2. Column mapping

| Dimension | Excel column | Questions | Codebook items |
|---|---|---|---|
| Governor and central bank board | `cbie_board` | `cbie_board_q1`…`cbie_board_q14` (14) | I.1–I.14 |
| Monetary policy and conflicts resolution | `cbie_policy` | `cbie_policy_q1`…`cbie_policy_q5` (5) | II.1–II.5 |
| Objectives | `cbie_obj` | single question; `cbie_obj` is the score | III.1 |
| Limitations on lending to the government | `cbie_lending` | `cbie_lending_q1`…`cbie_lending_q8` (8) | IV.1–IV.8 |
| Financial independence | `cbie_finindep` | `cbie_finindep_q1`…`cbie_finindep_q12` (12) | V.1–V.12 |
| Reporting and disclosure | `cbie_report` | `cbie_report_q1`…`cbie_report_q2` (2) | VI.1–VI.2 |

Other columns of the official file: `country`, `year`, `iso_a3`, `imf_country_code`, `cbie_index`, `cbie_index_ref`, `cbie_<dim>_ref` (reform dummies). Legacy indices `cbie_gmt`, `cbie_cwn_lvau`, `cbie_cwn_lvaw`, `cbie_cwne` and `cbie_cbiconstitution` are **out of scope** for this skill: left empty in the output.

Reform dummies: `cbie_<dim>_ref = 1` if any question of that dimension differs from the previous year, else 0; `cbie_index_ref = 1` if any of the 42 differs.

## 3. §1.1 Main guidelines for constructing the CBIE Index (verbatim)

These principles resolve most ambiguities. When an option does not fit the legal text cleanly, pick the option that best serves the principle of the dimension and record the reasoning in the evidence `note`.

- **Governor and central bank board.** In many countries, the governor and other senior officials of the central bank are appointed through a governmental process. However, to assure some measures of balance, the appointment of the governor should be done by separate bodies. In an optimal institutional setting, the term of office of the governor and board members should be longer than the electoral cycle, while their reappointment should be limited to avoid the favouring of politicians who decide on reappointment. To foster continuity and renewal, the central bank legislation might also require a staggering of terms for senior central bankers. This requirement should reduce the short-term political influence on the central bank. Improper behaviour of the central bank's governor and other board members can potentially damage the credibility of the institution in the financial markets and harm its reputation among the public. For this reason, most central bank statutes specify the circumstances or conditions for the dismissal of the governor and other board members. However, their dismissal should only occur in cases of personal misconduct or whether the member loses his/her qualification requirements. Indeed, the removal of central bankers for policy reasons might open the door to unwarranted pressure from the government. Similarly, the involvement of the governor and other board members in other offices of the government might create a conflict of interest between the two positions and this might pose some problems for the overall credibility of the central bank. Finally, the introduction in the legislation of qualification requirements can help to filter out those who might otherwise be selected on the basis of their political connections or simply as notable persons, but lacking any particular qualifications for the function. Given all these elements, central banks in which: i) the executive branch has little or no legal authority in appointing the governor and other board members; ii) the term of office exceeds the electoral cycle; iii) reappointment is limited; iv) dismissal is based on objective grounds; and v) parallel activities of management bodies are limited, can be considered to be more independent from the government.

- **Monetary policy and conflict resolution.** Central banks need the right to determine and implement monetary policy to achieve their objectives. To this end, in an optimal institutional design, the government should not interfere in monetary policy. Similarly, the central bank should have the authority to determine interest rates on its own, while banking supervision might be delegated to an autonomous agency to avoid this activity conflicting with monetary policy. In line with previous studies, I also assume that the central bank's role in approving public sector budget and/or debt represents useful instruments to help enforce fiscal discipline and strengthen monetary policy. Finally, whether any conflict might emerge between the central bank and the government, the central bank legislation should specify the procedure to follow and resolve such conflicts. In particular, to avoid that the monetary policy decisions adopted by the central bank are overruled by the government, the central bank should have the final authority over issues related to its objectives.

- **Objectives.** To strengthen the credibility of the monetary policy authority, its objectives need to be clearly defined. Given the social costs imposed by inflation in the long run, the objective of price stability is a natural long-run goal for any central bank. Price stability is now the primary objective of most monetary policy institutions. Yet, other goals such as aggregate output or employment might be taken into account. Moreover, especially since the onset of the 2008-09 financial crisis, there is a continuing debate about whether monetary policy frameworks focused on price stability should be amended to include financial stability. Smets (2014), for example, suggests that in order to avoid the time inconsistency problem and to ensure clear accountability, it is important that price stability remains the monetary authorities' primary objective. He considers that a lexicographic ordering with the price stability objective coming before the financial stability objective will avoid an inflationary bias that may arise from the central bank's involvement in financial stability while ensuring that financial stability concerns are still taken into account. Similar considerations hold if the central bank pursues multiple objectives. To a certain extent, the introduction of a more stringent price stability objective, i.e. the law prescribing what the central bank should do, might be considered as an element lowering the independence of a central bank. However, in our codification, I follow Cukierman et al. (1992) and de Haan and Eijffinger (2019) by assuming that this category captures both the degree of central bank independence and conservativeness embedded in the law.

- **Limitations on lending to the government.** Whenever the government can influence the quantity and conditions under which it borrows money from the central bank, it can also influence the creation of a monetary base and lessen the economic independence of the central bank (Grilli et al., 1991). Therefore, in an optimal institutional design, temporary advances to the government should be prohibited. However, if direct credits are allowed, these may be moderate. For example, monetary financing of the government might be allowed if: (i) loans are provided with strict limits; (ii) the terms of lending are controlled by the central bank; (iii) the beneficiary is only the government and not also local administrations or public enterprises; (iv) the maximum amount of advances is quantified; (v) their maturity is limited and clearly specified in the central bank legislation; and (vi) loans are at market-related interest rates. Finally, the central bank should be prohibited to underwrite government securities in the primary market. Consequently, central banks in which the legislation introduces tighter limits on their lending to the public sector are considered more independent.

- **Financial Independence.** Even if central banks are not generally concerned with liquidity, central bank financial strength appears to be positively associated with good policy performance. In extreme situations, financially weak central banks can generate losses that undermine macroeconomic stability and can put into question the credibility of the institution (Stella, 2010). Consequently, the central bank legislation should address the elements directly related to the financial position of the central bank, such as the conditions for capitalization and recapitalization, the determination of the central bank budget and the arrangements for profit distribution and loss coverage. To ensure financial independence, the central bank statute should describe precisely the provisions relating to the payment and level of the initial authorized capital, as well as information on the obligation of the government to re-capitalize the bank and provide details on whereby recapitalizations are subject to approval by the executive power or the parliament. Moreover, financial independence should not depend on the government's budget. To strengthen this point, the central bank's legislation should have a requirement to uncouple the approval of the central bank budget from the government's one. Similarly, the adoption of the central bank balance sheet should belong to its decision-making bodies and financial accountability might be ensured by requiring that the internal and external review of the bank's account is not conducted by the government or a state-owned auditing agency. Finally, the legal arrangements surrounding the distribution of the central bank's profits and losses play a relevant role in guaranteeing long-term financial independence. Only realized net profits, after prudent provisioning by the central bank and appropriate allocation to general reserves, should be returned to the government. It follows that the central bank legislation should specify: a) how the allocation of net profits is conducted, b) how the allocation of a percentage the profits to the general reserve fund is handled by the central bank, c) that the government or the central bank's shareholders are prohibited from receiving partial payments before the end of the fiscal year, and d) that unrealized profits cannot be included in the calculation of distributable profits.

- **Reporting and disclosure.** Policy and financial reporting should be clearly established and, for this reason, the central bank should prepare formal statements on monetary policy performance at fixed time intervals, without prior approval of the government (Lybek, 1999). Jacome and Vazquez (2008) recognize financial accountability as an integral component of central bank independence. Indeed, holding central banks accountable strengthens institutional credibility and hence underpins monetary policy effectiveness. Following these guidelines, in an optimal institutional design, the central bank legislation might require that central banks report on a regular basis their policy targets and achievements, and publish financial statements that follow international accounting standards and are certified by an independent auditor.

## 4. §1.2 Coding rules for the index (verbatim)

### I. Governor and central bank board  (`cbie_board`)

#### I.1) Who appoints the governor?  — `cbie_board_q1`

| Option | Score |
|---|---|
| Central bank board/shareholders (if different from the government) | 1.00 |
| A council of the central bank board, executive branch, and legislative branch | 0.75 |
| By legislative branch (congress, King) | 0.50 |
| By executive branch collectively (e.g. council of ministers) | 0.25 |
| By one or more members of the executive branch | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Score the body that **performs the act of appointment** ("appointed by X", "X appoints/designates"). Bodies that only propose, deliberate, hear, consult, approve or consent do not count.
- Coding note: Cabinet deliberation before a President appoints is not a collective-executive appointment → 0.00 (KOR art. 33(1)).
- Coding note: A President who appoints with an advisory body's concurrence → 0.00 (SGP MASA s.9(1), Public Service Commission).
- Coding note: "Central Government", "the Government", "Cabinet", "Federal Council", "Council of Ministers" or "Poder Ejecutivo" named **as an institution** → 0.25 (IND s.8(1)(a), CHE, JPN, ARG). A named individual (President, Prime Minister, Minister, Treasurer, monarch) → 0.00.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G1-1, R-G1-2, R-G1-3, R-G1-4, R-G1-5, R-G2-4.

#### I.2) Term of office of the governor  — `cbie_board_q2`

| Option | Score |
|---|---|
| More than 8 years | 1.00 |
| 6 to 8 years | 0.75 |
| Equal to 5 years | 0.50 |
| Equal to 4 years | 0.25 |
| Less than 4 years or at the discretion of the appointer (no limits or not mentioned) | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: When the statute gives a range ("five or six years"), code the **upper bound** (SWE 2022:1568 7 kap. 7 § → 0.75).
- Coding note: When the statute gives a ceiling ("not exceeding five years"), code the statutory maximum (IND s.8(4) → 0.50). Exception: "N years **or such shorter period as specified in the appointment**" → 0.00 (see `conventions.md`, Open conflicts OC-1). The 0.00 "at the discretion of the appointer" option otherwise applies only when the law sets no number at all.
- Coding note: A term fixed only in a presidential decree or regulation is "not mentioned" → 0.00 (TUR after 2018; H-3).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (0.75)
- Conventions to apply (`conventions.md`): R-G1-1, R-G2-10, H-3.

#### I.3) Is there any reappointment option for the governor?  — `cbie_board_q3`

| Option | Score |
|---|---|
| No | 1.00 |
| Restricted to two consecutive terms | 0.50 |
| Yes | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: "Restricted to two consecutive terms" (0.50) covers **any explicit cap on the number of (consecutive) terms**: once, two terms, three terms in a row (RUS 86-FZ art. 14 part 6 → 0.50). "Yes" (0.00) means reappointment allowed with no numerical limit.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G1-1, H-2 table.

#### I.4) Provisions for dismissal of the governor  — `cbie_board_q4`

| Option | Score |
|---|---|
| No provision for dismissal | 1.00 |
| Only for non-policy reasons (e.g., incapability, or violation of the law) | 0.83 |
| At the discretion of the central bank board | 0.67 |
| For policy reasons at the legislative branch's discretion | 0.50 |
| At the legislative branch's discretion | 0.33 |
| For policy reasons at the executive branch's discretion | 0.17 |
| At the executive branch's discretion | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Read the removal clause on its own terms. A legislative "decision" attached to the **appointment** does not carry over to removal unless the removal sentence names it (CHN PBC Law art. 10: "appointed or removed by the President", no grounds → 0.00).
- Coding note: Undefined "for cause" = executive discretion → 0.00 (USA FRA s.10(2)). A closed list of causes → 0.83 (MEX LBM art. 43; IRL s.21).
- Coding note: Automatic vacation of office on listed disqualifications (insolvency, conviction, incapacity) is not a dismissal provision. If there is no removal power → 1.00 (ZAF SARB Act s.4(4)–(5)).
- Coding note: Silence → 1.00 only if the governor has a fixed statutory term. No term + appointment at the appointer's pleasure → 0.00 (SAU).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (0.83)
- Conventions to apply (`conventions.md`): R-G1-1, R-G1-6, R-G1-7, H-2 table.

#### I.5) May the governor hold other offices in government?  — `cbie_board_q5`

| Option | Score |
|---|---|
| Prohibited by law | 1.00 |
| Not allowed unless authorized by executive branch | 0.50 |
| No prohibition for holding another office | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: A general full-time, exclusive-service or "no other office/employment" clause = "Prohibited by law" (1.00), even if the executive may approve exceptions (IND s.8(2), MYS s.15(8), TUR art. 27, ZAF s.5(4)).
- Coding note: A ban limited to one sector (banks, companies, private business) or no clause at all → 0.00 (BRA, CHN, DNK, SGP). The 0.50 option is not used in current coding.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G2-1, R-G2-2.

#### I.6) Is there any qualification requirement for the governor?  — `cbie_board_q6`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: A professional/expertise requirement set for the **appointed members of the board the governor chairs or sits on** counts as "Yes" (1.00), even if the governor is not named (JPN art. 23(2), KOR art. 13(3), SAU art. 9).
- Coding note: These do not count: composition criteria for the board as a whole (USA "fair representation", one community-bank seat); citizenship or residence only (RUS); negative disqualifications (AUS, GBR, CHL, SWE 7:6).
- Coding note: Apply this only to the board you code in I.7–I.14 (GBR: the Court, not the MPC).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G2-1, R-G2-3.

#### I.7) Who appoints the rest of the board?  — `cbie_board_q7`

| Option | Score |
|---|---|
| Central bank board/shareholders (if different from the government) | 1.00 |
| A council of the central bank board, executive branch, and legislative branch | 0.75 |
| By legislative branch (congress, King) | 0.50 |
| By executive branch collectively (e.g. council of ministers) | 0.25 |
| By one or more members of the executive branch | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Score the body that makes the **formal appointment**. Senate or parliamentary consent/confirmation of an executive nomination is not "By legislative branch". 0.50 applies only when the legislature itself elects or appoints (RUS Duma, HUN, ROU Parliament).
- Coding note: "Executive power / Central Government / Government / Cabinet" → 0.25. A single named office (President, Minister) → 0.00. USA, BRA, CHL, MEX "President with Senate consent" → 0.00; ARG "Poder Ejecutivo with Senate agreement" → 0.25; IND "nominated by the Central Government" → 0.25.
- Coding note: "The rest of the board" = the deputy governors / executive members when they are appointed by the same procedure as the governor; then I.7 = I.1 (CAN: Senior Deputy Governor appointed by the directors → 1.00).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G2-1, R-G2-4, R-G2-5, R-G2-6, R-G2-7, R-G2-8.

#### I.8) Term of office of the rest of the board  — `cbie_board_q8`

| Option | Score |
|---|---|
| More than 8 years | 1.00 |
| 6 to 8 years | 0.75 |
| Equal to 5 years | 0.50 |
| Equal to 4 years | 0.25 |
| Less than 4 years or at the discretion of the appointer (no limits or not mentioned) | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: "For a term not exceeding N years" combined with "or such shorter period as may be specified in the appointment" = appointer's discretion → 0.00 (GBR NEDs, BoE Act Sch.1 para 1(2)). See Open conflicts OC-1 for a bare ceiling.
- Coding note: A term given as a range ("five or six years") → upper bound (SWE 7 kap. 7 § → 0.75).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (0.75)
- Conventions to apply (`conventions.md`): R-G2-1, R-G2-9, R-G2-10.

#### I.9) Is there any reappointment option for the rest of the board?  — `cbie_board_q9`

| Option | Score |
|---|---|
| No | 1.00 |
| Restricted to two consecutive terms | 0.50 |
| Yes | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Silence on reappointment → 0.00 ("Yes").
- Coding note: Board components with different reappointment rules have no general rule; flag `needs_review` (R-G2-11).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G2-1, R-G2-11, H-2 table.

#### I.10) Provisions for dismissal of the rest of the board  — `cbie_board_q10`

| Option | Score |
|---|---|
| No provision for dismissal | 1.00 |
| Only for non-policy reasons (e.g., incapability, or violation of the law) | 0.83 |
| At the discretion of the central bank board | 0.67 |
| For policy reasons at the legislative branch's discretion | 0.50 |
| At the legislative branch's discretion | 0.33 |
| For policy reasons at the executive branch's discretion | 0.17 |
| At the executive branch's discretion | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: If the other board members have no dismissal regime of their own (same clause as the governor, or only a removing body with no grounds), code I.10 = I.4 (RUS art. 15; IND s.11). Code I.10 apart from I.4 only for distinct grounds or a distinct removing body (CHL art. 17, DNK Reglement §9, SAU art. 12, USA FRA s.10(2), TUR).
- Coding note: A list of disqualification / automatic-vacation events with no authority that removes the member → 1.00 ("No provision for dismissal"), not 0.83.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (0.83)
- Conventions to apply (`conventions.md`): R-G3-1, R-G3-2, R-G3-3, R-G3-4, R-G3-5.

#### I.11) May the rest of the board hold other offices in government?  — `cbie_board_q11`

| Option | Score |
|---|---|
| Prohibited by law | 1.00 |
| Not allowed unless authorized by executive branch | 0.50 |
| No prohibition for holding another office | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: 0.50 means authorisation **by the executive branch**. An exception granted by a central-bank body (FIN Parliamentary Supervisory Council s.17; CHE Bankrat) or fixed by law itself (GRC art. 29) → 1.00.
- Coding note: A general prohibition covering the non-executive members with an exception only for deputies, or an exception only "by special law or Presidential Decree" (TUR art. 19, ZAF s.4(4)/s.5(4)) → 1.00.
- Coding note: If government officials hold board seats by statute → at most 0.50.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G3-1, R-G3-6, R-G3-8, R-G3-9.

#### I.12) Is there any qualification requirement for the rest of the board?  — `cbie_board_q12`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: The requirement must apply to all, or most, rest-of-board members (JPN 6 of 8; MEX all 5). A requirement for a single seat or a sectoral-representation rule does not count (USA FRA s.10(1) community-bank seat).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00), even where the national law sets only citizenship/age conditions or is silent.
- Conventions to apply (`conventions.md`): R-G3-1, R-G3-10.

#### I.13) Does the legislation require a staggering term of office for the appointment of board members?  — `cbie_board_q13`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Count only a **standing** rotation rule (CHL art. 8 "por parcialidades"; TUR art. 20 "one third renewed each year"; USA, MEX, IDN, BRA). Transitional or first-appointment staggering (ARG art. 58, JPN Supplementary art. 7(5), KOR Addendum) and "term starts at the predecessor's expiry" rules (KOR art. 15(2), CAN s.9(1)) do not count.
- Coding note: Code the same body used as "rest of the board" in I.10 (DNK: the Direktion, not the Board of Directors and its §4(1)(c) rotation).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G3-1, R-G3-6, R-G3-11.

#### I.14) No mandatory participation of government representatives in the board  — `cbie_board_q14`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No, but without voting rights | 0.50 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Ask whether a government official is a **member** of the body. Optional attendance by a non-member ("may attend", with voice, proposals or even a suspensive veto) → 1.00. A statutory non-voting member → 0.50 (IND s.8(1)(d) + s.8(3)). A mandatory participant ("shall participate", consultative vote) → 0.00 (RUS art. 21 pt 2). A voting member, mandated (AUS) or permitted (MYS) → 0.00.
- Coding note: If a government-dominated council formulates monetary policy (BRA Conselho Monetário Nacional; CHN PBC Monetary Policy Committee under the State Council regulation) → 0.00, even if the bank's own board has no government members.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G3-1, R-G3-6, R-G3-7, R-G3-12, R-G3-13, R-G3-14.

### II. Monetary policy and conflicts resolution  (`cbie_policy`)

#### II.1) Who formulates monetary policy?  — `cbie_policy_q1`

| Option | Score |
|---|---|
| Central bank alone | 1.00 |
| Central bank participates but has little influence | 0.67 |
| Central bank only advises government | 0.30 |
| Central bank has no say | 0.00 |

**Data note (build time):** the author's data never use the printed 0.30; the option "Central bank only advises government" is stored as **0.33** (578 cells 1936–2023). Code it as 0.33 so new rows match the series. The validator accepts 0.33 and rejects nothing else outside the printed set.

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: If the government sets the **target** (inflation target, goals) but the central bank alone conducts policy towards it → 1.00, not 0.67 (BRA LC 179/2021 art. 2; IDN art. 10; TUR art. 4). What lowers II.1 is a government lever inside the decision process (R-G4-2) or an override (R-G4-1).
- Coding note: Check II.5 together with II.1. If the statute has any government override or directive power (II.5 < 1), II.1 cannot be 1.00.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G4-1, R-G4-2.

#### II.2) Is the central bank responsible for setting the policy rates?  — `cbie_policy_q2`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): none specific; H-2 table.

#### II.3) Is there no responsibility of the central bank for overseeing the banking sector?  — `cbie_policy_q3`

| Option | Score |
|---|---|
| Banking supervision not entrusted to the central bank | 1.00 |
| Banking supervision not entrusted to the central bank alone | 0.50 |
| Banking supervision entrusted to the central bank alone | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: "Banking supervision" = prudential (licensing, solvency) supervision of banks. These do **not** count as supervision by the bank (score stays 1.00 when a separate agency is the prudential supervisor): inspection limited to compliance with the bank's own rules (MEX LBM art. 35 Bis; CHN art. 32); macroprudential oversight (IDN art. 35B); a CB seat on the supervisor's board; joint visits.
- Coding note: Exception: a general on-site examination power over banks in the CB act itself counts as supervision (JPN art. 44 → 0.00).
- Coding note: Euro area: not blocked to one value; see R-G4-3 (0.00 if the NCB is the national supervisor, 0.50 if a separate agency is; carry euro-entry values forward).
- Conventions to apply (`conventions.md`): R-G4-3, R-G4-4.

#### II.4) Central bank given an active role in the formulation of government's budget and/or debt  — `cbie_policy_q4`

| Option | Score |
|---|---|
| Approves government budget and/or debt | 1.00 |
| Legally required to provide opinion on technical aspects | 0.50 |
| No involvement at all | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G4-5 (never 0.50).

#### II.5) Who has the final word in the resolution of conflicts?  — `cbie_policy_q5`

| Option | Score |
|---|---|
| The central bank, on issues clearly defined in the law as its objectives | 1.00 |
| Government, on policy issues not clearly defined as the central bank's goals | 0.80 |
| A council of the central bank, executive branch, and legislative branch | 0.60 |
| The legislature, on policy issues | 0.40 |
| The executive branch on policy issues, subject to due process and possible protest by the bank | 0.20 |
| The executive branch has unconditional priority | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G4-6, R-G4-7, R-G4-8.

### III. Objectives  (`cbie_obj`)

#### III.1) Price stability objective  — `cbie_obj`

| Option | Score |
|---|---|
| Price stability is the single or primary objective | 1.00 |
| Price stability together with non-conflicting objectives but without priority | 0.75 |
| Price stability plus other goals including financial stability of the financial system that may conflict with the former, without priority | 0.50 |
| Price stability together with economic growth/development with no priority | 0.25 |
| Objectives do not include price stability | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G4-9, R-G4-10, R-G4-11.

### IV. Limitations on lending to the government  (`cbie_lending`)

#### IV.1) Limitations on advances  — `cbie_lending_q1`

| Option | Score |
|---|---|
| Advances to government prohibited | 1.00 |
| Advances permitted but with strict limits (e.g., up to 15 percent of government revenue) | 0.67 |
| Advances permitted, and the limits are loose (e.g., over 15 percent of government revenue) | 0.33 |
| No legal limits on lending | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Intraday or same-day settlement credit to the State (repayable the day it is granted: NLD Bankwet art. 8(4), CHE NBG art. 11(2), SWE 3 kap. 3 §) is **not an advance**. Ignore it and code the remaining text, so 1.00 where all other credit is prohibited.
- Coding note: 0.67/0.33 need a cap **quantified in the central bank statute**. A ceiling voted by the legislature or budget, or a qualitative condition ("temporary shortfall"), is "No legal limits" (0.00).
- Coding note: Euro area: the Treaty art. 123 cross-reference triggers the prohibition cascade (1.00).
- Conventions to apply (`conventions.md`): R-G5-1, R-G5-2, R-G5-3, R-G5-4, R-G5-5, R-G5-7.

#### IV.2) Lending to government  — `cbie_lending_q2`

| Option | Score |
|---|---|
| Not allowed | 1.00 |
| In the secondary market with restricted limits | 0.75 |
| In the secondary market with lax or without limits | 0.50 |
| In the primary market with limits or approved by the central bank board with a qualified majority | 0.25 |
| In the primary market without limits | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: "Not allowed" = direct/primary acquisition from the government is expressly prohibited. Once an express ban exists ("shall not / may not / prohibido / no podrá" acquire directly, or a Treaty art. 123 cross-reference), secondary-market purchase powers do **not** lower the score to 0.75/0.50. Use 0.50 only when there is no prohibition clause and purchases are merely limited to "the open market" (USA FRA s.14(b)).
- Conventions to apply (`conventions.md`): R-G5-1, R-G5-4, R-G5-6, R-G5-7, R-G5-17.

#### IV.3) Who decides financing conditions to the government (maturity, interest, amount)?  — `cbie_lending_q3`

| Option | Score |
|---|---|
| Central bank defines terms and conditions | 1.00 |
| Specified by the bank charter | 0.67 |
| Agreed between the central bank and executive | 0.33 |
| Decided by the executive branch alone | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note (TRAIN round 2): when the terms of advances are fixed in an **agreement or arrangement with the government** (e.g. IND RBI Act s.17(5) advances under Ways and Means arrangements agreed with the Central/State Governments), score 0.33 ("agreed between the central bank and executive"), even if the act also sets a maximum maturity. The 0.67 default of R-G5-9 applies only when the government plays no part in setting terms.
- Conventions to apply (`conventions.md`): R-G5-4, R-G5-7, R-G5-9.

#### IV.4) Potential borrowers from the central bank  — `cbie_lending_q4`

| Option | Score |
|---|---|
| Only the government | 1.00 |
| Government plus local governments | 0.67 |
| All of the above plus public enterprises | 0.33 |
| All of the above and to the private sector, also if it is not mentioned otherwise | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G5-4, R-G5-10, R-G5-11, R-G5-16.

#### IV.5) Limits on central bank lending defined  — `cbie_lending_q5`

| Option | Score |
|---|---|
| As an absolute cash amount | 1.00 |
| As a percentage of central bank capital or other liabilities | 0.67 |
| As a percentage of government revenues | 0.33 |
| As a percentage of government expenditure | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G5-1, R-G5-4, R-G5-7, R-G5-12.

#### IV.6) Maturity of advances  — `cbie_lending_q6`

| Option | Score |
|---|---|
| Within 6 months | 1.00 |
| Within 1 year | 0.67 |
| More than 1 year | 0.33 |
| No mention of maturity in the law | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: A deadline for clearing an **excess over the statutory limit** (MEX LBM art. 12 IV, 15 business days) is not the maturity of the advances. If the within-limit balance has no maturity → 0.00.
- Conventions to apply (`conventions.md`): R-G5-1, R-G5-4, R-G5-13, R-G5-14.

#### IV.7) Interest rates on advances  — `cbie_lending_q7`

| Option | Score |
|---|---|
| At market rates | 1.00 |
| Interest rates not specified in law | 0.50 |
| At below market rates | 0.00 |

**Data note (build time):** the author's data use a five-level scale here — 1, **0.75**, 0.5, **0.25**, 0 — although only three options are printed (0.75: 136 cells; 0.25: 662 cells; 0.5: 285 cells). The extra levels look inherited from Cukierman et al. (1992), whose interest-rate item has five levels. **TRAIN v2 (2026-10-29, G5):** the five-level scale is confirmed (`conventions.md`, H-Q7 and R-G5-15). The v1 restriction "never pick 0.75/0.25 without a TRAIN-confirmed rule" is **lifted**: use all five levels as defined in R-G5-15. Silence on interest scores 0.25, not the printed 0.50.

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Use the author's five-level scale (R-G5-15): 1.00 market rates required in the government-lending article, or prohibition cascade; 0.75 rate tied to a published minimum/bank rate; 0.50 rate for government credit set by a named bank organ; 0.25 no rule on interest for government advances (silence); 0.00 zero cascade or below-market rates.
- Coding note: A general "market conditions" clause covering all the bank's operations does not count as "at market rates" for government credit. Only a market-rate requirement inside the government-lending article counts (MYS s.71(1) yes; MEX LBM art. 8 no).
- Conventions to apply (`conventions.md`): R-G5-4, R-G5-7, R-G5-15, H-Q7.

#### IV.8) Central bank prohibited from buying or selling government securities in the primary market  — `cbie_lending_q8`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G5-4, R-G5-8, R-G5-16.

### V. Financial independence  (`cbie_finindep`)

#### V.1) Does the statute describe precisely the provisions relating to the payment of the initial capital?  — `cbie_finindep_q1`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G6-1, R-G6-2, R-G7-13.

#### V.2) The Statute quantify precisely the authorized capital of the central bank  — `cbie_finindep_q2`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G6-2, R-G6-3, R-G7-13.

#### V.3) Financial autonomy  — `cbie_finindep_q3`

| Option | Score |
|---|---|
| Government should maintain central capital integrity | 1.00 |
| Government legally allowed to capitalize the central bank | 0.67 |
| The law does not allow the government to capitalize the central bank | 0.33 |
| The central bank conducts quasi-fiscal operations | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: A state guarantee of the bank's liabilities is **not** "Government should maintain central capital integrity" (AUS s.77, SGP s.172, FIN Constitution s.91). Neither is a rule that the government bears only certain revaluation losses (ZAF GFECRA ss.25–28). Score 1.00 only when the statute requires the government or budget to cover the bank's losses or restore its capital (BRA L.13.820 art. 6, CHN art. 39(2), HUN art. 166(3), IDN art. 62(3), KOR art. 100).
- Coding note: Score 0.67 only when the statute names the **government, treasury or budget as the payer** of a capital increase (CAN s.17; MYS s.6(2); CHL art. 5; SGP s.5). A capital increase that only needs government approval, or is paid from reserves or by shareholders, is not 0.67 (TUR art. 5, LUX art. 4, PRT art. 4).
- Coding note: Non-euro silence → 0.00, not 0.33.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (0.00)
- Conventions to apply (`conventions.md`): R-G6-4, R-G6-5, R-G7-13.

#### V.4) Are there legal arrangements allowing for an automatic capital contribution upon the request by the central bank (automatic recapitalization)?  — `cbie_finindep_q4`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G6-4, R-G6-6, R-G7-13.

#### V.5) How are managed, from a legislative point of view, transfers of money from the treasury to the central bank?  — `cbie_finindep_q5`

| Option | Score |
|---|---|
| The decision is based on technical criteria | 1.00 |
| The transfer requires approval by the Treasury | 0.50 |
| The transfer requires an act of the legislature | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: V.5 is about transfers of money **from the treasury to the bank**. Indemnities or guarantees for specific operations (GBR BoE Act s.7B) are not such transfers, nor is a capital increase approved by the executive but not paid by the treasury (TUR art. 5). Both → 0.00 unless another clause provides a treasury transfer.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (0.00)
- Conventions to apply (`conventions.md`): R-G6-4, R-G6-7, R-G7-13.

#### V.6) The central bank has the exclusive right to determine and approve its annual budget  — `cbie_finindep_q6`

| Option | Score |
|---|---|
| Yes | 1.00 |
| Ex-post approval by the government | 0.50 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Read V.6 on the **bank's own operating budget** only. Estimates and levies for a separate function (IRL regulatory-function funding, CBA 1942 ss.32C–32I) do not lower the score when the bank's body decides its budget.
- Coding note: When the bank's body adopts the budget but some items (e.g., salary-type items) need **prior** ministerial approval → 0.50 (KOR BOK Act art. 98(2)), not 0.00.
- Conventions to apply (`conventions.md`): R-G6-8, R-G6-9, R-G7-13.

#### V.7) The adoption of the annual balance sheet of the central bank belongs exclusively to its decision-making bodies  — `cbie_finindep_q7`

| Option | Score |
|---|---|
| Yes | 1.00 |
| No | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: "Decision-making bodies" excludes the **executive** and a **state-majority shareholders' meeting**, but **not parliament**. Adoption by the legislature → 1.00 (SWE 2022 Act 8 kap. 6 §). Transmission to a minister, head of state or parliament "for information/publication" → 1.00 (CAN, IND, MLT, MYS, SGP).
- Coding note: 0.00 when a government organ approves the accounts (BRA CMN, CHE Federal Council, DNK Royal Bank Commissioner, JPN MoF), or when a general meeting where the state holds a majority adopts them (TUR art. 15 with Treasury ≥ 51 %; GBR, Treasury sole stockholder).
- Coding note: Silence → 1.00 (CHN, USA).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G7-1, R-G7-2, R-G7-3, R-G7-13.

#### V.8) The accounts of the central bank are subject to the control of a state agency of auditing  — `cbie_finindep_q8`

| Option | Score |
|---|---|
| No | 1.00 |
| No, but the external audit agency is appointed by the government | 0.50 |
| Yes | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Code **who audits the annual financial statements under the central-bank statute**. 0.00 only when a state audit agency is the (sole) auditor of the accounts (AUS, BRA, CHN, IDN, MYS, SGP, SWE).
- Coding note: Ignore state-audit powers that are supplementary, ad hoc, on request, limited to non-core activities, or located outside the CB statute (constitution, general audit acts).
- Coding note: Regular auditors appointed by the **executive** (Governor in Council, minister, Cabinet, President, executive-appointed síndicos) → 0.50 (DNK, MEX, HUN, IND, JPN, KOR, ARG). Chosen by the CB, its shareholders, parliament or the ESCB procedure → 1.00.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G7-1, R-G7-4, R-G7-5, R-G7-13.

#### V.9) Allocation of the net profits of the central bank  — `cbie_finindep_q9`

| Option | Score |
|---|---|
| Prescribed by the statute / central bank charter | 1.00 |
| Left to the discretion of the central bank | 0.67 |
| A kind of negotiation between the government and the central bank | 0.33 |
| Left to the discretion of the government | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: 1.00 ("prescribed") when the statute lists the destinations and order of profit allocation (waterfall), even if the CB, or a minister acting on the CB's recommendation, sets the amounts inside it (MYS, CYP, FIN, SGP, SVK).
- Coding note: 0.33 when the payment to government is set by agreement with, or determination by, the government after consulting the CB (GBR s.1(4), AUS s.30), or when a joint council with government members approves the allocation (BRA CMN, RUS NFC).
- Coding note: 0.67 when the statute only says that "provisions usually made by bankers" come first, at the bank's discretion, and the residual goes to government (IND s.47).
- Coding note: Silence → 0.00.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G7-1, R-G7-6, R-G7-7, R-G7-8, R-G7-10, R-G7-13.

#### V.10) How is the allocation of profits to the general reserve fund handled by the central bank?  — `cbie_finindep_q10`

| Option | Score |
|---|---|
| The decision is just on objective criteria established precisely by the statute | 1.00 |
| The decision is left to the discretion of the central bank | 0.67 |
| The decision is made by the central bank in consultation with the government | 0.33 |
| Left to the discretion of the government | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Read the options by **who decides**. "Government decides after consulting the CB" → 0.00, not 0.33 (AUS s.30(1)(a)). 0.33 is a CB decision taken in consultation with government; a joint council with government members (RUS NFC) counts as consultation.
- Coding note: A **mandatory** statutory allocation with an objective threshold or criterion → 1.00, even if the CB computes the amount (ARG art. 38; CHE art. 30; SGP s.6). An **optional** allocation the board decides ("if the Council agrees", a board-decided dividend) → 0.67 (CHL, HUN).
- Coding note: No reserve-fund allocation rule at all → 0.00 (GBR, IND, SAU).
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G7-1, R-G7-8, R-G7-8b, R-G7-9, R-G7-10, R-G7-13.

#### V.11) Can the state or the shareholders receive partial payments before the end of the fiscal year, based on an estimate for that year?  — `cbie_finindep_q11`

| Option | Score |
|---|---|
| No | 1.00 |
| Yes | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: 0.00 only when the statute expressly lets the government obtain **partial payments during the year based on an estimate of that year's profit** (the JPN art. 53(6) pattern). Silence, interim dividends in by-laws (NLD), statutory monthly instalments (ROU), payments on account agreed with the minister (IRL) and cap-overflow transfers (USA) → 1.00.
- Conventions to apply (`conventions.md`): R-G7-11, R-G7-13.

#### V.12) Are unrealized profits included in the calculation of distributable profits?  — `cbie_finindep_q12`

| Option | Score |
|---|---|
| No | 1.00 |
| Yes | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: Silence → 1.00 ("No"). Mark-to-market valuation rules (DNK) and separate revaluation accounts credited to government (ZAF GFECRA) also → 1.00. Score 0.00 only on an express statutory inclusion of unrealised gains in distributable profit.
- Conventions to apply (`conventions.md`): R-G7-12, R-G7-13.

### VI. Reporting and disclosure  (`cbie_report`)

#### VI.1) Central Bank reporting  — `cbie_report_q1`

| Option | Score |
|---|---|
| Reports to the executive branch and informs at least annually to Congress. | 1.00 |
| Reports to the executive once a year and submits an annual report to Congress | 0.75 |
| Annual report to the executive. Informs the executive branch whenever fundamental disequilibria emerge, or reports through the media without specific periodicity | 0.50 |
| Issues annual report at specific time | 0.25 |
| Distributes an annual report without establishing a particular period of time | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- No question-specific coding note from TRAIN round 1.
- Conventions to apply (`conventions.md`): R-G4-12.

#### VI.2) Central bank financial statements  — `cbie_report_q2`

| Option | Score |
|---|---|
| Discloses detailed financial statements at least once a year with a certification of an independent auditor | 1.00 |
| Discloses consolidated financial statements at least once a year with the seal of the Banking Superintendent or other public sector authority | 0.75 |
| Discloses financial statements at least once a year, certified by an internal | 0.50 |
| Publishes partial financial statements | 0.25 |
| Does not publish financial statements or the law authorizes the central bank to deviate from international accounting standards | 0.00 |

**Coding notes (TRAIN v2, 2026-10-29):**
- Coding note: "Certified by an internal [auditor]" (0.50) includes statutory **auditors who are organs of the bank**, even when the government appoints them (JPN BoJ Act arts. 52, 55: the bank's own 監事). Approval of the accounts by the Minister of Finance does not raise the score to 0.75.
- Coding note: Euro-area NCB: apply the block value (`conventions.md`, Euro-area block values); do not code the national text. (1.00)
- Conventions to apply (`conventions.md`): R-G4-13, R-G4-14, R-G4-15.

## 5. §2 Variable codebook (verbatim, reflowed)

✓ Central Bank Independence - Extended index (cbie index) The CBIE index is computed as the average of the scores across the six dimensions of the index: (1) Governor and central bank board, (2) Monetary policy and conflicts resolution, (3) Objectives, (4) Limitations on lending to the government, (5) Financial independence and (6) Reporting and disclosure.

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level.

✓ Reforms in Central Bank Independence - Extended index (cbie index ref ) Dummy variable that takes the value of 1 if at least one of the 42 components of the CBIE index has been reformed between year t-1 and t.

✓ Governor and central bank board dimension (cbie board) The Governor and central bank board dimension is computed as the average of the following 14 components: Who appoints the governor (cbie board q1), Term of office of the governor (cbie board q2), Reappointment option for the governor (cbie board q3), Dismissal of governor (cbie board q4), Governor allowed to hold another office in government (cbie board q5), Qualification requirements for governor (cbie board q6), Who appoints the rest of the board members (cbie board q7), Term of office of the rest of the board members (cbie board q8), Reappointment option for the rest of the board members (cbie board q9), Dismissal of the rest of the board members (cbie board q10), Rest of the board members allowed to hold another office in government (cbie board q11), Qualification requirements for the rest of the board members (cbie board q12), Staggering term of office for board members (cbie board q13), Government representatives in the board (cbie board q14).

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level.

✓ Reforms in Governor and central bank board dimension (cbie board ref ) Dummy variable that takes the value of 1 if at least one of the 14 components of the Governor and central bank board dimension has been reformed between year t-1 and t.

✓ Monetary policy and conflicts resolution dimension (cbie policy) The Monetary policy and conflicts resolution dimension is computed as the average of the following 5 components: Who formulates monetary policy (cbie policy q1), Central bank responsible for setting key policy rates (cbie policy q2), Central bank responsible for the supervision of the banking sector (cbie policy q3), Central bank role in government's budget and/or debt (cbie policy q4), Final authority for the resolution of conflicts related to monetary policy (cbie policy q5).

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level.

✓ Reforms in Monetary policy and conflicts resolution dimension (cbie policy ref ) Dummy variable that takes the value of 1 if at least one of the 5 components of the Monetary policy and conflicts resolution dimension has been reformed between year t-1 and t.

✓ Objectives dimension (cbie obj) The Objectives dimension provides information on the central bank's statutory objectives.

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level.

✓ Reforms in Objectives dimension (cbie obj ref ) Dummy that takes the value of 1 if the Objectives component has been reformed between year t-1 and t.

✓ Limitations on lending to the government dimension (cbie lending) The Limitations on lending to the government dimension is computed as the average of the following 8 components: Direct credit: not automatic (cbie lending q1), Direct credit: market for lending (cbie lending q2), Who decides financing conditions to the government (cbie lending q3), Beneficiaries of central bank lending (cbie lending q4), Direct credit: type of limit (cbie lending q5), Direct credit: maturity of loans (cbie lending q6), Direct credit: interest rates (cbie lending q7), Prohibition from buying government securities in primary market (cbie lending q8).

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level.

✓ Reforms in Limitations on lending to the government dimension (cbie lending ref ) Dummy variable that takes the value of 1 if at least one of the 8 components of the Limitations on lending to the government dimension has been reformed between year t-1 and t.

✓ Financial independence dimension (cbie finindep) The Financial independence dimension is computed as the average of the following 12 components: Payment of the initial capital of the central bank (cbie finindep q1), Authorized capital of the central bank (cbie finindep q2), Central bank financial autonomy (cbie finindep q3), Arrangements for automatic recapitalization (cbie finindep q4), Transfers of money from the treasury (cbie finindep q5), Central bank approves its annual budget (cbie finindep q6), Central bank adopt its annual balance sheet (cbie finindep q7), Auditing of the central bank's accounts (cbie finindep q8), Allocation of net profits (cbie finindep q9), Allocation of profits to a general reserve fund (cbie finindep q10), Partial payments of dividends before the end of the fiscal year (cbie finindep q11), Unrealized profits included in the calculation of distributable profits (cbie finindep q12).

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level.

✓ Reforms in Financial independence dimension (cbie finindep ref ) Dummy variable that takes the value of 1 if at least one of the 12 components of the Financial independence dimension has been reformed between year t-1 and t.

✓ Reporting and disclosure dimension (cbie report) The Reporting and disclosure dimension is computed as the average of the following 2 components: Central bank reporting (cbie report q1), Central bank financial statements (cbie report q2).

The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level. ✓ Reforms in Reporting and disclosure dimension (cbie report ref ) Dummy variable that takes the value of 1 if at least one of the 2 components of the Reporting and disclosure dimension has been reformed between year t-1 and t. ✓ Grilli et al. (1991) index of central bank independence (cbie gmt) The Grilli et al. (1991) index of central bank independence provides information on the Grilli et al. (1991) index recomputed using the data collected for this project. The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level. ✓ Cukierman et al. (1992) index of central bank independence (cbie cwn lvau) The Cukierman et al. (1992) index of central bank independence provides information on the Cukierman et al. (1992) unweighted index recomputed using the data collected for this project. The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level. ✓ Jacome and Vazquez (2008) index of central bank independence (cbie cwne) The Jacome and Vazquez (2008) index of central bank independence provides information on the Jacome and Vazquez (2008) index recomputed using the data collected for this project. The index ranges from 0 to 1 where 0 corresponds to the lowest level of independence and 1 to the highest level. ✓ Central bank independence in the constitution (cbie cbiconstitution) Dummy that takes the value of 1 if the independence of the central bank is entrenched in the constitution. ✓ iso a3 refers to the country ISO Alpha-3 code. ✓ imf CountryCode refers to the IMF country code.

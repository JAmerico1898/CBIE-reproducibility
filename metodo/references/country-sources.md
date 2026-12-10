# Country sources — 42 CBIE countries + Hong Kong SAR

Built 2026-10-29. Catalog section of each country = every entry the author lists on https://cbidata.org/legislations (pulled from the page's own data file `https://cbidata.org/legislations/legislations_list.json`, which the table loads dynamically). PDF links point to the author's GitHub file store. HTTP status of official URLs was checked from the build machine; '403 to scripts' means the site blocks non-browser clients — open it in a browser.

## How to use this file

- **Primary source first**: consolidated text on the official portal (with amendment history). cbidata.org tells you *which* law the author used; its PDF is the fallback.
- **Statute in force in 2023 according to the author** = the most recent non-constitution entry dated ≤ 2023-12 (marked ★). Entries dated after 2023 are marked ⚑ (possible post-benchmark document added by the author — COLLECT must look at it).
- **Euro area** (`euro`): code the *national* central bank law, not the ESCB/ECB Statute; use the ESCB Statute only where the national law delegates explicitly. **EU** (`eu`/`euro`): check ECB Opinions (CON/2024/…, CON/2025/…); non-euro EU members also in the ECB Convergence Report 2024.
- **Dual-law** (`dual`): list and read every act that carries a coded feature — supervision (II.3), lending (IV) and audit (V.8) often live outside the central bank act; constitutional provisions too.
- Never cite an article you have not read. Unreachable text ⇒ `confidence: low`, `needs_review: true`.

## Contents

- [Argentina (ARG)](#arg)
- [Australia (AUS)](#aus)
- [Austria (AUT)](#aut)
- [Brazil (BRA)](#bra)
- [Canada (CAN)](#can)
- [Chile (CHL)](#chl)
- [China (CHN)](#chn)
- [Cyprus (CYP)](#cyp)
- [Denmark (DNK)](#dnk)
- [Estonia (EST)](#est)
- [Finland (FIN)](#fin)
- [France (FRA)](#fra)
- [Germany (DEU)](#deu)
- [Greece (GRC)](#grc)
- [Hungary (HUN)](#hun)
- [India (IND)](#ind)
- [Indonesia (IDN)](#idn)
- [Ireland (IRL)](#irl)
- [Italy (ITA)](#ita)
- [Japan (JPN)](#jpn)
- [Latvia (LVA)](#lva)
- [Lithuania (LTU)](#ltu)
- [Luxembourg (LUX)](#lux)
- [Malaysia (MYS)](#mys)
- [Malta (MLT)](#mlt)
- [Mexico (MEX)](#mex)
- [Netherlands (NLD)](#nld)
- [Portugal (PRT)](#prt)
- [Republic of Korea (KOR)](#kor)
- [Romania (ROU)](#rou)
- [Russia (RUS)](#rus)
- [Saudi Arabia (SAU)](#sau)
- [Singapore (SGP)](#sgp)
- [Slovakia (SVK)](#svk)
- [Slovenia (SVN)](#svn)
- [South Africa (ZAF)](#zaf)
- [Spain (ESP)](#esp)
- [Sweden (SWE)](#swe)
- [Switzerland (CHE)](#che)
- [Turkey (TUR)](#tur)
- [United Kingdom (GBR)](#gbr)
- [United States of America (USA)](#usa)
- [Hong Kong SAR (HKG)](#hkg)

<a id="arg"></a>
## Argentina (ARG)

- **Central bank:** Banco Central de la República Argentina (BCRA)
- **Name in Excel / cbidata.org:** Argentina
- **Language:** Spanish
- **Group:** —
- **Consolidated statute (official):**
  - Carta Orgánica del BCRA, Ley 24.144 (texto actualizado) — <https://servicios.infoleg.gob.ar/infolegInternet/anexos/0-4999/542/texact.htm> — build check: 200
- **Notes:** Charter amended frequently by decree and law (e.g., Ley 26.739 of 2012). DNU 70/2023 and the 2024 'Ley Bases' package are COLLECT leads — verify whether any article of the Carta Orgánica changed. Check InfoLEG 'normas modificatorias' list.
- **cbidata.org entries:** 13

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1935-03 | Legislation | Ley 12155 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1935-03_Ley%2012155%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1935-2006 | Legislation | Leyes, Decretos y Decretos-Ley | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1935-2006_Leyes,%20Decretos%20y%20Decretos-Ley%20(SPA).pdf) |
|  | 1935-2008 | Reprint | Ley 12155 until Ley 26442 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBLR_1935-2008_Ley%2012155%20until%20Ley%2026442%20(SPA).pdf) |
|  | 1946-05 | Legislation | Decreto 14957-1946 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1946-05_Decreto%2014957-1946%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1949-09 | Legislation | Ley 13571 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1949-09_Ley%2013571%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1949-10 | Legislation | Decreto 25120-1949 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1949-10_Decreto%2025120-1949%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1957-10 | Legislation | Decreto-Ley 13126-1957 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1957-10_Decreto-Ley%2013126-1957%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1973-10 | Legislation | Ley 20539 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1973-10_Ley%2020539%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1992-10 | Legislation | Ley 24144 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBL_1992-10_Ley%2024144%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1994 | Constitution | Constitution of Argentina | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_Constitution_1994_Constitution%20of%20Argentina.pdf) |
|  | 2003-09 | Reprint | Charter of the BCRA | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBLR_2003-09_Charter%20of%20the%20BCRA.pdf) |
|  | 2007-09 | Reprint | Charter of the BCRA | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBLR_2007-09_Charter%20of%20the%20BCRA.pdf) |
| ★ | 2012-03 | Reprint | Charter of the BCRA | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AR_CBLR_2012-03_Charter%20of%20the%20BCRA.pdf) |

<a id="aus"></a>
## Australia (AUS)

- **Central bank:** Reserve Bank of Australia (RBA)
- **Name in Excel / cbidata.org:** Australia
- **Language:** English
- **Group:** —
- **Consolidated statute (official):**
  - Reserve Bank Act 1959 (latest compilation) — <https://www.legislation.gov.au/C1959A00004/latest/text> — build check: 200
- **Notes:** Lead (unverified at build): a Reserve Bank amendment creating a separate Monetary Policy Board was legislated around late 2024 with the Board starting in 2025 — strong COLLECT candidate (I.7–I.14, II.1). Confirm the amending Act, its assent date and commencement on the legislation.gov.au compilation history.
- **cbidata.org entries:** 41

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1945-08 | Legislation | Commonwealth Bank Act 1945 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBL_1945-08_Commonwealth%20Bank%20Act%201945.pdf) |
|  | 1959-04 | Legislation | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBL_1959-04_Reserve%20Bank%20Act%201959.pdf) |
|  | 1965-12 | Amendment | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLA_1965-12_Reserve%20Bank%20Act%201959.pdf) |
|  | 1966-12 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1966-12_Reserve%20Bank%20Act%201959.pdf) |
|  | 1971-03 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1971-03_Reserve%20Bank%20Act%201959.pdf) |
|  | 1973-10 | Amendment | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLA_1973-10_Reserve%20Bank%20Act%201959.pdf) |
|  | 1973-12 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1973-12_Reserve%20Bank%20Act%201959.pdf) |
|  | 1984-06 | Amendment | Public service reform Act 1984 No 63 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLA_1984-06_Public%20service%20reform%20Act%201984%20No%2063.pdf) |
|  | 1986-12 | Amendment | Banking legislation amendment Act 1986 No 166 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLA_1986-12_Banking%20legislation%20amendment%20Act%201986%20No%20166.pdf) |
|  | 1992-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1992-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 1993-10 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1993-10_Reserve%20Bank%20Act%201959.pdf) |
|  | 1996-04 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1996-04_Reserve%20Bank%20Act%201959.pdf) |
|  | 1996-11 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1996-11_Reserve%20Bank%20Act%201959.pdf) |
|  | 1997-08 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1997-08_Reserve%20Bank%20Act%201959.pdf) |
|  | 1997-10 | Amendment | Audit Amendment Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLA_1997-10_Audit%20Amendment%20Act%201997.pdf) |
|  | 1997-12 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1997-12_Reserve%20Bank%20Act%201959.pdf) |
|  | 1998-03 | Amendment | Financial Sector Reform Bill 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLA_1998-03_Financial%20Sector%20Reform%20Bill%201998.pdf) |
|  | 1999-05 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1999-05_Reserve%20Bank%20Act%201959.pdf) |
|  | 1999-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_1999-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2000-03 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2000-03_Reserve%20Bank%20Act%201959.pdf) |
|  | 2000-04 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2000-04_Reserve%20Bank%20Act%201959.pdf) |
|  | 2001-01 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2001-01_Reserve%20Bank%20Act%201959.pdf) |
|  | 2001-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2001-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2002-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2002-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2002-07Bis | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2002-07Bis_Reserve%20Bank%20Act%201959.pdf) |
|  | 2003 | Constitution | Commonwealth of Australia Constitution Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_Constitution_2003_Commonwealth%20of%20Australia%20Constitution%20Act.pdf) |
|  | 2003-03 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2003-03_Reserve%20Bank%20Act%201959.pdf) |
|  | 2007-11 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2007-11_Reserve%20Bank%20Act%201959.pdf) |
|  | 2008-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2008-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2008-10 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2008-10_Reserve%20Bank%20Act%201959.pdf) |
|  | 2008-10Bis | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2008-10Bis_Reserve%20Bank%20Act%201959.pdf) |
|  | 2009-03 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2009-03_Reserve%20Bank%20Act%201959.pdf) |
|  | 2010-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2010-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2011-09 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2011-09_Reserve%20Bank%20Act%201959.pdf) |
|  | 2012-03 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2012-03_Reserve%20Bank%20Act%201959.pdf) |
|  | 2013-01 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2013-01_Reserve%20Bank%20Act%201959.pdf) |
|  | 2013-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2013-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2014-06 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2014-06_Reserve%20Bank%20Act%201959.pdf) |
|  | 2014-07 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2014-07_Reserve%20Bank%20Act%201959.pdf) |
|  | 2015-04 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2015-04_Reserve%20Bank%20Act%201959.pdf) |
| ★ | 2020-10 | Reprint | Reserve Bank Act 1959 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AU_CBLR_2020-10_Reserve%20Bank%20Act%201959.pdf) |

<a id="aut"></a>
## Austria (AUT)

- **Central bank:** Oesterreichische Nationalbank (OeNB)
- **Name in Excel / cbidata.org:** Austria
- **Language:** German
- **Group:** euro area
- **Consolidated statute (official):**
  - Nationalbankgesetz 1984 (geltende Fassung, RIS) — <https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000293> — build check: 503 at build (transient; retry in browser)
- **Notes:** National law coded, not ESCB Statute.
- **cbidata.org entries:** 24

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1955-09 | Legislation | National Bank Act 1955 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBL_1955-09_National%20Bank%20Act%201955.pdf) |
|  | 1967-06 | Amendment | National Bank Act 1955 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1967-06_National%20Bank%20Act%201955%20(GER).pdf) |
|  | 1969-07 | Amendment | National Bank Act 1955 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1969-07_National%20Bank%20Act%201955%20(GER).pdf) |
|  | 1972-06 | Amendment | National Bank Act 1955 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1972-06_National%20Bank%20Act%201955%20(GER).pdf) |
|  | 1974-08 | Amendment | National Bank Act 1955 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1974-08_National%20Bank%20Act%201955%20(GER).pdf) |
|  | 1981-02 | Amendment | National Bank Act 1955 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1981-02_National%20Bank%20Act%201955%20(GER).pdf) |
|  | 1984-01 | Legislation | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBL_1984-01_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1984-01 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1984-01_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1987-12 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1987-12_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1988-11 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1988-11_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1990-09 | Reprint | National Bank Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLR_1990-09_National%20Bank%20Act%201984.pdf) |
|  | 1991-04 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1991-04_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1991-12 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1991-12_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1991-12Bis | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1991-12Bis_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1993-07 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1993-07_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 1998-08 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_1998-08_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 2003 | Constitution | Federal Constitutional Law | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_Constitution_2003_Federal%20Constitutional%20Law.pdf) |
|  | 2008-01 | Reprint | National Bank Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLR_2008-01_National%20Bank%20Act%201984.pdf) |
|  | 2009-01 | Reprint | National Bank Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLR_2009-01_National%20Bank%20Act%201984.pdf) |
|  | 2011-08 | Reprint | National Bank Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLR_2011-08_National%20Bank%20Act%201984.pdf) |
|  | 2013-04 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_2013-04_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 2015-01 | Amendment | National Bank Act 1984 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLA_2015-01_National%20Bank%20Act%201984%20(GER).pdf) |
|  | 2015-12 | Reprint | National Bank Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLR_2015-12_National%20Bank%20Act%201984.pdf) |
| ★ | 2018-06 | Reprint | National Bank Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/AT_CBLR_2018-06_National%20Bank%20Act%201984.pdf) |

<a id="bra"></a>
## Brazil (BRA)

- **Central bank:** Banco Central do Brasil (BCB)
- **Name in Excel / cbidata.org:** Brazil
- **Language:** Portuguese
- **Group:** dual-law
- **Consolidated statute (official):**
  - Lei 4.595/1964 (compilada) — <https://www.planalto.gov.br/ccivil_03/leis/l4595.htm> — build check: 200
  - Lei Complementar 179/2021 (autonomia do BCB) — <https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp179.htm> — build check: 200
- **Notes:** Dual-law: LC 179/2021 (governance, mandates, objectives) + Lei 4.595/1964 (CMN, supervision, lending). Also Constitution art. 164 (prohibition of lending to Treasury) and Lei de Responsabilidade Fiscal (LC 101/2000) art. 39. PEC 65/2023 (financial autonomy) is a lead only until promulgated as a constitutional amendment.
- **cbidata.org entries:** 48

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1964-12 | Legislation | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBL_1964-12_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1965-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1965-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1965-11Bis | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1965-11Bis_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1966-06 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1966-06_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1966-10 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1966-10_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1967 | Constitution | Constitution of Brazil | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_Constitution_1967_Constitution%20of%20Brazil%20(POR).pdf) |
|  | 1967-01 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1967-01_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1967-02 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1967-02_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1967-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1967-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1969-05 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1969-05_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1970-02 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1970-02_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1971-10 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1971-10_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1974-03 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1974-03_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1974-05 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1974-05_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1976-12 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1976-12_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1977-10 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1977-10_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1978-10 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1978-10_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1982-09 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1982-09_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1983-12 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1983-12_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1985-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1985-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1986-02 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1986-02_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1986-03 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1986-03_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1986-06 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1986-06_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1986-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1986-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1987-02 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1987-02_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1987-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1987-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1988 | Constitution | Constitution of Brazil | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_Constitution_1988_Constitution%20of%20Brazil.pdf) |
|  | 1989-01 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1989-01_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1989-01 | Reprint | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLR_1989-01_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1991-12 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1991-12_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1992-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1992-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 1998-05 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_1998-05_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2001-01 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2001-01_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2001-01 | Reprint | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLR_2001-01_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2006 | Constitution | Constitution of Brazil | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_Constitution_2006_Constitution%20of%20Brazil.pdf) |
|  | 2009 | Constitution | Constitution of Brazil | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_Constitution_2009_Constitution%20of%20Brazil%20(POR).pdf) |
|  | 2009-04 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2009-04_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2009-04 | Reprint | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLR_2009-04_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2010 | Constitution | Constitution of Brazil | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_Constitution_2010_Constitution%20of%20Brazil.pdf) |
|  | 2017-06 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2017-06_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2017-06 | Reprint | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLR_2017-06_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2017-11 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2017-11_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2019-05 | Amendment | Lei 4595 de 1964 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2019-05_Lei%204595%20de%201964%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2019-05 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2019-05_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2021-02 | Amendment | Lei 4595 de 1964 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2021-02_Lei%204595%20de%201964%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2021-02 | Amendment | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLA_2021-02_Lei%204595%20de%201964%20(POR).pdf) |
|  | 2021-02 | Reprint | Lei 4595 de 1964 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLR_2021-02_Lei%204595%20de%201964%20(Google%20Translated%20to%20ENG).pdf) |
| ★ | 2021-02 | Reprint | Lei 4595 de 1964 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/BR_CBLR_2021-02_Lei%204595%20de%201964%20(POR).pdf) |

<a id="can"></a>
## Canada (CAN)

- **Central bank:** Bank of Canada
- **Name in Excel / cbidata.org:** Canada
- **Language:** English/French
- **Group:** —
- **Consolidated statute (official):**
  - Bank of Canada Act, R.S.C. 1985, c. B-2 — <https://laws-lois.justice.gc.ca/eng/acts/B-2/> — build check: 200
- **Notes:** Justice Laws site shows 'Amendments not in force' and point-in-time versions — use them for dating.
- **cbidata.org entries:** 23

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1954-07 | Legislation | Statutes of Canada | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBL_1954-07_Statutes%20of%20Canada.pdf) |
|  | 1970 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_1970_Bank%20of%20Canada%20Act.pdf) |
|  | 1985 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_1985_Bank%20of%20Canada%20Act.pdf) |
|  | 1999 | Constitution | Constitution of Canada | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_Constitution_1999_Constitution%20of%20Canada.pdf) |
|  | 2001-10 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2001-10_Bank%20of%20Canada%20Act.pdf) |
|  | 2003-01 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2003-01_Bank%20of%20Canada%20Act.pdf) |
|  | 2004-12 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2004-12_Bank%20of%20Canada%20Act.pdf) |
|  | 2005-04 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2005-04_Bank%20of%20Canada%20Act.pdf) |
|  | 2007-04 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2007-04_Bank%20of%20Canada%20Act.pdf) |
|  | 2008-08 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2008-08_Bank%20of%20Canada%20Act.pdf) |
|  | 2008-10 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2008-10_Bank%20of%20Canada%20Act.pdf) |
|  | 2010-12 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2010-12_Bank%20of%20Canada%20Act.pdf) |
|  | 2012-05 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2012-05_Bank%20of%20Canada%20Act.pdf) |
|  | 2012-12 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2012-12_Bank%20of%20Canada%20Act.pdf) |
|  | 2014-04 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2014-04_Bank%20of%20Canada%20Act.pdf) |
|  | 2014-06 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2014-06_Bank%20of%20Canada%20Act.pdf) |
|  | 2014-12 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2014-12_Bank%20of%20Canada%20Act.pdf) |
|  | 2017-08 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2017-08_Bank%20of%20Canada%20Act.pdf) |
|  | 2017-12 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2017-12_Bank%20of%20Canada%20Act.pdf) |
|  | 2020-01 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2020-01_Bank%20of%20Canada%20Act.pdf) |
|  | 2020-05 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2020-05_Bank%20of%20Canada%20Act.pdf) |
|  | 2021-06 | Amendment | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLA_2021-06_Bank%20of%20Canada%20Act.pdf) |
| ★ | 2023-06 | Reprint | Bank of Canada Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CA_CBLR_2023-06_Bank%20of%20Canada%20Act.pdf) |

<a id="chl"></a>
## Chile (CHL)

- **Central bank:** Banco Central de Chile
- **Name in Excel / cbidata.org:** Chile
- **Language:** Spanish
- **Group:** dual-law
- **Consolidated statute (official):**
  - Ley 18.840 Orgánica Constitucional del Banco Central (LeyChile) — <https://www.bcn.cl/leychile/navegar?idNorma=30216> — build check: 200
- **Notes:** Organic constitutional law; Constitution arts. 108–109 also relevant. LeyChile shows version history ('Versiones').
- **cbidata.org entries:** 36

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1925-08 | Legislation | Organic Law of the Central Bank of Chile 1925 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBL_1925-08_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201925%20(SPA).pdf) |
|  | 1953-06 | Legislation | Organic Law of the Central Bank of Chile 1953 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBL_1953-06_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201953%20(SPA).pdf) |
|  | 1960-04 | Legislation | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBL_1960-04_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1960-10 | Amendment | Organic Law of the Central Bank of Chile 1960 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1960-10_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960.pdf) |
|  | 1965-07 | Amendment | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1965-07_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1966-02 | Amendment | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1966-02_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1966-04 | Amendment | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1966-04_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1967-04 | Amendment | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1967-04_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1971-11 | Amendment | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1971-11_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1973-12 | Amendment | Organic Law of the Central Bank of Chile 1960 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1973-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201960%20(SPA).pdf) |
|  | 1975-06 | Legislation | Organic Law of the Central Bank of Chile 1975 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBL_1975-06_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201975%20(SPA).pdf) |
|  | 1979-12 | Amendment | Organic Law of the Central Bank of Chile 1975 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1979-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201975%20(SPA).pdf) |
|  | 1980 | Constitution | Constitution of the Republic of Chile | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_Constitution_1980_Constitution%20of%20the%20Republic%20of%20Chile.pdf) |
|  | 1989-10 | Legislation | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBL_1989-10_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 1990-01 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1990-01_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 1990-03 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1990-03_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 1991-02 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1991-02_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 1999-12 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_1999-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 1999-12 | Reprint | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_1999-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2000-12 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2000-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2001-08 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2001-08_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2002-05 | Amendment | Organic Law of the Central Bank of Chile 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2002-05_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989.pdf) |
|  | 2003-12 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2003-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2005-02 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2005-02_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2006-01 | Reprint | Organic Law of the Central Bank of Chile 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2006-01_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989.pdf) |
|  | 2006-01 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2006-01_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2008-08 | Amendment | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLA_2008-08_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2008-08 | Reprint | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2008-08_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2008-08 | Reprint | Organic Law of the Central Bank of Chile, 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2008-08_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile,%201989%20(SPA).pdf) |
|  | 2009 | Constitution | Constitution of the Republic of Chile | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_Constitution_2009_Constitution%20of%20the%20Republic%20of%20Chile%20(SPA).pdf) |
|  | 2011 | Constitution | Constitution of the Republic of Chile | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_Constitution_2011_Constitution%20of%20the%20Republic%20of%20Chile%20(SPA).pdf) |
|  | 2014-11 | Reprint | Organic Law of the Central Bank of Chile 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2014-11_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989.pdf) |
|  | 2016-10 | Reprint | Organic Law of the Central Bank of Chile 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2016-10_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989.pdf) |
|  | 2020-09 | Reprint | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2020-09_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
|  | 2023-02 | Reprint | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2023-02_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |
| ★ | 2023-12 | Reprint | Organic Law of the Central Bank of Chile 1989 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CL_CBLR_2023-12_Organic%20Law%20of%20the%20Central%20Bank%20of%20Chile%201989%20(SPA).pdf) |

<a id="chn"></a>
## China (CHN)

- **Central bank:** People's Bank of China (PBC)
- **Name in Excel / cbidata.org:** China
- **Language:** Chinese/English
- **Group:** —
- **Consolidated statute (official):**
  - Law of the PRC on the People's Bank of China (NPC English text) — <http://www.npc.gov.cn/zgrdw/englishnpc/Law/2007-12/12/content_1383712.htm> — build check: 200
  - PBC English laws page — <http://www.pbc.gov.cn/english/130733/2941519/index.html> — build check: 302 (redirect; open in browser)
- **Notes:** A draft revision of the PBC Law was published for comment in 2020 and is a COLLECT lead; confirm whether the NPC Standing Committee adopted it in 2024/2025.
- **cbidata.org entries:** 4

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1995-03 | Legislation | Law on The People’s Bank of China 1995 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CN_CBL_1995-03_Law%20on%20The%20People’s%20Bank%20of%20China%201995.pdf) |
|  | 2003-12 | Reprint | Law on The People’s Bank of China 1995 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CN_CBLR_2003-12_Law%20on%20The%20People’s%20Bank%20of%20China%201995.pdf) |
|  | 2004 | Constitution | Constitution law of People's Republic of China | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CN_Constitution_2004_Constitution%20law%20of%20People's%20Republic%20of%20China.pdf) |
| ★ | 2015-08 | Reprint | Law on The People’s Bank of China 1995 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CN_CBLR_2015-08_Law%20on%20The%20People’s%20Bank%20of%20China%201995.pdf) |

<a id="cyp"></a>
## Cyprus (CYP)

- **Central bank:** Central Bank of Cyprus
- **Name in Excel / cbidata.org:** Cyprus
- **Language:** Greek/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Central Bank of Cyprus Law of 2002 (N.138(I)/2002), CyLaw consolidated — <http://www.cylaw.org/nomoi/enop/non-ind/2002_1_138/full.html> — build check: 200
  - CBC legal framework page — <https://www.centralbank.cy/en/the-bank/legal-framework> — build check: 200
- **Notes:** Supervision moved partly to SSM; national law coded.
- **cbidata.org entries:** 24

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1960 | Constitution | The Constitution of the Republic of Cyprus | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_Constitution_1960_The%20Constitution%20of%20the%20Republic%20of%20Cyprus.pdf) |
|  | 1963-06 | Legislation | The CBCY Law 1963 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBL_1963-06_The%20CBCY%20Law%201963.pdf) |
|  | 1979-01 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1979-01_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1990-03 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1990-03_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1991-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1991-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1992-07 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1992-07_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1993-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1993-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1994-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1994-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1995-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1995-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1996-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1996-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1997-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1997-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1998-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1998-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1999-07 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1999-07_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1999-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_1999-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2000-07 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2000-07_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2000-12 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2000-12_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2001-11 | Amendment | The CBCY Law 1963 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2001-11_The%20CBCY%20Law%201963%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2002-07 | Legislation | The CBCY Law 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBL_2002-07_The%20CBCY%20Law%202002.pdf) |
|  | 2003-10 | Amendment | The CBCY Law 2002 | Greek | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2003-10_The%20CBCY%20Law%202002%20(GRE).pdf) |
|  | 2007-03 | Reprint | The CBCY Law 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLR_2007-03_The%20CBCY%20Law%202002.pdf) |
|  | 2007-03 | Amendment | The CBCY Law 2002 | Greek | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2007-03_The%20CBCY%20Law%202002%20(GRE).pdf) |
|  | 2013-07 | Amendment | The CBCY Law 2002 | Greek | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2013-07_The%20CBCY%20Law%202002%20(GRE).pdf) |
|  | 2013-09 | Amendment | The CBCY Law 2002 | Greek | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLA_2013-09_The%20CBCY%20Law%202002%20(GRE).pdf) |
| ★ | 2017-12 | Reprint | The CBCY Law 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CY_CBLR_2017-12_The%20CBCY%20Law%202002.pdf) |

<a id="dnk"></a>
## Denmark (DNK)

- **Central bank:** Danmarks Nationalbank
- **Name in Excel / cbidata.org:** Denmark
- **Language:** Danish
- **Group:** EU non-euro
- **Consolidated statute (official):**
  - Lov om Danmarks Nationalbank (LOV nr 116 af 07/04/1936), Retsinformation — <https://www.retsinformation.dk/eli/lta/1936/116> — build check: 200
- **Notes:** Very short 1936 act; many questions answered by silence → test the 'silence' hypothesis here. EU non-euro: check ECB Opinions.
- **cbidata.org entries:** 11

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1936-07 | Legislation | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBL_1936-07_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
|  | 1938-04 | Amendment | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLA_1938-04_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
|  | 1942-03 | Reprint | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLR_1942-03_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
|  | 1953 | Constitution | The Constitution of Denmark | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_Constitution_1953_The%20Constitution%20of%20Denmark.pdf) |
|  | 1966-07 | Reprint | The National Bank of Denmark Act & NBD By Law | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLR_1966-07_The%20National%20Bank%20of%20Denmark%20Act%20&%20NBD%20By%20Law.pdf) |
|  | 1967-03 | Amendment | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLA_1967-03_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
|  | 1967-03 | Reprint | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLR_1967-03_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
|  | 1969-04 | Reprint | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLR_1969-04_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
|  | 2009 | Constitution | The Constitution of Denmark | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_Constitution_2009_The%20Constitution%20of%20Denmark.pdf) |
|  | 2010-06 | Reprint | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLR_2010-06_The%20National%20Bank%20of%20Denmark%20Act.pdf) |
| ★ | 2021-06 | Reprint | The National Bank of Denmark Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DK_CBLR_2021-06_The%20National%20Bank%20of%20Denmark%20Act.pdf) |

<a id="est"></a>
## Estonia (EST)

- **Central bank:** Eesti Pank
- **Name in Excel / cbidata.org:** Estonia
- **Language:** Estonian/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Eesti Pank Act (Riigi Teataja, English consolidated) — <https://www.riigiteataja.ee/en/eli/ee/Riigikogu/act/510122013003/consolide> — build check: 403 to scripts (bot filter; opens in browser)
- **Notes:** Author also lists the Statute of Eesti Pank 2007. Riigi Teataja id may change with each consolidation — search 'Eesti Panga seadus' if link is stale.
- **cbidata.org entries:** 22

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1993-05 | Legislation | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBL_1993-05_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 1994-05 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_1994-05_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 1998-06 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_1998-06_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 1999-01 | Reprint | Eesti Pank Act 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLR_1999-01_Eesti%20Pank%20Act%201993.pdf) |
|  | 1999-01 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_1999-01_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2001-06 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2001-06_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2001-06Bis | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2001-06Bis_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2002-06 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2002-06_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2003-01 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2003-01_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2003-01Bis | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2003-01Bis_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2006-07 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2006-07_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2007 | Constitution | The Constitution of the Republic of Estonia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_Constitution_2007_The%20Constitution%20of%20the%20Republic%20of%20Estonia.pdf) |
|  | 2007-01 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2007-01_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2008-04 | Reprint | Eesti Pank Act 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLR_2008-04_Eesti%20Pank%20Act%201993.pdf) |
|  | 2008-04 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2008-04_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2010-03 | Amendment | Eesti Pank Act 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2010-03_Eesti%20Pank%20Act%201993.pdf) |
|  | 2010-04 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2010-04_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2010-10 | Reprint | Eesti Pank Act 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLR_2010-10_Eesti%20Pank%20Act%201993.pdf) |
|  | 2010-10 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2010-10_Eesti%20Pank%20Act%201993%20(EST).pdf) |
|  | 2011-12 | Reprint | Eesti Pank Act 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLR_2011-12_Eesti%20Pank%20Act%201993.pdf) |
|  | 2011-12 | Amendment | Eesti Pank Act 1993 | Estonian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBLA_2011-12_Eesti%20Pank%20Act%201993%20(EST).pdf) |
| ★ | 2015-04 | Reprint | Statute of Eesti Pank 2007 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/EE_CBSR_2015-04_Statute%20of%20Eesti%20Pank%202007.pdf) |

<a id="fin"></a>
## Finland (FIN)

- **Central bank:** Suomen Pankki (Bank of Finland)
- **Name in Excel / cbidata.org:** Finland
- **Language:** Finnish/Swedish/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Laki Suomen Pankista 214/1998 (ajantasainen, Finlex) — <https://www.finlex.fi/fi/laki/ajantasa/1998/19980214> — build check: 200
- **Notes:** Supervision through FIN-FSA (housed in the Bank of Finland) — II.3 is a known ambiguity (dual-law: Laki Finanssivalvonnasta 878/2008).
- **cbidata.org entries:** 49

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1925-12 | Legislation | BoFi Act 1925 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBL_1925-12_BoFi%20Act%201925.pdf) |
|  | 1929-06 | Amendment | Act 227-1929 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1929-06_Act%20227-1929%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1931-10 | Amendment | Act 288-1931 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1931-10_Act%20288-1931%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1938 | Amendment | Act 440-1938 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1938_Act%20440-1938%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1938-11 | Amendment | Act 349-1938 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1938-11_Act%20349-1938%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1939-12 | Amendment | Act 490-1939 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1939-12_Act%20490-1939%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1943-03 | Amendment | Act 205-1943 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1943-03_Act%20205-1943%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1943-12 | Amendment | Act 976-1943 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1943-12_Act%20976-1943%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1947-06 | Amendment | Act 549-1947 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1947-06_Act%20549-1947%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1948-06 | Amendment | Act 443-1948 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1948-06_Act%20443-1948%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1950-04 | Amendment | Act 189-1950 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1950-04_Act%20189-1950%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1951-01 | Amendment | Act 11-1951 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1951-01_Act%2011-1951%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1952-03 | Amendment | Act 142-1952 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1952-03_Act%20142-1952%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1953-06 | Amendment | Act 282-1953 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1953-06_Act%20282-1953%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1955-11 | Amendment | Act 453-1955 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1955-11_Act%20453-1955%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1955-12 | Amendment | Act 521-1955 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1955-12_Act%20521-1955%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1962-12 | Amendment | Act 678-1962 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1962-12_Act%20678-1962%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1965-12 | Amendment | Act 744-1965 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1965-12_Act%20744-1965%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1966-03 | Amendment | Act 174-1966 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1966-03_Act%20174-1966%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1966-05 | Amendment | Act 294-1966 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1966-05_Act%20294-1966%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1966-07 | Reprint | BoFi Act 1925 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLR_1966-07_BoFi%20Act%201925.pdf) |
|  | 1966-11 | Amendment | Act 560-1966 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1966-11_Act%20560-1966%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1968-06 | Amendment | Act 348-1968 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1968-06_Act%20348-1968%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1968-12 | Amendment | Act 790-1968 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1968-12_Act%20790-1968%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1970-12 | Amendment | Act 773-1970 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1970-12_Act%20773-1970%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1971-12 | Amendment | Act 863-1971 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1971-12_Act%20863-1971%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1973-05 | Amendment | Act 380-1973 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1973-05_Act%20380-1973%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1973-11 | Amendment | Act 863-1973 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1973-11_Act%20863-1973%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1974-12 | Amendment | Act 1000-1974 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1974-12_Act%201000-1974%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1976-01 | Amendment | Act 18-1976 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1976-01_Act%2018-1976%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1976-12 | Amendment | Act 1014-1976 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1976-12_Act%201014-1976%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1981-11 | Amendment | Act 768-1981 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1981-11_Act%20768-1981%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1982-10 | Amendment | Act 771-1982 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1982-10_Act%20771-1982%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1984-12 | Amendment | Act 890-1984 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1984-12_Act%20890-1984%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1986-02 | Amendment | Act 434-1986 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1986-02_Act%20434-1986%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1986-05 | Amendment | Act 360-1986 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1986-05_Act%20360-1986%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1986-12 | Reprint | BoFi Act 1925 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLR_1986-12_BoFi%20Act%201925.pdf) |
|  | 1986-12 | Amendment | Act 1060-1986 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1986-12_Act%201060-1986%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1993-04 | Amendment | Act 359-1993 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1993-04_Act%20359-1993%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1993-06 | Reprint | BoFi Act 1925 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLR_1993-06_BoFi%20Act%201925.pdf) |
|  | 1993-06 | Amendment | Act 504-1993 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1993-06_Act%20504-1993%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1993-06 | Amendment | Act 583-1993 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1993-06_Act%20583-1993%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1994-12 | Amendment | Act 1192-1994 (Google Translation to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLA_1994-12_Act%201192-1994%20(Google%20Translation%20to%20ENG).pdf) |
|  | 1998-03 | Legislation | BoFi Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBL_1998-03_BoFi%20Act%201998.pdf) |
|  | 1998-03Bis | Legislation | BoFi Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBL_1998-03Bis_BoFi%20Act%201998.pdf) |
|  | 2007 | Constitution | The Constitution of Finland | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_Constitution_2007_The%20Constitution%20of%20Finland.pdf) |
|  | 2011 | Constitution | The Constitution of Finland | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_Constitution_2011_The%20Constitution%20of%20Finland.pdf) |
|  | 2011-12 | Reprint | BoFi Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLR_2011-12_BoFi%20Act%201998.pdf) |
| ★ | 2016-12 | Reprint | BoFi Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FI_CBLR_2016-12_BoFi%20Act%201998.pdf) |

<a id="fra"></a>
## France (FRA)

- **Central bank:** Banque de France
- **Name in Excel / cbidata.org:** France
- **Language:** French
- **Group:** euro area
- **Consolidated statute (official):**
  - Code monétaire et financier, Livre I, Titre IV (arts. L141-1 ss.), Légifrance — <https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072026/LEGISCTA000006154627/> — build check: 403 to scripts (opens in browser)
- **Notes:** Statute lives in the Code monétaire et financier; ACPR (supervision) is attached to the Banque de France (II.3).
- **cbidata.org entries:** 8

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1800-2005 | Legislation | Statuts Lois 1800-2005 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBL_1800-2005_Statuts%20Lois%201800-2005%20(FRA).pdf) |
|  | 1808-2003 | Legislation | Lois Comptoirs 1808-2003 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBL_1808-2003_Lois%20Comptoirs%201808-2003%20(FRA).pdf) |
|  | 1936-12 | Legislation | Statute of Banque de France 1936 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBL_1936-12_Statute%20of%20Banque%20de%20France%201936%20(FRA).pdf) |
|  | 1965-09 | Reprint | Statute of Banque de France | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBLR_1965-09_Statute%20of%20Banque%20de%20France.pdf) |
|  | 1973-01 | Legislation | Statute of Banque de France 1973 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBL_1973-01_Statute%20of%20Banque%20de%20France%201973%20(FRA).pdf) |
|  | 1993-08 | Legislation | Statute of Banque de France 1993 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBL_1993-08_Statute%20of%20Banque%20de%20France%201993%20(FRA).pdf) |
|  | 2008 | Constitution | Constitution of France | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_Constitution_2008_Constitution%20of%20France.pdf) |
| ★ | 2015-06 | Reprint | Statute of Banque de France | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/FR_CBSR_2015-06_Statute%20of%20Banque%20de%20France%20(FRA).pdf) |

<a id="deu"></a>
## Germany (DEU)

- **Central bank:** Deutsche Bundesbank
- **Name in Excel / cbidata.org:** Germany
- **Language:** German
- **Group:** euro area
- **Consolidated statute (official):**
  - Gesetz über die Deutsche Bundesbank (BBankG), gesetze-im-internet — <https://www.gesetze-im-internet.de/bbankg/> — build check: 200
- **Notes:** Author codes national BBankG (2023 index 0.912). Supervision shared with BaFin (KWG §7) — II.3.
- **cbidata.org entries:** 16

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1948-02 | Legislation | New Central Bank for United States and British zones of Germany | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBL_1948-02_New%20Central%20Bank%20for%20United%20States%20and%20British%20zones%20of%20Germany.pdf) |
|  | 1948-03 | Legislation | Federal Reserve Bulletin (Washington) March 1948 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBL_1948-03_Federal%20Reserve%20Bulletin%20(Washington)%20March%201948.pdf) |
|  | 1949 | Constitution | Constitution of Germany | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_Constitution_1949_Constitution%20of%20Germany.pdf) |
|  | 1957 | Legislation | Gesetz über die Deutsche Bundesbank Vom 26 Juli 1957 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBL_1957_Gesetz%20über%20die%20Deutsche%20Bundesbank%20Vom%2026%20Juli%201957%20(GER).pdf) |
|  | 1966-07 | Reprint | Law Concerning the Deutsche Bundesbank 1957 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLR_1966-07_Law%20Concerning%20the%20Deutsche%20Bundesbank%201957.pdf) |
|  | 1968 | Constitution | Constitution of Germany | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_Constitution_1968_Constitution%20of%20Germany.pdf) |
|  | 1986 | Reprint | Federal Bank Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLR_1986_Federal%20Bank%20Act.pdf) |
|  | 1990 | Constitution | Constitution of Germany | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_Constitution_1990_Constitution%20of%20Germany.pdf) |
|  | 1990-06 | Amendment | Artikel 3 des Gesetzes vom 25 Juni 1990 (BGBI 1990 ll S 518) | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLA_1990-06_Artikel%203%20des%20Gesetzes%20vom%2025%20Juni%201990%20(BGBI%201990%20ll%20S%20518)%20(GER).pdf) |
|  | 1992-01 | Reprint | Neufassung des Gesetzes über die Deutsche Bundesbank | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLR_1992-01_Neufassung%20des%20Gesetzes%20über%20die%20Deutsche%20Bundesbank%20(GER).pdf) |
|  | 1994-07 | Amendment | Änderung von Vorschriften über die Deutsche Bundesbank Vom 8 Juli 1994 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLA_1994-07_Änderung%20von%20Vorschriften%20über%20die%20Deutsche%20Bundesbank%20Vom%208%20Juli%201994%20(GER).pdf) |
|  | 1994-07 | Amendment | Änderung von Vorschriften über die Deutsche Bundesbank Vom 8 Juli 1994 (Google translate to ENG) | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLA_1994-07_Änderung%20von%20Vorschriften%20über%20die%20Deutsche%20Bundesbank%20Vom%208%20Juli%201994%20(Google%20translate%20to%20ENG).pdf) |
|  | 1997-12 | Amendment | Änderung des Gesetzes über die Deutsche Bundesbank 22 Dez 1997 | German | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLA_1997-12_Änderung%20des%20Gesetzes%20über%20die%20Deutsche%20Bundesbank%2022%20Dez%201997%20(GER).pdf) |
|  | 2002-03 | Reprint | Act concerning the Deutsche Bundesbank | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLR_2002-03_Act%20concerning%20the%20Deutsche%20Bundesbank.pdf) |
|  | 2010 | Constitution | Constitution of Germany | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_Constitution_2010_Constitution%20of%20Germany.pdf) |
| ★ | 2013-07 | Reprint | Bundesbank Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/DE_CBLR_2013-07_Bundesbank%20Act.pdf) |

<a id="grc"></a>
## Greece (GRC)

- **Central bank:** Bank of Greece
- **Name in Excel / cbidata.org:** Greece
- **Language:** Greek/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Statute of the Bank of Greece (BoG site) — <https://www.bankofgreece.gr/en/the-bank/legal-framework> — build check: 403 to scripts (opens in browser)
- **Notes:** Statute amended by Law 4892/2022 and others — check the BoG 'Statute' consolidated edition number.
- **cbidata.org entries:** 11

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1966-03 | Reprint | Bank of Greece Statute 1927 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLR_1966-03_Bank%20of%20Greece%20Statute%201927.pdf) |
|  | 1966-03 | Reprint | Bank of Greece Statute 1927 (5th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLR_1966-03_Bank%20of%20Greece%20Statute%201927%20(5th%20Ed).pdf) |
|  | 1973-12 | Amendment | Bank of Greece Statute 1927 (5th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLA_1973-12_Bank%20of%20Greece%20Statute%201927%20(5th%20Ed).pdf) |
|  | 1975-01 | Reprint | Bank of Greece Statute 1927 (6th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLR_1975-01_Bank%20of%20Greece%20Statute%201927%20(6th%20Ed).pdf) |
|  | 2000-06 | Reprint | Bank of Greece Statute 1927 (9th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLR_2000-06_Bank%20of%20Greece%20Statute%201927%20(9th%20Ed).pdf) |
|  | 2001 | Constitution | Constitution of Greece | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_Constitution_2001_Constitution%20of%20Greece.pdf) |
|  | 2005-07 | Amendment | Bank of Greece Statute (9th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLA_2005-07_Bank%20of%20Greece%20Statute%20(9th%20Ed).pdf) |
|  | 2008 | Constitution | Constitution of Greece | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_Constitution_2008_Constitution%20of%20Greece.pdf) |
|  | 2009-05 | Amendment | Bank of Greece Statute (9th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLA_2009-05_Bank%20of%20Greece%20Statute%20(9th%20Ed).pdf) |
|  | 2011-10 | Amendment | Bank of Greece Statute (9th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLA_2011-10_Bank%20of%20Greece%20Statute%20(9th%20Ed).pdf) |
| ★ | 2013-07 | Amendment | Bank of Greece Statute (9th Ed) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GR_CBLA_2013-07_Bank%20of%20Greece%20Statute%20(9th%20Ed).pdf) |

<a id="hun"></a>
## Hungary (HUN)

- **Central bank:** Magyar Nemzeti Bank (MNB)
- **Name in Excel / cbidata.org:** Hungary
- **Language:** Hungarian/English
- **Group:** EU non-euro
- **Consolidated statute (official):**
  - 2013. évi CXXXIX. törvény a Magyar Nemzeti Bankról (Jogtár, hatályos) — <https://net.jogtar.hu/jogszabaly?docid=a1300139.tv> — build check: 200
- **Notes:** MNB Act amended almost every year; author lists a 2024-01 reprint (post-2023 entry). COLLECT lead: 2024–2025 amendments (ECB Opinions CON/2024/… on MNB). Supervision integrated in MNB since 2013.
- **cbidata.org entries:** 63

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1949 | Constitution | Constitution of Hungary | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_Constitution_1949_Constitution%20of%20Hungary.pdf) |
|  | 1991-12 | Legislation | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBL_1991-12_Act%20on%20the%20MNB%201991.pdf) |
|  | 1992-12 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_1992-12_Act%20on%20the%20MNB%201991.pdf) |
|  | 1994-01 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_1994-01_Act%20on%20the%20MNB%201991.pdf) |
|  | 1994-12 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_1994-12_Act%20on%20the%20MNB%201991.pdf) |
|  | 1998-11 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_1998-11_Act%20on%20the%20MNB%201991.pdf) |
|  | 1999-01 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_1999-01_Act%20on%20the%20MNB%201991.pdf) |
|  | 1999-12 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_1999-12_Act%20on%20the%20MNB%201991.pdf) |
|  | 2000-01 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2000-01_Act%20on%20the%20MNB%201991.pdf) |
|  | 2001-01 | Reprint | Act on the MNB 1991 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2001-01_Act%20on%20the%20MNB%201991.pdf) |
|  | 2001-07 | Legislation | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBL_2001-07_Act%20on%20the%20MNB%202001.pdf) |
|  | 2001-12 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2001-12_Act%20on%20the%20MNB%202001.pdf) |
|  | 2002-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2002-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2002-07 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2002-07_Act%20on%20the%20MNB%202001.pdf) |
|  | 2003-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2003-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2003-12 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2003-12_Act%20on%20the%20MNB%202001.pdf) |
|  | 2004-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2004-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2004-05 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2004-05_Act%20on%20the%20MNB%202001.pdf) |
|  | 2004-06 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2004-06_Act%20on%20the%20MNB%202001.pdf) |
|  | 2004-12 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2004-12_Act%20on%20the%20MNB%202001.pdf) |
|  | 2006-07 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2006-07_Act%20on%20the%20MNB%202001.pdf) |
|  | 2006-07 | Statute | Statutes of the MNB | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBS_2006-07_Statutes%20of%20the%20MNB.pdf) |
|  | 2007-04 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2007-04_Act%20on%20the%20MNB%202001.pdf) |
|  | 2007-07 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2007-07_Act%20on%20the%20MNB%202001.pdf) |
|  | 2007-07 | Statute | Statutes of the MNB | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBS_2007-07_Statutes%20of%20the%20MNB.pdf) |
|  | 2007-07Bis | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2007-07Bis_Act%20on%20the%20MNB%202001.pdf) |
|  | 2008-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2008-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2009-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2009-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2009-10 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2009-10_Act%20on%20the%20MNB%202001.pdf) |
|  | 2009-11 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2009-11_Act%20on%20the%20MNB%202001.pdf) |
|  | 2010 | Constitution | Constitution of Hungary | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_Constitution_2010_Constitution%20of%20Hungary.pdf) |
|  | 2010-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2010-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2010-03 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2010-03_Act%20on%20the%20MNB%202001.pdf) |
|  | 2010-04 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2010-04_Act%20on%20the%20MNB%202001.pdf) |
|  | 2010-08 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2010-08_Act%20on%20the%20MNB%202001.pdf) |
|  | 2011 | Constitution | Constitution of Hungary | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_Constitution_2011_Constitution%20of%20Hungary.pdf) |
|  | 2011-01 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2011-01_Act%20on%20the%20MNB%202001.pdf) |
|  | 2011-02 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2011-02_Act%20on%20the%20MNB%202001.pdf) |
|  | 2011-07 | Reprint | Act on the MNB 2001 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2011-07_Act%20on%20the%20MNB%202001.pdf) |
|  | 2012-01 | Legislation | Act on the MNB 2011 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBL_2012-01_Act%20on%20the%20MNB%202011.pdf) |
|  | 2012-07 | Reprint | Act on the MNB 2011 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2012-07_Act%20on%20the%20MNB%202011.pdf) |
|  | 2013-01 | Reprint | Act on the MNB 2011 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2013-01_Act%20on%20the%20MNB%202011.pdf) |
|  | 2013-03 | Statute | Statutes of the MNB | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBS_2013-03_Statutes%20of%20the%20MNB.pdf) |
|  | 2013-06 | Reprint | Act on the MNB 2011 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2013-06_Act%20on%20the%20MNB%202011.pdf) |
|  | 2013-10 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2013-10_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-01 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-01_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-02 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-02_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-03 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-03_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-03Bis | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-03Bis_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-03Ter | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-03Ter_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-07 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-07_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-07Bis | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-07Bis_Act%20on%20the%20MNB%202013.pdf) |
|  | 2014-09 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2014-09_Act%20on%20the%20MNB%202013.pdf) |
|  | 2017-01 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2017-01_Act%20on%20the%20MNB%202013.pdf) |
|  | 2017-06 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2017-06_Act%20on%20the%20MNB%202013.pdf) |
|  | 2018-02 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2018-02_Act%20on%20the%20MNB%202013.pdf) |
|  | 2019-04 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2019-04_Act%20on%20the%20MNB%202013.pdf) |
|  | 2021-11 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2021-11_Act%20on%20the%20MNB%202013.pdf) |
|  | 2022-08 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2022-08_Act%20on%20the%20MNB%202013.pdf) |
|  | 2023-01 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2023-01_Act%20on%20the%20MNB%202013.pdf) |
|  | 2023-03 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2023-03_Act%20on%20the%20MNB%202013.pdf) |
| ★ | 2023-07 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2023-07_Act%20on%20the%20MNB%202013.pdf) |
| ⚑ | 2024-01 | Reprint | Act on the MNB 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/HU_CBLR_2024-01_Act%20on%20the%20MNB%202013.pdf) |

<a id="ind"></a>
## India (IND)

- **Central bank:** Reserve Bank of India (RBI)
- **Name in Excel / cbidata.org:** India
- **Language:** English
- **Group:** dual-law
- **Consolidated statute (official):**
  - Reserve Bank of India Act, 1934 (RBI publication) — <https://rbi.org.in/Scripts/OccasionalPublications.aspx?head=Reserve%20Bank%20of%20India%20Act> — build check: 200
  - India Code — RBI Act 1934 — <https://www.indiacode.nic.in/handle/123456789/2398> — build check: timeout at build (retry in browser)
- **Notes:** Banking Regulation Act 1949 for supervision (II.3). MPC created by Finance Act 2016 amending RBI Act ch. IIIF.
- **cbidata.org entries:** 65

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1934-03 | Legislation | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBL_1934-03_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 1937-04 | Amendment | The Repealing and Amending Act 1937 (20 of 1937) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1937-04_The%20Repealing%20and%20Amending%20Act%201937%20(20%20of%201937).pdf) |
|  | 1940 | Amendment | The Reserve Bank of India (Amendments) Act 1940 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1940_The%20Reserve%20Bank%20of%20India%20(Amendments)%20Act%201940.pdf) |
|  | 1946-11 | Amendment | The Reserve Bank of India (Amendment) Act 1946 (23 of 1946) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1946-11_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201946%20(23%20of%201946).pdf) |
|  | 1947 | Amendment | The Reserve Bank of India (Amendments) Act 1947 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1947_The%20Reserve%20Bank%20of%20India%20(Amendments)%20Act%201947.pdf) |
|  | 1948 | Amendment | The Reserve Bank (Transfer to Public Ownership) Act 1948 (62 of 1948) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1948_The%20Reserve%20Bank%20(Transfer%20to%20Public%20Ownership)%20Act%201948%20(62%20of%201948).pdf) |
|  | 1949 | Amendment | The Reserve Bank of India (Amendment) Act 1949 (44 of 1949) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1949_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201949%20(44%20of%201949).pdf) |
|  | 1951-05 | Amendment | The Reserve Bank of India (Amendment) Act 1951 (32 of 1951) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1951-05_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201951%20(32%20of%201951).pdf) |
|  | 1953-12 | Amendment | The Reserve Bank of India (Amendment and Miscellaneous provisions) Act 1953 (54 of 1953) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1953-12_The%20Reserve%20Bank%20of%20India%20(Amendment%20and%20Miscellaneous%20provisions)%20Act%201953%20(54%20of%201953).pdf) |
|  | 1955-05 | Amendment | The Reserve Bank of India (Amendment) Act 1955 (24 of 1955) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1955-05_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201955%20(24%20of%201955).pdf) |
|  | 1956-06 | Amendment | The Agricultural Produce (Development and Warehousing) Corporations Act 1956 (28 of 1956) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1956-06_The%20Agricultural%20Produce%20(Development%20and%20Warehousing)%20Corporations%20Act%201956%20(28%20of%201956).pdf) |
|  | 1956-09 | Amendment | The Reserve Bank of India (Amendment) Act 1956 (38 of 1956) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1956-09_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201956%20(38%20of%201956).pdf) |
|  | 1957-06 | Amendment | The Reserve Bank of India (Amendment) Act 1957 (19 of 1957) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1957-06_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201957%20(19%20of%201957).pdf) |
|  | 1957-06 | Amendment | The Reserve Bank of India (Second Amendment) Act 1957 (19 of 1957) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1957-06_The%20Reserve%20Bank%20of%20India%20(Second%20Amendment)%20Act%201957%20(19%20of%201957).pdf) |
|  | 1957-12 | Amendment | The Reserve Bank of India (Second Amendment) Act 1957 (48 of 1957) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1957-12_The%20Reserve%20Bank%20of%20India%20(Second%20Amendment)%20Act%201957%20(48%20of%201957).pdf) |
|  | 1959-05 | Amendment | The Reserve Bank of India (Amendment) Act 1959 (14 of 1959) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1959-05_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201959%20(14%20of%201959).pdf) |
|  | 1960-04 | Legislation | Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBL_1960-04_Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 1960-04 | Amendment | The Reserve Bank of India (Amendment) Act 1960 (14 of 1960) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1960-04_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201960%20(14%20of%201960).pdf) |
|  | 1961-12 | Amendment | The Deposit Insurance Corporation Act 1961 (47 of 1961) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1961-12_The%20Deposit%20Insurance%20Corporation%20Act%201961%20(47%20of%201961).pdf) |
|  | 1962-09 | Amendment | Reserve Bank of India (Amendment) Act 1962 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1962-09_Reserve%20Bank%20of%20India%20(Amendment)%20Act%201962.pdf) |
|  | 1962-09 | Amendment | The Reserve Bank of India (Amendment) Act 1962 (35 of 1962) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1962-09_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201962%20(35%20of%201962).pdf) |
|  | 1963-03 | Amendment | Agricultural Refinance And Development Corporation Act 1963 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1963-03_Agricultural%20Refinance%20And%20Development%20Corporation%20Act%201963.pdf) |
|  | 1963-12 | Amendment | Banking Laws (Miscellaneous Provisions) Act 1963 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1963-12_Banking%20Laws%20(Miscellaneous%20Provisions)%20Act%201963.pdf) |
|  | 1963-12 | Amendment | The Unit Trust of India Act 1963 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1963-12_The%20Unit%20Trust%20of%20India%20Act%201963.pdf) |
|  | 1963-12 | Amendment | The Banking Laws (Miscellaneous Provisions) Act 1963 (55 of 1963) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1963-12_The%20Banking%20Laws%20(Miscellaneous%20Provisions)%20Act%201963%20(55%20of%201963).pdf) |
|  | 1964-05 | Amendment | The Industrial Development Bank of India Act 1964 (18 of 1964) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1964-05_The%20Industrial%20Development%20Bank%20of%20India%20Act%201964%20(18%20of%201964).pdf) |
|  | 1965-09 | Amendment | Banking Laws (Application To Co-Operative Societies) Act 1965 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1965-09_Banking%20Laws%20(Application%20To%20Co-Operative%20Societies)%20Act%201965.pdf) |
|  | 1965-09 | Amendment | The Banking Laws (Application to Co-operative Societies) Act 1965 (23 of 1965) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1965-09_The%20Banking%20Laws%20(Application%20to%20Co-operative%20Societies)%20Act%201965%20(23%20of%201965).pdf) |
|  | 1966-05 | Amendment | The Unit Trust of India (Amendment) Act 1966 (17 of 1966) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1966-05_The%20Unit%20Trust%20of%20India%20(Amendment)%20Act%201966%20(17%20of%201966).pdf) |
|  | 1966-06 | Amendment | Unit Trust of India (Amendment) Act 1966 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1966-06_Unit%20Trust%20of%20India%20(Amendment)%20Act%201966.pdf) |
|  | 1968-12 | Amendment | Banking Laws (Amendment) Act 1968 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1968-12_Banking%20Laws%20(Amendment)%20Act%201968.pdf) |
|  | 1968-12 | Amendment | The Banking Laws (Amendment) Act 1968 (58 of 1968) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1968-12_The%20Banking%20Laws%20(Amendment)%20Act%201968%20(58%20of%201968).pdf) |
|  | 1969-12 | Amendment | The Assam Reorganisation (Meghalaya) Act 1969 (55 of 1969) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1969-12_The%20Assam%20Reorganisation%20(Meghalaya)%20Act%201969%20(55%20of%201969).pdf) |
|  | 1971-08 | Amendment | Agricultural Refinance Corporation (Amendment) Act 1971 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1971-08_Agricultural%20Refinance%20Corporation%20(Amendment)%20Act%201971.pdf) |
|  | 1971-12 | Amendment | The North-Eastern Areas (Reorganisation) Act 1971 (81 of 1971) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1971-12_The%20North-Eastern%20Areas%20(Reorganisation)%20Act%201971%20(81%20of%201971).pdf) |
|  | 1973-09 | Legislation | The Reserve Bank of India (Amendment) Act 1973 (44 of 1973) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBL_1973-09_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201973%20(44%20of%201973).pdf) |
|  | 1973-09 | Amendment | The Reserve Bank of India (Amendment) Act 1973 (44 of 1973) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1973-09_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201973%20(44%20of%201973).pdf) |
|  | 1974-12 | Amendment | The Reserve Bank of India (Amendment) Act 1974 (51 of 1974) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1974-12_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201974%20(51%20of%201974).pdf) |
|  | 1975-08 | Amendment | The Public Financial Institutions Laws (Amendment) Act 1975 (52 of 1975) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1975-08_The%20Public%20Financial%20Institutions%20Laws%20(Amendment)%20Act%201975%20(52%20of%201975).pdf) |
|  | 1976-02 | Amendment | The Regional Rural Banks Act 1976 (21 of 1976) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1976-02_The%20Regional%20Rural%20Banks%20Act%201976%20(21%20of%201976).pdf) |
|  | 1978-06 | Amendment | The Reserve Bank of India (Amendment) Act 1978 (24 of 1978) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1978-06_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201978%20(24%20of%201978).pdf) |
|  | 1981-12 | Amendment | The National Bank for Agricultural and Rural Development Act 1981 (61 of 1981) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1981-12_The%20National%20Bank%20for%20Agricultural%20and%20Rural%20Development%20Act%201981%20(61%20of%201981).pdf) |
|  | 1984-09 | Amendment | The Industrial Reconstruction Bank of India Act 1984 (62 of 1984) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1984-09_The%20Industrial%20Reconstruction%20Bank%20of%20India%20Act%201984%20(62%20of%201984).pdf) |
|  | 1985-12 | Amendment | The Banking Laws (Amendment) Act 1985 (81 of 1985) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1985-12_The%20Banking%20Laws%20(Amendment)%20Act%201985%20(81%20of%201985).pdf) |
|  | 1987-12 | Amendment | The National Housing Bank Act 1987 (53 of 1987) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1987-12_The%20National%20Housing%20Bank%20Act%201987%20(53%20of%201987).pdf) |
|  | 1988-12 | Amendment | The Banking Public Financial Institutions and Negotiable Instruments Laws (Amendment) Act 1988 (66 of 1988) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1988-12_The%20Banking%20Public%20Financial%20Institutions%20and%20Negotiable%20Instruments%20Laws%20(Amendment)%20Act%201988%20(66%20of%201988).pdf) |
|  | 1989-10 | Amendment | The Small Industries Development Bank of India Act 1989 (39 of 1989) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1989-10_The%20Small%20Industries%20Development%20Bank%20of%20India%20Act%201989%20(39%20of%201989).pdf) |
|  | 1991-01 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_1991-01_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 1991-01 | Amendment | The Reserve Bank of India (Amendment) Act 1991 (8 & 9 of 1991) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1991-01_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201991%20(8%20&%209%20of%201991).pdf) |
|  | 1997-03 | Amendment | The Reserve Bank of India (Amendment) Act 1997 (23 of 1997) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_1997-03_The%20Reserve%20Bank%20of%20India%20(Amendment)%20Act%201997%20(23%20of%201997).pdf) |
|  | 2003-12 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2003-12_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 2003-12 | Amendment | Industrial Development Bank (Transfer of Undertaking and Repeal) Act 2003 (Act No 53 of 2003) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_2003-12_Industrial%20Development%20Bank%20(Transfer%20of%20Undertaking%20and%20Repeal)%20Act%202003%20(Act%20No%2053%20of%202003).pdf) |
|  | 2005-05 | Amendment | Credit Information Companies (Regulation) Act 2005 (Act No 30 of 2005) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_2005-05_Credit%20Information%20Companies%20(Regulation)%20Act%202005%20(Act%20No%2030%20of%202005).pdf) |
|  | 2006-06 | Amendment | Reserve Bank of India (Amendment) Act 2006 (Act No 26 of 2006) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_2006-06_Reserve%20Bank%20of%20India%20(Amendment)%20Act%202006%20(Act%20No%2026%20of%202006).pdf) |
|  | 2007 | Constitution | Constitution of India | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_Constitution_2007_Constitution%20of%20India.pdf) |
|  | 2009-02 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2009-02_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 2010-08 | Amendment | Securities and Insurance Laws (Amendment and Validation) Act 2010 (Act No 26 of 2010) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_2010-08_Securities%20and%20Insurance%20Laws%20(Amendment%20and%20Validation)%20Act%202010%20(Act%20No%2026%20of%202010).pdf) |
|  | 2012-01 | Amendment | The Factoring Regulation Act 2011 (Act No 12 of 2012) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_2012-01_The%20Factoring%20Regulation%20Act%202011%20(Act%20No%2012%20of%202012).pdf) |
|  | 2013-01 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2013-01_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 2013-01 | Amendment | The Banking Laws (Amendment) Act 2012 (Act No 4 of 2013) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLA_2013-01_The%20Banking%20Laws%20(Amendment)%20Act%202012%20(Act%20No%204%20of%202013).pdf) |
|  | 2016-06 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2016-06_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 2016-11 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2016-11_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
|  | 2018-03 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2018-03_The%20Reserve%20Bank%20of%20India%20Act%201934.PDF) |
|  | 2019-04 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2019-04_The%20Reserve%20Bank%20of%20India%20Act%201934.pdf) |
| ★ | 2022-04 | Reprint | The Reserve Bank of India Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IN_CBLR_2022-04_The%20Reserve%20Bank%20of%20India%20Act%201934.PDF) |

<a id="idn"></a>
## Indonesia (IDN)

- **Central bank:** Bank Indonesia
- **Name in Excel / cbidata.org:** Indonesia
- **Language:** Indonesian/English
- **Group:** dual-law
- **Consolidated statute (official):**
  - UU 23/1999 tentang Bank Indonesia (BPK JDIH) — <https://peraturan.bpk.go.id/Details/45405/uu-no-23-tahun-1999> — build check: 403 to scripts (opens in browser)
  - UU 4/2023 P2SK (amends UU 23/1999) — <https://peraturan.bpk.go.id/Details/240203/uu-no-4-tahun-2023> — build check: 403 to scripts (opens in browser)
- **Notes:** P2SK Law (Jan 2023) coded as 2023 reform by the author. COLLECT lead: implementing regulations and any Constitutional Court rulings on P2SK in 2024/2025 (rulings are not statute amendments unless they strike articles).
- **cbidata.org entries:** 12

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1953-05 | Legislation | Bank Indonesia Act 1953 (IND) | Indonesian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBL_1953-05_Bank%20Indonesia%20Act%201953%20(IND).pdf) |
|  | 1958-12 | Reprint | Bank Indonesia Act 1953 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLR_1958-12_Bank%20Indonesia%20Act%201953.pdf) |
|  | 1958-12 | Amendment | Bank Indonesia Act 1953 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLA_1958-12_Bank%20Indonesia%20Act%201953%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1968-12 | Reprint | Bank Indonesia Act 1953 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLR_1968-12_Bank%20Indonesia%20Act%201953%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1989 | Constitution | Constitution of Indonesia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_Constitution_1989_Constitution%20of%20Indonesia.pdf) |
|  | 1999-05 | Legislation | Bank Indonesia Act 1999 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBL_1999-05_Bank%20Indonesia%20Act%201999.pdf) |
|  | 2001 | Constitution | Constitution of Indonesia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_Constitution_2001_Constitution%20of%20Indonesia.pdf) |
|  | 2002 | Constitution | Constitution of Indonesia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_Constitution_2002_Constitution%20of%20Indonesia.pdf) |
|  | 2004-01 | Amendment | Bank Indonesia Act 1999 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLA_2004-01_Bank%20Indonesia%20Act%201999.pdf) |
|  | 2004-01Bis | Amendment | Bank Indonesia Act 1999 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLA_2004-01Bis_Bank%20Indonesia%20Act%201999.pdf) |
|  | 2009-01 | Amendment | Bank Indonesia Act 1999 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLA_2009-01_Bank%20Indonesia%20Act%201999.pdf) |
| ★ | 2023-01 | Reprint | Bank Indonesia Act 1999 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ID_CBLR_2023-01_Bank%20Indonesia%20Act%201999.pdf) |

<a id="irl"></a>
## Ireland (IRL)

- **Central bank:** Central Bank of Ireland
- **Name in Excel / cbidata.org:** Ireland
- **Language:** English
- **Group:** euro area
- **Consolidated statute (official):**
  - Central Bank Act 1942 (Revised Acts, Law Reform Commission) — <https://revisedacts.lawreform.ie/eli/1942/act/22/front/revised/en/html> — build check: 200
- **Notes:** Dual-law: Central Bank Reform Act 2010 (single integrated regulator, Commission). Revised Act shows annotations of amending acts.
- **cbidata.org entries:** 21

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1942-11 | Legislation | Central Bank Act 1942 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBL_1942-11_Central%20Bank%20Act%201942.pdf) |
|  | 1942-12 | Amendment | Central Bank Act 1942 Appointed day order | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1942-12_Central%20Bank%20Act%201942%20Appointed%20day%20order.pdf) |
|  | 1943-03 | Amendment | Central Bank of Ireland (Surplus Income) Regulations 1943 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1943-03_Central%20Bank%20of%20Ireland%20(Surplus%20Income)%20Regulations%201943.pdf) |
|  | 1961-03 | Amendment | Central Bank Act 1961 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1961-03_Central%20Bank%20Act%201961.pdf) |
|  | 1964-03 | Amendment | Central Bank Act 1964 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1964-03_Central%20Bank%20Act%201964.pdf) |
|  | 1966-07 | Reprint | Central Bank Act 1942 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLR_1966-07_Central%20Bank%20Act%201942.pdf) |
|  | 1971-07 | Amendment | Central Bank Act 1971 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1971-07_Central%20Bank%20Act%201971.pdf) |
|  | 1989-07 | Amendment | Central Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1989-07_Central%20Bank%20Act%201989.pdf) |
|  | 1997-03 | Amendment | Central Bank Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1997-03_Central%20Bank%20Act%201997.pdf) |
|  | 1998-03 | Amendment | Central Bank Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_1998-03_Central%20Bank%20Act%201998.pdf) |
|  | 2000-12 | Amendment | Insurance Act 2000 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2000-12_Insurance%20Act%202000.pdf) |
|  | 2003-04 | Amendment | Central Bank and Financial Services Authority of Ireland Act 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2003-04_Central%20Bank%20and%20Financial%20Services%20Authority%20of%20Ireland%20Act%202003.pdf) |
|  | 2004 | Constitution | Constitution of Ireland | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_Constitution_2004_Constitution%20of%20Ireland.pdf) |
|  | 2010-07 | Amendment | Central Bank Reform Act 2010 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2010-07_Central%20Bank%20Reform%20Act%202010.PDF) |
|  | 2010-07 | Amendment | Central Bank Reform Bill 2010 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2010-07_Central%20Bank%20Reform%20Bill%202010.pdf) |
|  | 2013-07 | Amendment | Central Bank (Supervision and Enforcement) Act, 2013 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2013-07_Central%20Bank%20(Supervision%20and%20Enforcement)%20Act,%202013.pdf) |
|  | 2014-06 | Amendment | Central Bank Act 2014 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2014-06_Central%20Bank%20Act%202014.pdf) |
|  | 2015-02 | Amendment | Central Bank (Amendment) Act 2015 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLA_2015-02_Central%20Bank%20(Amendment)%20Act%202015.pdf) |
|  | 2015-11 | Reprint | Central Bank Act 1942 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLR_2015-11_Central%20Bank%20Act%201942.pdf) |
|  | 2021-11 | Reprint | Central Bank Act 1942 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLR_2021-11_Central%20Bank%20Act%201942.pdf) |
| ★ | 2022-12 | Reprint | Central Bank Act 1942 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IE_CBLR_2022-12_Central%20Bank%20Act%201942.pdf) |

<a id="ita"></a>
## Italy (ITA)

- **Central bank:** Banca d'Italia
- **Name in Excel / cbidata.org:** Italy
- **Language:** Italian/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Statuto della Banca d'Italia — <https://www.bancaditalia.it/chi-siamo/funzioni-governance/statuto/> — build check: 404 at build — find current URL from bancaditalia.it 'Statuto'
  - TUB D.Lgs. 385/1993 (Normattiva) — <https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1993-09-01;385> — build check: 200
- **Notes:** Statute approved by shareholders' meeting and government decree; also Law 262/2005 and DL 133/2013 (capital). Dual-law (TUB for supervision).
- **cbidata.org entries:** 13

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1963-02 | Reprint | Statuto della Banca d'Italia 1936 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_1963-02_Statuto%20della%20Banca%20d'Italia%201936.pdf) |
|  | 1973-07 | Reprint | Statuto della Banca d'Italia 1936 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_1973-07_Statuto%20della%20Banca%20d'Italia%201936%20(ITA).pdf) |
|  | 1992-07 | Reprint | Statuto della Banca d'Italia 1936 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_1992-07_Statuto%20della%20Banca%20d'Italia%20%201936%20(ITA).pdf) |
|  | 1998-04 | Reprint | Statuto della Banca d'Italia 1936 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_1998-04_Statuto%20della%20Banca%20d'Italia%20%201936%20(ITA).pdf) |
|  | 2005-12 | Amendment | Legge 28 Dicembre 2005 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLA_2005-12_Legge%2028%20Dicembre%202005%20(ITA).pdf) |
|  | 2006-01 | Reprint | Statuto della Banca d'Italia 1936 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_2006-01_Statuto%20della%20Banca%20d'Italia%20%201936.pdf) |
|  | 2006-12 | Amendment | Decreto Legislatibo 29 Dicembre 2006 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLA_2006-12_Decreto%20Legislatibo%2029%20Dicembre%202006%20(ITA).pdf) |
|  | 2007 | Constitution | Constitution of Italy | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_Constitution_2007_Constitution%20of%20Italy.pdf) |
|  | 2013-12 | Reprint | Statuto della Banca d'Italia 1936 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_2013-12_Statuto%20della%20Banca%20d'Italia%20%201936.pdf) |
|  | 2014-01 | Amendment | On the Capital of Bank of Italy | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLA_2014-01_On%20the%20Capital%20of%20Bank%20of%20Italy.pdf) |
|  | 2015-10 | Reprint | Statuto della Banca d'Italia 1936 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_2015-10_Statuto%20della%20Banca%20d'Italia%20%201936.pdf) |
|  | 2016-04 | Reprint | Statuto della Banca d'Italia 1936 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_2016-04_Statuto%20della%20Banca%20d'Italia%20%201936.pdf) |
| ★ | 2022-08 | Reprint | Statuto della Banca d'Italia 1936 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/IT_CBLR_2022-08_Statuto%20della%20Banca%20d'Italia%20%201936.pdf) |

<a id="jpn"></a>
## Japan (JPN)

- **Central bank:** Bank of Japan
- **Name in Excel / cbidata.org:** Japan
- **Language:** Japanese/English
- **Group:** —
- **Consolidated statute (official):**
  - Bank of Japan Act (Act No. 89 of 1997), Japanese Law Translation — <https://www.japaneselawtranslation.go.jp/en/laws/view/3778> — build check: 200
  - e-Gov 日本銀行法 — <https://laws.e-gov.go.jp/law/409AC0000000089> — build check: 200
- **Notes:** Supervision is FSA's; BoJ on-site examinations by contract (II.3).
- **cbidata.org entries:** 8

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1946 | Constitution | Constitution of Japan | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_Constitution_1946_Constitution%20of%20Japan.pdf) |
|  | 1957-05 | Reprint | Bank of Japan Act 1942 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBLR_1957-05_Bank%20of%20Japan%20Act%201942.pdf) |
|  | 1997-06 | Legislation | Bank of Japan Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBL_1997-06_Bank%20of%20Japan%20Act%201997.pdf) |
|  | 1997-06Bis | Legislation | Bank of Japan Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBL_1997-06Bis_Bank%20of%20Japan%20Act%201997.pdf) |
|  | 2005-06 | Reprint | Bank of Japan Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBLR_2005-06_Bank%20of%20Japan%20Act%201997.pdf) |
|  | 2007-06 | Reprint | Bank of Japan Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBLR_2007-06_Bank%20of%20Japan%20Act%201997.pdf) |
|  | 2007-06Bis | Reprint | Bank of Japan Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBLR_2007-06Bis_Bank%20of%20Japan%20Act%201997.pdf) |
| ★ | 2007-09 | Amendment | Bank of Japan Law 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/JP_CBLA_2007-09_Bank%20of%20Japan%20Law%201997.pdf) |

<a id="lva"></a>
## Latvia (LVA)

- **Central bank:** Latvijas Banka
- **Name in Excel / cbidata.org:** Latvia
- **Language:** Latvian/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Latvijas Bankas likums (23.09.2021), likumi.lv id 326575 — <https://likumi.lv/ta/id/326575> — build check: timeout from build machine (open in browser)
  - Par Latvijas Banku (1992, repealed), likumi.lv id 65544 — <https://likumi.lv/ta/id/65544> — build check: timeout from build machine
- **Notes:** New Law on Latvijas Banka adopted 23 Sep 2021, replacing the 1992 law; FKTK merged into Latvijas Banka from 1 Jan 2023. The author's history shows no reform in 2021–2023 — TRAIN must check whether the author coded the new law (II.3 in particular). Use the 'Attēlotā redakcija' selector for point-in-time text.
- **cbidata.org entries:** 25

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1992-05 | Legislation | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBL_1992-05_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
|  | 1997-07 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_1997-07_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1998-11 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_1998-11_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1999-02 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_1999-02_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
|  | 1999-11 | Amendment | Law on Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_1999-11_Law%20on%20Bank%20of%20Latvia%201992.pdf) |
|  | 1999-11 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_1999-11_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2000-06 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2000-06_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2001-07 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2001-07_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
|  | 2001-10 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2001-10_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2002 | Constitution | Constitution of Latvia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_Constitution_2002_Constitution%20of%20Latvia.pdf) |
|  | 2002-06 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2002-06_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2002-07 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2002-07_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
|  | 2005-12 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2005-12_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2006-06 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2006-06_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
|  | 2006-06 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2006-06_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2007 | Constitution | Constitution of Latvia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_Constitution_2007_Constitution%20of%20Latvia.pdf) |
|  | 2009-10 | Reprint | Law on Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2009-10_Law%20on%20Bank%20of%20Latvia%201992.pdf) |
|  | 2009-10 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2009-10_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2012-05 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2012-05_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2013-01 | Reprint | Law on Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2013-01_Law%20on%20Bank%20of%20Latvia%201992.pdf) |
|  | 2013-01 | Amendment | Law on Bank of Latvia 1992 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLA_2013-01_Law%20on%20Bank%20of%20Latvia%201992%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2016-12 | Reprint | Law on Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2016-12_Law%20on%20Bank%20of%20Latvia%201992.pdf) |
|  | 2017-01 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2017-01_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
|  | 2019-12 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2019-12_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |
| ★ | 2021-10 | Reprint | Law on the Bank of Latvia 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LV_CBLR_2021-10_Law%20on%20the%20Bank%20of%20Latvia%201992.pdf) |

<a id="ltu"></a>
## Lithuania (LTU)

- **Central bank:** Lietuvos bankas
- **Name in Excel / cbidata.org:** Lithuania
- **Language:** Lithuanian/English
- **Group:** euro area
- **Consolidated statute (official):**
  - Law on the Bank of Lithuania I-678 (e-seimas, consolidated) — <https://e-seimas.lrs.lt/portal/legalAct/lt/TAD/TAIS.5847/asr> — build check: 403 to scripts (opens in browser)
- **Notes:** Bank of Lithuania is integrated supervisor since 2012.
- **cbidata.org entries:** 24

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1990-02 | Legislation | Law on the Bank of Lithuania 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBL_1990-02_Law%20on%20the%20Bank%20of%20Lithuania%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1992 | Constitution | Constitution of Lithuania | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_Constitution_1992_Constitution%20of%20Lithuania.pdf) |
|  | 1992-09 | Amendment | Law on the Bank of Lithuania 1990 | Lithuanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_1992-09_Law%20on%20the%20Bank%20of%20Lithuania%201990%20(LIT).pdf) |
|  | 1993-05 | Amendment | Law on the Bank of Lithuania 1990 | Lithuanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_1993-05_Law%20on%20the%20Bank%20of%20Lithuania%201990%20(LIT).pdf) |
|  | 1993-10 | Amendment | Law on the Bank of Lithuania 1990 | Lithuanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_1993-10_Law%20on%20the%20Bank%20of%20Lithuania%201990%20(LIT).pdf) |
|  | 1994-12 | Legislation | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBL_1994-12_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 1996-04 | Amendment | Law on the Bank of Lithuania 1994 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_1996-04_Law%20on%20the%20Bank%20of%20Lithuania%201994%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1997-04 | Amendment | Law on the Bank of Lithuania 1994 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_1997-04_Law%20on%20the%20Bank%20of%20Lithuania%201994%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1997-07 | Amendment | Law on the Bank of Lithuania 1994 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_1997-07_Law%20on%20the%20Bank%20of%20Lithuania%201994%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2001-03 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2001-03_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2004-04 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2004-04_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2006 | Constitution | Constitution of Lithuania | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_Constitution_2006_Constitution%20of%20Lithuania.pdf) |
|  | 2006-04 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2006-04_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2009-12 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2009-12_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2009-12Bis | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2009-12Bis_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2011-04 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2011-04_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2011-12 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2011-12_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2014-01 | Amendment | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_2014-01_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2014-01Bis | Amendment | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_2014-01Bis_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2015-05 | Amendment | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_2015-05_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2015-11 | Amendment | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLA_2015-11_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2015-11 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2015-11_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
|  | 2016-06 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2016-06_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |
| ★ | 2021-12 | Reprint | Law on the Bank of Lithuania 1994 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LT_CBLR_2021-12_Law%20on%20the%20Bank%20of%20Lithuania%201994.pdf) |

<a id="lux"></a>
## Luxembourg (LUX)

- **Central bank:** Banque centrale du Luxembourg (BCL)
- **Name in Excel / cbidata.org:** Luxembourg
- **Language:** French
- **Group:** euro area
- **Consolidated statute (official):**
  - Loi du 23 décembre 1998 relative au statut monétaire et à la BCL (Legilux) — <https://legilux.public.lu/eli/etat/leg/loi/1998/12/23/n12/jo> — build check: 200
  - BCL legal framework — <https://www.bcl.lu/en/Legal-Framework/> — build check: 200
- **Notes:** Supervision by CSSF (not BCL) — II.3.
- **cbidata.org entries:** 17

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1983-05 | Legislation | Loi du 20 mai 1983 portant création d´un IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBL_1983-05_Loi%20du%2020%20mai%201983%20portant%20création%20d´un%20IML%20(FRA).pdf) |
|  | 1983-08 | Amendment | Loi du 20 mai 1983 portant création d´un IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_1983-08_Loi%20du%2020%20mai%201983%20portant%20création%20d´un%20IML%20(FRA).pdf) |
|  | 1990-09 | Amendment | Loi du 20 mai 1983 portant création d´un IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_1990-09_Loi%20du%2020%20mai%201983%20portant%20création%20d´un%20IML%20(FRA).pdf) |
|  | 1991-08 | Amendment | Loi du 20 mai 1983 portant création d´un IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_1991-08_Loi%20du%2020%20mai%201983%20portant%20création%20d´un%20IML%20(FRA).pdf) |
|  | 1992-12 | Amendment | Projet de Loi portant modification à l'IML | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_1992-12_Projet%20de%20Loi%20portant%20modification%20à%20l'IML.pdf) |
|  | 1993-08 | Amendment | Loi du 20 mai 1983 portant création d´un IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_1993-08_Loi%20du%2020%20mai%201983%20portant%20création%20d´un%20IML%20(FRA).pdf) |
|  | 1995-12 | Amendment | Loi du 20 mai 1983 portant création d´un IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_1995-12_Loi%20du%2020%20mai%201983%20portant%20création%20d´un%20IML%20(FRA).pdf) |
|  | 1998-04 | Legislation | Loi du 22 avril 1998 portant modification des lois relatives l'IML | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBL_1998-04_Loi%20du%2022%20avril%201998%20portant%20modification%20des%20lois%20relatives%20l'IML%20(FRA).pdf) |
|  | 1998-12 | Legislation | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBL_1998-12_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
|  | 2007-07 | Amendment | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_2007-07_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
|  | 2008-10 | Amendment | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_2008-10_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
|  | 2008-12 | Amendment | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_2008-12_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
|  | 2009 | Constitution | Constitution of Luxemburg | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_Constitution_2009_Constitution%20of%20Luxemburg%20(FRA).pdf) |
|  | 2009-11 | Amendment | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_2009-11_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
|  | 2009-12 | Reprint | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLR_2009-12_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
|  | 2010-02 | Amendment | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLA_2010-02_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |
| ★ | 2021-07 | Reprint | Loi du 23 décembre 1998 relative au statut monétaire et à la BCL | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/LU_CBLR_2021-07_Loi%20du%2023%20décembre%201998%20relative%20au%20statut%20monétaire%20et%20à%20la%20BCL%20(FRA).pdf) |

<a id="mys"></a>
## Malaysia (MYS)

- **Central bank:** Bank Negara Malaysia (BNM)
- **Name in Excel / cbidata.org:** Malaysia
- **Language:** English/Malay
- **Group:** dual-law
- **Consolidated statute (official):**
  - BNM legislation page — Central Bank of Malaysia Act 2009 (Act 701) — <https://www.bnm.gov.my/legislation> — build check: 200
- **Notes:** Dual-law: Financial Services Act 2013, Islamic Financial Services Act 2013 for supervision.
- **cbidata.org entries:** 11

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1982-07 | Reprint | Central Bank of Malaysia Act 1958 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_1982-07_Central%20Bank%20of%20Malaysia%20Act%201958.pdf) |
|  | 1983-04 | Amendment | Islamic Banking Act 1983 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLA_1983-04_Islamic%20Banking%20Act%201983.pdf) |
|  | 1984 | Constitution | Constitution of Malaysia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_Constitution_1984_Constitution%20of%20Malaysia.pdf) |
|  | 1989-09 | Reprint | Central Bank of Malaysia Act 1958 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_1989-09_Central%20Bank%20of%20Malaysia%20Act%201958.pdf) |
|  | 1994-05 | Reprint | Central Bank of Malaysia Act 1958 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_1994-05_Central%20Bank%20of%20Malaysia%20Act%201958.pdf) |
|  | 2006-10 | Reprint | Central Bank of Malaysia Act 1958 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_2006-10_Central%20Bank%20of%20Malaysia%20Act%201958.pdf) |
|  | 2008-02 | Reprint | Central Bank of Malaysia Act 1958 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_2008-02_Central%20Bank%20of%20Malaysia%20Act%201958.pdf) |
|  | 2009-11 | Legislation | Central Bank of Malaysia Act 2009 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBL_2009-11_Central%20Bank%20of%20Malaysia%20Act%202009.pdf) |
|  | 2010 | Constitution | Constitution of Malaysia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_Constitution_2010_Constitution%20of%20Malaysia.pdf) |
|  | 2013-02 | Reprint | Central Bank of Malaysia Act 2009 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_2013-02_Central%20Bank%20of%20Malaysia%20Act%202009.pdf) |
| ★ | 2020-10 | Reprint | Central Bank of Malaysia Act 2009 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MY_CBLR_2020-10_Central%20Bank%20of%20Malaysia%20Act%202009.pdf) |

<a id="mlt"></a>
## Malta (MLT)

- **Central bank:** Central Bank of Malta
- **Name in Excel / cbidata.org:** Malta
- **Language:** English/Maltese
- **Group:** euro area
- **Consolidated statute (official):**
  - Central Bank of Malta Act, Cap. 204 (legislation.mt) — <https://legislation.mt/eli/cap/204/eng> — build check: 200
- **Notes:** Supervision by MFSA (II.3).
- **cbidata.org entries:** 23

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1986-10 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1986-10_CBM%20Act%201967.pdf) |
|  | 1988-04 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1988-04_CBM%20Act%201967.pdf) |
|  | 1994-09 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1994-09_CBM%20Act%201967.pdf) |
|  | 1994-11 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1994-11_CBM%20Act%201967.pdf) |
|  | 1995-09 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1995-09_CBM%20Act%201967.pdf) |
|  | 1997-06 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1997-06_CBM%20Act%201967.pdf) |
|  | 1997-07 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_1997-07_CBM%20Act%201967.pdf) |
|  | 1997-07 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_1997-07_CBM%20Act%201967.pdf) |
|  | 2002-09 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_2002-09_CBM%20Act%201967.pdf) |
|  | 2002-09 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2002-09_CBM%20Act%201967.pdf) |
|  | 2004-05 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_2004-05_CBM%20Act%201967.pdf) |
|  | 2005-07 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_2005-07_CBM%20Act%201967.pdf) |
|  | 2005-07 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2005-07_CBM%20Act%201967.pdf) |
|  | 2007 | Constitution | Constition of Malta | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_Constitution_2007_Constition%20of%20Malta.pdf) |
|  | 2007-03 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_2007-03_CBM%20Act%201967.pdf) |
|  | 2007-03 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2007-03_CBM%20Act%201967.pdf) |
|  | 2007-03Bis | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_2007-03Bis_CBM%20Act%201967.pdf) |
|  | 2011-04 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2011-04_CBM%20Act%201967.pdf) |
|  | 2013-02 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2013-02_CBM%20Act%201967.pdf) |
|  | 2014-08 | Amendment | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLA_2014-08_CBM%20Act%201967.pdf) |
|  | 2014-08 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2014-08_CBM%20Act%201967.pdf) |
|  | 2016-11 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2016-11_CBM%20Act%201967.pdf) |
| ★ | 2021-03 | Reprint | CBM Act 1967 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MT_CBLR_2021-03_CBM%20Act%201967.pdf) |

<a id="mex"></a>
## Mexico (MEX)

- **Central bank:** Banco de México (Banxico)
- **Name in Excel / cbidata.org:** Mexico
- **Language:** Spanish
- **Group:** dual-law
- **Consolidated statute (official):**
  - Ley del Banco de México (Cámara de Diputados, texto vigente) — <https://www.diputados.gob.mx/LeyesBiblio/ref/lbm.htm> — build check: timeout from build machine (open in browser)
- **Notes:** Constitution art. 28 (autonomy); supervision by CNBV (II.3). COLLECT lead: verify reform history on the 'ref/lbm.htm' page.
- **cbidata.org entries:** 16

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1911-05 | Legislation | Ley Orgánica del Banco de México 1984 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBL_1911-05_Ley%20Orgánica%20del%20Banco%20de%20México%201984%20(SPA).pdf) |
|  | 1925-08 | Legislation | Ley Orgánica del Banco de México 1984 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBL_1925-08_Ley%20Orgánica%20del%20Banco%20de%20México%201984%20(SPA).pdf) |
|  | 1932-04 | Legislation | Ley Orgánica del Banco de México 1984 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBL_1932-04_Ley%20Orgánica%20del%20Banco%20de%20México%201984%20(SPA).PDF) |
|  | 1936-08 | Legislation | Ley Orgánica del Banco de México 1984 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBL_1936-08_Ley%20Orgánica%20del%20Banco%20de%20México%201984%20(SPA).PDF) |
|  | 1960-06 | Reprint | Ley Orgánica del Banco de México | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBLR_1960-06_Ley%20Orgánica%20del%20Banco%20de%20México.pdf) |
|  | 1966 | Constitution | 1917 Constitution with amendment to 1966 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_Constitution_1966_1917%20Constitution%20with%20amendment%20to%201966.pdf) |
|  | 1984-12 | Legislation | Ley Orgánica del Banco de México 1984 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBL_1984-12_Ley%20Orgánica%20del%20Banco%20de%20México%201984%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1993-12 | Legislation | Ley Orgánica del Banco de México 1993 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBL_1993-12_Ley%20Orgánica%20del%20Banco%20de%20México%201993%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1999-01 | Reprint | Ley Orgánica del Banco de México 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBLR_1999-01_Ley%20Orgánica%20del%20Banco%20de%20México%201993.pdf) |
|  | 1999-01 | Reprint | Ley Orgánica del Banco de México 1993 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBLR_1999-01_Ley%20Orgánica%20del%20Banco%20de%20México%201993%20(SPA).pdf) |
|  | 2008 | Constitution | Constitution of Mexico | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_Constitution_2008_Constitution%20of%20Mexico.pdf) |
|  | 2010 | Constitution | Constitution of Mexico | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_Constitution_2010_Constitution%20of%20Mexico.pdf) |
|  | 2014 | Constitution | Extract from Constitution of Mexico | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_Constitution_2014_Extract%20from%20Constitution%20of%20Mexico.pdf) |
|  | 2014-01 | Amendment | Amendments 1993-2014 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBLA_2014-01_Amendments%201993-2014%20(SPA).pdf) |
|  | 2014-01 | Reprint | Ley Orgánica del Banco de México 1993 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBLR_2014-01_Ley%20Orgánica%20del%20Banco%20de%20México%201993%20(SPA).pdf) |
| ★ | 2014-01Bis | Reprint | Ley Orgánica del Banco de México 1993 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/MX_CBLR_2014-01Bis_Ley%20Orgánica%20del%20Banco%20de%20México%201993%20(SPA).pdf) |

<a id="nld"></a>
## Netherlands (NLD)

- **Central bank:** De Nederlandsche Bank (DNB)
- **Name in Excel / cbidata.org:** Netherlands
- **Language:** Dutch
- **Group:** euro area
- **Consolidated statute (official):**
  - Bankwet 1998 (wetten.overheid.nl) — <https://wetten.overheid.nl/BWBR0009508/> — corrected 2026-10-29 (old ID BWBR0009572 wrong)
- **Notes:** Dual-law: Wet op het financieel toezicht (Wft) for supervision (II.3).
- **cbidata.org entries:** 5

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1948-04 | Legislation | DNBA1948 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/NL_CBL_1948-04_DNBA1948.pdf) |
|  | 1966-07 | Reprint | DNBA1948 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/NL_CBLR_1966-07_DNBA1948.pdf) |
| ★ | 1998-04 | Legislation | DNBA1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/NL_CBL_1998-04_DNBA1998.pdf) |
|  | 2002 | Constitution | Constitution of the Netherlands | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/NL_Constitution_2002_Constitution%20of%20the%20Netherlands.pdf) |
|  | 2008 | Constitution | Constitution of the Netherlands | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/NL_Constitution_2008_Constitution%20of%20the%20Netherlands.pdf) |

<a id="prt"></a>
## Portugal (PRT)

- **Central bank:** Banco de Portugal
- **Name in Excel / cbidata.org:** Portugal
- **Language:** Portuguese
- **Group:** euro area
- **Consolidated statute (official):**
  - Lei Orgânica do Banco de Portugal, Lei 5/98 (Diário da República, consolidada) — <https://diariodarepublica.pt/dr/legislacao-consolidada/lei/1998-67284217> — corrected 2026-10-29 (old 1998-34460575 dead)
- **Notes:** Reform of financial-supervision model debated since 2020 — lead only.
- **cbidata.org entries:** 23

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1962-12 | Reprint | Decreto-Lei 19962-31 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLR_1962-12_Decreto-Lei%2019962-31.pdf) |
|  | 1970-05 | Amendment | Decreto-Lei 219-70 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1970-05_Decreto-Lei%20219-70%20(POR).pdf) |
|  | 1972-02 | Amendment | Decreto-Lei 50-72 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1972-02_Decreto-Lei%2050-72%20(POR).pdf) |
|  | 1974-09 | Amendment | Decreto-Lei 452-74 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1974-09_Decreto-Lei%20452-74%20(POR).pdf) |
|  | 1975-11 | Legislation | Decreto-Lei 644-75 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBL_1975-11_Decreto-Lei%20644-75%20(POR).pdf) |
|  | 1976 | Constitution | Constitution of Portugal | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_Constitution_1976_Constitution%20of%20Portugal%20(POR).pdf) |
|  | 1976-12 | Amendment | Decreto-Lei 883-76 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1976-12_Decreto-Lei%20883-76%20(POR).pdf) |
|  | 1978-01 | Amendment | Decreto-Lei 02-78 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1978-01_Decreto-Lei%2002-78%20(POR).pdf) |
|  | 1978-09 | Amendment | Decreto-Lei 273-78 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1978-09_Decreto-Lei%20273-78%20(POR).pdf) |
|  | 1980-08 | Amendment | Decreto-Lei 298-80 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1980-08_Decreto-Lei%20298-80%20(POR).pdf) |
|  | 1983-10 | Amendment | Decreto-Lei 380-83 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1983-10_Decreto-Lei%20380-83%20(POR).pdf) |
|  | 1985-10 | Amendment | Decreto-Lei 415-85 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1985-10_Decreto-Lei%20415-85%20(POR).pdf) |
|  | 1986-01 | Reprint | Decreto-Lei 644-75 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLR_1986-01_Decreto-Lei%20644-75.pdf) |
|  | 1990-04 | Amendment | Decreto-Lei 132-90 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLA_1990-04_Decreto-Lei%20132-90%20(POR).pdf) |
|  | 1990-10 | Legislation | Decreto-Lei 337-90 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBL_1990-10_Decreto-Lei%20337-90.pdf) |
|  | 1995-09 | Legislation | Decreto-Lei 231-95 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBL_1995-09_Decreto-Lei%20231-95%20(POR).pdf) |
|  | 1996-02 | Reprint | Decreto-Lei 337-90 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLR_1996-02_Decreto-Lei%20337-90.pdf) |
|  | 1996-02 | Legislation | Decreto-Lei 3-96 | Portuguese | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBL_1996-02_Decreto-Lei%203-96%20(POR).pdf) |
|  | 1998-01 | Legislation | Decreto-Lei 5-98 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBL_1998-01_Decreto-Lei%205-98.pdf) |
|  | 2005 | Constitution | Constitution of Portugal | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_Constitution_2005_Constitution%20of%20Portugal.pdf) |
|  | 2007-02 | Reprint | Decreto-Lei 5-98 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLR_2007-02_Decreto-Lei%205-98.pdf) |
|  | 2013-10 | Reprint | Decreto-Lei 5-98 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLR_2013-10_Decreto-Lei%205-98.pdf) |
| ★ | 2020-11 | Reprint | Decreto-Lei 5-98 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/PT_CBLR_2020-11_Decreto-Lei%205-98.pdf) |

<a id="kor"></a>
## Republic of Korea (KOR)

- **Central bank:** Bank of Korea (BOK)
- **Name in Excel / cbidata.org:** South Korea
- **Language:** Korean/English
- **Group:** dual-law
- **Consolidated statute (official):**
  - Bank of Korea Act (KLRI English) — <https://elaw.klri.re.kr/eng_service/lawView.do?lang=ENG&hseq=56026> — build check: 200
  - National Law Information Center (law.go.kr) — <https://www.law.go.kr/LSW/eng/engLsSc.do?menuId=2&query=BANK%20OF%20KOREA%20ACT> — build check: 200
- **Notes:** Excel name 'South Korea' (KOR). Supervision by FSC/FSS (II.3). KLRI hseq may point to an older version — check the enforcement date shown.
- **cbidata.org entries:** 10

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1950-05 | Legislation | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBL_1950-05_Bank%20of%20Korea%20Act.pdf) |
|  | 1987 | Constitution | Constitution of Korea | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_Constitution_1987_Constitution%20of%20Korea.pdf) |
|  | 1996-08 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_1996-08_Bank%20of%20Korea%20Act.pdf) |
|  | 1997-12 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_1997-12_Bank%20of%20Korea%20Act.pdf) |
|  | 2002-12 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_2002-12_Bank%20of%20Korea%20Act.pdf) |
|  | 2003-09 | Amendment | Details of the Revision of the Bank of Korea | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLA_2003-09_Details%20of%20the%20Revision%20of%20the%20Bank%20of%20Korea.pdf) |
|  | 2003-09 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_2003-09_Bank%20of%20Korea%20Act.pdf) |
|  | 2008-02 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_2008-02_Bank%20of%20Korea%20Act.pdf) |
|  | 2012-03 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_2012-03_Bank%20of%20Korea%20Act.pdf) |
| ★ | 2018-03 | Reprint | Bank of Korea Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/KR_CBLR_2018-03_Bank%20of%20Korea%20Act.pdf) |

<a id="rou"></a>
## Romania (ROU)

- **Central bank:** Banca Națională a României (BNR)
- **Name in Excel / cbidata.org:** Romania
- **Language:** Romanian/English
- **Group:** EU non-euro
- **Consolidated statute (official):**
  - Legea 312/2004 privind Statutul BNR (portal legislativ) — <https://legislatie.just.ro/Public/DetaliiDocument/56025> — build check: timeout from build machine (open in browser)
  - BNR legislation page — <https://www.bnr.ro/Legislation-1220.aspx> — build check: 200
- **Notes:** EU non-euro: ECB Convergence Report 2024 covers BNR law compatibility.
- **cbidata.org entries:** 6

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1970-12 | Legislation | Decret nr.504 din 16 decembrie 1970 | Romanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RO_CBL_1970-12_Decret%20nr.504%20din%2016%20decembrie%201970%20(RUM).pdf) |
|  | 1991-03 | Legislation | Lege Nr 34 1991 BNR | Romanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RO_CBL_1991-03_Lege%20Nr%2034%201991%20BNR%20(RUM).pdf) |
|  | 1991-03 - 2004-08 | Legislation | Statutes from 1991 to 2004 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RO_CBL_1991-03_2004-08_Statutes%20from%201991%20to%202004.pdf) |
|  | 1998-05 | Legislation | Lege nr.101 din 26 mai 1998 | Romanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RO_CBL_1998-05_Lege%20nr.101%20din%2026%20mai%201998%20(RUM).pdf) |
|  | 2003 | Constitution | Constitution of Romania | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RO_Constitution_2003_Constitution%20of%20Romania.pdf) |
| ★ | 2004-06 | Legislation | Lege nr. 312 din 28.iun.2004 | Romanian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RO_CBL_2004-06_Lege%20nr.%20312%20din%2028.iun.2004%20(RUM).pdf) |

<a id="rus"></a>
## Russia (RUS)

- **Central bank:** Central Bank of the Russian Federation (Bank of Russia)
- **Name in Excel / cbidata.org:** Russia
- **Language:** Russian
- **Group:** —
- **Consolidated statute (official):**
  - Federal Law 86-FZ 'On the Central Bank of the Russian Federation' (ConsultantPlus consolidated) — <https://www.consultant.ru/document/cons_doc_LAW_37570/> — build check: 200
  - Official portal pravo.gov.ru — <http://pravo.gov.ru/proxy/ips/?docbody=&nd=102077052> — build check: timeout from build machine
- **Notes:** 86-FZ is amended several times a year, mostly on supervision/payments — re-code only if an amended article touches one of the 42 questions. Each amending law has its own date; dating rule applies.
- **cbidata.org entries:** 63

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1991-06 | Legislation | Charter of the Central Bank of Russia 1991 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBL_1991-06_Charter%20of%20the%20Central%20Bank%20of%20Russia%201991%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1992-06 | Reprint | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_1992-06_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1992-12 | Legislation | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBL_1992-12_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1992-12 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1992-12_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1993-12 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1993-12_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1995-04 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1995-04_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1995-04 | Reprint | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_1995-04_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1995-07 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1995-07_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1995-07 | Reprint | Federal Law on Bank of Russia 1990 | Russian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_1995-07_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(RUS).pdf) |
|  | 1995-12 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1995-12_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1995-12Bis | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1995-12Bis_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1996-01 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1996-01_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1996-06 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1996-06_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1997-02 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1997-02_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1997-04 | Reprint | Federal Law on Bank of Russia 1990 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_1997-04_Federal%20Law%20on%20Bank%20of%20Russia%201990.pdf) |
|  | 1997-04 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1997-04_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1998-03 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1998-03_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1998-07 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1998-07_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1999-07 | Reprint | Federal Law on Bank of Russia 1990 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_1999-07_Federal%20Law%20on%20Bank%20of%20Russia%201990.pdf) |
|  | 1999-07 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_1999-07_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2001 | Constitution | Constitution of Russia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_Constitution_2001_Constitution%20of%20Russia.pdf) |
|  | 2001-06 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2001-06_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2001-08 | Amendment | Federal Law on Bank of Russia 1990 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2001-08_Federal%20Law%20on%20Bank%20of%20Russia%201990%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2002-07 | Legislation | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBL_2002-07_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2003-01 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2003-01_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2003-12 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2003-12_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2004-06 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2004-06_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2004-07 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2004-07_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2005-06 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2005-06_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2005-07 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2005-07_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2006-05 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2006-05_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2006-06 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2006-06_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2006-12 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2006-12_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2006-12Bis | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2006-12Bis_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2007-03 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2007-03_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2007-03 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2007-03_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2007-04 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2007-04_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-10 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2008-10_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-10Bis | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2008-10Bis_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-10Ter | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2008-10Ter_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-12 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2008-12_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-12 | Reprint | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2008-12_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-12Bis | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2008-12Bis_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2008-12Ter | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2008-12Ter_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2009-07 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2009-07_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2009-09 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2009-09_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2009-11 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2009-11_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2010-09 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2010-09_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2010-11 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2010-11_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2011-02 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2011-02_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2011-06 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2011-06_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2011-10 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2011-10_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2011-10 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2011-10_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2011-11 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2011-11_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2012-12 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2012-12_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2013-07 | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2013-07_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2013-07Bis | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2013-07Bis_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2013-07Ter | Amendment | Federal Law on Bank of Russia 2002 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLA_2013-07Ter_Federal%20Law%20on%20Bank%20of%20Russia%202002%20(Google%20Translated%20to%20ENG).pdf) |
|  | 2013-12 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2013-12_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2014-12 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2014-12_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2018-12 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2018-12_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
|  | 2020-09 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2020-09_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |
| ★ | 2021-07 | Reprint | Federal Law on Bank of Russia 2002 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/RU_CBLR_2021-07_Federal%20Law%20on%20Bank%20of%20Russia%202002.pdf) |

<a id="sau"></a>
## Saudi Arabia (SAU)

- **Central bank:** Saudi Central Bank (SAMA)
- **Name in Excel / cbidata.org:** Saudi Arabia
- **Language:** Arabic/English
- **Group:** —
- **Consolidated statute (official):**
  - SAMA laws page (Saudi Central Bank Law, Royal Decree M/36 of 2020) — <https://www.sama.gov.sa/en-US/Laws/Pages/default.aspx> — build check: 200
  - Bureau of Experts — Saudi Central Bank Law — <https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/84b5ee52-a8b0-4aa8-b0d4-ac6400ad1d56/1> — build check: timeout from build machine (open in browser)
- **Notes:** 2020 law coded as reform by the author. Lead: later amendments.
- **cbidata.org entries:** 4

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1957-12 | Legislation | Charter of the Saudi Arabian Monetary Agency | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SA_CBL_1957-12_Charter%20of%20the%20Saudi%20Arabian%20Monetary%20Agency.pdf) |
|  | 1992 | Constitution | Basic Law | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SA_Constitution_1992_Basic%20Law.pdf) |
|  | 2005 | Constitution | Basic Law | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SA_Constitution_2005_Basic%20Law.pdf) |
| ★ | 2020-11 | Legislation | Saudi Central Bank Law | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SA_CBL_2020-11_Saudi%20Central%20Bank%20Law.pdf) |

<a id="sgp"></a>
## Singapore (SGP)

- **Central bank:** Monetary Authority of Singapore (MAS)
- **Name in Excel / cbidata.org:** Singapore
- **Language:** English
- **Group:** —
- **Consolidated statute (official):**
  - Monetary Authority of Singapore Act 1970 (SSO, revised edition) — <https://sso.agc.gov.sg/Act/MASA1970> — build check: 200
- **Notes:** Integrated regulator. Exchange-rate-centred policy; Currency Act separate.
- **cbidata.org entries:** 26

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1991-01 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_1991-01_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 1991-01 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_1991-01_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 1998-07 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_1998-07_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 1999-12 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_1999-12_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2000-03 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2000-03_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2000-11 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2000-11_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2001 | Constitution | Constitution of Sierra Leone | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_Constitution_2001_Constitution%20of%20Sierra%20Leone.pdf) |
|  | 2002-09 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2002-09_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2002-12 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2002-12_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2003-12 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2003-12_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2004-09 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2004-09_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2005-06 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2005-06_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2005-10 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2005-10_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2007-06 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2007-06_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2007-10 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2007-10_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2008-10 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2008-10_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2010 | Constitution | Constitution of Singapore | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_Constitution_2010_Constitution%20of%20Singapore.pdf) |
|  | 2010-01 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2010-01_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2013-04 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2013-04_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2013-08 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_2013-08_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2015-06 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2015-06_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2017-08 | Amendment | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLA_2017-08_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2019-06 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_2019-06_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2020-01 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_2020-01_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
|  | 2021-12 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_2021-12_Monetary%20Authority%20of%20Singapore%20Act.pdf) |
| ★ | 2023-04 | Reprint | Monetary Authority of Singapore Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SG_CBLR_2023-04_Monetary%20Authority%20of%20Singapore%20Act.pdf) |

<a id="svk"></a>
## Slovakia (SVK)

- **Central bank:** Národná banka Slovenska (NBS)
- **Name in Excel / cbidata.org:** Slovakia
- **Language:** Slovak
- **Group:** euro area
- **Consolidated statute (official):**
  - Zákon 566/1992 Zb. o Národnej banke Slovenska (Slov-Lex) — <https://www.slov-lex.sk/pravne-predpisy/SK/ZZ/1992/566/> — build check: 200
- **Notes:** Integrated supervisor since 2006.
- **cbidata.org entries:** 29

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1992 | Constitution | Constitution of the Slovak Republic | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_Constitution_1992_Constitution%20of%20the%20Slovak%20Republic.pdf) |
|  | 1992-11 | Legislation | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_1992-11_NBSA%201992%20(SLO).pdf) |
|  | 1993-02 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1993-02_NBSA%201992%20(SLO).pdf) |
|  | 1993-07 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1993-07_NBSA%201992%20(SLO).pdf) |
|  | 1994-08 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1994-08_NBSA%201992%20(SLO).pdf) |
|  | 1994-12 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1994-12_NBSA%201992%20(SLO).pdf) |
|  | 1995-09 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1995-09_NBSA%201992%20(SLO).pdf) |
|  | 1996-03 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1996-03_NBSA%201992%20(SLO).pdf) |
|  | 1996-12 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_1996-12_NBSA%201992.pdf) |
|  | 1996-12 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1996-12_NBSA%201992%20(SLO).pdf) |
|  | 1999-11 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_1999-11_NBSA%201992%20(SLO).pdf) |
|  | 2001-04 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_2001-04_NBSA%201992.pdf) |
|  | 2001-04 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2001-04_NBSA%201992%20(SLO).pdf) |
|  | 2003-12 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_2003-12_NBSA%201992.pdf) |
|  | 2003-12 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2003-12_NBSA%201992%20(SLO).pdf) |
|  | 2004-12 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2004-12_NBSA%201992%20(SLO).pdf) |
|  | 2005-10 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_2005-10_NBSA%201992.pdf) |
|  | 2005-10 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2005-10_NBSA%201992%20(SLO).pdf) |
|  | 2006 | Constitution | Constitution of the Slovak Republic | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_Constitution_2006_Constitution%20of%20the%20Slovak%20Republic.pdf) |
|  | 2007-11 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_2007-11_NBSA%201992.pdf) |
|  | 2007-11 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2007-11_NBSA%201992%20(SLO).pdf) |
|  | 2009-11 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_2009-11_NBSA%201992.pdf) |
|  | 2009-11 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2009-11_NBSA%201992%20(SLO).pdf) |
|  | 2010-10 | Legislation | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBL_2010-10_NBSA%201992.pdf) |
|  | 2010-10 | Amendment | NBSA 1992 (SLO) | Slovak | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLA_2010-10_NBSA%201992%20(SLO).pdf) |
|  | 2015-01 | Reprint | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLR_2015-01_NBSA%201992.pdf) |
|  | 2016-07 | Reprint | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLR_2016-07_NBSA%201992.pdf) |
|  | 2019-05 | Reprint | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLR_2019-05_NBSA%201992.pdf) |
| ★ | 2019-09 | Reprint | NBSA 1992 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SK_CBLR_2019-09_NBSA%201992.pdf) |

<a id="svn"></a>
## Slovenia (SVN)

- **Central bank:** Banka Slovenije
- **Name in Excel / cbidata.org:** Slovenia
- **Language:** Slovenian
- **Group:** euro area
- **Consolidated statute (official):**
  - Zakon o Banki Slovenije ZBS-1 (PISRS) — <http://www.pisrs.si/Pis.web/pregledPredpisa?id=ZAKO2988> — corrected in TRAIN 2026-10-29 (ZAKO3326 was stale); consolidated NPB 4 in force 2017-10-21 → 2026-03-12, so a 2026 amendment exists (outside 2024/25 scope, confirm dating)
- **cbidata.org entries:** 5

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1991-06 | Legislation | Law on the Bank of Slovenia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SI_CBL_1991-06_Law%20on%20the%20Bank%20of%20Slovenia.pdf) |
|  | 2002-07 | Legislation | Law on the Bank of Slovenia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SI_CBL_2002-07_Law%20on%20the%20Bank%20of%20Slovenia.pdf) |
|  | 2006 | Constitution | Constitution of Slovenia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SI_Constitution_2006_Constitution%20of%20Slovenia.pdf) |
|  | 2006-07 | Legislation | Law on the Bank of Slovenia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SI_CBL_2006-07_Law%20on%20the%20Bank%20of%20Slovenia.pdf) |
| ★ | 2011-07 | Amendment | Law on the Bank of Slovenia | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SI_CBLA_2011-07_Law%20on%20the%20Bank%20of%20Slovenia.pdf) |

<a id="zaf"></a>
## South Africa (ZAF)

- **Central bank:** South African Reserve Bank (SARB)
- **Name in Excel / cbidata.org:** South Africa
- **Language:** English
- **Group:** dual-law
- **Consolidated statute (official):**
  - South African Reserve Bank Act 90 of 1989 (SARB compilation PDF) — <https://www.resbank.co.za/content/dam/sarb/what-we-do/banknotes-and-coin/SA%20Reserve%20Bank%20Act%2090%20of%201989.pdf> — build check: search result (not HTTP-checked)
- **Notes:** SARB compilation lists amendments only to 2003; Financial Sector Laws Amendment Act 23 of 2021 also amended the Act — check Government Gazette. Constitution ss. 223–225 (primary object); Financial Sector Regulation Act 2017 (Prudential Authority inside SARB) for II.3.
- **cbidata.org entries:** 21

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1956-12 | Reprint | South African Reserve Bank Act 1944 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLR_1956-12_South%20African%20Reserve%20Bank%20Act%201944.pdf) |
|  | 1960-03 | Amendment | South African Reserve Bank Amendment Act 1960 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1960-03_South%20African%20Reserve%20Bank%20Amendment%20Act%201960.pdf) |
|  | 1961-03 | Amendment | South African Reserve Bank Amendment Act 1961 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1961-03_South%20African%20Reserve%20Bank%20Amendment%20Act%201961.pdf) |
|  | 1970-10 | Amendment | General Law Further Amendment Act 1970 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1970-10_General%20Law%20Further%20Amendment%20Act%201970.pdf) |
|  | 1973-05 | Amendment | South African Reserve Bank Amendment Act 1973 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1973-05_South%20African%20Reserve%20Bank%20Amendment%20Act%201973.pdf) |
|  | 1977-06 | Amendment | South African Reserve Bank Amendment Act 1977 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1977-06_South%20African%20Reserve%20Bank%20Amendment%20Act%201977.pdf) |
|  | 1981-10 | Amendment | South African Reserve Bank Amendment Act 1981 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1981-10_South%20African%20Reserve%20Bank%20Amendment%20Act%201981.pdf) |
|  | 1984-03 | Amendment | South African Reserve Bank Amendment Act 1984 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1984-03_South%20African%20Reserve%20Bank%20Amendment%20Act%201984.pdf) |
|  | 1988-07 | Reprint | South African Reserve Bank Act 1944 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLR_1988-07_South%20African%20Reserve%20Bank%20Act%201944.pdf) |
|  | 1989-06 | Legislation | South African Reserve Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBL_1989-06_South%20African%20Reserve%20Bank%20Act%201989.pdf) |
|  | 1993-02 | Amendment | South African Reserve Bank Amendment Act 1993 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1993-02_South%20African%20Reserve%20Bank%20Amendment%20Act%201993.pdf) |
|  | 1996-03 | Amendment | South African Reserve Bank Amendment Act 1996 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1996-03_South%20African%20Reserve%20Bank%20Amendment%20Act%201996.pdf) |
|  | 1997-10 | Amendment | South African Reserve Bank Amendment Act 1997 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_1997-10_South%20African%20Reserve%20Bank%20Amendment%20Act%201997.pdf) |
|  | 2000-12 | Amendment | South African Reserve Bank Amendment Act 2000 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_2000-12_South%20African%20Reserve%20Bank%20Amendment%20Act%202000.pdf) |
|  | 2003-05 | Amendment | South African Reserve Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_2003-05_South%20African%20Reserve%20Bank%20Act%201989.pdf) |
|  | 2003-05 | Reprint | South African Reserve Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLR_2003-05_South%20African%20Reserve%20Bank%20Act%201989.pdf) |
|  | 2005 | Constitution | Constitution of South Africa | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_Constitution_2005_Constitution%20of%20South%20Africa.pdf) |
|  | 2010-09 | Amendment | South African Reserve Bank Act 2010 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLA_2010-09_South%20African%20Reserve%20Bank%20Act%202010.pdf) |
|  | 2014-02 | Reprint | South African Reserve Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLR_2014-02_South%20African%20Reserve%20Bank%20Act%201989.pdf) |
|  | 2019-03 | Reprint | South African Reserve Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLR_2019-03_South%20African%20Reserve%20Bank%20Act%201989.pdf) |
| ★ | 2023-05 | Reprint | South African Reserve Bank Act 1989 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ZA_CBLR_2023-05_South%20African%20Reserve%20Bank%20Act%201989.pdf) |

<a id="esp"></a>
## Spain (ESP)

- **Central bank:** Banco de España
- **Name in Excel / cbidata.org:** Spain
- **Language:** Spanish
- **Group:** euro area
- **Consolidated statute (official):**
  - Ley 13/1994 de Autonomía del Banco de España (BOE consolidado) — <https://www.boe.es/buscar/act.php?id=BOE-A-1994-12553> — build check: 200
- **Notes:** BOE consolidated text has a 'Análisis' tab listing every amending norm with dates.
- **cbidata.org entries:** 7

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1946-12 | Legislation | Ley de Ordenación Bancaria de 31 de diciembre de 1946 | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_CBL_1946-12_Ley%20de%20Ordenación%20Bancaria%20de%2031%20de%20diciembre%20de%201946%20(SPA).pdf) |
|  | 1962-06 | Reprint | Decreto-ley 18 1962 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_CBLR_1962-06_Decreto-ley%2018%201962.pdf) |
|  | 1980-06 | Legislation | Ley 30 1980 de 21 de junio por la que se regulan los órganos rectores del Banco de España | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_CBL_1980-06_Ley%2030%201980%20de%2021%20de%20junio%20por%20la%20que%20se%20regulan%20los%20órganos%20rectores%20del%20Banco%20de%20España%20(SPA).pdf) |
|  | 1992 | Constitution | Spanish Constitution | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_Constitution_1992_Spanish%20Constitution.pdf) |
|  | 1994-06 | Legislation | Ley 13 1994 de 1 de junio de Autonomía del Banco de España | Spanish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_CBL_1994-06_Ley%2013%201994%20de%201%20de%20junio%20de%20Autonomía%20del%20Banco%20de%20España%20(SPA).pdf) |
|  | 2014-12 | Reprint | Ley 13 1994 de 1 de junio de Autonomía del Banco de España | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_CBLR_2014-12_Ley%2013%201994%20de%201%20de%20junio%20de%20Autonomía%20del%20Banco%20de%20España.pdf) |
| ★ | 2023-11 | Reprint | Ley 13 1994 de 1 de junio de Autonomía del Banco de España | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/ES_CBLR_2023-11_Ley%2013%201994%20de%201%20de%20junio%20de%20Autonomía%20del%20Banco%20de%20España.pdf) |

<a id="swe"></a>
## Sweden (SWE)

- **Central bank:** Sveriges riksbank
- **Name in Excel / cbidata.org:** Sweden
- **Language:** Swedish
- **Group:** EU non-euro
- **Consolidated statute (official):**
  - Lag (2022:1568) om Sveriges riksbank (Riksdagen SFS) — <https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-20221568-om-sveriges-riksbank_sfs-2022-1568/> — build check: 200
- **Notes:** New Act coded as 2022 reform (in force 1 Jan 2023) — evidence for the dating hypothesis. Instrument of Government ch. 9 also relevant.
- **cbidata.org entries:** 43

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1966-07 | Reprint | The Sveriges Riksbank Act 1934 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_1966-07_The%20Sveriges%20Riksbank%20Act%201934.pdf) |
|  | 1974 | Constitution | Constitution of Sweden | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_Constitution_1974_Constitution%20of%20Sweden.pdf) |
|  | 1989-01 | Reprint | The Sveriges Riksbank Act 1934 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_1989-01_The%20Sveriges%20Riksbank%20Act%201934%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1994-01 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_1994-01_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 1995-07 | Amendment | The Sveriges Riksbank Act 1988 | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1995-07_The%20Sveriges%20Riksbank%20Act%201988%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1998-11 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1998-11_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).pdf) |
|  | 1998-11Bis | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1998-11Bis_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 1998-12 | Amendment | The Sveriges Riksbank Act 1988 (From ECB Draft) | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1998-12_The%20Sveriges%20Riksbank%20Act%201988%20(From%20ECB%20Draft).pdf) |
|  | 1999-01 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_1999-01_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 1999-04 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1999-04_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 1999-06 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1999-06_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 1999-12 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_1999-12_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2000-04 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2000-04_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2000-04Bis | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2000-04Bis_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2000-05 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2000-05_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2002-12 | Amendment | The Sveriges Riksbank Act 1988 (SWE) Bis | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2002-12_The%20Sveriges%20Riksbank%20Act%201988%20(SWE)%20Bis.pdf) |
|  | 2002-12 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2002-12_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2003-04 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2003-04_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2003-04Bis | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2003-04Bis_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2003-11 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2003-11_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2004-05 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2004-05_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2004-05Bis | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2004-05Bis_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2004-07 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2004-07_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2004-12 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2004-12_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2006-06 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2006-06_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2008-04 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2008-04_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2008-07 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2008-07_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 2009-05 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2009-05_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2009-06 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2009-06_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2010-06 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2010-06_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 2010-06 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2010-06_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2010-12 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2010-12_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2010-12Bis | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2010-12Bis_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2011-01 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2011-01_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 2011-03 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2011-03_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2011-03Bis | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2011-03Bis_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2011-05 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2011-05_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2011-06 | Amendment | The Sveriges Riksbank Act 1988 | Swedish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLA_2011-06_The%20Sveriges%20Riksbank%20Act%201988%20(SWE).PDF) |
|  | 2012 | Constitution | Constitution of Sweden | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_Constitution_2012_Constitution%20of%20Sweden.pdf) |
|  | 2012-07 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2012-07_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 2015-01 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2015-01_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
|  | 2016-02 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2016-02_The%20Sveriges%20Riksbank%20Act%201988.pdf) |
| ★ | 2022-11 | Reprint | The Sveriges Riksbank Act 1988 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/SE_CBLR_2022-11_The%20Sveriges%20Riksbank%20Act%201988.pdf) |

<a id="che"></a>
## Switzerland (CHE)

- **Central bank:** Swiss National Bank (SNB)
- **Name in Excel / cbidata.org:** Switzerland
- **Language:** German/French/Italian/English
- **Group:** —
- **Consolidated statute (official):**
  - National Bank Act (NBA), SR 951.11 (Fedlex) — <https://www.fedlex.admin.ch/eli/cc/2004/221/en> — build check: 200
- **Notes:** Constitution art. 99. Supervision by FINMA (II.3).
- **cbidata.org entries:** 25

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1921-04 | Legislation | Federal Act of the Swiss National Bank 1921 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBL_1921-04_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201921%20(FRA).pdf) |
|  | 1936-11 | Amendment | Federal Act of the Swiss National Bank 1921 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1936-11_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201921.pdf) |
|  | 1937-12 | Amendment | Federal Act of the Swiss National Bank 1921 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1937-12_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201921%20(FRA).pdf) |
|  | 1939-09 | Amendment | Federal Act of the Swiss National Bank 1921 | French | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1939-09_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201921%20(FRA).pdf) |
|  | 1953-12 | Legislation | Federal Act of the Swiss National Bank 1953 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBL_1953-12_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953.pdf) |
|  | 1976-11 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1976-11_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 1978-12 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1978-12_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 1991 | Constitution | Constitution of Switzerland | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_Constitution_1991_Constitution%20of%20Switzerland.pdf) |
|  | 1992-10 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1992-10_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 1997-04 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1997-04_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 1997-06 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1997-06_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 1998-03 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1998-03_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 1999-12 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_1999-12_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 2003-06 | Amendment | Federal Act of the Swiss National Bank 1953 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_2003-06_Federal%20Act%20of%20the%20Swiss%20National%20Bank%201953%20(ITA).pdf) |
|  | 2003-10 | Legislation | Federal Act of the Swiss National Bank 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBL_2003-10_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003.pdf) |
|  | 2005-06 | Amendment | Federal Act of the Swiss National Bank 2003 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_2005-06_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003%20(ITA).pdf) |
|  | 2006-10 | Amendment | Federal Act of the Swiss National Bank 2003 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_2006-10_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003%20(ITA).pdf) |
|  | 2007-06 | Amendment | Federal Act of the Swiss National Bank 2003 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_2007-06_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003%20(ITA).pdf) |
|  | 2009 | Constitution | Constitution of Switzerland | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_Constitution_2009_Constitution%20of%20Switzerland.pdf) |
|  | 2009-01 | Reprint | Federal Act of the Swiss National Bank 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLR_2009-01_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003.pdf) |
|  | 2011-09 | Amendment | Federal Act of the Swiss National Bank 2003 | Italian | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLA_2011-09_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003%20(ITA).pdf) |
|  | 2012-03 | Reprint | Federal Act of the Swiss National Bank 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLR_2012-03_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003.pdf) |
|  | 2016-01 | Reprint | Federal Act of the Swiss National Bank 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLR_2016-01_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003.pdf) |
|  | 2021-08 | Reprint | Federal Act of the Swiss National Bank 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLR_2021-08_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003.pdf) |
| ★ | 2023-10 | Reprint | Federal Act of the Swiss National Bank 2003 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/CH_CBLR_2023-10_Federal%20Act%20of%20the%20Swiss%20National%20Bank%202003.pdf) |

<a id="tur"></a>
## Turkey (TUR)

- **Central bank:** Central Bank of the Republic of Türkiye (CBRT)
- **Name in Excel / cbidata.org:** Turkey
- **Language:** Turkish
- **Group:** —
- **Consolidated statute (official):**
  - Law 1211 on the CBRT (mevzuat.gov.tr PDF) — <https://www.mevzuat.gov.tr/mevzuatmetin/1.5.1211.pdf> — build check: 200
- **Notes:** Decree-laws (KHK) and presidential decrees amended the law (2018 coded as reform). Lead: 2024–2025 amendments.
- **cbidata.org entries:** 28

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1929-06 | Amendment | Law on the Replacement of Notes | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1929-06_Law%20on%20the%20Replacement%20of%20Notes%20(TUR).pdf) |
|  | 1930-06 | Legislation | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBL_1930-06_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1943-06 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1943-06_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1948-02 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1948-02_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1948-07 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1948-07_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1949-05 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1949-05_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1955-04 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1955-04_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1955-05 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1955-05_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1956-06 | Amendment | Law on Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1956-06_Law%20on%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1970-01 | Legislation | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBL_1970-01_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 1970-01 | Legislation | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBL_1970-01_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 1970-01 | Legislation | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBL_1970-01_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1970-06 | Amendment | Law on the Central Bank of the Republic of Turkey | English* | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1970-06_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(Google%20Translated%20to%20ENG).pdf) |
|  | 1984-12 | Amendment | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1984-12_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1986-05 | Amendment | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1986-05_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1990-04 | Amendment | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1990-04_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1994-04 | Amendment | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1994-04_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 1996-08 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_1996-08_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 1999-06 | Amendment | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLA_1999-06_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 2001-04 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2001-04_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 2004 | Constitution | Constitution of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_Constitution_2004_Constitution%20of%20Turkey.pdf) |
|  | 2008-01 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2008-01_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 2012-06 | Reprint | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2012-06_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 2013-06 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2013-06_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 2013-06 | Reprint | Law on the Central Bank of the Republic of Turkey | Turkish | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2013-06_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey%20(TUR).pdf) |
|  | 2017-01 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2017-01_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
|  | 2019-07 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2019-07_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |
| ★ | 2022-01 | Reprint | Law on the Central Bank of the Republic of Turkey | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/TR_CBLR_2022-01_Law%20on%20the%20Central%20Bank%20of%20the%20Republic%20of%20Turkey.pdf) |

<a id="gbr"></a>
## United Kingdom (GBR)

- **Central bank:** Bank of England
- **Name in Excel / cbidata.org:** United Kingdom
- **Language:** English
- **Group:** dual-law
- **Consolidated statute (official):**
  - Bank of England Act 1998 (legislation.gov.uk) — <https://www.legislation.gov.uk/ukpga/1998/11/contents> — build check: 202 (accepted; opens in browser)
- **Notes:** Dual-law: Financial Services Act 2012 (PRA, FPC), Financial Services and Markets Act 2023. legislation.gov.uk shows 'changes to legislation' pending — use the timeline view.
- **cbidata.org entries:** 20

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1694-07 | Legislation | The Charter of Bank of the England Act 1694 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBL_1694-07_The%20Charter%20of%20Bank%20of%20the%20England%20Act%201694.pdf) |
|  | 1861 | Reprint | The Charter of the Bank of England Act 1694 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_1861_The%20Charter%20of%20the%20Bank%20of%20England%20Act%201694.pdf) |
|  | 1946-02 | Legislation | Bank of England Act 1946 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBL_1946-02_Bank%20of%20England%20Act%201946.pdf) |
|  | 1987-05 | Amendment | Banking Act 1987 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLA_1987-05_Banking%20Act%201987.pdf) |
|  | 1992 | Constitution | United Kingdom Constitution | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_Constitution_1992_United%20Kingdom%20Constitution.pdf) |
|  | 1998-04 | Legislation | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBL_1998-04_Bank%20of%20England%20Act%201998.pdf) |
|  | 2009-02 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2009-02_Bank%20of%20England%20Act%201998.pdf) |
|  | 2012-12 | Reprint | Financial Services Act 2012 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2012-12_Financial%20Services%20Act%202012.pdf) |
|  | 2012-12 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2012-12_Bank%20of%20England%20Act%201998.pdf) |
|  | 2013-04 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2013-04_Bank%20of%20England%20Act%201998.pdf) |
|  | 2013-06 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2013-06_Bank%20of%20England%20Act%201998.pdf) |
|  | 2014-01 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2014-01_Bank%20of%20England%20Act%201998.pdf) |
|  | 2014-03 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2014-03_Bank%20of%20England%20Act%201998.pdf) |
|  | 2017-03 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2017-03_Bank%20of%20England%20Act%201998.pdf) |
|  | 2017-11 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2017-11_Bank%20of%20England%20Act%201998.pdf) |
|  | 2018-01 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2018-01_Bank%20of%20England%20Act%201998.pdf) |
|  | 2018-10 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2018-10_Bank%20of%20England%20Act%201998.pdf) |
|  | 2020-12 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2020-12_Bank%20of%20England%20Act%201998.pdf) |
|  | 2021-06 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2021-06_Bank%20of%20England%20Act%201998.pdf) |
| ★ | 2023-06 | Reprint | Bank of England Act 1998 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/GB_CBLR_2023-06_Bank%20of%20England%20Act%201998.pdf) |

<a id="usa"></a>
## United States of America (USA)

- **Central bank:** Board of Governors of the Federal Reserve System
- **Name in Excel / cbidata.org:** United States of America / United States
- **Language:** English
- **Group:** dual-law
- **Consolidated statute (official):**
  - Federal Reserve Act (Board's annotated text) — <https://www.federalreserve.gov/aboutthefed/fract.htm> — build check: 200
  - 12 U.S.C. ch. 3 (Cornell LII mirror of the US Code) — <https://www.law.cornell.edu/uscode/text/12/chapter-3> — build check: not HTTP-checked
- **Notes:** cbidata.org label is 'United States'; Excel is 'United States of America' (USA).
- **cbidata.org entries:** 56

| ★/⚑ | Year-Month | Type | Title | Language | PDF |
|---|---|---|---|---|---|
|  | 1787 | Constitution | US Constitution | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_Constitution_1787_US%20Constitution.pdf) |
|  | 1791 | Constitution | US Constitution | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_Constitution_1791_US%20Constitution.pdf) |
|  | 1913-12 | Legislation | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBL_1913-12_Federal%20Reserve%20Act%201913.pdf) |
|  | 1915-06 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_1915-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1917-08 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_1917-08_Federal%20Reserve%20Act%201913.pdf) |
|  | 1918-11 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_1918-11_Federal%20Reserve%20Act%201913.pdf) |
|  | 1920-02 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_1920-02_Federal%20Reserve%20Act%201913.pdf) |
|  | 1921-01 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_1921-01_Federal%20Reserve%20Act%201913.pdf) |
|  | 1923-10 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1923-10_Federal%20Reserve%20Act%201913.pdf) |
|  | 1923-12 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1923-12_Federal%20Reserve%20Act%201913.pdf) |
|  | 1932-02 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1932-02_Federal%20Reserve%20Act%201913.pdf) |
|  | 1932-02Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1932-02Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1933-03 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1933-03_Federal%20Reserve%20Act%201913.pdf) |
|  | 1933-05 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1933-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 1933-05Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1933-05Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-01 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-01_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-04 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-04_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-04Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-04Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-05 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-06Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-06Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-06Quarter | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-06Quarter_Federal%20Reserve%20Act%201913.pdf) |
|  | 1934-06Ter | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1934-06Ter_Federal%20Reserve%20Act%201913.pdf) |
|  | 1935-01 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1935-01_Federal%20Reserve%20Act%201913.pdf) |
|  | 1935-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1935-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1943-03 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1943-03_Federal%20Reserve%20Act%201913.pdf) |
|  | 1945-03 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1945-03_Federal%20Reserve%20Act%201913.pdf) |
|  | 1945-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1945-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1947-02 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1947-02_Federal%20Reserve%20Act%201913.pdf) |
|  | 1947-02Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1947-02Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1949-12 | Amendment | Federal Reserve Act 1913 Amendments 1946-1949 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1949-12_Federal%20Reserve%20Act%201913%20Amendments%201946-1949.pdf) |
|  | 1958-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1958-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1960-05 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1960-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 1960-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1960-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1962-05 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1962-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 1962-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1962-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1962-06Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1962-06Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1964-05 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1964-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 1964-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1964-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1964-06Bis | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1964-06Bis_Federal%20Reserve%20Act%201913.pdf) |
|  | 1965-01 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1965-01_Federal%20Reserve%20Act%201913.pdf) |
|  | 1967-03 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1967-03_Federal%20Reserve%20Act%201913.pdf) |
|  | 1967-05 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1967-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 1968-04 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1968-04_Federal%20Reserve%20Act%201913.pdf) |
|  | 1976-09 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1976-09_Federal%20Reserve%20Act%201913.pdf) |
|  | 1977-06 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1977-06_Federal%20Reserve%20Act%201913.pdf) |
|  | 1977-07 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1977-07_Federal%20Reserve%20Act%201913.pdf) |
|  | 1977-11 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1977-11_Federal%20Reserve%20Act%201913.pdf) |
|  | 1979-10 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1979-10_Federal%20Reserve%20Act%201913.pdf) |
|  | 1979-11 | Amendment | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_1979-11_Federal%20Reserve%20Act%201913.pdf) |
|  | 1992 | Constitution | US Constitution | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_Constitution_1992_US%20Constitution.pdf) |
|  | 2010-07 | Amendment | Dodd-Frank Wall Street Reform and Consumer Protection Act | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLA_2010-07_Dodd-Frank%20Wall%20Street%20Reform%20and%20Consumer%20Protection%20Act.pdf) |
|  | 2010-07 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_2010-07_Federal%20Reserve%20Act%201913.pdf) |
|  | 2018-05 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_2018-05_Federal%20Reserve%20Act%201913.pdf) |
|  | 2018-12 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_2018-12_Federal%20Reserve%20Act%201913.pdf) |
| ★ | 2022-12 | Reprint | Federal Reserve Act 1913 | English | [pdf](https://raw.githubusercontent.com/DRomelli/cbidata/main/legislations/files/US_CBLR_2022-12_Federal%20Reserve%20Act%201913.pdf) |

<a id="hkg"></a>
## Hong Kong SAR (HKG)

- **Central bank:** Hong Kong Monetary Authority (HKMA)
- **Name in Excel / cbidata.org:** (not in Romelli)
- **Language:** English/Chinese
- **Group:** —
- **Consolidated statute (official):**
  - Exchange Fund Ordinance, Cap. 66 (eLegislation) — <https://www.elegislation.gov.hk/hk/cap66> — build check: 200
  - Banking Ordinance, Cap. 155 (eLegislation) — <https://www.elegislation.gov.hk/hk/cap155> — build check: 200
  - Linked Exchange Rate System (HKMA) — <https://www.hkma.gov.hk/eng/key-functions/money/linked-exchange-rate-system/> — build check: 200
- **Not in Romelli's dataset.** Coded from scratch for 2023, 2024, 2025 (`not_in_romelli: true`, `cbie_*_ref` empty for 2023). HKMA is established by the Financial Secretary under the Exchange Fund Ordinance (Cap. 66, s. 5A); the Monetary Authority is appointed by the Financial Secretary. Supervision under the Banking Ordinance (Cap. 155). Monetary policy = currency board (Linked Exchange Rate System), with the objective set by the Financial Secretary (letter of 'Monetary Policy Objective'). Many questions fit badly (no board in the usual sense; Exchange Fund Advisory Committee is advisory; no lending-to-government framework); answer with the option matching the legal text and document the fit problem in `note`. Results are flagged **not comparable** with Romelli countries.

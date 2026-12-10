#!/usr/bin/env python3
"""Merge work/<ISO3>/<year>.json into the deliverables, in Romelli's layout.

Usage
  python -I build_output.py --work WORK_DIR [--out OUT_DIR] [--years 2024,2025] [--allow-partial]

Writes to OUT_DIR (default WORK_DIR/output):
  cbie_2024_2025.xlsx  sheets: "CBI data" (the 64 official columns, same order; legacy-index
                       columns empty), "Evidence" (re-coded or flagged cells), "Amendment checks",
                       "Run log" (from WORK_DIR/state.json)
  cbie_2024_2025.csv   the "CBI data" sheet
  report.md            reforms, cells needing review, Hong Kong caveat, cbie_index 2023 -> 2025
Rows: 42 countries x years, plus Hong Kong SAR x {2023} + years. Every file must have its
"computed" block filled (run compute_index.py first). Without --allow-partial, a missing
country-year is an error (exit 1); with it, missing rows are listed in report.md.
"""
import argparse, csv, json, os, sys

try:
    import openpyxl
except ImportError:  # `python -I` hides the user site-packages, where pip --user puts openpyxl
    import site
    sys.path.append(site.getusersitepackages())
    import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(os.path.dirname(HERE), "references")
QJ = json.load(open(os.path.join(REF, "questions.json"), encoding="utf-8"))
QKEYS = [q for d in QJ["dimensions"] for q in d["questions"]]
LEGACY = {"cbie_gmt", "cbie_cwn_lvau", "cbie_cwn_lvaw", "cbie_cwne", "cbie_cbiconstitution"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out")
    ap.add_argument("--years", default="2024,2025")
    ap.add_argument("--allow-partial", action="store_true")
    a = ap.parse_args()
    years = [int(y) for y in a.years.split(",")]
    out = a.out or os.path.join(a.work, "output")
    os.makedirs(out, exist_ok=True)

    with open(os.path.join(REF, "benchmark-2023.csv"), encoding="utf-8") as f:
        rd = csv.DictReader(f); header = rd.fieldnames; bench = {r["iso_a3"]: r for r in rd}
    targets = [(iso, y) for iso in sorted(bench) for y in years] + [("HKG", y) for y in [2023] + years]

    docs, missing, errors = [], [], []
    for iso, y in targets:
        p = os.path.join(a.work, iso, f"{y}.json")
        if not os.path.exists(p):
            missing.append(f"{iso} {y}"); continue
        d = json.load(open(p, encoding="utf-8"))
        if d["computed"].get("cbie_index") is None:
            errors.append(f"{iso} {y}: computed block empty — run compute_index.py"); continue
        docs.append(d)
    if errors or (missing and not a.allow_partial):
        for e in errors: print("ERROR", e)
        if missing and not a.allow_partial: print("ERROR missing country-years:", ", ".join(missing))
        return 1

    data = []
    for d in docs:
        row = {"country": d["country"], "year": d["year"], "iso_a3": d["iso_a3"], "imf_country_code": d["imf_country_code"]}
        row |= {q: d["questions"][q]["score"] for q in QKEYS}
        row |= d["computed"]
        data.append([None if h in LEGACY else row.get(h) for h in header])

    wb = openpyxl.Workbook()
    ws = wb.active; ws.title = "CBI data"; ws.append(header)
    for r in data: ws.append(r)
    ev = wb.create_sheet("Evidence")
    ev.append(["country", "iso_a3", "year", "question", "item", "score", "option", "basis", "quote", "url",
               "confidence", "carried_forward", "needs_review", "note", "accessed"])
    am = wb.create_sheet("Amendment checks")
    am.append(["country", "iso_a3", "year", "amended", "enacted_on", "in_force_on", "source", "url", "accessed", "result"])
    review, reforms = [], []
    for d in docs:
        acc = ";".join(s.get("accessed", "") for s in d["statutes"])
        for q in QKEYS:
            c = d["questions"][q]
            if not c["carried_forward"] or c["needs_review"] or c["confidence"] != "high":
                ev.append([d["country"], d["iso_a3"], d["year"], q, QJ["questions"][q]["item"], c["score"], c["option"],
                           c["basis"], c["quote"], c["url"], c["confidence"], c["carried_forward"], c["needs_review"],
                           c["note"], acc])
            if c["needs_review"]:
                review.append(f"{d['iso_a3']} {d['year']} `{q}` ({c['confidence']}): {c['note'] or c['basis']}")
        ac = d["amendment_check"]
        for s in ac["sources_checked"]:
            am.append([d["country"], d["iso_a3"], d["year"], ac["amended"], ac["enacted_on"], ac["in_force_on"],
                       s.get("source"), s.get("url"), s.get("accessed"), s.get("result")])
        if d["computed"].get("cbie_index_ref") == 1:
            dims = [k[:-4] for k, v in d["computed"].items() if k.endswith("_ref") and k != "cbie_index_ref" and v == 1]
            reforms.append(f"{d['country']} {d['year']}: dimensions {', '.join(dims)} (enacted {ac['enacted_on']})")
    rl = wb.create_sheet("Run log")
    rl.append(["started", "ended", "countries", "notes"])
    sp = os.path.join(a.work, "state.json")
    if os.path.exists(sp):
        for r in json.load(open(sp, encoding="utf-8")).get("runs", []):
            rl.append([r.get("started"), r.get("ended"), ", ".join(r.get("countries", [])), r.get("notes")])
    tag = "_".join(str(y) for y in years)
    wb.save(os.path.join(out, f"cbie_{tag}.xlsx"))
    with open(os.path.join(out, f"cbie_{tag}.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)

    idx = {(d["iso_a3"], d["year"]): d["computed"]["cbie_index"] for d in docs}
    names = {d["iso_a3"]: d["country"] for d in docs} | {k: v["country"] for k, v in bench.items()}
    R = [f"# CBIE update {years[0]}–{years[-1]} — run report\n",
         f"Rows built: **{len(docs)}** of {len(targets)}." + (f" Missing: {', '.join(missing)}." if missing else "") + "\n",
         "## Countries with statute reforms\n", *(f"- {x}" for x in reforms or ["none"]),
         "\n## Cells needing review\n", *(f"- {x}" for x in review or ["none"]),
         "\n## Hong Kong SAR caveat\n",
         "Hong Kong SAR is **not in Romelli's dataset**. Its 2023–2025 rows were coded from scratch by this skill "
         "(Exchange Fund Ordinance Cap. 66, Banking Ordinance Cap. 155, Linked Exchange Rate System) and are flagged "
         "`not_in_romelli`. Many questions fit a currency board badly; treat its values as **not comparable** with the other 42.\n",
         "## cbie_index, 2023 → " + str(years[-1]) + "\n",
         "| Country | ISO3 | 2023 (official) | " + " | ".join(str(y) for y in years) + " | Δ |",
         "|---|---|---|" + "---|" * len(years) + "---|"]
    for iso in sorted(set(bench) | {"HKG"}):
        b = float(bench[iso]["cbie_index"]) if iso in bench else idx.get((iso, 2023))
        vals = [idx.get((iso, y)) for y in years]
        last = vals[-1]
        delta = f"{last - b:+.4f}" if (last is not None and b is not None) else "—"
        b_s = (f"{b:.4f}" if b is not None else "—") + ("" if iso in bench else " (skill)")
        R.append(f"| {names.get(iso, 'Hong Kong SAR')} | {iso} | {b_s} | " +
                 " | ".join(f"{v:.4f}" if v is not None else "—" for v in vals) + f" | {delta} |")
    open(os.path.join(out, "report.md"), "w", encoding="utf-8").write("\n".join(R) + "\n")
    print(f"OK rows={len(docs)} missing={len(missing)} out={out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

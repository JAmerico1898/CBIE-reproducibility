#!/usr/bin/env python3
"""CBIE aggregation: 42 question scores -> 6 dimensions, index, reform dummies.

Usage
  python -I compute_index.py --selftest [--benchmark CSV]
      Recompute cbie_<dim> and cbie_index for every row of benchmark-2023.csv from the
      official question scores; fail if any differs by more than 0.001.
  python -I compute_index.py WORKFILE.json [--prev PREV.json] [--benchmark CSV]
      Fill the "computed" block of a work file in place. The previous year (for the _ref
      dummies) is, in order: --prev; <same folder>/<year-1>.json; the benchmark row for
      (iso_a3, year-1). With no previous year (Hong Kong 2023) the _ref fields stay null.
  python -I compute_index.py --init ISO3 YEAR --out PATH [--country NAME] [--prev PREV.json]
      Write a carried-forward work file for ISO3/YEAR from the previous year's 42 scores
      (benchmark row or PREV.json). Workers then edit only the questions that changed.

Formulas (references/aggregation.md): dimension = simple mean of its unrounded question
scores; index = simple mean of the six unrounded dimensions; dimensions and index are
rounded to 4 decimals for storage. Exit code 1 on any failure.
"""
import argparse, csv, json, os, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(os.path.dirname(HERE), "references")
QJ = json.load(open(os.path.join(REF, "questions.json"), encoding="utf-8"))
DIMS = [(d["column"], d["questions"]) for d in QJ["dimensions"]]
QKEYS = [q for _, qs in DIMS for q in qs]
TOL = 0.001
DEFAULT_BENCH = os.path.join(REF, "benchmark-2023.csv")


def aggregate(scores):
    """scores: {question_key: float}. Returns dict of dims + index, rounded to 4 dp."""
    dims = {}
    for col, qs in DIMS:
        dims[col] = sum(float(scores[q]) for q in qs) / len(qs)
    out = {c: round(v, 4) for c, v in dims.items()}
    out["cbie_index"] = round(sum(dims.values()) / len(dims), 4)
    return out


def ref_dummies(cur, prev):
    """1 if any question of the dimension changed vs previous year, else 0."""
    if prev is None:
        return {f"{c}_ref": None for c, _ in DIMS} | {"cbie_index_ref": None}
    same = lambda q: abs(float(cur[q]) - float(prev[q])) < 1e-9
    out = {f"{c}_ref": int(any(not same(q) for q in qs)) for c, qs in DIMS}
    out["cbie_index_ref"] = int(any(out.values()))
    return out


def load_bench(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def bench_scores(rows, iso, year):
    for r in rows:
        if r["iso_a3"] == iso and int(r["year"]) == int(year):
            return r, {q: float(r[q]) for q in QKEYS}
    return None, None


def selftest(bench):
    rows = load_bench(bench)
    worst, fails = 0.0, []
    for r in rows:
        got = aggregate({q: float(r[q]) for q in QKEYS})
        for col in [c for c, _ in DIMS] + ["cbie_index"]:
            d = abs(got[col] - float(r[col]))
            worst = max(worst, d)
            if d > TOL:
                fails.append(f"{r['country']} {col}: official {r[col]} computed {got[col]}")
    countries = len({r["iso_a3"] for r in rows})
    print(f"selftest: {len(rows)} rows, {countries} countries, 7 checks each "
          f"({len(rows) * 7} comparisons); max |diff| = {worst:.6f}; tolerance {TOL}")
    if fails:
        print("FAIL:"); print("\n".join(fails))
        return 1
    print("PASS: every cbie_<dim> and cbie_index reproduced within +/-0.001")
    return 0


def prev_scores_for(doc, path, prev_arg, bench):
    if prev_arg:
        p = json.load(open(prev_arg, encoding="utf-8"))
        return {q: p["questions"][q]["score"] for q in QKEYS}
    sib = os.path.join(os.path.dirname(os.path.abspath(path)), f"{int(doc['year']) - 1}.json")
    if os.path.exists(sib):
        p = json.load(open(sib, encoding="utf-8"))
        return {q: p["questions"][q]["score"] for q in QKEYS}
    _, s = bench_scores(load_bench(bench), doc["iso_a3"], int(doc["year"]) - 1)
    return s


def compute_file(path, prev_arg, bench):
    doc = json.load(open(path, encoding="utf-8"))
    missing = [q for q in QKEYS if q not in doc.get("questions", {}) or doc["questions"][q].get("score") is None]
    if missing:
        print(f"FAIL: {path}: missing scores for {', '.join(missing)}"); return 1
    cur = {q: doc["questions"][q]["score"] for q in QKEYS}
    prev = prev_scores_for(doc, path, prev_arg, bench)
    comp = aggregate(cur) | ref_dummies(cur, prev)
    doc["computed"] = comp
    with open(path, "w", encoding="utf-8") as f:
        json.dump(doc, f, indent=2, ensure_ascii=False)
    changed = [q for q in QKEYS if prev is not None and abs(cur[q] - prev[q]) > 1e-9]
    print(f"OK {doc['iso_a3']} {doc['year']}: cbie_index={comp['cbie_index']} "
          f"cbie_index_ref={comp['cbie_index_ref']} changed={changed or 'none'}")
    return 0


def label_for(q, score):
    for o in QJ["questions"][q]["options"]:
        if abs(o["score"] - score) < 1e-9:
            return o["label"]
    if any(abs(v - score) < 1e-9 for v in QJ["questions"][q]["observed_variants"]):
        return "(data-observed value, not printed in codebook — see codebook.md data note)"
    return "(value not in codebook)"


def init_file(iso, year, out, country, prev_arg, bench):
    tpl = json.load(open(os.path.join(os.path.dirname(HERE), "templates", "country_year.json"), encoding="utf-8"))
    if prev_arg:
        p = json.load(open(prev_arg, encoding="utf-8"))
        prev = {q: p["questions"][q]["score"] for q in QKEYS}
        country = country or p["country"]; imf = p.get("imf_country_code")
        src = f"{os.path.basename(prev_arg)}"
    else:
        row, prev = bench_scores(load_bench(bench), iso, int(year) - 1)
        if row is None:
            print(f"FAIL: no baseline for {iso} {int(year) - 1} in benchmark; pass --prev"); return 1
        country = country or row["country"]; imf = int(row["imf_country_code"])
        src = f"benchmark-2023.csv ({iso} {int(year) - 1})"
    tpl.update(country=country, iso_a3=iso, imf_country_code=imf, year=int(year), mode="COLLECT",
               not_in_romelli=(iso == "HKG"))
    tpl["questions"] = {q: {"score": prev[q], "option": label_for(q, prev[q]),
                            "basis": f"carried forward from {src}", "quote": "", "url": "",
                            "confidence": "high", "carried_forward": True, "needs_review": False, "note": ""}
                        for q in QKEYS}
    tpl["computed"] = {k: None for k in tpl["computed"]}
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(tpl, f, indent=2, ensure_ascii=False)
    print(f"OK initialised {out} from {src} ({date.today().isoformat()})")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("workfile", nargs="?", help="work/<iso3>/<year>.json to compute in place")
    ap.add_argument("--selftest", action="store_true", help="reproduce official 2023 dims/index from official question scores")
    ap.add_argument("--benchmark", default=DEFAULT_BENCH, help="path to benchmark-2023.csv")
    ap.add_argument("--prev", help="previous-year work file (overrides automatic lookup)")
    ap.add_argument("--init", nargs=2, metavar=("ISO3", "YEAR"), help="create a carried-forward work file")
    ap.add_argument("--out", help="output path for --init")
    ap.add_argument("--country", help="country name for --init (default: from baseline)")
    a = ap.parse_args()
    if a.selftest:
        return selftest(a.benchmark)
    if a.init:
        if not a.out:
            ap.error("--init needs --out")
        return init_file(a.init[0].upper(), a.init[1], a.out, a.country, a.prev, a.benchmark)
    if a.workfile:
        return compute_file(a.workfile, a.prev, a.benchmark)
    ap.print_help(); return 1


if __name__ == "__main__":
    sys.exit(main())

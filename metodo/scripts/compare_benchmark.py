#!/usr/bin/env python3
"""TRAIN: cell-by-cell comparison of blind 2023 re-coding against the official 2023 values.

Usage
  python -I compare_benchmark.py --train-dir WORK/train [--out WORK/train/diff-report.md]
                                 [--countries ARG,BRA,...] [--gate 0.95]

Reads every <train-dir>/<ISO3>/2023.json, compares each of the 42 question scores with
references/benchmark-2023.csv (agreement = |skill - author| < 0.005) and writes a markdown
report: overall agreement, by question, by dimension, by country, and the list of mismatches
sorted by question (with the skill's basis so the adjudicator can re-read the article).
--countries restricts to a subset (regression pass). --gate makes the exit code 1 when
overall agreement is below the threshold. Exit code 1 also when no file is found.
"""
import argparse, csv, glob, json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(os.path.dirname(HERE), "references")
QJ = json.load(open(os.path.join(REF, "questions.json"), encoding="utf-8"))
DIM_OF = {q: d["column"] for d in QJ["dimensions"] for q in d["questions"]}
QKEYS = list(DIM_OF)


def pct(a, n):
    return f"{100 * a / n:.1f}%" if n else "—"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train-dir", required=True)
    ap.add_argument("--out")
    ap.add_argument("--benchmark", default=os.path.join(REF, "benchmark-2023.csv"))
    ap.add_argument("--countries", help="comma-separated ISO3 subset")
    ap.add_argument("--gate", type=float, help="fail (exit 1) below this overall agreement, e.g. 0.95")
    a = ap.parse_args()

    bench = {r["iso_a3"]: r for r in csv.DictReader(open(a.benchmark, encoding="utf-8"))}
    want = set(a.countries.upper().split(",")) if a.countries else None
    files = sorted(glob.glob(os.path.join(a.train_dir, "*", "2023.json")))
    rows, mism = [], []
    for f in files:
        d = json.load(open(f, encoding="utf-8"))
        iso = d["iso_a3"]
        if iso not in bench or (want and iso not in want):
            continue
        for q in QKEYS:
            s = d["questions"][q]["score"]; o = float(bench[iso][q])
            ok = abs(float(s) - o) < 0.005
            rows.append((iso, q, ok))
            if not ok:
                c = d["questions"][q]
                mism.append((q, iso, o, s, c.get("basis", ""), c.get("confidence", "")))
    if not rows:
        print("FAIL: no TRAIN files found for the requested countries"); return 1

    n, agree = len(rows), sum(r[2] for r in rows)
    byq, byd, byc = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0])
    for iso, q, ok in rows:
        for m, k in ((byq, q), (byd, DIM_OF[q]), (byc, iso)):
            m[k][0] += ok; m[k][1] += 1
    L = [f"# TRAIN diff report — blind 2023 re-coding vs official CBIE 2023\n",
         f"Countries compared: **{len(byc)}**{' (subset)' if want else ''} · cells: **{n}** · "
         f"agreement: **{pct(agree, n)}** ({agree}/{n}) · mismatches: **{n - agree}**\n"]
    if a.gate is not None:
        L.append(f"Gate {a.gate:.0%}: **{'PASS' if agree / n >= a.gate else 'FAIL'}**\n")
    L += ["## By dimension\n", "| Dimension | Agreement | Cells |", "|---|---|---|"]
    L += [f"| `{k}` | {pct(*v)} | {v[1]} |" for k, v in byd.items()]
    L += ["\n## By question (worst first)\n", "| Question | Item | Agreement | Mismatches |", "|---|---|---|---|"]
    L += [f"| `{k}` | {QJ['questions'][k]['item']} | {pct(*v)} | {v[1] - v[0]} |"
          for k, v in sorted(byq.items(), key=lambda kv: kv[1][0] / kv[1][1])]
    L += ["\n## By country (worst first)\n", "| ISO3 | Agreement | Mismatches |", "|---|---|---|"]
    L += [f"| {k} | {pct(*v)} | {v[1] - v[0]} |" for k, v in sorted(byc.items(), key=lambda kv: kv[1][0] / kv[1][1])]
    L += ["\n## Mismatches (sorted by question) — adjudicate each into bin (a) misread, (b) author convention, (c) suspected author error\n",
          "| Question | ISO3 | Author | Skill | Skill basis | Conf. | Bin |", "|---|---|---|---|---|---|---|"]
    order = {q: i for i, q in enumerate(QKEYS)}
    for q, iso, o, s, b, c in sorted(mism, key=lambda m: (order[m[0]], m[1])):
        L.append(f"| `{q}` | {iso} | {o:g} | {s:g} | {str(b).replace('|', '/')[:120]} | {c} | |")
    out = a.out or os.path.join(a.train_dir, "diff-report.md")
    open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"countries={len(byc)} cells={n} agreement={agree / n:.4f} mismatches={n - agree} report={out}")
    if a.gate is not None and agree / n < a.gate:
        print(f"GATE FAIL: {agree / n:.4f} < {a.gate}"); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

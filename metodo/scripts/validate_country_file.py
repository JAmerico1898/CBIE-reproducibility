#!/usr/bin/env python3
"""Schema check of one CBIE work file (work/<iso3>/<year>.json or work/train/<iso3>/2023.json).

Usage
  python -I validate_country_file.py FILE.json [FILE2.json ...]

Checks: header fields; mode TRAIN|COLLECT; all 42 question keys present and no extras;
score in the allowed set of that question (printed options + data-observed variants, which
raise a warning); option label filled; evidence fields (basis always; quote <= 50 words and
url when the cell was re-coded); confidence high|medium|low, low => needs_review; TRAIN cells
never carried forward; COLLECT has at least one source checked; amended => enacted_on;
Hong Kong rows not_in_romelli=true. Exit code 1 if any file fails.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
QJ = json.load(open(os.path.join(os.path.dirname(HERE), "references", "questions.json"), encoding="utf-8"))
QKEYS = [q for d in QJ["dimensions"] for q in d["questions"]]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
COMPUTED = ["cbie_board", "cbie_policy", "cbie_obj", "cbie_lending", "cbie_finindep", "cbie_report", "cbie_index",
            "cbie_board_ref", "cbie_policy_ref", "cbie_obj_ref", "cbie_lending_ref", "cbie_finindep_ref",
            "cbie_report_ref", "cbie_index_ref"]


def validate(path):
    err, warn = [], []
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        return [f"cannot parse JSON: {e}"], []
    for k in ("country", "iso_a3", "imf_country_code", "year", "mode", "not_in_romelli", "statutes",
              "amendment_check", "questions", "computed"):
        if k not in d:
            err.append(f"missing top-level field '{k}'")
    if err:
        return err, warn
    if d["mode"] not in ("TRAIN", "COLLECT"):
        err.append(f"mode must be TRAIN or COLLECT, got {d['mode']!r}")
    if not re.fullmatch(r"[A-Z]{3}", str(d["iso_a3"])):
        err.append("iso_a3 must be 3 upper-case letters")
    if not isinstance(d["year"], int) or not 2023 <= d["year"] <= 2030:
        err.append("year must be an integer 2023-2030")
    if d["iso_a3"] == "HKG" and d["not_in_romelli"] is not True:
        err.append("Hong Kong rows must have not_in_romelli: true")
    if d["iso_a3"] != "HKG" and d["not_in_romelli"] is not False:
        err.append("not_in_romelli must be false for Romelli countries")
    if d["iso_a3"] != "HKG" and d["imf_country_code"] in (None, ""):
        err.append("imf_country_code missing")

    st = d["statutes"]
    if not st or not all(s.get("title") and s.get("consolidated_url") for s in st):
        err.append("statutes: at least one entry with title and consolidated_url")
    for s in st:
        if s.get("accessed") and not DATE.match(s["accessed"]):
            err.append(f"statutes.accessed not YYYY-MM-DD: {s['accessed']!r}")

    ac = d["amendment_check"]
    for k in ("amended", "enacted_on", "in_force_on", "sources_checked"):
        if k not in ac:
            err.append(f"amendment_check.{k} missing")
    if d["mode"] == "COLLECT":
        sc = ac.get("sources_checked") or []
        real = [s for s in sc if s.get("source") and s.get("url") and s.get("result")]
        if not real:
            err.append("COLLECT: amendment_check.sources_checked needs >= 1 entry with source, url, result")
        for s in sc:
            if not DATE.match(str(s.get("accessed", ""))):
                err.append(f"sources_checked '{s.get('source')}': accessed must be YYYY-MM-DD")
        if ac.get("amended") is True and not ac.get("enacted_on"):
            err.append("amended=true requires enacted_on (dating rule: enactment/publication)")
        if ac.get("amended") is False and any(not d["questions"].get(q, {}).get("carried_forward", True) for q in QKEYS):
            warn.append("amended=false but some cells are re-coded (carried_forward=false) — explain in note")

    qs = d["questions"]
    extra = sorted(set(qs) - set(QKEYS))
    miss = [q for q in QKEYS if q not in qs]
    if miss: err.append(f"missing questions ({len(miss)}): {', '.join(miss)}")
    if extra: err.append(f"unknown question keys: {', '.join(extra)}")
    for q in QKEYS:
        if q not in qs:
            continue
        c, spec = qs[q], QJ["questions"][q]
        s = c.get("score")
        if not isinstance(s, (int, float)) or isinstance(s, bool):
            err.append(f"{q}: score missing or not a number"); continue
        printed = [o["score"] for o in spec["options"]]
        if not any(abs(s - v) < 1e-9 for v in printed):
            if any(abs(s - v) < 1e-9 for v in spec["observed_variants"]):
                warn.append(f"{q}: {s} is a data-observed value not printed in the codebook (allowed; see codebook.md)")
            else:
                err.append(f"{q} ({spec['item']}): score {s} not in allowed set {printed + spec['observed_variants']}")
        for k in ("option", "basis", "confidence", "carried_forward", "needs_review"):
            if k not in c or c[k] in ("", None):
                err.append(f"{q}: '{k}' empty")
        if c.get("confidence") not in ("high", "medium", "low"):
            err.append(f"{q}: confidence must be high|medium|low")
        if c.get("confidence") == "low" and c.get("needs_review") is not True:
            err.append(f"{q}: confidence low requires needs_review true")
        if d["mode"] == "TRAIN" and c.get("carried_forward") is not False:
            err.append(f"{q}: TRAIN cells must be coded from the law (carried_forward false)")
        if c.get("carried_forward") is False:
            if not c.get("url"):
                err.append(f"{q}: re-coded cell needs url")
            if not c.get("quote") and c.get("confidence") != "low" and "no provision" not in str(c.get("basis", "")).lower():
                err.append(f"{q}: re-coded cell needs quote (or basis stating 'no provision …' for silence)")
        if len(str(c.get("quote", "")).split()) > 50:
            err.append(f"{q}: quote longer than 50 words")

    comp = d["computed"]
    if set(comp) != set(COMPUTED):
        err.append("computed block must have exactly the 14 keys of the template")
    return err, warn


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        e, w = validate(f)
        for x in w: print(f"WARN {f}: {x}")
        if e:
            bad += 1
            for x in e: print(f"ERROR {f}: {x}")
            print(f"FAIL {f}: {len(e)} error(s)")
        else:
            print(f"PASS {f} (42/42 questions, {len(w)} warning(s))")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

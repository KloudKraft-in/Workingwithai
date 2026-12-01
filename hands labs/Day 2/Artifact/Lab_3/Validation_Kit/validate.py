#!/usr/bin/env python3
import argparse, csv, json, os, re, sys

SPECS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "specs")

def load_specs():
    specs = {}
    if os.path.isdir(SPECS_DIR):
        for fn in sorted(os.listdir(SPECS_DIR)):
            if fn.endswith(".json"):
                data = json.load(open(os.path.join(SPECS_DIR, fn)))
                specs[data["lab_id"]] = data
    return specs

def has_fill(text):
    return bool(re.search(r"<<\s*FILL[^>]*>>", text, re.I))

def validate_d2l3(work_dir, spec):
    results = []
    def add(vid, label, pts, max_pts, critical=False, note=""):
        tag = "PASS" if pts == max_pts else ("PART" if pts > 0 else "FAIL")
        crit = " [CRITICAL]" if critical else ""
        msg = f"[{tag}]{crit} {vid}: {label} ({pts}/{max_pts} pts)" + (f" — {note}" if note else "")
        results.append((vid, tag, pts, max_pts, critical, msg))

    req = spec["required_files"]
    missing = [f for f in req if not os.path.isfile(os.path.join(work_dir, f))]
    add("V01", "All four submission files exist", 1 if not missing else 0, 1, True,
        "all present" if not missing else f"missing: {', '.join(missing)}")
    if missing:
        return results

    files_txt = {f: open(os.path.join(work_dir, f)).read() for f in req}
    fill_hits = [f for f, t in files_txt.items() if has_fill(t)]
    add("V02", "No <<FILL>> placeholders remain", 2 if not fill_hits else 0, 2, True,
        "clean" if not fill_hits else f"found in: {', '.join(fill_hits)}")

    # V03, V04, V05: persona-prompts.md
    pp = files_txt["persona-prompts.md"]
    sections = ["Baseline", "SRE", "Production Support", "DBA", "Cloud Engineer"]
    sec_texts = {}
    for idx, s in enumerate(sections):
        nxt = sections[idx + 1] if idx + 1 < len(sections) else None
        pat = rf"##\s*{re.escape(s)}\s*\n(.*?)" + (rf"(?=\n##\s*{re.escape(nxt)})" if nxt else r"\Z")
        m = re.search(pat, pp, re.S | re.I)
        sec_texts[s] = m.group(1).strip() if m else ""

    with_scen = sum(1 for s in sections if re.search(r"checkout|85%|database connection timeout|30 minutes", sec_texts[s], re.I) and len(sec_texts[s]) >= 40)
    add("V03", "Five prompts written (baseline + four personas) with the scenario/question", 4 if with_scen == 5 else int(4 * with_scen / 5), 4, True, f"{with_scen}/5 complete")

    you_are_ok = sum(1 for s in sections[1:] if re.search(r"\bYou are\b", sec_texts[s], re.I))
    add("V04", "Four persona prompts assign a role with 'You are'", 3 if you_are_ok == 4 else int(3 * you_are_ok / 4), 3, True, f"{you_are_ok}/4 matched")

    role_words_ok = all(re.search(w, sec_texts[s], re.I) for s, w in [("SRE", r"\bSRE\b"), ("Production Support", r"Production Support"), ("DBA", r"\bDBA\b"), ("Cloud Engineer", r"\bCloud\b")])
    add("V05", "Persona prompts name the right role words (SRE, Production Support, DBA, Cloud)", 1 if role_words_ok else 0, 1)

    # V06, V07, V08: persona-comparison.csv
    rows = list(csv.DictReader(open(os.path.join(work_dir, "persona-comparison.csv"))))
    exp_personas = {"Baseline", "SRE", "Production Support", "DBA", "Cloud Engineer"}
    valid_rows = []
    for r in rows:
        p = r.get("persona", "").strip()
        fa = r.get("first_action_recommended", "").strip()
        mf = r.get("main_focus", "").strip()
        ui = r.get("unique_insight", "").strip()
        try:
            q = float(r.get("quality_1to5", ""))
            bq = float(r.get("baseline_quality_1to5", ""))
            scores_ok = 1 <= q <= 5 and 1 <= bq <= 5
        except ValueError:
            scores_ok = False
        if p in exp_personas and len(fa) >= 8 and len(mf) >= 5 and len(ui) >= 10 and scores_ok:
            valid_rows.append((p, mf, q, bq))

    add("V06", "Comparison table complete: five personas with scores and insights", 4 if len(valid_rows) >= 5 else int(4 * len(valid_rows) / 5), 4, True, f"{len(valid_rows)}/5 complete")

    distinct_focus = len({r[1].lower() for r in valid_rows})
    add("V07", "Roles produced at least three different focus areas", 2 if distinct_focus >= 3 else (1 if distinct_focus == 2 else 0), 2, False, f"{distinct_focus} distinct focus values")

    ge_base = sum(1 for r in valid_rows if r[0] != "Baseline" and r[2] >= r[3])
    add("V08", "At least three personas scored >= the baseline", 1 if ge_base >= 3 else 0, 1, False, f"{ge_base}/4 >= baseline")

    # V09: context-effect.md
    ce = files_txt["context-effect.md"]
    ce_ok = all(re.search(rf"{lbl}\s*:\s*\S.{{15,}}", ce, re.I) for lbl in ["Without context", "With context", "Difference"]) and bool(re.search(r"SQL Server|IIS|Windows Server|200", ce, re.I))
    add("V09", "Context effect and improvement summary are written", 2 if ce_ok else 0, 2)

    # V10: improvement-summary.md
    imp = files_txt["improvement-summary.md"]
    diffs_ok = all(re.search(rf"Difference\s*{i}\s*:\s*\S.{{15,}}", imp, re.I) for i in (1, 2, 3))
    qual_ok = bool(re.search(r"Quality change\s*:\s*\S.{15,}", imp, re.I))
    add("V10", "Three concrete differences and a quality conclusion", 2 if (diffs_ok and qual_ok) else (1 if (diffs_ok or qual_ok) else 0), 2)

    return results

def main():
    specs = load_specs()
    ap = argparse.ArgumentParser()
    ap.add_argument("lab_id", nargs="?")
    ap.add_argument("work_dir", nargs="?")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--report")
    args = ap.parse_args()

    if args.list:
        print("Available labs:")
        for k, v in specs.items():
            print(f"  {k}  -  {v['title']}")
        sys.exit(0)

    if not args.lab_id or not args.work_dir or args.lab_id not in specs:
        print("Usage: python3 validate.py <lab_id> <work_dir> [--report file]")
        sys.exit(2)

    spec = specs[args.lab_id]
    res = validate_d2l3(args.work_dir, spec)
    earned = sum(r[2] for r in res)
    total = sum(r[3] for r in res)
    pct = round(100 * earned / total) if total else 0
    crit_ok = all(r[2] == r[3] for r in res if r[4])
    passed = pct >= spec["pass_mark"] and crit_ok

    lines = [f"Lab: {spec['title']} ({args.lab_id})", f"Work folder: {os.path.abspath(args.work_dir)}", ""]
    lines += [r[5] for r in res]
    lines += ["", f"SCORE: {earned}/{total} ({pct}%)", f"RESULT: {'PASS' if passed else 'FAIL'}"]
    out = "\n".join(lines)
    print(out)
    if args.report:
        open(args.report, "w").write(out + "\n")
    sys.exit(0 if passed else 1)

if __name__ == "__main__":
    main()

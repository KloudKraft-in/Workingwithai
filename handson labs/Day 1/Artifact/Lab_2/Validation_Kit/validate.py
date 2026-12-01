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

def validate_d1l2(work_dir, spec):
    results = []
    def add(vid, label, pts, max_pts, critical=False, note=""):
        tag = "PASS" if pts == max_pts else ("PART" if pts > 0 else "FAIL")
        crit = " [CRITICAL]" if critical else ""
        msg = f"[{tag}]{crit} {vid}: {label} ({pts}/{max_pts} pts)" + (f" — {note}" if note else "")
        results.append((vid, tag, pts, max_pts, critical, msg))

    req = spec["required_files"]
    missing = [f for f in req if not os.path.isfile(os.path.join(work_dir, f))]
    add("V01", "All five submission files exist", 1 if not missing else 0, 1, True,
        "all present" if not missing else f"missing: {', '.join(missing)}")
    if missing:
        return results

    files_txt = {f: open(os.path.join(work_dir, f)).read() for f in req}
    fill_hits = [f for f, t in files_txt.items() if "<<FILL" in t]
    add("V02", "No <<FILL>> placeholders remain", 2 if not fill_hits else 0, 2, True,
        "clean" if not fill_hits else f"found in: {', '.join(fill_hits)}")

    sm = files_txt["summaries.md"]
    s101 = re.search(r"##\s*TKT-101\s*\n(.*?)(?=\n##\s|\Z)", sm, re.S | re.I)
    s103 = re.search(r"##\s*TKT-103\s*\n(.*?)(?=\n##\s|\Z)", sm, re.S | re.I)
    s105 = re.search(r"##\s*TKT-105\s*\n(.*?)(?=\n##\s|\Z)", sm, re.S | re.I)
    k1 = bool(s101 and re.search(r"payment|checkout", s101.group(1), re.I))
    k3 = bool(s103 and re.search(r"finance|month-end", s103.group(1), re.I))
    k5 = bool(s105 and re.search(r"admin|login|security", s105.group(1), re.I))
    v03_pts = sum([k1, k3, k5])
    add("V03", "Summaries keep the key fact of each ticket", v03_pts, 3, False, f"TKT-101={k1}, TKT-103={k3}, TKT-105={k5}")

    c_rows = list(csv.DictReader(open(os.path.join(work_dir, "classification.csv"))))
    exp_p = {"TKT-101": "P1", "TKT-102": "P3", "TKT-103": "P2", "TKT-104": "P4", "TKT-105": "P1", "TKT-106": "P4"}
    p_ok = sum(1 for r in c_rows if r.get("priority", "").strip().upper() == exp_p.get(r.get("ticket_id", "").strip()))
    add("V04", "Priority assigned per the matrix for all six tickets", 4 if p_ok == 6 else int(4 * p_ok / 6), 4, True, f"{p_ok}/6 matched")

    allowed_cats = {"Application", "Hardware", "Performance", "Security", "Request"}
    cat_ok = sum(1 for r in c_rows if r.get("category", "").strip() in allowed_cats and len(r.get("reason", "").strip()) >= 15)
    add("V05", "Category is from the allowed list and each reason is written (15+ chars)", 2 if cat_ok == 6 else (1 if cat_ok >= 3 else 0), 2, False, f"{cat_ok}/6 valid")

    ts = files_txt["troubleshooting.md"]
    m_steps = re.search(r"##\s*Steps\s*\n(.*?)(?=\n##\s|\Z)", ts, re.S | re.I)
    steps_txt = m_steps.group(1).strip() if m_steps else ""
    step_lines = [l for l in steps_txt.splitlines() if re.match(r"^\s*\d+[\.\)]\s+", l)]
    add("V06", "At least five numbered troubleshooting steps", 2 if len(step_lines) >= 5 else (1 if len(step_lines) >= 3 else 0), 2, False, f"{len(step_lines)} steps")

    kw_ok = all(re.search(k, steps_txt, re.I) for k in (r"nginx", r"log", r"upstream|backend"))
    add("V07", "Steps mention nginx, logs and upstream/backend", 1 if kw_ok else 0, 1)

    m_risk = re.search(r"##\s*Risky steps\s*\n(.*)", ts, re.S | re.I)
    risk_txt = m_risk.group(1).strip() if m_risk else ""
    risk_ok = bool(re.search(r"restart|change|reload|stop|delete|config", risk_txt, re.I)) and bool(re.search(r"check|verify|status|before|first", risk_txt, re.I)) and len(risk_txt) >= 30
    add("V08", "Risky steps are identified with a check", 1 if risk_ok else 0, 1)

    r_rows = {r.get("question_id", "").strip(): r for r in csv.DictReader(open(os.path.join(work_dir, "retrieval.csv")))}
    r1_ok = r_rows.get("R1", {}).get("found_in_document", "").strip().upper() == "Y" and "error.log" in r_rows.get("R1", {}).get("answer", "").lower()
    r2_ok = r_rows.get("R2", {}).get("found_in_document", "").strip().upper() == "Y" and "15" in r_rows.get("R2", {}).get("answer", "") and "platform" in r_rows.get("R2", {}).get("answer", "").lower()
    r3_ok = r_rows.get("R3", {}).get("found_in_document", "").strip().upper() == "N" and "NOT FOUND IN DOCUMENT" in r_rows.get("R3", {}).get("answer", "").upper()
    v09_ok = sum([r1_ok, r2_ok, r3_ok])
    add("V09", "Retrieval: found/not-found correct and answers grounded in the runbook", 4 if v09_ok == 3 else int(4 * v09_ok / 3), 4, True, f"R1={r1_ok}, R2={r2_ok}, R3={r3_ok}")

    p_rows = {r.get("task_id", "").strip(): r for r in csv.DictReader(open(os.path.join(work_dir, "pattern-selection.csv")))}
    exp_pat = {"P1": "Summarization", "P2": "Classification", "P3": "Generation", "P4": "Retrieval", "P5": "Classification", "P6": "Summarization"}
    pat_ok = sum(1 for tid, ep in exp_pat.items() if p_rows.get(tid, {}).get("best_pattern", "").strip() == ep and len(p_rows.get(tid, {}).get("why", "").strip()) >= 10)
    add("V10", "Pattern selection: each of the six tasks mapped to the correct pattern", 4 if pat_ok == 6 else int(4 * pat_ok / 6), 4, True, f"{pat_ok}/6 matched")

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
    res = validate_d1l2(args.work_dir, spec)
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

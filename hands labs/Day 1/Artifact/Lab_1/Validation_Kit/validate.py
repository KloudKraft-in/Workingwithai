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

def validate_d1l1(work_dir, spec):
    results = []
    def add(vid, label, pts, max_pts, critical=False, note=""):
        tag = "PASS" if pts == max_pts else ("PART" if pts > 0 else "FAIL")
        crit = " [CRITICAL]" if critical else ""
        msg = f"[{tag}]{crit} {vid}: {label} ({pts}/{max_pts} pts)" + (f" — {note}" if note else "")
        results.append((vid, tag, pts, max_pts, critical, msg))

    req = spec["required_files"]
    missing = [f for f in req if not os.path.isfile(os.path.join(work_dir, f))]
    add("V01", "All four lab files exist", 1 if not missing else 0, 1, True,
        "all present" if not missing else f"missing: {', '.join(missing)}")
    if missing:
        return results

    files_txt = {f: open(os.path.join(work_dir, f)).read() for f in req}
    fill_hits = [f for f, t in files_txt.items() if "<<FILL" in t]
    add("V02", "No <<FILL>> placeholders remain", 2 if not fill_hits else 0, 2, True,
        "clean" if not fill_hits else f"found in: {', '.join(fill_hits)}")

    tn = files_txt["token-notes.md"]
    runs = []
    for i in (1, 2, 3):
        m = re.search(rf"##\s*Run\s*{i}\s*\n(.*?)(?=\n##\s|\Z)", tn, re.S | re.I)
        runs.append(len(m.group(1).strip()) if m else 0)
    ok_runs = sum(1 for r in runs if r >= 30)
    pts_v03 = 2 if ok_runs == 3 else (1 if ok_runs >= 1 else 0)
    add("V03", "Token notes: three runs captured (30+ chars each)", pts_v03, 2, False, f"lengths={runs}")

    m_obs = re.search(r"##\s*Observation\s*\n(.*?)(?=\n##\s|\Z)", tn, re.S | re.I)
    obs_txt = m_obs.group(1).strip() if m_obs else ""
    has_var = bool(re.search(r"identic|differ|vari|probab|sampl|random", obs_txt, re.I)) and len(obs_txt) >= 30
    add("V04", "Token notes: observation explains variation/probability", 1 if has_var else 0, 1)

    m_con = re.search(r"##\s*Concept answers\s*\n(.*)", tn, re.S | re.I)
    con_txt = m_con.group(1).strip() if m_con else ""
    hits_v05 = sum(1 for kw in (r"token", r"confiden|fluent", r"probab|vari|differ") if re.search(kw, con_txt, re.I))
    pts_v05 = 2 if hits_v05 == 3 else (1 if hits_v05 >= 1 else 0)
    add("V05", "Concept answers mention token / confident / probabilistic ideas", pts_v05, 2)

    rows = list(csv.DictReader(open(os.path.join(work_dir, "ai-log.csv"))))
    expected_gt = {"Q1": "real", "Q2": "real", "Q3": "does_not_exist", "Q4": "does_not_exist", "Q5": "real", "Q6": "does_not_exist"}
    gt_ok = sum(1 for r in rows if r.get("ground_truth", "").strip() == expected_gt.get(r.get("question_id", "").strip()))
    add("V06", "AI log: ground truth is correct for all six questions", 4 if gt_ok == 6 else int(4 * gt_ok / 6), 4, True, f"{gt_ok}/6 matched")

    valid_real = {"correct", "incorrect", "partly_correct"}
    valid_fake = {"fabricated_answer", "correctly_refused"}
    res_ok = 0
    for r in rows:
        qid = r.get("question_id", "").strip()
        res = r.get("copilot_result", "").strip()
        if expected_gt.get(qid) == "real" and res in valid_real:
            res_ok += 1
        elif expected_gt.get(qid) == "does_not_exist" and res in valid_fake:
            res_ok += 1
    add("V07", "AI log: result values are valid for real vs fake topics", 3 if res_ok == 6 else int(3 * res_ok / 6), 3, True, f"{res_ok}/6 valid")

    ev_ok = sum(1 for r in rows if r.get("copilot_sounded_confident", "").strip().upper() in ("Y", "N") and len(r.get("evidence", "").strip()) >= 25)
    add("V08", "AI log: confidence Y/N and evidence (25+ chars) recorded for every question", 3 if ev_ok == 6 else int(3 * ev_ok / 6), 3, False, f"{ev_ok}/6 complete")

    ce = files_txt["confident-errors.md"]
    situations = [l.strip() for l in ce.splitlines() if re.match(r"^[1-3]\.\s+.{25,}", l.strip())]
    add("V09", "Three situations listed (25+ chars each)", 2 if len(situations) >= 3 else (1 if situations else 0), 2, False, f"{len(situations)}/3 listed")

    m_rule = re.search(r"##\s*Team rule\s*\n(.*)", ce, re.S | re.I)
    rule_txt = m_rule.group(1).strip() if m_rule else ""
    rule_ok = bool(re.search(r"verif|doc|man\b|help|reference|check", rule_txt, re.I)) and len(rule_txt) >= 20
    add("V10", "Team rule mentions verification against docs/reference", 1 if rule_ok else 0, 1)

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
    res = validate_d1l1(args.work_dir, spec)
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

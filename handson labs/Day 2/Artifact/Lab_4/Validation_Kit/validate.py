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

def validate_d2l4(work_dir, spec):
    results = []
    def add(vid, label, pts, max_pts, critical=False, note=""):
        tag = "PASS" if pts == max_pts else ("PART" if pts > 0 else "FAIL")
        crit = " [CRITICAL]" if critical else ""
        msg = f"[{tag}]{crit} {vid}: {label} ({pts}/{max_pts} pts)" + (f" — {note}" if note else "")
        results.append((vid, tag, pts, max_pts, critical, msg))

    req = spec["required_files"]
    missing = [f for f in req if not os.path.isfile(os.path.join(work_dir, f))]
    add("V01", "All submission files exist", 1 if not missing else 0, 1, True,
        "all present" if not missing else f"missing: {', '.join(missing)}")
    if missing:
        return results

    files_txt = {f: open(os.path.join(work_dir, f)).read() for f in req}
    fill_hits = [f for f, t in files_txt.items() if has_fill(t)]
    add("V02", "No <<FILL>> placeholders remain", 2 if not fill_hits else 0, 2, True,
        "clean" if not fill_hits else f"found in: {', '.join(fill_hits)}")

    # V03 & V04: foundry-config.md
    fc = files_txt["foundry-config.md"]
    fc_ok = len(fc.strip()) >= 40 and bool(re.search(r"system", fc, re.I)) and bool(re.search(r"never invent|only the incident notes", fc, re.I))
    add("V03", "Foundry configuration recorded", 2 if fc_ok else 0, 2, True)

    t_m = re.search(r"temperature\s*[:=\-]?\s*(0(?:\.\d+)?)", fc, re.I)
    temp_ok = bool(t_m) and (0.0 <= float(t_m.group(1)) <= 0.5)
    add("V04", "Temperature is low (0 - 0.5)", 1 if temp_ok else 0, 1, False, f"temp={t_m.group(1)}" if t_m else "not found")

    # V05 & V06: incident-report.json
    req_keys = ["incident_id", "severity", "summary", "impact", "root_cause", "actions", "status", "confidence"]
    json_ok = False
    grounded_ok = False
    try:
        jdata = json.loads(files_txt["incident-report.json"])
        if isinstance(jdata, dict) and all(k in jdata for k in req_keys) and isinstance(jdata["actions"], list) and len(jdata["actions"]) >= 1:
            json_ok = True
            jstr = json.dumps(jdata)
            g_hits = sum(1 for pat in [r"INC-3301", r"index|CHG-7420", r"Resolved"] if re.search(pat, jstr, re.I))
            grounded_ok = (g_hits == 3)
    except Exception:
        pass
    add("V05", "incident-report.json is valid JSON and follows the schema", 5 if json_ok else 0, 5, True)
    add("V06", "JSON is grounded in the notes (INC-3301, index/CHG-7420, Resolved)", 2 if grounded_ok else 0, 2, True)

    # V07: parse-output.txt
    po = files_txt["parse-output.txt"]
    po_ok = bool(re.search(r"PARSE OK", po)) and bool(re.search(r"INC-3301", po))
    add("V07", "parse_report.py output pasted (PARSE OK and INC-3301)", 2 if po_ok else 0, 2)

    # V08 & V09: rca-report.md
    rca = files_txt["rca-report.md"]
    headings = ["Summary", "Impact", "Timeline", "Root Cause", "Resolution", "Preventive Actions"]
    h_ok = 0
    for idx, h in enumerate(headings):
        nxt = headings[idx + 1] if idx + 1 < len(headings) else None
        pat = rf"##\s*{re.escape(h)}\s*\n(.*?)" + (rf"(?=\n##\s*{re.escape(nxt)})" if nxt else r"\Z")
        m = re.search(pat, rca, re.S | re.I)
        if m and len(m.group(1).strip()) >= 15:
            h_ok += 1
    add("V08", "RCA has all six headings with content", 4 if h_ok == 6 else int(4 * h_ok / 6), 4, True, f"{h_ok}/6 headings")

    tl_m = re.search(r"##\s*Timeline\s*\n(.*?)(?=\n##\s*Root Cause)", rca, re.S | re.I)
    tl_txt = tl_m.group(1) if tl_m else ""
    tl_rows = [ln for ln in tl_txt.splitlines() if "|" in ln and not re.match(r"^\s*\|?\s*[-: ]+\|", ln) and not re.search(r"\bTime\b.*\bEvent\b", ln, re.I)]
    add("V09", "RCA timeline is a table (Time | Event) with 4+ rows", 2 if len(tl_rows) >= 4 else 0, 2, False, f"{len(tl_rows)} rows")

    # V10: troubleshooting-table.md
    tt = files_txt["troubleshooting-table.md"]
    has_cols = all(re.search(c, tt, re.I) for c in ["Step", "Command", "Expected result", "Risk", "Owner"])
    tt_rows = [ln for ln in tt.splitlines() if "|" in ln and not re.match(r"^\s*\|?\s*[-: ]+\|", ln) and not re.search(r"\bStep\b.*\bCommand\b", ln, re.I)]
    add("V10", "Troubleshooting table has the five columns and 6+ rows", 3 if (has_cols and len(tt_rows) >= 6) else 0, 3, True, f"{len(tt_rows)} rows")

    # V11 & V12: consistency-check.csv
    crows = list(csv.DictReader(open(os.path.join(work_dir, "consistency-check.csv"))))
    valid_c = [r for r in crows if r.get("run", "").strip() in {"1", "2", "3"} and r.get("valid_json", "").strip().upper() in {"Y", "N"} and r.get("same_keys_as_schema", "").strip().upper() in {"Y", "N"} and len(r.get("note", "").strip()) >= 5]
    y_runs = sum(1 for r in valid_c if r.get("valid_json", "").strip().upper() == "Y" and r.get("same_keys_as_schema", "").strip().upper() == "Y")
    add("V11", "Consistency table filled for three runs", 2 if len(valid_c) >= 3 else 0, 2)
    add("V12", "At least two runs produced valid JSON", 1 if y_runs >= 2 else 0, 1)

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
    res = validate_d2l4(args.work_dir, spec)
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

import csv
import json
import os
import re
import sys

ALLOWED_CATEGORIES = {"Access", "Network", "Database", "Application", "Infrastructure"}

REQUIRED_FILES = [
    "zeroshot.csv",
    "fewshot.csv",
    "accuracy-comparison.csv",
    "comparison.md",
    "refinement-prompts.md",
    "refinement-log.csv",
]

EXPECTED_LABELS = {
    "T01": "Access",
    "T02": "Network",
    "T03": "Database",
    "T04": "Application",
    "T05": "Infrastructure",
    "T06": "Database",
    "T07": "Access",
    "T08": "Network",
    "T09": "Application",
    "T10": "Database",
}


def load_ticket_rows(path):
    rows = {}
    if not os.path.isfile(path):
        return rows
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.lower().startswith("ticket_id") or line.lower().startswith("id,"):
                continue
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 2:
                tid = parts[0].upper()
                cat = parts[1]
                rows[tid] = cat
    return rows


def has_fill_placeholder(work_dir):
    for fname in REQUIRED_FILES:
        fpath = os.path.join(work_dir, fname)
        if os.path.isfile(fpath):
            with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                content = f.read()
                if "<<FILL" in content or ("<<" in content and ">>" in content):
                    return True, fname
    return False, None


def validate_d2l5(work_dir, report_path):
    results = []
    earned = 0
    total = 26

    missing = [fn for fn in REQUIRED_FILES if not os.path.isfile(os.path.join(work_dir, fn))]
    if not missing:
        earned += 1
        results.append("V01 All six submission files exist: PASS (1/1)")
    else:
        results.append(f"V01 All six submission files exist: FAIL (0/1) - missing: {', '.join(missing)}")

    fill_found, fill_file = has_fill_placeholder(work_dir)
    if not fill_found:
        earned += 2
        results.append("V02 No <<FILL>> placeholders remain: PASS (2/2)")
    else:
        results.append(f"V02 No <<FILL>> placeholders remain: FAIL (0/2) - found in {fill_file}")

    zs_rows = load_ticket_rows(os.path.join(work_dir, "zeroshot.csv"))
    fs_rows = load_ticket_rows(os.path.join(work_dir, "fewshot.csv"))

    zs_valid = len(zs_rows) == 10 and all(cat in ALLOWED_CATEGORIES for cat in zs_rows.values())
    if zs_valid:
        earned += 2
        results.append("V03 Zero-shot file has ten rows with allowed categories: PASS (2/2)")
    else:
        results.append(f"V03 Zero-shot file has ten rows with allowed categories: FAIL (0/2) - count={len(zs_rows)}")

    fs_valid = len(fs_rows) == 10 and all(cat in ALLOWED_CATEGORIES for cat in fs_rows.values())
    if fs_valid:
        earned += 2
        results.append("V04 Few-shot file has ten rows with allowed categories: PASS (2/2)")
    else:
        results.append(f"V04 Few-shot file has ten rows with allowed categories: FAIL (0/2) - count={len(fs_rows)}")

    fs_correct = sum(1 for tid, exp in EXPECTED_LABELS.items() if fs_rows.get(tid, "").lower() == exp.lower())
    zs_correct = sum(1 for tid, exp in EXPECTED_LABELS.items() if zs_rows.get(tid, "").lower() == exp.lower())
    if fs_correct >= 8:
        earned += 4
        results.append(f"V05 Few-shot accuracy is at least 80% against organisation rules: PASS (4/4) - {fs_correct}/10")
    else:
        results.append(f"V05 Few-shot accuracy is at least 80% against organisation rules: FAIL (0/4) - {fs_correct}/10")

    acc_path = os.path.join(work_dir, "accuracy-comparison.csv")
    v06_ok = False
    if os.path.isfile(acc_path):
        with open(acc_path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
            nums = re.findall(r"\b(?:10|[0-9])\b", text)
            if str(zs_correct) in nums and str(fs_correct) in nums:
                v06_ok = True
    if v06_ok:
        earned += 3
        results.append("V06 Reported correct counts match what your two files really score: PASS (3/3)")
    else:
        results.append(f"V06 Reported correct counts match what your two files really score: FAIL (0/3) - expected zs={zs_correct}, fs={fs_correct}")

    comp_path = os.path.join(work_dir, "comparison.md")
    comp_text = ""
    if os.path.isfile(comp_path):
        with open(comp_path, "r", encoding="utf-8", errors="replace") as f:
            comp_text = f.read().lower()
    has_ba = ("zero" in comp_text or "before" in comp_text) and ("few" in comp_text or "after" in comp_text)
    has_fix = any(k in comp_text for k in ["t06", "t10", "database", "counter", "example", "fix", "accuracy"])
    if len(comp_text.strip()) >= 80 and has_ba and has_fix:
        earned += 2
        results.append("V07 Comparison explains before/after and the biggest fix: PASS (2/2)")
    else:
        results.append("V07 Comparison explains before/after and the biggest fix: FAIL (0/2)")

    rp_path = os.path.join(work_dir, "refinement-prompts.md")
    rp_text = ""
    if os.path.isfile(rp_path):
        with open(rp_path, "r", encoding="utf-8", errors="replace") as f:
            rp_text = f.read()
    rp_low = rp_text.lower()
    has_v123 = ("version 1" in rp_low or "v1" in rp_low) and ("version 2" in rp_low or "v2" in rp_low) and ("version 3" in rp_low or "v3" in rp_low)
    has_fb = any(w in rp_low for w in ["feedback", "problem", "issue", "change", "improv", "fix"])
    if len(rp_text.strip()) >= 120 and has_v123 and has_fb:
        earned += 3
        results.append("V08 Three prompt versions written; versions 2 and 3 state the feedback applied: PASS (3/3)")
    else:
        results.append("V08 Three prompt versions written; versions 2 and 3 state the feedback applied: FAIL (0/3)")

    has_aud = any(w in rp_low for w in ["executive", "executives", "management", "manager", "audience"])
    has_fmt = any(w in rp_low for w in ["bullet", "bullets", "word", "format", "summary"])
    has_ver = any(w in rp_low for w in ["not confirmed", "confirm", "unconfirm", "uncertain", "verify", "verification"])
    if has_aud and has_fmt and has_ver:
        earned += 3
        results.append("V09 Version 3 is audience-aware, formatted and asks for verification: PASS (3/3)")
    else:
        results.append("V09 Version 3 is audience-aware, formatted and asks for verification: FAIL (0/3)")

    rl_path = os.path.join(work_dir, "refinement-log.csv")
    scores = []
    rl_lines = []
    if os.path.isfile(rl_path):
        with open(rl_path, "r", encoding="utf-8", errors="replace") as f:
            for raw in f:
                s = raw.strip()
                if not s or s.lower().startswith("iteration") or s.lower().startswith("version") or s.lower().startswith("step"):
                    continue
                rl_lines.append(s)
                found_scores = [int(x) for x in re.findall(r"\b([1-5])\b", s)]
                if found_scores:
                    scores.append(found_scores[0])

    if len(rl_lines) >= 3:
        earned += 2
        results.append("V10 Refinement log: three iterations with changes and observations: PASS (2/2)")
    else:
        results.append(f"V10 Refinement log: three iterations with changes and observations: FAIL (0/2) - rows={len(rl_lines)}")

    v11_ok = len(scores) >= 3 and scores[0] <= scores[1] <= scores[2] and scores[2] > scores[0]
    if v11_ok:
        earned += 2
        results.append(f"V11 Scores never go down and version 3 beats version 1: PASS (2/2) - scores={scores[:3]}")
    else:
        results.append(f"V11 Scores never go down and version 3 beats version 1: FAIL (0/2) - scores={scores}")

    pct = int(round((earned / total) * 100))
    status = "PASS" if pct >= 80 else "FAIL"

    report_lines = results + [f"SCORE: {pct}% ({earned}/{total})", f"RESULT: {status}"]
    report_content = "\n".join(report_lines) + "\n"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)

    print(report_content)


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--list":
        print("d2l5")
        return

    if len(sys.argv) < 3 or sys.argv[1] != "d2l5":
        print("Usage: python3 validate.py --list | python3 validate.py d2l5 <work-folder> [--report validation-report.txt]")
        sys.exit(1)

    work_dir = sys.argv[2]
    report_path = os.path.join(work_dir, "validation-report.txt")
    if "--report" in sys.argv:
        idx = sys.argv.index("--report")
        if idx + 1 < len(sys.argv):
            report_path = sys.argv[idx + 1]

    validate_d2l5(work_dir, report_path)


if __name__ == "__main__":
    main()

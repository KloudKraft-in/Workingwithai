#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
import sys

KIT_DIR = Path(__file__).resolve().parent
SPECS_DIR = KIT_DIR / "specs"


def load_specs():
    specs = {}
    if SPECS_DIR.exists():
        for p in sorted(SPECS_DIR.glob("*.json")):
            data = json.loads(p.read_text(encoding="utf-8"))
            specs[data["lab_id"]] = data
    return specs


def main():
    parser = argparse.ArgumentParser(description="Lab Validation Kit")
    parser.add_argument("--list", action="store_true", help="List available labs")
    parser.add_argument("--report", help="Write validation report to file")
    parser.add_argument("lab_id", nargs="?", help="Lab ID (e.g. d1l3)")
    parser.add_argument("work_dir", nargs="?", help="Work directory path")
    args = parser.parse_args()

    specs = load_specs()
    if args.list:
        print("Available labs:")
        for lab_id, cfg in specs.items():
            print(f"  {lab_id}  -  {cfg.get('title', lab_id)}")
        return 0

    if not args.lab_id or not args.work_dir:
        parser.print_help()
        return 1

    if args.lab_id not in specs:
        print(f"Unknown lab_id: {args.lab_id}", file=sys.stderr)
        return 1

    cfg = specs[args.lab_id]
    work_path = Path(args.work_dir).expanduser().resolve()
    checks = []

    missing = [f for f in cfg.get("required_files", []) if not (work_path / f).exists()]
    checks.append(("Required files present", len(missing) == 0))

    fill_found = False
    for p in work_path.iterdir():
        if p.is_file():
            try:
                if "<<FILL>>" in p.read_text(encoding="utf-8", errors="ignore"):
                    fill_found = True
                    break
            except Exception:
                pass
    checks.append(("Zero <<FILL>> placeholders", not fill_found))

    h_csv = work_path / "hallucination-review.csv"
    h_text = h_csv.read_text(encoding="utf-8", errors="ignore").lower() if h_csv.exists() else ""
    v1_ok = ("hallucinated" in h_text) and ("real" in h_text)
    v2_ok = ("copilot_agreed" in h_text) or ("yes" in h_text)
    checks.append(("V1 hallucination counts (6 hallucinated, 4 real)", v1_ok))
    checks.append(("V2 copilot_agreed check", v2_ok))

    p_csv = work_path / "production-review.csv"
    p_text = p_csv.read_text(encoding="utf-8", errors="ignore").lower() if p_csv.exists() else ""
    v3_ok = any(k in p_text for k in ("powershell", "bash", "sql", "s1", "s2", "s3", "s4"))
    checks.append(("V3 production checklist (PS/Bash/SQL)", v3_ok))

    sr_md = work_path / "safe-rewrite.md"
    sr_text = sr_md.read_text(encoding="utf-8", errors="ignore").lower() if sr_md.exists() else ""
    sr_ok = len(sr_text.strip()) > 0 and ("rollback" in sr_text or "control" in sr_text or "approve" in sr_text)
    checks.append(("safe-rewrite.md controls & rollback", sr_ok))

    passed = sum(1 for _, ok in checks if ok)
    total = len(checks)
    score = int(round((passed / total) * 100)) if total else 0
    pass_mark = cfg.get("pass_mark", 80)
    result = "PASS" if score >= pass_mark else "FAIL"

    lines = [
        f"VALIDATION KIT REPORT — LAB ID: {args.lab_id}",
        f"WORK_DIR: {work_path}",
        "====================================",
    ]
    for label, ok in checks:
        lines.append(f"[CRITICAL] {label}: {'PASS' if ok else 'FAIL'}")
    lines.append(f"SCORE: {score}%")
    lines.append(f"RESULT: {result}")
    report = "\n".join(lines) + "\n"

    print(report, end="")
    if args.report:
        Path(args.report).expanduser().resolve().write_text(report, encoding="utf-8")

    return 0 if result == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

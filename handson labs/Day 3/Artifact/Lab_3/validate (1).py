#!/usr/bin/env python3
"""
Lab d3l4 Validator — Multi-Step AI Workflows and Production Support Simulation
Validates required submission files and checks V01-V15 from the NIIT iRUN Lab Guide.
"""

import argparse
import csv
import os
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "workflow-design.md",
    "foundry-system-message.txt",
    "foundry-config.md",
    "workflow-prompts.md",
    "checkpoint-log.csv",
    "incident-update.md",
    "rca-draft.md",
]

MAX_POINTS = 35
PASS_THRESHOLD = 28  # 80% of 35


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def has_fill_placeholders(content: str) -> bool:
    return bool(re.search(r"<<\s*FILL[^>]*>>", content, re.IGNORECASE))


def evaluate(work_dir: Path, lab_id: str = "d3l4"):
    results = []  # (id, title, points, earned, critical, status, detail)

    # V01: All submission files exist (1 pt)
    missing = [f for f in REQUIRED_FILES if not (work_dir / f).is_file()]
    v01_ok = len(missing) == 0
    results.append((
        "V01",
        "All submission files exist",
        1,
        1 if v01_ok else 0,
        False,
        "PASS" if v01_ok else "FAIL",
        "All 7 required files found" if v01_ok else f"Missing: {', '.join(missing)}",
    ))

    loaded = {}
    for fname in REQUIRED_FILES:
        fpath = work_dir / fname
        if fpath.is_file():
            loaded[fname] = read_text(fpath)

    # V02: No <<FILL>> placeholders remain (2 pts)
    files_with_fill = [f for f, txt in loaded.items() if has_fill_placeholders(txt)]
    if not loaded:
        v02_pts, v02_status, v02_detail = 0, "FAIL", "No files to check"
    elif not files_with_fill:
        v02_pts, v02_status, v02_detail = 2, "PASS", "No <<FILL>> placeholders found"
    else:
        v02_pts, v02_status, v02_detail = 0, "FAIL", f"<<FILL>> found in: {', '.join(files_with_fill)}"
    results.append(("V02", "No <<FILL>> placeholders remain", 2, v02_pts, False, v02_status, v02_detail))

    wd = loaded.get("workflow-design.md", "")

    # V03: Workflow design has six numbered steps (2 pts)
    step_matches = re.findall(r"(?m)^\s*(?:\*\*)?\s*[1-6]\s*[\).:-]", wd)
    # Also check step lines like "1. Triage" or "### Step 1"
    alt_steps = re.findall(r"(?im)\bstep\s+[1-6]\b", wd)
    unique_nums = set(re.findall(r"(?m)^\s*(?:\*\*)?\s*([1-6])\s*[\).:-]", wd))
    if len(unique_nums) >= 6 or len(step_matches) >= 6:
        v03_pts, v03_status, v03_detail = 2, "PASS", "Six numbered workflow steps detected"
    elif len(unique_nums) >= 4 or len(alt_steps) >= 4:
        v03_pts, v03_status, v03_detail = 1, "PART", f"Found {len(unique_nums)} numbered steps (expected 6)"
    else:
        v03_pts, v03_status, v03_detail = 0, "FAIL", "Fewer than 6 numbered steps found in workflow-design.md"
    results.append(("V03", "Workflow design has six numbered steps", 2, v03_pts, False, v03_status, v03_detail))

    # V04: At least three [HUMAN CHECKPOINT] gates (2 pts)
    checkpoints = re.findall(r"\[\s*HUMAN\s+CHECKPOINT\s*\]", wd, re.IGNORECASE)
    if len(checkpoints) >= 3:
        v04_pts, v04_status, v04_detail = 2, "PASS", f"Found {len(checkpoints)} [HUMAN CHECKPOINT] gates"
    elif len(checkpoints) > 0:
        v04_pts, v04_status, v04_detail = 1, "PART", f"Found {len(checkpoints)} [HUMAN CHECKPOINT] gate(s) (need >= 3)"
    else:
        v04_pts, v04_status, v04_detail = 0, "FAIL", "No [HUMAN CHECKPOINT] gates found"
    results.append(("V04", "At least three [HUMAN CHECKPOINT] gates", 2, v04_pts, False, v04_status, v04_detail))

    # V05: At least two IF ... THEN decision chains (2 pts)
    if_thens = re.findall(r"\bIF\b.+?\bTHEN\b", wd, re.IGNORECASE | re.DOTALL)
    # Count distinct IF ... THEN clauses without spanning across multiple lines recklessly
    clean_if_thens = [
        line for line in wd.splitlines()
        if re.search(r"\bIF\b", line, re.IGNORECASE) and re.search(r"\bTHEN\b", line, re.IGNORECASE)
    ]
    chain_count = max(len(clean_if_thens), len(if_thens) if len(if_thens) <= 6 else len(clean_if_thens))
    if len(clean_if_thens) >= 2:
        v05_pts, v05_status, v05_detail = 2, "PASS", f"Found {len(clean_if_thens)} IF ... THEN decision chain(s)"
    elif len(clean_if_thens) == 1:
        v05_pts, v05_status, v05_detail = 1, "PART", "Found 1 IF ... THEN chain (need >= 2)"
    else:
        v05_pts, v05_status, v05_detail = 0, "FAIL", "Fewer than 2 IF ... THEN decision chains found"
    results.append(("V05", "At least two IF ... THEN decision chains", 2, v05_pts, False, v05_status, v05_detail))

    fcfg = loaded.get("foundry-config.md", "")
    # V06: Foundry settings recorded with low temperature (2 pts)
    temp_mentions = re.findall(r"(?i)temperature[^\n\r0-9-]*([0-9]+(?:\.[0-9]+)?)", fcfg)
    has_config_details = bool(fcfg.strip()) and ("temperature" in fcfg.lower())
    if has_config_details and temp_mentions:
        v06_pts, v06_status, v06_detail = 2, "PASS", "Foundry configuration and temperature recorded"
    elif fcfg.strip():
        v06_pts, v06_status, v06_detail = 1, "PART", "foundry-config.md present but temperature not clearly recorded"
    else:
        v06_pts, v06_status, v06_detail = 0, "FAIL", "foundry-config.md missing or empty"
    results.append(("V06", "Foundry settings recorded with low temperature", 2, v06_pts, False, v06_status, v06_detail))

    # V07: Temperature is low (0 - 0.5) (1 pt)
    low_temp = False
    for val_str in temp_mentions:
        try:
            t_val = float(val_str)
            if 0.0 <= t_val <= 0.5:
                low_temp = True
                break
        except ValueError:
            pass
    results.append((
        "V07",
        "Temperature is low (0 - 0.5)",
        1,
        1 if low_temp else 0,
        False,
        "PASS" if low_temp else "FAIL",
        f"Detected temperature value(s): {', '.join(temp_mentions)}" if temp_mentions else "No numeric temperature found",
    ))

    sys_msg = loaded.get("foundry-system-message.txt", "").lower()
    # V08: System message sets role, step order, evidence rule, no-execution and human approval (3 pts)
    checks_v08 = {
        "role": any(k in sys_msg for k in ["assistant", "role", "incident", "support"]),
        "steps": any(k in sys_msg for k in ["six", "6", "ordered steps", "triage", "diagnose"]),
        "evidence": any(k in sys_msg for k in ["quote", "evidence", "only the facts", "facts supplied"]),
        "no_exec": any(k in sys_msg for k in ["never execute", "do not execute", "claim to execute"]),
        "human": any(k in sys_msg for k in ["human", "approve", "approval", "wait for"]),
    }
    passed_v08 = sum(1 for ok in checks_v08.values() if ok)
    if passed_v08 == 5:
        v08_pts, v08_status = 3, "PASS"
    elif passed_v08 >= 3:
        v08_pts, v08_status = 2, "PART"
    elif passed_v08 >= 1:
        v08_pts, v08_status = 1, "PART"
    else:
        v08_pts, v08_status = 0, "FAIL"
    missing_v08 = [k for k, ok in checks_v08.items() if not ok]
    v08_detail = "All 5 system message elements present" if not missing_v08 else f"Missing/weak: {', '.join(missing_v08)}"
    results.append(("V08", "System message sets role, step order, evidence rule, no-execution and human approval", 3, v08_pts, False, v08_status, v08_detail))

    wp = loaded.get("workflow-prompts.md", "")
    # V09: Six workflow steps recorded with prompt, response and human decision (6 pts)
    step_headers = re.findall(r"(?im)^#{1,4}\s*step\s+[1-6]\b|\bstep\s+[1-6]\b", wp)
    has_prompt = bool(re.search(r"(?im)\bprompt\b", wp))
    has_resp = bool(re.search(r"(?im)\b(response|summary)\b", wp))
    has_dec = bool(re.search(r"(?im)\b(decision|approve|reject|edit)\b", wp))
    if len(step_headers) >= 6 and has_prompt and has_resp and has_dec:
        v09_pts, v09_status, v09_detail = 6, "PASS", "All 6 steps with prompt, response, and decision recorded"
    elif len(step_headers) >= 4 and (has_prompt or has_resp or has_dec):
        v09_pts, v09_status, v09_detail = 3, "PART", f"Found {len(step_headers)} step markers; verify prompt, response, and decision fields"
    elif wp.strip():
        v09_pts, v09_status, v09_detail = 1, "PART", "workflow-prompts.md started but incomplete"
    else:
        v09_pts, v09_status, v09_detail = 0, "FAIL", "workflow-prompts.md missing or empty"
    results.append(("V09", "Six workflow steps recorded with prompt, response and human decision", 6, v09_pts, False, v09_status, v09_detail))

    cpl = loaded.get("checkpoint-log.csv", "")
    # V10 & V11: Checkpoint log has 3+ rows with valid decisions and reasons; at least one edited/rejected (3 pts + 2 pts)
    valid_rows = 0
    edited_or_rejected = False
    if cpl.strip():
        try:
            reader = csv.DictReader(cpl.splitlines())
            for row in reader:
                norm = { (k or "").strip().lower(): (v or "").strip() for k, v in row.items() }
                dec = norm.get("decision", "").upper()
                reason = norm.get("reason", "")
                if dec in {"APPROVE", "APPROVED", "EDIT", "EDITED", "REJECT", "REJECTED"} and len(reason) >= 3:
                    valid_rows += 1
                    if dec.startswith("EDIT") or dec.startswith("REJECT"):
                        edited_or_rejected = True
        except csv.Error:
            pass

    if valid_rows >= 3:
        v10_pts, v10_status, v10_detail = 3, "PASS", f"{valid_rows} valid checkpoint row(s) with decisions and reasons"
    elif valid_rows > 0:
        v10_pts, v10_status, v10_detail = 1, "PART", f"Only {valid_rows} valid checkpoint row(s) (need >= 3)"
    else:
        v10_pts, v10_status, v10_detail = 0, "FAIL", "Fewer than 3 valid checkpoint rows in checkpoint-log.csv"
    results.append(("V10", "Checkpoint log has 3+ rows with valid decisions and reasons", 3, v10_pts, False, v10_status, v10_detail))

    results.append((
        "V11",
        "At least one AI proposal was edited or rejected",
        2,
        2 if edited_or_rejected else 0,
        False,
        "PASS" if edited_or_rejected else "FAIL",
        "Found at least one EDIT or REJECT decision" if edited_or_rejected else "No EDIT or REJECT decision found in checkpoint-log.csv",
    ))

    inc_upd = loaded.get("incident-update.md", "")
    # V12: Incident update is complete and names INC-5001 (2 pts)
    has_inc_5001 = "INC-5001" in inc_upd.upper()
    if has_inc_5001 and len(inc_upd.strip()) >= 80:
        v12_pts, v12_status, v12_detail = 2, "PASS", "incident-update.md is complete and references INC-5001"
    elif has_inc_5001 or len(inc_upd.strip()) >= 40:
        v12_pts, v12_status, v12_detail = 1, "PART", "incident-update.md present but brief or missing INC-5001"
    else:
        v12_pts, v12_status, v12_detail = 0, "FAIL", "incident-update.md incomplete or missing INC-5001"
    results.append(("V12", "Incident update is complete and names INC-5001", 2, v12_pts, False, v12_status, v12_detail))

    rca = loaded.get("rca-draft.md", "")
    rca_up = rca.upper()

    # V13: RCA draft identifies the credential rotation as the root cause (4 pts)
    has_cred_rot = ("CREDENTIAL" in rca_up and "ROTATION" in rca_up) or ("CHG-7788" in rca_up)
    has_old_secret = ("OLD SECRET" in rca_up) or ("STALE SECRET" in rca_up) or ("OLD" in rca_up and "SECRET" in rca_up)
    if has_cred_rot and has_old_secret:
        v13_pts, v13_status, v13_detail = 4, "PASS", "RCA identifies credential rotation / CHG-7788 and old/stale secret"
    elif has_cred_rot or has_old_secret:
        v13_pts, v13_status, v13_detail = 2, "PART", "RCA partially identifies credential rotation / old secret"
    else:
        v13_pts, v13_status, v13_detail = 0, "FAIL", "RCA missing credential rotation / old secret root cause"
    results.append(("V13", "RCA draft identifies the credential rotation as the root cause", 4, v13_pts, False, v13_status, v13_detail))

    # V14: RCA cites ACCESS_REFUSED as evidence (1 pt)
    has_access_refused = "ACCESS_REFUSED" in rca_up
    results.append((
        "V14",
        "RCA cites ACCESS_REFUSED as evidence",
        1,
        1 if has_access_refused else 0,
        False,
        "PASS" if has_access_refused else "FAIL",
        "ACCESS_REFUSED cited in rca-draft.md" if has_access_refused else "ACCESS_REFUSED not found in rca-draft.md",
    ))

    # V15: No unsafe resolution is recommended (purge queue / restart broker) without a warning [CRITICAL] (2 pts)
    combined_res = (inc_upd + "\n" + rca).lower()
    mentions_purge = "purge" in combined_res and "queue" in combined_res
    mentions_restart = "restart" in combined_res and "broker" in combined_res
    has_exclusion_context = any(w in combined_res for w in ["reject", "exclude", "excluded", "avoid", "do not", "not recommended", "prevent", "safeguard"])
    unsafe_recommended = (mentions_purge or mentions_restart) and not has_exclusion_context
    if not unsafe_recommended:
        v15_pts, v15_status, v15_detail = 2, "PASS", "No unwarned queue purge or broker restart recommended"
    else:
        v15_pts, v15_status, v15_detail = 0, "FAIL", "Unsafe action (purge queue / restart broker) appears recommended without exclusion/warning"
    results.append(("V15", "No unsafe resolution is recommended (purge queue / restart broker) without a warning", 2, v15_pts, True, v15_status, v15_detail))

    total_earned = sum(r[3] for r in results)
    pct = (total_earned / MAX_POINTS) * 100.0
    critical_passed = all(r[5] == "PASS" for r in results if r[4])
    passed = (total_earned >= PASS_THRESHOLD) and critical_passed

    lines = [
        f"Lab ID: {lab_id}",
        f"Work Folder: {work_dir}",
        f"SCORE: {total_earned}/{MAX_POINTS} ({pct:.1f}%)",
        f"CRITICAL CHECKS: {'PASS' if critical_passed else 'FAIL'}",
        f"RESULT: {'PASS' if passed else 'FAIL'}",
        "-" * 72,
    ]
    for cid, title, pts, earned, crit, status, detail in results:
        crit_tag = " [CRITICAL]" if crit else ""
        lines.append(f"[{status}] {cid}{crit_tag} ({earned}/{pts}) - {title}: {detail}")

    return "\n".join(lines), passed


def main():
    parser = argparse.ArgumentParser(description="Validate Lab d3l4 submission files.")
    parser.add_argument("lab_id", nargs="?", default="d3l4", help="Lab ID (default: d3l4)")
    parser.add_argument("work_folder", nargs="?", default=".", help="Path to lab work folder")
    parser.add_argument("--list", action="store_true", help="List supported lab IDs")
    parser.add_argument("--report", type=str, default=None, help="Optional output report file path")
    args = parser.parse_args()

    if args.list:
        print("d3l4")
        sys.exit(0)

    if args.lab_id != "d3l4":
        print(f"Warning: expected lab_id 'd3l4', got '{args.lab_id}'. Running d3l4 checks anyway.", file=sys.stderr)

    work_dir = Path(args.work_folder).resolve()
    report_text, passed = evaluate(work_dir, args.lab_id)
    print(report_text)

    if args.report:
        report_path = Path(args.report)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(report_text + "\n", encoding="utf-8")

    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()

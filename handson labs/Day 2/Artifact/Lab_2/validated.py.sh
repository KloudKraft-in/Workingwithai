cd ~/GenAI-Labs/Day2-Lab2

# 1. Artifact फोल्डर तयार करा आणि त्यामध्ये Validation_Kit व रिपोर्ट सेव्ह करा
mkdir -p Artifact/Validation_Kit/specs ~/bin

if ! command -v python >/dev/null 2>&1 && command -v python3 >/dev/null 2>&1; then
  ln -sf "$(command -v python3)" ~/bin/python
  export PATH="$HOME/bin:$PATH"
fi

# 2. d2l2 साठी spec तयार करा
cat << 'EOF' > Artifact/Validation_Kit/specs/d2l2.json
{
  "lab_id": "d2l2",
  "title": "CRISP Prompt Framework for Operational Prompts",
  "required_files": [
    "crisp-prompts.md",
    "crisp-results.csv",
    "weak-vs-crisp.md"
  ],
  "forbidden_placeholders": [
    "<<FILL",
    "TODO",
    "TBD"
  ],
  "required_content": {
    "crisp-prompts.md": [
      "Ticket analysis",
      "Log investigation",
      "Incident response",
      "Context:",
      "Role:",
      "Instruction:",
      "Specifics:",
      "Proof:"
    ],
    "crisp-results.csv": [
      "Ticket analysis",
      "Log investigation",
      "Incident response"
    ],
    "weak-vs-crisp.md": [
      "Weak prompt tested:",
      "Observation"
    ]
  }
}
EOF

# 3. validate.py जर Artifact/Validation_Kit मध्ये नसेल तर तयार करा
if [ ! -f Artifact/Validation_Kit/validate.py ]; then
  if [ -f Validation_Kit/validate.py ]; then
    cp Validation_Kit/validate.py Artifact/Validation_Kit/validate.py
  else
    cat << 'EOF' > Artifact/Validation_Kit/validate.py
import sys
import os
import json
import argparse

def load_specs(specs_dir):
    specs = {}
    if not os.path.isdir(specs_dir):
        return specs
    for fname in sorted(os.listdir(specs_dir)):
        if fname.endswith(".json"):
            fpath = os.path.join(specs_dir, fname)
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                lab_id = data.get("lab_id") or os.path.splitext(fname)[0]
                title = data.get("title", "")
                specs[lab_id] = {"data": data, "title": title, "path": fpath}
            except Exception as e:
                print(f"Warning: could not parse {fpath}: {e}")
    return specs

def validate_lab(spec_info, target_dir):
    data = spec_info["data"]
    results = []
    passed = 0
    total = 0

    for rel_file in data.get("required_files", []):
        total += 1
        full_path = os.path.join(target_dir, rel_file)
        if os.path.isfile(full_path) and os.path.getsize(full_path) > 0:
            passed += 1
            results.append(f"[PASS] File exists and non-empty: {rel_file}")
        else:
            results.append(f"[FAIL] Missing or empty file: {rel_file}")

    placeholders = data.get("forbidden_placeholders", ["<<FILL"])
    for rel_file in data.get("required_files", []):
        full_path = os.path.join(target_dir, rel_file)
        if os.path.isfile(full_path):
            total += 1
            with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            found = [p for p in placeholders if p in content]
            if not found:
                passed += 1
                results.append(f"[PASS] No leftover placeholders in: {rel_file}")
            else:
                results.append(f"[FAIL] Found placeholders {found} in: {rel_file}")

    req_content = data.get("required_content", {})
    for rel_file, phrases in req_content.items():
        full_path = os.path.join(target_dir, rel_file)
        if os.path.isfile(full_path):
            with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            for phrase in phrases:
                total += 1
                if phrase in content:
                    passed += 1
                    results.append(f"[PASS] '{rel_file}' contains '{phrase}'")
                else:
                    results.append(f"[FAIL] '{rel_file}' missing '{phrase}'")

    status = "PASS" if passed == total and total > 0 else "FAIL"
    report_lines = [
        f"Validation Report: {data.get('lab_id')} - {data.get('title')}",
        f"Target Directory: {os.path.abspath(target_dir)}",
        f"Summary: {passed}/{total} checks passed -> {status}",
        "-" * 50,
    ] + results
    return "\n".join(report_lines), status

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    specs_dir = os.path.join(script_dir, "specs")
    specs = load_specs(specs_dir)

    parser = argparse.ArgumentParser(description="Lab Validator")
    parser.add_argument("lab_id", nargs="?", help="Lab ID to validate (e.g., d2l2)")
    parser.add_argument("target_dir", nargs="?", default=".", help="Path to lab submission directory")
    parser.add_argument("--list", action="store_true", help="List available labs")
    parser.add_argument("--report", help="Write validation report to file")
    args = parser.parse_args()

    if args.list:
        for lab_id, info in specs.items():
            print(f"{lab_id}\t{info['title']}")
        sys.exit(0)

    if not args.lab_id:
        parser.print_help()
        sys.exit(1)

    if args.lab_id not in specs:
        print(f"Unknown lab_id: {args.lab_id}")
        sys.exit(1)

    report_text, status = validate_lab(specs[args.lab_id], args.target_dir)
    print(report_text)
    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        with open(args.report, "w", encoding="utf-8") as f:
            f.write(report_text + "\n")
    sys.exit(0 if status == "PASS" else 1)

if __name__ == "__main__":
    main()
EOF
  fi
fi

# 4. सबमिशन फाईल्स आणि रिपोर्ट Artifact फोल्डरमध्ये कॉपी करा
cp crisp-prompts.md crisp-results.csv weak-vs-crisp.md Artifact/

cd ~/GenAI-Labs/Day2-Lab2/Artifact/Validation_Kit
python validate.py --list
python validate.py d2l2 ~/GenAI-Labs/Day2-Lab2/Artifact --report ~/GenAI-Labs/Day2-Lab2/Artifact/validation-report.txt
cat ~/GenAI-Labs/Day2-Lab2/Artifact/validation-report.txt

# 5. Google Drive मध्ये अपलोड करण्यासाठी Artifact चा zip तयार करा
cd ~/GenAI-Labs/Day2-Lab2
zip -qr ~/Downloads/Day2-Lab2-Artifact-Validated.zip Artifact
ls -lh ~/GenAI-Labs/Day2-Lab2/Artifact ~/Downloads/Day2-Lab2-Artifact-Validated.zip
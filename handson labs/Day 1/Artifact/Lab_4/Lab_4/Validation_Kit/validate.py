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
        for spec_file in sorted(SPECS_DIR.glob("*.json")):
            data = json.loads(spec_file.read_text(encoding="utf-8"))
            lab_id = data.get("lab_id")
            if lab_id:
                specs[lab_id] = data
    return specs


def main():
    parser = argparse.ArgumentParser(description="Lab Validation Kit")
    parser.add_argument("--list", action="store_true", help="List available labs")
    parser.add_argument("--report", help="Write validation report to file")
    parser.add_argument("lab_id", nargs="?", help="Lab ID")
    parser.add_argument("work_dir", nargs="?", help="Work directory path")
    args = parser.parse_args()

    specs = load_specs()
    if args.list:
        print("Available labs:")
        for lab_id, cfg in specs.items():
            print(f"  {lab_id} - {cfg.get('title', lab_id)}")
        return 0

    if not args.lab_id or not args.work_dir:
        parser.print_help()
        return 1

    if args.lab_id not in specs:
        print(f"Unknown lab_id: {args.lab_id}", file=sys.stderr)
        return 1

    print(f"Loaded spec for {args.lab_id} from {args.work_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

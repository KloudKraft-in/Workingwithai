#!/usr/bin/env python3
"""Read-only helper: parses incident-report.json and prints the key fields.
Usage: python parse_report.py incident-report.json"""
import json, sys

REQUIRED = ["incident_id", "severity", "summary", "impact", "root_cause", "actions", "status", "confidence"]
with open(sys.argv[1], encoding="utf-8") as f:
    data = json.load(f)
missing = [k for k in REQUIRED if k not in data]
if missing:
    print("MISSING KEYS:", ", ".join(missing)); sys.exit(1)
print("incident_id :", data["incident_id"])
print("severity    :", data["severity"])
print("status      :", data["status"])
print("actions     :", len(data["actions"]))
print("PARSE OK - machine-readable")

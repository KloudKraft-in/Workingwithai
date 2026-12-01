#!/usr/bin/env python3
"""scan_sensitive.py - self-check: lists secrets / PII still present in a file. Usage: python scan_sensitive.py <file>"""
import re, sys
PATTERNS = {
    "api-key": "sk_live_\\w+",
    "password": "Pr0d#DbPass2026",
    "token": "eyJ[\\w\\-]+\\.[\\w\\-]+\\.[\\w\\-]+",
    "cloud-key": "AKIA[A-Z0-9]{12,}",
    "email": "[\\w.+-]+@[\\w-]+\\.[\\w.]+",
    "phone": "\\+91-?\\d{5}-?\\d{5}",
    "card": "\\b\\d{4}[ -]\\d{4}[ -]\\d{4}[ -]\\d{4}\\b",
    "name": "Rahul Mehta|Anita Rao",
    "client-ip": "\\b203\\.0\\.113\\.\\d+\\b"
}
text = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
found = 0
for n, line in enumerate(text, 1):
    for name, pat in PATTERNS.items():
        if re.search(pat, line):
            print("line %d: %s still present" % (n, name)); found += 1
print("RESULT: %s" % ("CLEAN - nothing sensitive found" if not found else "%d sensitive item(s) remain" % found))
sys.exit(1 if found else 0)

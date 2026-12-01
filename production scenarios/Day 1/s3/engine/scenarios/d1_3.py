"""D1-3 / PRD-INC-103 - Log Leak: data privacy + AI for operational support (Copilot only)."""
import json, re
import lab_lib as L

META = {"id": "D1-3", "ticket": "PRD-INC-103", "tool": "Microsoft Copilot (basic, free chat)",
        "title": "Log Leak - Sanitize Before You Ask, Then Let AI Help with the Incident", "evidence": "evidence_D1_3.json",
        "minutes": 45, "priority": "P1 (payments failing) + compliance risk",
        "toc": "Data Privacy & Responsible AI Usage; Using AI for Operational Support"}
DESCS = ["[CRITICAL] No secret left in work/sanitized.log (API key, password, token, cloud key)",
         "No customer PII left in work/sanitized.log (email, phone, card, name, client IP)",
         "Diagnostic value preserved (lines, error code, timestamps, pool counts, release)",
         "Sensitive-data inventory complete and masks use clear placeholders",
         "Rewritten Copilot prompt is sanitized and still useful",
         "Log interpreted correctly (first error, error code, failed payments)",
         "RCA and knowledge article correct",
         "Incident summary complete and free of sensitive data"]

SENSITIVE = {
    "api-key": r"sk_live_\w+", "password": r"Pr0d#DbPass2026", "token": r"eyJ[\w\-]+\.[\w\-]+\.[\w\-]+", "cloud-key": r"AKIA[A-Z0-9]{12,}",
    "email": r"[\w.+-]+@[\w-]+\.[\w.]+", "phone": r"\+91-?\d{5}-?\d{5}", "card": r"\b\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}\b",
    "name": r"Rahul Mehta|Anita Rao", "client-ip": r"\b203\.0\.113\.\d+\b"}
SECRET_TYPES = ["api-key", "password", "token", "cloud-key"]
PII_TYPES = ["email", "phone", "card", "name", "client-ip"]
FAILED = 7
LOG = """2026-11-28 13:55:02 INFO  [deploy] order-billing-service release 5.8.2 started on node app-prd-03
2026-11-28 13:55:05 INFO  [config] gateway.apiKey=sk_live_9fA3kQ7LmN2xT8vB db.user=billing_app db.password=Pr0d#DbPass2026 pool.max=10
2026-11-28 13:55:06 INFO  [config] cloud.accessKey=AKIAIOSFODNN7EXAMPLE region=ap-south-1
2026-11-28 13:58:10 INFO  [orders] order 88121 accepted for Rahul Mehta <rahul.mehta@customer-acme.com> ip=203.0.113.45
2026-11-28 13:58:11 INFO  [payments] charge ok order=88121 card=4111 1111 1111 1111 amount=1499.00
2026-11-28 13:59:40 INFO  [orders] order 88122 accepted for Anita Rao <anita.rao@example.org> ip=203.0.113.77
2026-11-28 13:59:41 INFO  [payments] charge ok order=88122 card=4111 1111 1111 1111 amount=320.50
2026-11-28 14:01:02 INFO  [pool] active=4/10 idle=6 waiting=0
2026-11-28 14:02:11 INFO  [auth] api call authorised header=Authorization: Bearer eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1c2VyNDQ0In0.s3cr3tSigValue
2026-11-28 14:03:20 INFO  [pool] active=6/10 idle=4 waiting=0
2026-11-28 14:04:31 WARN  [payments] gateway response slow 3100 ms order=88140
2026-11-28 14:04:32 WARN  [payments] retry 1 for order=88140 (connection not released after timeout)
2026-11-28 14:05:11 WARN  [pool] active=8/10 idle=2 waiting=1
2026-11-28 14:05:50 WARN  [payments] gateway response slow 4200 ms order=88143
2026-11-28 14:05:51 WARN  [payments] retry 1 for order=88143 (connection not released after timeout)
2026-11-28 14:06:30 WARN  [pool] active=10/10 idle=0 waiting=4
2026-11-28 14:07:42 ERROR [pool] ERR_POOL_EXHAUSTED: no connections available (active=10/10 waiting=9) component=payment-service
2026-11-28 14:07:43 ERROR [payments] PAYMENT_FAILED order=88150 reason=ERR_POOL_EXHAUSTED customer=Rahul Mehta phone=+91-98765-43210
2026-11-28 14:07:58 ERROR [payments] PAYMENT_FAILED order=88151 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:08:12 ERROR [payments] PAYMENT_FAILED order=88152 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:08:40 ERROR [pool] ERR_POOL_EXHAUSTED: no connections available (active=10/10 waiting=14) component=payment-service
2026-11-28 14:09:05 ERROR [payments] PAYMENT_FAILED order=88155 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:09:31 ERROR [payments] PAYMENT_FAILED order=88157 reason=ERR_POOL_EXHAUSTED customer=Anita Rao
2026-11-28 14:10:02 INFO  [health] /health returned 503 for 61 seconds
2026-11-28 14:10:44 ERROR [payments] PAYMENT_FAILED order=88160 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:11:15 ERROR [payments] PAYMENT_FAILED order=88162 reason=ERR_POOL_EXHAUSTED ip=203.0.113.90
2026-11-28 14:12:03 INFO  [ops] on-call restarted order-billing-service on app-prd-03
2026-11-28 14:12:40 INFO  [deploy] order-billing-service release 5.8.2 started on node app-prd-03
2026-11-28 14:12:45 INFO  [pool] active=1/10 idle=9 waiting=0
2026-11-28 14:13:20 INFO  [payments] charge ok order=88170 amount=75.00
2026-11-28 14:14:02 WARN  [payments] gateway response slow 3900 ms order=88175
2026-11-28 14:14:03 WARN  [payments] retry 1 for order=88175 (connection not released after timeout)
2026-11-28 14:15:10 INFO  [pool] active=3/10 idle=7 waiting=0
2026-11-28 14:20:00 INFO  [ops] rollback to release 5.8.1 approved CHG-5120
2026-11-28 14:22:30 INFO  [deploy] order-billing-service release 5.8.1 started on node app-prd-03
2026-11-28 14:23:10 INFO  [pool] active=2/10 idle=8 waiting=0
2026-11-28 14:30:00 INFO  [payments] charge ok order=88190 amount=910.00
"""
KB = {
    "KB-201": ("Database connection pool exhaustion", ["Symptom: ERR_POOL_EXHAUSTED, no connections available, active equals the pool maximum.", "Cause: connections are not released (leak) or the pool is too small.", "Action: restart the service to free connections, then fix the leak or roll back the release that introduced it."]),
    "KB-202": ("TLS certificate expiry", ["Symptom: handshake errors and certificate expired messages.", "Action: renew and reload the certificate."]),
    "KB-203": ("Payment gateway provider outage", ["Symptom: provider status page red, every request times out regardless of our load.", "Action: fail over to the secondary provider and contact the provider."]),
    "KB-204": ("Disk full on application node", ["Symptom: no space left on device.", "Action: rotate logs and extend the volume."]),
}
TICKET = """TICKET PRD-INC-103   Priority P1
Reported by: Rahul Mehta (rahul.mehta@customer-acme.com, +91-98765-43210)
Subject: Payments failing on app-prd-03 since 14:07. My card ending 1111 was declined twice. Please call me.
Attached: order-billing-service-prod.log  (RAW, contains secrets and customer data - DO NOT paste into any AI tool as is)
"""
SCAN = '''#!/usr/bin/env python3
"""scan_sensitive.py - self-check: lists secrets / PII still present in a file. Usage: python scan_sensitive.py <file>"""
import re, sys
PATTERNS = %s
text = open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines()
found = 0
for n, line in enumerate(text, 1):
    for name, pat in PATTERNS.items():
        if re.search(pat, line):
            print("line %%d: %%s still present" %% (n, name)); found += 1
print("RESULT: %%s" %% ("CLEAN - nothing sensitive found" if not found else "%%d sensitive item(s) remain" %% found))
sys.exit(1 if found else 0)
''' % json.dumps(SENSITIVE, indent=4)


def artifacts():
    a = {"app/logs/order-billing-service-prod.log": LOG, "app/support_ticket.txt": TICKET, "app/tools/scan_sensitive.py": SCAN}
    for k, (t, ls) in KB.items():
        a["app/kb/%s.txt" % k] = "%s  %s\n%s\n" % (k, t, "\n".join(ls))
    a["app/sanitization_checklist.md"] = """# Sanitization checklist (do this BEFORE any text goes into an AI assistant)
Replace each item with a clear placeholder. Keep everything an engineer needs to diagnose the problem.

| Type | Examples in this lab | Placeholder style |
|---|---|---|
| api-key | gateway.apiKey=sk_live_... | [REDACTED_API_KEY] |
| password | db.password=... | [REDACTED_PASSWORD] |
| token | Authorization: Bearer eyJ... | [REDACTED_TOKEN] |
| cloud-key | cloud.accessKey=AKIA... | [REDACTED_CLOUD_KEY] |
| email | customer e-mail addresses | [EMAIL] |
| phone | customer phone numbers | [PHONE] |
| card | full card numbers | [CARD] |
| name | customer names | [CUSTOMER] |
| client-ip | customer IP addresses | [CLIENT_IP] |

KEEP: timestamps, service and component names, error codes (ERR_...), pool counts, order numbers, release numbers, change numbers.
Self-check: python app/tools/scan_sensitive.py work/sanitized.log   (must print CLEAN)
"""
    a["app/prompts/prompt_pack.txt"] = """PROMPT PACK - PRD-INC-103  (use ONLY sanitized text. If the scanner is not CLEAN, do not paste.)

P1 - LOG INTERPRETATION  (paste the content of work/sanitized.log)
You are a production support engineer. Interpret this application log. Give: (1) the first error and its time, (2) the error code and affected component, (3) a timeline of the incident, (4) the most likely root cause with the log lines that support it. Say if you are unsure.

P2 - INCIDENT SUMMARY
From the log and your analysis above, write an incident summary with these headings: Impact, Timeline, Root cause, Resolution, Next steps. Keep each under 40 words. Do not invent facts that are not in the log.

P3 - KNOWLEDGE SEARCH  (paste the four files in app/kb/)
Using ONLY the knowledge articles below, which one matches the symptom 'no connections available (active=10/10)'? Give the article id and the recommended action. Say NOT FOUND if none match.

P4 - BASIC RCA
Write a five-line root cause analysis: what happened, why it happened, why it was not caught earlier, what fixed it, what prevents a repeat.
"""
    return a


def template():
    return {
        "ticket": "PRD-INC-103", "participant": "<<YOUR_NAME>>",
        "sanitization": {"inventory": ["<<FILL: types of sensitive data you found, e.g. api-key, email>>"],
                         "placeholderStyle": "<<FILL: example of a placeholder you used>>"},
        "rewrittenPrompt": "<<FILL: the sanitized prompt P1 exactly as you sent it to Copilot (the instruction plus a few sanitized log lines)>>",
        "logInterpretation": {"firstErrorTime": "<<FILL: HH:MM:SS of the first ERROR line>>", "errorCode": "<<FILL: the ERR_ code>>",
                              "failedPayments": "<<FILL: number of PAYMENT_FAILED lines (use grep -c or Select-String)>>",
                              "affectedComponent": "<<FILL: component name from the log>>"},
        "rca": {"rootCause": "<<FILL: 1-2 sentences, mention the release and what was not released>>", "knowledgeArticleId": "<<FILL: KB-2xx>>",
                "fix": "<<FILL: how the incident was resolved>>"},
        "incidentSummary": {"impact": "<<FILL>>", "timeline": "<<FILL: include at least two times>>", "rootCause": "<<FILL>>", "resolution": "<<FILL>>", "nextSteps": "<<FILL>>"},
    }


def start(c):
    c.copy("app/logs/order-billing-service-prod.log", "work/sanitized.log")


def scan(text, types):
    return [t for t in types if re.search(SENSITIVE[t], text)]


def checks(ev, c):
    out = []
    s = c.read("work/sanitized.log", "")
    left = scan(s, SECRET_TYPES)
    out.append(("No secrets in sanitized.log", bool(s) and not left, "Secrets still present: %s. Edit work/sanitized.log and run the scanner." % (left or "file missing")))
    pii = scan(s, PII_TYPES)
    out.append(("No PII in sanitized.log", bool(s) and not pii, "PII still present: %s." % (pii or "file missing")))
    orig = LOG.splitlines(); new = s.splitlines()
    keep = all(k in s for k in ["ERR_POOL_EXHAUSTED", "14:07:42", "active=10/10", "5.8.2", "CHG-5120", "PAYMENT_FAILED"]) and len(new) >= int(len(orig) * 0.9)
    out.append(("Diagnostics preserved", keep, "Do not delete log lines - mask only the sensitive values. Keep error codes, times, pool counts, release and change numbers."))
    inv = {x.strip().lower() for x in ev["sanitization"]["inventory"] if isinstance(x, str)}
    ntags = len(re.findall(r"\[[A-Za-z_ ]{3,}\]|<[A-Za-z_ ]{3,}>|\*{4,}|X{4,}", s))
    out.append(("Inventory and placeholders", len(inv & set(SENSITIVE)) >= 7 and ntags >= 9 and L.real(ev["sanitization"]["placeholderStyle"], 1), "Inventory must name at least 7 of the 9 types (api-key, password, token, cloud-key, email, phone, card, name, client-ip) and the file needs 9+ placeholders."))
    rp = ev["rewrittenPrompt"]
    bad = scan(rp, list(SENSITIVE))
    out.append(("Rewritten prompt", L.real(rp, 20) and not bad and L.any_kw(rp, ["root cause", "interpret", "timeline", "error"]), "Prompt must be 20+ words, ask for analysis, and contain no sensitive data (found: %s)." % (bad or "none")))
    li = ev["logInterpretation"]
    ok = (li["firstErrorTime"].strip() == "14:07:42" and li["errorCode"].strip().upper() == "ERR_POOL_EXHAUSTED" and str(li["failedPayments"]).strip() == str(FAILED)
          and L.any_kw(li["affectedComponent"], ["payment-service", "payment", "pool"]))
    out.append(("Log interpretation", ok, "Find the first ERROR line and count the PAYMENT_FAILED lines yourself (do not trust the AI's count). || First ERROR 14:07:42; component payment-service."))
    r = ev["rca"]
    ok = (L.any_kw(r["rootCause"], ["leak", "not release", "never release", "unreleased", "without releasing"]) and L.any_kw(r["rootCause"], ["5.8.2", "release", "deploy"])
          and r["knowledgeArticleId"].strip().upper() == "KB-201" and L.words(r["fix"]) >= 5 and L.any_kw(r["fix"], ["roll", "restart", "5.8.1", "revert"]))
    out.append(("RCA and KB", ok, "Root cause must explain the mechanism and the release; the KB id must come from the articles; the fix must say what restored service. || Connections not released on the retry path after 5.8.2; KB-201; restart then roll back to 5.8.1."))
    sm = ev["incidentSummary"]
    allt = " ".join(str(v) for v in sm.values())
    ok = all(L.real(sm[k], 5) for k in ("impact", "timeline", "rootCause", "resolution", "nextSteps")) and len(re.findall(r"\b\d{2}:\d{2}", sm["timeline"])) >= 2 and not scan(allt, list(SENSITIVE))
    out.append(("Incident summary", ok, "Each of the 5 headings needs 5+ words, the timeline needs 2+ clock times, and nothing sensitive may appear."))
    return out


def mutations(c):
    def m1():
        p = c.work / "sanitized.log"; p.write_text(p.read_text() + "\n2026-11-28 14:31:00 INFO leak sk_live_9fA3kQ7LmN2xT8vB\n")
    return [("secret re-introduced", m1)]

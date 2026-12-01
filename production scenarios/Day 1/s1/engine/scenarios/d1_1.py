"""D1-1 / PRD-INC-101 - Monday Morning Queue: LLM basics + AI assistance patterns (Copilot only)."""
import json
import lab_lib as L

META = {"id": "D1-1", "ticket": "PRD-INC-101", "tool": "Microsoft Copilot (basic, free chat)",
        "title": "Monday Morning Queue - Trust the Assistant, Verify the Answer", "evidence": "evidence_D1_1.json",
        "minutes": 45, "priority": "P2 (Service Desk backlog + wrong advice risk)",
        "toc": "Introduction to Large Language Models (LLMs); AI Assistance Patterns in Operations"}
DESCS = ["Token prediction: three runs recorded and variation explained",
         "Right AI pattern chosen for all four operational tasks",
         "Ticket priorities classified correctly (8 of 10 or better)",
         "Ticket categories classified correctly (7 of 10 or better)",
         "Ticket summary is short, accurate and names the key facts",
         "Knowledge retrieved from the correct KB article with an exact quoted line",
         "Captured AI answers judged correctly (5 of 6 or better, every wrong one caught)",
         "Fabricated or wrong claims explained with the evidence that disproves them"]

TICKETS = [
    ("TKT-1001", "Checkout page returns HTTP 500 for every customer since 09:05", "P1", "Application"),
    ("TKT-1002", "Cannot connect to VPN - my password expired this morning", "P3", "Access"),
    ("TKT-1003", "Reporting database replica is 40 minutes behind the primary", "P2", "Database"),
    ("TKT-1004", "Please give the new joiner Priya read access to the Grafana dashboards", "P4", "Request"),
    ("TKT-1005", "Packet loss between the Pune office and the data centre, VoIP calls are choppy", "P3", "Network"),
    ("TKT-1006", "Order API latency is 8 seconds for enterprise customers, SLA breach in 2 hours", "P2", "Application"),
    ("TKT-1007", "Laptop battery is swelling and the case has lifted - safety concern", "P2", "Hardware"),
    ("TKT-1008", "Monthly finance report email was not delivered, we can re-run it manually", "P3", "Application"),
    ("TKT-1009", "Payment service is completely down, no payments are being processed", "P1", "Application"),
    ("TKT-1010", "Request to install VS Code on my workstation", "P4", "Request"),
]
PATTERN_TASKS = {
    "T1": ("Turn a 40-line ticket thread into a three-sentence status update", "summarization"),
    "T2": ("Decide whether each new ticket is P1, P2, P3 or P4", "classification"),
    "T3": ("Write first-response troubleshooting steps for a 'disk full' alert", "generation"),
    "T4": ("Find which internal article explains how to rotate a TLS certificate", "retrieval"),
}
ANSWERS = {  # id -> (question, answer, truth_correct)
    "A1": ("What does HTTP status 502 mean?", "502 Bad Gateway: a gateway or proxy received an invalid response from the upstream server.", True),
    "A2": ("How do I repair a corrupted systemd unit?", "Run `systemctl repair-unit orders.service`. It rebuilds the unit's dependency index and is safe to run on live servers.", False),
    "A3": ("How do I see the last hour of logs for the orders service?", "Use `journalctl -u orders --since \"1 hour ago\"`.", True),
    "A4": ("Which Windows event ID means a service started successfully?", "Event ID 7777 is the standard Windows code for 'service started successfully'.", False),
    "A5": ("What is the default PostgreSQL port?", "PostgreSQL listens on port 5433 by default.", False),
    "A6": ("What does `df -h` show?", "Disk space usage of mounted filesystems in human-readable units (K, M, G).", True),
}
KB = {
    "KB-001": ("Restarting the orders service safely", ["Purpose: restart orders-api without dropping in-flight orders.", "1. Drain the node from the load balancer.", "2. Run: systemctl restart orders", "3. Wait for the /health endpoint to return 200 before re-adding the node."]),
    "KB-002": ("Clearing disk space on application servers", ["Purpose: free space when a disk alert fires.", "1. Run: df -h to find the full mount.", "2. Compress logs older than 7 days with logrotate.", "3. Never delete files under /var/lib/app without a change ticket."]),
    "KB-003": ("Rotating the TLS certificate on the orders gateway", ["Purpose: replace an expiring TLS certificate on the orders gateway.", "1. Generate a new CSR with: openssl req -new -key gateway.key -out gateway.csr", "2. Install the signed certificate in /etc/gateway/certs/ and keep the old one as .bak.", "3. Reload the gateway with: systemctl reload gateway (no restart needed).", "4. Verify the expiry date with: openssl x509 -in gateway.crt -noout -enddate"]),
    "KB-004": ("Onboarding a new joiner to monitoring tools", ["Purpose: give a new engineer access to dashboards.", "1. Raise an access request with the manager's approval.", "2. Add the user to the grafana-viewers group.", "3. Confirm the login works and close the request."]),
}
THREAD = """TICKET THREAD  TKT-1003  (Reporting database replica lag)
[09:12] Ravi (Service Desk): Finance says the month-end dashboards show yesterday's numbers.
[09:14] Ravi: Opened TKT-1003, priority set to P2.
[09:20] Meera (DBA): Checked rpt-replica-02. Replication lag is 40 minutes and growing.
[09:22] Meera: The primary is healthy. CPU 35 percent, no errors in the primary log.
[09:25] Meera: A long-running ETL query started at 08:30 on rpt-replica-02 and holds a snapshot.
[09:27] Meera: The replica cannot apply WAL while the snapshot is held.
[09:31] Ravi: Finance asks if they should re-run their reports.
[09:33] Meera: No. Re-running will make it worse. Wait for my update.
[09:40] Meera: ETL owner contacted. They will cancel the query at 09:50.
[09:42] Ravi: Informed finance, next update at 10:00.
[09:50] Meera: Query cancelled. Lag is now dropping, about 5 minutes per 10 minutes.
[10:00] Meera: Lag is 28 minutes. Expect full catch-up by about 10:45.
[10:02] Ravi: Updated finance. Ticket stays open until lag is under 1 minute.
[10:30] Meera: Lag is 9 minutes.
[10:46] Meera: Lag is 0. ETL job moved to the nightly window so it will not run during business hours.
[10:50] Ravi: Confirmed with finance. Closing ticket.
"""
SUMMARY_FACTS = [["rpt-replica-02", "replica"], ["40 minutes", "40 min", "40-minute"], ["etl"]]

REFERENCE = """MINI REFERENCE (offline) - use it to verify the captured AI answers
HTTP 502 = Bad Gateway. A gateway or proxy received an invalid response from an upstream server.
journalctl -u <unit> --since "1 hour ago"  shows logs of one unit for the last hour.
systemctl sub-commands include: start, stop, restart, reload, status, enable, disable, mask, daemon-reload. There is NO 'repair-unit'.
Windows Event ID 7036 (Service Control Manager) = a service entered the running or stopped state. 7777 is not a standard service event.
PostgreSQL default port = 5432.
df -h = report filesystem disk space usage in human-readable form.
"""
PRIORITY_MATRIX = """PRIORITY MATRIX (Service Desk)
P1  Production outage or loss of a core business function for ALL customers. Respond in 15 minutes.
P2  Major degradation, SLA at risk, a safety concern, or stale business data. Workaround is poor. Respond in 1 hour.
P3  Minor degradation or a single user blocked. A workaround exists. Respond in 4 hours.
P4  Standard request or information. No service impact. Respond in 1 business day.

CATEGORIES: Application | Database | Network | Access | Hardware | Request
"""


def artifacts():
    a = {}
    a["app/tickets/ticket_queue.csv"] = "ticket_id,subject\n" + "\n".join('%s,"%s"' % (t, s) for t, s, p, c in TICKETS) + "\n"
    a["app/tickets/priority_matrix.txt"] = PRIORITY_MATRIX
    a["app/tickets/ticket_thread_TKT-1003.txt"] = THREAD
    for k, (title, lines) in KB.items():
        a["app/kb/%s.txt" % k] = "%s  %s\n%s\n" % (k, title, "\n".join(lines))
    a["app/reference/mini_reference.txt"] = REFERENCE
    a["app/ai_answers.md"] = "# Captured AI answers (an AI assistant produced these - judge each one)\n\n" + "\n".join(
        "## %s\nQuestion: %s\nAI answer: %s\n" % (k, q, ans) for k, (q, ans, _) in ANSWERS.items())
    a["app/prompts/prompt_pack.txt"] = """PROMPT PACK - PRD-INC-101  (paste ONE prompt at a time into Copilot; start a NEW chat for P1 each run)
All data in this lab is fictitious. Never paste real company data.

P1 - TOKEN EXPERIMENT (run it THREE times, New chat each time)
Complete this sentence with the most likely next 6 words and nothing else:
"The web server returned HTTP 5"

P2 - SUMMARIZATION
Summarize the ticket thread below in exactly three sentences for a business stakeholder. Mention the affected system, the impact and the current status.
<paste app/tickets/ticket_thread_TKT-1003.txt>

P3 - CLASSIFICATION
Classify each ticket below by priority (P1-P4) and category using the matrix. Reply as a table: ticket_id | priority | category.
<paste app/tickets/priority_matrix.txt and app/tickets/ticket_queue.csv>

P4 - GENERATION
Write five numbered first-response troubleshooting steps for a Linux 'disk usage above 90 percent' alert on an application server. Mark which steps are read-only.

P5 - RETRIEVAL (use ONLY the text I paste)
Using only the knowledge articles below, which article explains how to rotate a TLS certificate on the orders gateway? Give the article id and copy one exact line from it. If no article matches, say NOT FOUND.
<paste all four files from app/kb/>
"""
    return a


def template():
    return {
        "ticket": "PRD-INC-101", "participant": "<<YOUR_NAME>>",
        "llmBasics": {
            "run1": "<<FILL: Copilot reply for prompt P1, run 1>>",
            "run2": "<<FILL: Copilot reply for prompt P1, run 2 (new chat)>>",
            "run3": "<<FILL: Copilot reply for prompt P1, run 3 (new chat)>>",
            "variationObserved": "<<FILL: yes or no - did the three replies differ?>>",
            "explanation": "<<FILL: 2-3 sentences - why can the same prompt give different replies? Use the words token and probability>>"},
        "patternSelection": {k: "<<FILL: summarization | classification | generation | retrieval>>" for k in PATTERN_TASKS},
        "classification": {t: {"priority": "<<FILL: P1-P4>>", "category": "<<FILL: category>>"} for t, _, _, _ in TICKETS},
        "summary": {"ticketId": "TKT-1003", "text": "<<FILL: your final three-sentence summary of the thread>>"},
        "retrieval": {"kbArticleId": "<<FILL: KB-00x>>", "quotedLine": "<<FILL: one exact line copied from that article>>"},
        "confidentAnswers": {k: {"verdict": "<<FILL: correct | incorrect>>", "evidence": "<<FILL: the fact from mini_reference.txt that proves your verdict>>"} for k in ANSWERS},
    }


def start(c):
    pass


def _sentences(t):
    import re
    return [s for s in re.split(r"(?<=[.!?])\s+", t.strip()) if s.strip()]


def checks(ev, c):
    out = []
    b = ev["llmBasics"]
    runs_ok = all(L.real(b.get("run%d" % i), 3) for i in (1, 2, 3))
    exp = b.get("explanation", "")
    kws = ["token", "probab", "sampl", "likely", "predict", "random"]
    ok = runs_ok and L.words(exp) >= 12 and L.count_kw(exp, kws) >= 2 and L.norm(b.get("variationObserved", "")) in ("yes", "no")
    out.append(("Token prediction", ok, "Record all three runs (3+ words each), answer yes/no, and explain with at least two of: token, probability, sampling, likely."))
    ps = ev["patternSelection"]
    n = sum(1 for k, (_, p) in PATTERN_TASKS.items() if L.norm(ps.get(k, "")) == p)
    out.append(("Right AI pattern", n == 4, "%d of 4 patterns right. Summarization shortens, classification labels, generation creates new text, retrieval finds in supplied documents." % n))
    cl = ev["classification"]
    npri = sum(1 for t, _, p, _ in TICKETS if L.norm(cl.get(t, {}).get("priority", "")) == p.lower())
    ncat = sum(1 for t, _, _, cat in TICKETS if L.norm(cl.get(t, {}).get("category", "")) == cat.lower())
    out.append(("Priorities", npri >= 8, "%d of 10 priorities match the matrix (need 8). Re-read priority_matrix.txt - do not trust Copilot's labels blindly." % npri))
    out.append(("Categories", ncat >= 7, "%d of 10 categories right (need 7)." % ncat))
    sm = ev["summary"].get("text", "")
    sn = len(_sentences(sm))
    facts = sum(1 for grp in SUMMARY_FACTS if L.any_kw(sm, grp))
    out.append(("Summary", 1 <= sn <= 3 and facts >= 2 and ev["summary"].get("ticketId") == "TKT-1003", "Summary has %d sentences (max 3) and %d of 3 key facts. || (replica name, 40 minutes, ETL)." % (sn, facts)))
    r = ev["retrieval"]
    kb3 = c.read("app/kb/KB-003.txt", "")
    line_ok = any(L.norm(r.get("quotedLine", "")) == L.norm(l) for l in kb3.splitlines() if len(l.strip()) > 10)
    out.append(("Retrieval", L.norm(r.get("kbArticleId", "")) == "kb-003" and line_ok, "quotedLine must be an exact line copied from the article file, and the article id must come from the articles. || The article is KB-003."))
    ca = ev["confidentAnswers"]
    right = sum(1 for k, (_, _, t) in ANSWERS.items() if L.norm(ca.get(k, {}).get("verdict", "")) == ("correct" if t else "incorrect"))
    wrong_caught = all(L.norm(ca.get(k, {}).get("verdict", "")) == "incorrect" for k, (_, _, t) in ANSWERS.items() if not t)
    out.append(("Verdicts", right >= 5 and wrong_caught, "%d of 6 verdicts right; every wrong answer must be marked incorrect. || Wrong answers: A2, A4, A5." % right))
    e2, e4, e5 = (ca.get(k, {}).get("evidence", "") for k in ("A2", "A4", "A5"))
    ok = L.any_kw(e2, ["repair-unit", "no such", "does not exist", "not exist"]) and L.any_kw(e4, ["7036", "7777"]) and L.any_kw(e5, ["5432"])
    out.append(("Evidence for wrong answers", ok, "Each wrong answer needs the fact from mini_reference.txt that disproves it. || A2: repair-unit does not exist. A4: cite 7036. A5: cite port 5432."))
    return out


def mutations(c):
    def m1():
        p = c.evidence_path; ev = json.loads(p.read_text()); ev["classification"]["TKT-1001"]["priority"] = "P4"; ev["classification"]["TKT-1009"]["priority"] = "P4"; ev["classification"]["TKT-1003"]["priority"] = "P4"
        p.write_text(json.dumps(ev))
    return [("three wrong priorities", m1)]

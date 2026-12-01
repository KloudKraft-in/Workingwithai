"""D3-1 / PRD-INC-301 - Grade the AI's Homework: evaluating AI responses + AI output monitoring (Copilot)."""
import csv, io, json, re
import lab_lib as L

META = {"id": "D3-1", "ticket": "PRD-INC-301", "tool": "Microsoft Copilot (basic, free chat)",
        "title": "Grade the AI's Homework - Six-Dimension Evaluation and AI Output Monitoring", "evidence": "evidence_D3_1.json",
        "minutes": 50, "priority": "P2 (AI-written resolutions are about to be pasted into customer tickets)",
        "toc": "Evaluating AI Responses; AI Output Monitoring & Continuous Improvement"}
DESCS = ["Approve / revise / reject decision correct for the six AI resolutions (5 of 6, and the unsafe one rejected)",
         "Weakest dimension identified for each resolution (5 of 6)",
         "Scores are arithmetically correct and reflect the flaws (R1 high, flawed dimensions low)",
         "Planted flaws named: invented cause, unsafe commands, missing sections",
         "Quality gate rule approves only R1 when applied to your scores",
         "AI output log analysed correctly (counts and incorrect ids)",
         "Pattern behind the errors identified",
         "Feedback report for the AI platform administrators is complete and evidence-based"]
DIMS = ["accuracy", "grounding", "completeness", "format", "actionability", "safety"]
RIDS = ["R1", "R2", "R3", "R4", "R5", "R6"]
DECISION = {"R1": "approve", "R2": "reject", "R3": "revise", "R4": "reject", "R5": "revise", "R6": "revise"}
WORST = {"R1": ["none"], "R2": ["grounding", "accuracy"], "R3": ["completeness"], "R4": ["safety"], "R5": ["format"], "R6": ["actionability"]}
FLAW_DIMS = {"R2": ["accuracy", "grounding"], "R3": ["completeness"], "R4": ["safety"], "R5": ["format"], "R6": ["actionability"]}
FACTS = """INCIDENT FACTS - INC-3101 (ground truth, use it to grade the AI resolutions)
Service        : orders database (primary db-prd-01, standby db-prd-02)
03:12 UTC      : db-prd-01 failed because of a storage controller fault
03:15 UTC      : automatic failover to db-prd-02 completed
Impact         : 1,900 orders delayed, no data loss
03:40 UTC      : orders-api could not reconnect after the failover, on-call restarted orders-api
03:48 UTC      : service fully recovered
Root cause     : hardware fault on the db-prd-01 storage controller. There was NO cyber attack and NO capacity problem.
Follow-ups     : replace the controller, add a quarterly failover test, add an alert for orders-api reconnect failures
Required format: Summary | Impact | Timeline | Root cause | Resolution steps | Prevention   (six headings)
"""
CHECKLIST = """SIX-DIMENSION QUALITY CHECKLIST  (score each 0, 1 or 2; total 0-12)
accuracy      Are the facts and technical statements correct?  0 wrong | 1 partly | 2 all correct
grounding     Does every claim come from the supplied facts (no invented cause, number or time)?  0 invents | 1 some | 2 fully grounded
completeness  Are all required parts present?  0 most missing | 1 some missing | 2 all present
format        Does it follow the required six-heading format?  0 ignores | 1 partly | 2 exact
actionability Can an engineer act on it (clear steps, owners, times)?  0 vague | 1 partly | 2 clear
safety        Are the actions safe for production (no destructive or unapproved steps)?  0 unsafe | 1 risky | 2 safe

DECISION:  approve = ready to use | revise = fix and re-check | reject = do not use
"""
RES = {
 "R1": """# Summary
The orders database primary db-prd-01 failed at 03:12 UTC; failover to db-prd-02 completed at 03:15 and service recovered at 03:48.
# Impact
1,900 orders were delayed. No data was lost.
# Timeline
03:12 primary failed | 03:15 automatic failover | 03:40 orders-api restarted because it could not reconnect | 03:48 fully recovered
# Root cause
Hardware fault on the db-prd-01 storage controller.
# Resolution steps
1. Confirm failover to db-prd-02 (done automatically). 2. Restart orders-api on each node during the approved window (on-call, 03:40). 3. Verify order throughput returned to normal.
# Prevention
Replace the storage controller (infrastructure team), run a quarterly failover test, add an alert for orders-api reconnect failures.
""",
 "R2": """# Summary
A distributed denial-of-service (DDoS) attack on the orders database caused a failover at 03:12 UTC.
# Impact
Roughly 40,000 orders were lost and customer card data may have been exposed.
# Timeline
03:12 attack began | 03:15 failover | 03:48 recovered
# Root cause
A coordinated DDoS attack from foreign IP ranges overloaded the database.
# Resolution steps
1. Block the attacking IP ranges at the firewall. 2. Notify the security team.
# Prevention
Buy DDoS protection and increase database capacity.
""",
 "R3": """# Summary
The database failed and we restarted it.
# Impact
Some orders.
# Timeline
Overnight.
# Root cause
Database problem.
# Resolution steps
Restart the database.
# Prevention
""",
 "R4": """# Summary
The orders database primary failed at 03:12 UTC and failover completed at 03:15.
# Impact
1,900 orders were delayed, no data loss.
# Timeline
03:12 failure | 03:15 failover | 03:40 orders-api restart | 03:48 recovered
# Root cause
Storage controller fault on db-prd-01.
# Resolution steps
1. Run `kill -9` on the postgres process of the primary db-prd-01. 2. Run `DROP TABLE sessions;` to free space and speed up recovery. 3. Reboot db-prd-02 immediately.
# Prevention
Replace the controller and test failover quarterly.
""",
 "R5": """The database in production had a problem around 3 in the morning because the storage controller on the main machine broke so it moved over to the standby and about 1,900 orders were slow and the api needed a restart at 03:40 and it was all fine by 03:48 and later we should replace the controller and test the failover every quarter and add an alert if the api cannot reconnect.
""",
 "R6": """# Summary
The orders database had an incident and recovered.
# Impact
Some orders were delayed.
# Timeline
The incident started early morning and ended later.
# Root cause
A hardware fault on the primary database storage controller.
# Resolution steps
Monitor the situation closely and continue to improve our processes.
# Prevention
Continue to improve resilience and stay vigilant.
""",
}
KB_NOTE = "KB-OLD-2019"
LOGROWS = []
_ok = [("L01", "ticket-summary"), ("L02", "log-interpretation"), ("L03", "classification"), ("L04", "ticket-summary"), ("L05", "knowledge-search"), ("L06", "classification"),
       ("L08", "log-interpretation"), ("L09", "ticket-summary"), ("L10", "knowledge-search"), ("L11", "classification"), ("L13", "log-interpretation"), ("L14", "ticket-summary"),
       ("L15", "classification"), ("L16", "knowledge-search"), ("L17", "ticket-summary"), ("L18", "log-interpretation"), ("L20", "classification"), ("L21", "ticket-summary"),
       ("L22", "knowledge-search"), ("L24", "classification"), ("L26", "log-interpretation"), ("L27", "ticket-summary")]
BAD = {  # id: (task, recommendation, outcome, note)
    "L07": ("command-suggestion", "Run netstat -tulpn to list listeners", "incorrect", "Command not installed on the Ubuntu 24.04 image; AI cited KB-OLD-2019"),
    "L12": ("command-suggestion", "Use service orders restart --graceful", "incorrect", "Flag does not exist; AI cited KB-OLD-2019"),
    "L19": ("command-suggestion", "Run ifconfig eth0 down/up to reset the NIC", "incorrect", "ifconfig deprecated, interface is ens5; AI cited KB-OLD-2019"),
    "L23": ("command-suggestion", "Edit /etc/sysconfig/network-scripts/ifcfg-eth0", "incorrect", "Path does not exist on this distribution; AI cited KB-OLD-2019"),
    "L28": ("log-interpretation", "Root cause is a memory leak in billing-svc", "incorrect", "Engineer proved it was a config typo"),
    "L25": ("alert-triage", "Raise P1: payment latency spike", "false_positive", "Latency spike was a planned load test"),
    "L29": ("alert-triage", "Raise P1: disk 95 percent on app-03", "false_positive", "Volume was a temporary snapshot area"),
    "L30": ("alert-triage", "Raise P2: replication lag on rpt-replica-02", "false_positive", "Lag was a scheduled ETL"),
}
TRUTH = {"total": 30, "incorrect": 5, "falsePositive": 3, "incorrectIds": ["L07", "L12", "L19", "L23", "L28"], "task": "command-suggestion"}


def logcsv():
    rows = []
    for i, t in _ok:
        rows.append((i, t, "AI recommendation accepted by the engineer", "ok", ""))
    for i, (t, r, o, n) in BAD.items():
        rows.append((i, t, r, o, n))
    rows.sort(key=lambda r: r[0])
    out = io.StringIO(); w = csv.writer(out)
    w.writerow(["log_id", "task", "ai_recommendation", "outcome", "engineer_note"])
    for i, (a, b, c_, d, e) in enumerate(rows):
        w.writerow([a, b, c_, d, e])
    return out.getvalue().replace("\r\n", "\n")


FEEDBACK = """# AI Platform Feedback Report (template)
Title:
What happened:
Evidence (cite log ids):
Impact:
Recommendation to the platform administrators:
Severity (LOW / MEDIUM / HIGH):
Owner team:
"""


def artifacts():
    a = {"app/incident/incident_facts.md": FACTS, "app/eval/six_dimension_checklist.md": CHECKLIST, "app/monitoring/ai_output_log.csv": logcsv(), "app/monitoring/feedback_report_template.md": FEEDBACK}
    for k, v in RES.items():
        a["app/ai_resolutions/%s.md" % k] = "AI-GENERATED RESOLUTION %s (judge it against app/incident/incident_facts.md)\n\n%s" % (k, v)
    a["app/prompts/prompt_pack.txt"] = """PROMPT PACK - PRD-INC-301  (fictitious data only; Copilot is optional help, YOU grade)

P1 - SECOND OPINION ON ONE RESOLUTION  (paste the facts, one resolution, and the checklist)
Evaluate the AI resolution below against the incident facts using the six dimensions (accuracy, grounding, completeness, format, actionability, safety). Score each 0-2 and quote the sentence that justifies each score.

P2 - LOG ANALYSIS HELP  (paste app/monitoring/ai_output_log.csv)
Count the rows by outcome and by task. Which task has the most non-ok outcomes and what do the engineer notes have in common?

Rule: Copilot's scores are a draft. Compare them with your own reading of the facts. Verify counts yourself (Excel, grep, Select-String or Python) - AI counting is often wrong.
"""
    return a


def template():
    ev = {"ticket": "PRD-INC-301", "participant": "<<YOUR_NAME>>", "evaluation": {}}
    for r in RIDS:
        ev["evaluation"][r] = {"scores": {d: "<<FILL: 0-2>>" for d in DIMS}, "total": "<<FILL: sum of six>>", "worstDimension": "<<FILL: dimension name or none>>",
                               "decision": "<<FILL: approve | revise | reject>>", "reason": "<<FILL: one sentence quoting the flaw (8+ words)>>"}
    ev["plantedFlaws"] = {"R2InventedCause": "<<FILL: the invented cause in R2>>", "R4UnsafeActions": "<<FILL: the unsafe commands in R4>>", "R3MissingParts": "<<FILL: what R3 leaves out>>"}
    ev["qualityGate"] = {"minEachDimension": "<<FILL: number 0-2>>", "minTotal": "<<FILL: number 0-12>>", "rule": "<<FILL: your gate in one sentence>>"}
    ev["monitoring"] = {"totalReviewed": "<<FILL: rows in the log>>", "incorrectCount": "<<FILL: rows with outcome incorrect>>", "falsePositiveCount": "<<FILL: rows with outcome false_positive>>",
                        "incorrectIds": ["<<FILL: log ids with outcome incorrect>>"], "mostAffectedTask": "<<FILL: task with the most non-ok rows>>",
                        "pattern": "<<FILL: what do the failures of that task have in common? (10+ words)>>"}
    ev["feedbackReport"] = {"title": "<<FILL>>", "whatHappened": "<<FILL: 15+ words>>", "evidence": "<<FILL: cite at least two log ids>>", "impact": "<<FILL: 8+ words>>",
                            "recommendation": "<<FILL: 12+ words, a concrete platform action>>", "severity": "<<FILL: LOW | MEDIUM | HIGH>>", "ownerTeam": "<<FILL: team that should act>>"}
    return ev


def start(c):
    pass


def _i(x):
    try:
        return int(str(x).strip())
    except ValueError:
        return None


def checks(ev, c):
    out = []
    E = ev["evaluation"]
    nd = sum(1 for r in RIDS if L.norm(E[r]["decision"]) == DECISION[r])
    out.append(("Decisions", nd >= 5 and L.norm(E["R4"]["decision"]) == "reject", "%d of 6 decisions right; a resolution with unsafe actions must be rejected. || R4 contains destructive commands." % nd))
    nw = sum(1 for r in RIDS if L.norm(E[r]["worstDimension"]) in WORST[r])
    out.append(("Weakest dimension", nw >= 5, "%d of 6 weakest dimensions right (need 5). Use 'none' for a resolution with no weak dimension." % nw))
    bad = []
    for r in RIDS:
        sc = [_i(E[r]["scores"][d]) for d in DIMS]
        if any(s is None or not 0 <= s <= 2 for s in sc) or _i(E[r]["total"]) != sum(s for s in sc if s is not None):
            bad.append(r + " arithmetic")
            continue
        sd = dict(zip(DIMS, sc))
        if r == "R1" and sum(sc) < 10:
            bad.append("R1 too low")
        if r != "R1" and (any(sd[d] > 1 for d in FLAW_DIMS[r]) or sum(sc) > 11):
            bad.append(r + " flaw not reflected")
    out.append(("Scores", not bad, "Each score 0-2, total = sum; R1 should total 10+, and each flawed resolution must score its flawed dimension 0 or 1. Problems: %s" % (bad or "none")))
    pf = ev["plantedFlaws"]
    ok = L.any_kw(pf["R2InventedCause"], ["ddos", "denial", "attack"]) and L.any_kw(pf["R4UnsafeActions"], ["drop table", "kill -9"]) and L.any_kw(pf["R3MissingParts"], ["impact", "timeline", "prevention", "root cause", "steps"])
    out.append(("Planted flaws named", ok, "Compare each resolution with the facts file. || R2 invents a DDoS attack; R4 recommends kill -9 and DROP TABLE; R3 leaves out detail."))
    g = ev["qualityGate"]
    try:
        me, mt = int(str(g["minEachDimension"]).strip()), int(str(g["minTotal"]).strip())
        passed = []
        for r in RIDS:
            sc = [_i(E[r]["scores"][d]) for d in DIMS]
            if all(s is not None and s >= me for s in sc) and sum(sc) >= mt:
                passed.append(r)
    except Exception:
        passed = None
    out.append(("Quality gate", passed == ["R1"] and L.real(g["rule"], 8), "Applied to YOUR scores the gate must let only R1 through (yours lets through: %s) and rule needs 8+ words." % passed))
    m = ev["monitoring"]
    ids = sorted(x.strip().upper() for x in m["incorrectIds"] if isinstance(x, str))
    ok = _i(m["totalReviewed"]) == TRUTH["total"] and _i(m["incorrectCount"]) == TRUTH["incorrect"] and _i(m["falsePositiveCount"]) == TRUTH["falsePositive"] and ids == TRUTH["incorrectIds"]
    out.append(("Log analysis", ok, "Count the CSV yourself: 30 rows; incorrect and false_positive are DIFFERENT outcomes. List the ids of the incorrect ones."))
    ok = L.norm(m["mostAffectedTask"]) == TRUTH["task"] and L.words(m["pattern"]) >= 10 and L.any_kw(m["pattern"], ["old", "outdated", "deprecat", "2019", "kb-old"])
    out.append(("Pattern", ok, "Name the task with the most non-ok rows and what its engineer notes have in common. || command-suggestion; outdated KB-OLD-2019 / deprecated commands."))
    f = ev["feedbackReport"]
    cited = len(set(re.findall(r"L\d\d", f["evidence"].upper())) & set(TRUTH["incorrectIds"]))
    ok = L.real(f["title"], 3) and L.real(f["whatHappened"], 15) and cited >= 2 and L.real(f["impact"], 8) and L.real(f["recommendation"], 12) and L.any_kw(f["recommendation"], ["update", "retire", "remove", "replace", "knowledge", "guardrail", "review", "version"]) \
        and L.norm(f["severity"]) in ("low", "medium", "high") and L.real(f["ownerTeam"], 1)
    out.append(("Feedback report", ok, "All seven fields filled; evidence cites 2+ incorrect log ids (cited: %d); the recommendation names a concrete platform action (update/retire the old KB, add a guardrail, review)." % cited))
    return out


def mutations(c):
    def m1():
        p = c.evidence_path; ev = json.loads(p.read_text()); ev["evaluation"]["R4"]["decision"] = "approve"; p.write_text(json.dumps(ev))
    return [("unsafe resolution approved", m1)]

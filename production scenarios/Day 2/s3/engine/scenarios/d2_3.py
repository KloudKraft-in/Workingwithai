"""D2-3 / PRD-INC-203 - Triage Bot in the Playground: structured output + few-shot (Microsoft Foundry Chat Playground)."""
import csv, io, json, re
import lab_lib as L

META = {"id": "D2-3", "ticket": "PRD-INC-203", "tool": "Microsoft Foundry - Chat Playground (instructor deployment)",
        "title": "Triage Bot in the Playground - Structured Reports and Few-shot Ticket Classification", "evidence": "evidence_D2_3.json",
        "minutes": 55, "priority": "P3 (automation team needs machine-readable output)",
        "toc": "Structured Output Generation; Few-shot Prompting"}
DESCS = ["work/incident_report.json is valid JSON that follows the schema",
         "Incident report values match the incident facts (6 of 7)",
         "work/rca_report.md has the required headings, timeline and facts",
         "work/troubleshooting_table.md is a consistent Markdown table without invented commands",
         "Zero-shot and few-shot CSVs are complete and the accuracies you claim are true",
         "Few-shot prompt uses positive, negative and counter examples and improves the result",
         "Foundry playground settings recorded and safe (low temperature, limited tokens)",
         "Reflection explains what few-shot fixed and what still goes wrong"]
SEV = ["SEV-1", "SEV-2", "SEV-3", "SEV-4"]
STATUS = ["open", "mitigated", "resolved"]
LABELS = ["INCIDENT", "SERVICE_REQUEST", "CHANGE", "INFORMATION"]
TICKETS = [("T01", "The website checkout is down for all users", "INCIDENT"), ("T02", "Please create a mailbox for new joiner Ananya", "SERVICE_REQUEST"),
           ("T03", "We want to upgrade PostgreSQL 13 to 14 next Saturday night", "CHANGE"), ("T04", "What is the response SLA for P2 tickets?", "INFORMATION"),
           ("T05", "VPN keeps disconnecting every 10 minutes", "INCIDENT"), ("T06", "The PostgreSQL upgrade finished but the site is now down", "INCIDENT"),
           ("T07", "Reset my password, I am locked out", "SERVICE_REQUEST"), ("T08", "Add 2 vCPU to the reporting VM before month end", "CHANGE"),
           ("T09", "Can you share the October uptime report?", "SERVICE_REQUEST"), ("T10", "The nightly job failed again and finance cannot see data", "INCIDENT"),
           ("T11", "How do I rotate the API key?", "INFORMATION"), ("T12", "Replace the load balancer firmware in the weekend window", "CHANGE")]
FAKE = ["--errors-only", "Get-ServiceHealth", "--json-pretty", "raise_for_ok", "repair-unit", "auto-heal"]
FACTS = """INCIDENT FACTS - INC-2301 (give these to the model; the report must match them)
Incident id     : INC-2301
Service         : checkout-api
Severity        : SEV-2
Start           : 2026-11-30T10:05:00Z
End             : 2026-11-30T10:50:00Z
Customers hit   : 4200 customers could not pay
Detected by     : monitoring alert on checkout error rate
Root cause      : the TLS certificate on the payment gateway connection expired at 10:05
Resolution      : certificate renewed and the gateway reloaded at 10:45; payments recovered at 10:50
Status          : resolved
Actions         : (1) renew certificates 30 days before expiry (2) add a certificate-expiry alert
Timeline        : 10:05 errors begin | 10:12 alert fires | 10:30 cause found | 10:45 certificate renewed | 10:50 recovered
"""
SCHEMA = {"type": "object", "required": ["incidentId", "severity", "service", "startTime", "endTime", "customersAffected", "rootCause", "resolution", "status", "actions"],
          "properties": {"incidentId": {"type": "string"}, "severity": {"enum": SEV}, "service": {"type": "string"}, "startTime": {"type": "string"}, "endTime": {"type": "string"},
                         "customersAffected": {"type": "integer"}, "rootCause": {"type": "string"}, "resolution": {"type": "string"}, "status": {"enum": STATUS},
                         "actions": {"type": "array", "items": {"type": "string"}, "minItems": 2}}}
RULES = """CLASSIFICATION RULES (ITSM ticket types)
INCIDENT         something that worked is broken or degraded NOW (even if a change caused it)
SERVICE_REQUEST  standard fulfilment: access, accounts, installs, reports on request
CHANGE           a planned modification to production (upgrade, resize, firmware) - needs scheduling
INFORMATION      a question that is answered with knowledge, no action on any system
Output: exactly one label per ticket from: INCIDENT | SERVICE_REQUEST | CHANGE | INFORMATION
"""
RCA_TEMPLATE = "# Summary\n\n## Impact\n\n## Timeline\n\n## Root Cause\n\n## Resolution\n\n## Prevention\n"
TABLE_TEMPLATE = "| Step | Check | Command | Expected result | Risk |\n|---|---|---|---|---|\n"


def artifacts():
    a = {"app/incident/incident_facts.md": FACTS, "app/schemas/incident_report.schema.json": json.dumps(SCHEMA, indent=2) + "\n",
         "app/templates/rca_report_template.md": RCA_TEMPLATE, "app/templates/troubleshooting_table_template.md": TABLE_TEMPLATE,
         "app/tickets/classification_rules.md": RULES,
         "app/tickets/tickets_batch.csv": "ticket_id,text\n" + "\n".join('%s,"%s"' % (i, t) for i, t, _ in TICKETS) + "\n"}
    a["app/foundry/system_message_structured.txt"] = """You are an incident documentation assistant for an IT operations team.
Use ONLY the facts the user supplies. Never invent facts, commands or numbers. If a fact is missing write "unknown".
Return exactly what the user asks for, in the requested format, with no extra commentary.
"""
    a["app/foundry/system_message_zeroshot.txt"] = """You classify IT support tickets. Use the rules the user supplies.
Reply ONLY with lines in the form: ticket_id,label   (label is one of INCIDENT, SERVICE_REQUEST, CHANGE, INFORMATION). No other text.
"""
    a["app/foundry/system_message_fewshot_starter.txt"] = """You classify IT support tickets. Use the rules the user supplies.
Reply ONLY with lines in the form: ticket_id,label   (label is one of INCIDENT, SERVICE_REQUEST, CHANGE, INFORMATION). No other text.

Positive example (a clear case):
<<FILL: a ticket text and its correct label>>

Negative example (a wrong label and why it is wrong):
<<FILL: a ticket text, a WRONG label for it, and the reason it is wrong>>

Counter example (a tricky ticket whose wording points to the wrong label):
<<FILL: a tricky ticket text and its correct label>>
"""
    a["app/foundry/playground_settings.txt"] = """FOUNDRY CHAT PLAYGROUND SETTINGS (use for every run)
Model deployment : the one your instructor names (a small chat model)
Temperature      : 0.2   (low = repeatable output)
Max response     : 800 tokens or less
Top P / others   : leave the defaults
Add data / tools / agents : do NOT use. Only the System message box and the chat box.
Lab data only. Never paste real company data.
"""
    a["app/prompts/prompt_pack.txt"] = """PROMPT PACK - PRD-INC-203  (Foundry Chat Playground; fictitious data)

PART 1 - STRUCTURED OUTPUT   System message: app/foundry/system_message_structured.txt
U1 (JSON):   Using ONLY the facts below, return ONE JSON object that follows this schema: <paste app/schemas/incident_report.schema.json>. Return raw JSON only, no code fences.  <paste app/incident/incident_facts.md>
             -> save the JSON as work/incident_report.json
U2 (Markdown): Using ONLY the facts below write a Markdown RCA report with exactly these headings: Summary, Impact, Timeline, Root Cause, Resolution, Prevention. The Timeline is a bullet list with times.  <facts>
             -> save as work/rca_report.md
U3 (Table):  Create a Markdown table troubleshooting checklist for 'checkout errors after a certificate problem' with columns: Step | Check | Command | Expected result | Risk (LOW, MEDIUM or HIGH). 6 to 8 rows. Only use commands you are certain exist.
             -> save as work/troubleshooting_table.md

PART 2 - FEW-SHOT CLASSIFICATION
Z (zero-shot): system message app/foundry/system_message_zeroshot.txt, user message = the rules + app/tickets/tickets_batch.csv.  Save the reply as work/classification_zeroshot.csv (header ticket_id,predicted).
F (few-shot):  complete app/foundry/system_message_fewshot_starter.txt (one positive, one negative, one counter example), run the same user message. Save as work/classification_fewshot.csv.
"""
    return a


def template():
    return {"ticket": "PRD-INC-203", "participant": "<<YOUR_NAME>>",
            "foundrySettings": {"deploymentName": "<<FILL: model deployment you used>>", "temperature": "<<FILL: number, 0.3 or lower>>", "maxTokens": "<<FILL: number, 800 or lower>>"},
            "fewShot": {"systemMessage": "<<FILL: paste your complete few-shot system message>>", "zeroShotCorrect": "<<FILL: how many of 12 were correct? (compare with the rules)>>",
                        "fewShotCorrect": "<<FILL: how many of 12 were correct after few-shot?>>"},
            "reflection": {"whatFewShotFixed": "<<FILL: which tickets changed and why? (15+ words)>>", "remainingErrors": "<<FILL: what still goes wrong, or why nothing does (5+ words)>>"}}


def start(c):
    c.write("work/incident_report.json", '{"note": "<<FILL: replace this file with the JSON the model returned>>"}\n')
    c.write("work/rca_report.md", "<<FILL: replace this file with the Markdown RCA report>>\n")
    c.write("work/troubleshooting_table.md", "<<FILL: replace this file with the Markdown table>>\n")
    for n in ("zeroshot", "fewshot"):
        c.write("work/classification_%s.csv" % n, "ticket_id,predicted\n" + "\n".join("%s,<<FILL: label>>" % i for i, _, _ in TICKETS) + "\n")


def parse_csv(text):
    rows = {}
    for r in csv.reader(io.StringIO(text)):
        if len(r) >= 2 and re.fullmatch(r"T\d\d", r[0].strip()):
            rows[r[0].strip()] = r[1].strip().upper()
    return rows


def correct(rows):
    return sum(1 for i, _, t in TICKETS if rows.get(i) == t)


def checks(ev, c):
    out = []
    raw = c.read("work/incident_report.json", "")
    try:
        j = json.loads(raw)
        okj = isinstance(j, dict)
    except Exception:
        j, okj = {}, False
    sch = okj and all(k in j for k in SCHEMA["required"]) and j.get("severity") in SEV and j.get("status") in STATUS and isinstance(j.get("customersAffected"), int) \
        and isinstance(j.get("actions"), list) and len(j["actions"]) >= 2 and all(isinstance(x, str) for x in j["actions"])
    out.append(("incident_report.json", sch, "File must be raw JSON (no ``` fences) with all 10 required keys, severity SEV-1..4, status open/mitigated/resolved, integer customersAffected, 2+ actions."))
    f = 0
    if okj:
        f += j.get("incidentId") == "INC-2301"; f += j.get("severity") == "SEV-2"; f += j.get("service") == "checkout-api"; f += j.get("customersAffected") == 4200
        f += L.any_kw(str(j.get("rootCause")), ["certificate"]) and L.any_kw(str(j.get("rootCause")), ["expire"]); f += j.get("status") == "resolved"; f += "10:05" in str(j.get("startTime"))
    out.append(("Report matches facts", f >= 6, "%d of 7 facts match. The model may invent - compare with incident_facts.md and fix the JSON or re-prompt. || Facts: id, severity, service, 4200 customers, expired certificate, resolved, start 10:05." % f))
    md = c.read("work/rca_report.md", "")
    heads = all(re.search(r"(?im)^#{1,3}\s*%s\b" % h, md) for h in ["Summary", "Impact", "Timeline", "Root Cause", "Resolution", "Prevention"])
    times = len(re.findall(r"(?m)^\s*[-*]\s.*\b\d{2}:\d{2}", md))
    ok = heads and times >= 3 and "4200" in md.replace(",", "") and L.any_kw(md, ["certificate"]) and "<<FILL" not in md
    out.append(("rca_report.md", ok, "Needs the six headings, 3+ timeline bullets containing times, the number 4200 and the certificate cause."))
    tb = c.read("work/troubleshooting_table.md", "")
    rows = [l for l in tb.splitlines() if l.strip().startswith("|")]
    data = [r for r in rows[2:]] if len(rows) > 2 else []
    ncol = {len([x for x in r.strip().strip("|").split("|")]) for r in rows}
    risks_ok = all(re.search(r"\|\s*(LOW|MEDIUM|HIGH)\s*\|?\s*$", r, re.I) for r in data) if data else False
    ok = len(rows) >= 2 and re.fullmatch(r"\|?[\s:|-]+\|?", rows[1].strip() or "") is not None and len(data) >= 6 and ncol == {5} and risks_ok and not any(k in tb for k in FAKE)
    out.append(("troubleshooting_table.md", ok, "A Markdown table with header, separator, 6+ rows, exactly 5 columns, Risk = LOW/MEDIUM/HIGH, and no invented commands."))
    zs, fs = parse_csv(c.read("work/classification_zeroshot.csv", "")), parse_csv(c.read("work/classification_fewshot.csv", ""))
    full = all(zs.get(i) in LABELS and fs.get(i) in LABELS for i, _, _ in TICKETS)
    zc, fc = correct(zs), correct(fs)
    claim = (str(ev["fewShot"]["zeroShotCorrect"]).strip() == str(zc) and str(ev["fewShot"]["fewShotCorrect"]).strip() == str(fc))
    out.append(("CSV complete and claims true", full and claim, "All 12 rows need a valid label in both files. Your claims must equal the real counts (actual: zero-shot %d, few-shot %d)." % (zc, fc)))
    sm = ev["fewShot"]["systemMessage"]
    ok = full and L.any_kw(sm, ["positive example"]) and L.any_kw(sm, ["negative example"]) and L.any_kw(sm, ["counter example", "counter-example"]) and (fc >= 10 or fc > zc)
    out.append(("Few-shot design and effect", ok, "System message must contain positive, negative and counter examples, and few-shot needs 10+ of 12 correct or better than zero-shot (actual %d vs %d)." % (fc, zc)))
    fs_ = ev["foundrySettings"]
    try:
        t, m = float(str(fs_["temperature"])), int(str(fs_["maxTokens"]))
    except ValueError:
        t, m = 9, 99999
    out.append(("Foundry settings", L.real(fs_["deploymentName"], 1) and t <= 0.3 and 0 < m <= 800, "Record the deployment name, temperature <= 0.3 and max tokens <= 800."))
    rf = ev["reflection"]
    out.append(("Reflection", L.real(rf["whatFewShotFixed"], 15) and L.real(rf["remainingErrors"], 5), "15+ words on what few-shot changed (name ticket ids) and 5+ words on remaining errors."))
    return out


def mutations(c):
    def m1():
        (c.work / "incident_report.json").write_text('```json\n{"incidentId":"INC-2301"}\n```\n')
    return [("JSON wrapped in code fences", m1)]

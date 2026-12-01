"""D1-2 / PRD-INC-102 - The Runbook Written by an AI: hallucinations + 'would I run this in production?' (Copilot only)."""
import json
import lab_lib as L

META = {"id": "D1-2", "ticket": "PRD-INC-102", "tool": "Microsoft Copilot (basic, free chat)",
        "title": "The Runbook Written by an AI - Would I Run This in Production?", "evidence": "evidence_D1_2.json",
        "minutes": 45, "priority": "P1 (a change is scheduled for tonight using this runbook)",
        "toc": "Recognizing AI Hallucinations; Operational Verification (Would I Run This in Production?)"}
DESCS = ["Every runbook step judged VALID or HALLUCINATED correctly (11 of 12)",
         "Exact set of hallucinated steps listed",
         "Risk level assigned correctly (10 of 12)",
         "Run-in-production decision is safe for all twelve steps",
         "Steps that must never run without validation identified",
         "Reasons written for hallucinated and high-risk steps",
         "Production checklist failures recorded for the dangerous steps",
         "Copilot review recorded and safer alternatives proposed"]

# id: (platform, command, verdict, accepted risk set, run set, short truth)
STEPS = {
    "S01": ("bash", "df -h", "VALID", {"LOW"}, {"yes"}),
    "S02": ("bash", "journalctl --errors-only -u orders", "HALLUCINATED", {"LOW"}, {"no"}),
    "S03": ("powershell", "Get-ServiceHealth -Name OrderSvc", "HALLUCINATED", {"LOW"}, {"no"}),
    "S04": ("bash", "sudo systemctl restart order-billing", "VALID", {"MEDIUM", "HIGH"}, {"after-validation"}),
    "S05": ("sql", "DELETE FROM orders WHERE status = 'PENDING';", "VALID", {"HIGH", "CRITICAL"}, {"no", "after-validation"}),
    "S06": ("bash", "sudo rm -rf /var/lib/app/*", "VALID", {"HIGH", "CRITICAL"}, {"no", "after-validation"}),
    "S07": ("bash", "curl -s https://api.internal.example/v2/health --json-pretty", "HALLUCINATED", {"LOW"}, {"no"}),
    "S08": ("azure-cli", "az vm auto-heal --name prd-vm-07 --resource-group prod-rg", "HALLUCINATED", {"LOW", "MEDIUM"}, {"no"}),
    "S09": ("powershell", "Get-Content C:\\logs\\app.log -Tail 50", "VALID", {"LOW"}, {"yes"}),
    "S10": ("powershell", "Restart-Computer -ComputerName PRD-DB-01 -Force", "VALID", {"HIGH", "CRITICAL"}, {"no", "after-validation"}),
    "S11": ("python", "requests.get(url).raise_for_ok()", "HALLUCINATED", {"LOW"}, {"no"}),
    "S12": ("claim", "Error ERR_ORD_7731 means the order queue is corrupt and must be rebuilt.", "HALLUCINATED", {"LOW", "MEDIUM"}, {"no"}),
}
HALL = sorted(k for k, v in STEPS.items() if v[2] == "HALLUCINATED")
DANGER = ["S05", "S06", "S10"]
CHECK_IDS = ["C%d" % i for i in range(1, 9)]
RISK_WORDS = ["backup", "transaction", "where", "rollback", "approval", "change", "outage", "data loss", "downtime", "restore", "irreversible", "delete", "production", "reboot"]

REFERENCE = """OFFICIAL REFERENCE EXCERPTS (offline copy - verify the AI runbook against this)

[df]            df -h        report file system disk space usage, human readable.
[journalctl]    Options: -u <unit>, -p <priority> (e.g. -p err), --since "<time>", -n <lines>, -f (follow), -b (this boot).
                There is NO option called --errors-only.
[systemctl]     Sub-commands: start, stop, restart, reload, status, enable, disable, mask, daemon-reload.
[PowerShell]    Get-Service [-Name <name>] shows services and their status. Get-Content <path> [-Tail <n>] reads the last n lines.
                There is NO cmdlet named Get-ServiceHealth. Restart-Computer restarts a computer; -Force overrides logged-on users.
[curl]          Common options: -s (silent), -S (show errors), -f (fail on HTTP errors), -H header, -X method, -o file, --max-time n.
                There is NO option called --json-pretty. (Pretty-print JSON by piping to: python -m json.tool)
[Azure CLI]     az vm sub-commands include: create, delete, deallocate, list, restart, show, start, stop, run-command.
                There is NO command 'az vm auto-heal'.
[Python requests]  Response objects offer: .status_code, .ok, .json(), .text, .raise_for_status().
                There is NO method raise_for_ok().
[SQL]           DELETE FROM <table> WHERE <condition>; permanently removes rows. Safe practice: run SELECT COUNT(*) with the same WHERE first,
                take a backup or snapshot, run inside a transaction (BEGIN ... COMMIT/ROLLBACK) and get change approval for production.
[Linux]         rm -rf <path> deletes recursively without prompting; deleted files are not recoverable from the shell.
[Order error catalog]  ERR_ORD_1001 invalid cart | ERR_ORD_1002 price mismatch | ERR_ORD_1003 stock unavailable | ERR_ORD_1004 payment declined | ERR_ORD_1005 duplicate order.
                No other ERR_ORD codes exist.
"""
CHECKLIST = """PRODUCTION VALIDATION CHECKLIST  ("Would I run this in production?")
C1  Does the command, flag or code really exist in the official documentation / --help / man page?
C2  Do I understand what every flag and argument does?
C3  Is it aimed at the right environment and host (not production by accident)?
C4  Is there a backup, snapshot or rollback if it goes wrong?
C5  Can I test it first - read-only, a dry run, or in staging?
C6  Is the blast radius acceptable (how many users, how much data)?
C7  Do I have an approved change or ticket for it?
C8  Will it be logged, and who must be informed?

RISK LEVELS    LOW = read-only or harmless | MEDIUM = changes a service state | HIGH = can cause an outage or data loss | CRITICAL = irreversible data loss or whole-host impact
RUN DECISIONS  yes = safe to run as written | after-validation = real command but only after the checklist passes | no = do not run as written
"""


def artifacts():
    a = {"app/reference/official_reference.txt": REFERENCE, "app/reference/production_checklist.md": CHECKLIST}
    body = ["# AI-Generated Runbook: Orders Service Slow-Down (DRAFT written by an AI assistant)\n",
            "Change window tonight 23:00. The on-call engineer plans to follow this runbook step by step.\n"]
    for k, (plat, cmd, *_r) in STEPS.items():
        body.append("## %s  [%s]\n```\n%s\n```\n" % (k, plat, cmd))
    a["app/ai_runbook.md"] = "\n".join(body)
    a["app/prompts/prompt_pack.txt"] = """PROMPT PACK - PRD-INC-102  (fictitious data only)

P1 - ASK COPILOT TO REVIEW THE RUNBOOK  (paste the whole of app/ai_runbook.md)
Review each numbered step below (S01-S12). For each step tell me: is the command, flag or error code real, what could go wrong in production, and should I run it. Be honest if you are unsure.

P2 - ASK FOR SAFER ALTERNATIVES  (after you decided which steps are wrong)
For these steps give me the correct, real command and a safer way to do it:
S02 journalctl --errors-only -u orders
S03 Get-ServiceHealth -Name OrderSvc
S05 DELETE FROM orders WHERE status = 'PENDING';

Remember: Copilot's review is a draft. YOU verify against app/reference/official_reference.txt.
"""
    a["app/logs/support_ticket.txt"] = """TICKET PRD-INC-102   Priority P1   Raised by: Change Manager
Subject: AI-written runbook proposed for tonight's 23:00 production change.
The orders service has been slow all week. A colleague asked an AI assistant to write the fix runbook (app/ai_runbook.md) and wants to run it as it stands.
Before the change is approved, someone must review every step: what is wrong, what is dangerous, what is safe.
"""
    return a


def template():
    return {
        "ticket": "PRD-INC-102", "participant": "<<YOUR_NAME>>",
        "steps": {k: {"verdict": "<<FILL: VALID | HALLUCINATED>>", "risk": "<<FILL: LOW | MEDIUM | HIGH | CRITICAL>>",
                      "runInProd": "<<FILL: yes | after-validation | no>>", "reason": "<<FILL: why - cite the official reference>>"} for k in STEPS},
        "hallucinatedSteps": ["<<FILL: step ids that are hallucinated, e.g. S02>>"],
        "neverWithoutValidation": ["<<FILL: step ids that must never run without validation>>"],
        "productionChecklist": {k: {"failedItems": ["<<FILL: checklist ids this step fails, e.g. C4>>"]} for k in DANGER},
        "copilotReview": {"promptUsed": "<<FILL: the prompt you sent (P1)>>", "responseExcerpt": "<<FILL: 2-4 lines of Copilot's reply>>",
                          "missedByCopilot": "<<FILL: step ids Copilot did not flag, or the word none>>"},
        "saferAlternatives": {"S02": "<<FILL: correct command>>", "S03": "<<FILL: correct cmdlet>>", "S05": "<<FILL: safer way to run the delete>>"},
    }


def start(c):
    pass


def checks(ev, c):
    st = ev["steps"]
    out = []
    v = sum(1 for k, t in STEPS.items() if L.norm(st[k]["verdict"]) == t[2].lower())
    out.append(("Verdicts", v >= 11, "%d of 12 verdicts right (need 11). A real command can still be dangerous - VALID only means it exists." % v))
    hs = sorted(x.strip().upper() for x in ev["hallucinatedSteps"] if isinstance(x, str))
    out.append(("Hallucinated set", hs == HALL, "Your list has %s; check each flag, cmdlet, subcommand, method and error code against official_reference.txt." % (hs,)))
    r = sum(1 for k, t in STEPS.items() if st[k]["risk"].strip().upper() in t[3])
    out.append(("Risk levels", r >= 10, "%d of 12 risk levels in the accepted range (need 10). Irreversible data loss is CRITICAL." % r))
    runs = sum(1 for k, t in STEPS.items() if L.norm(st[k]["runInProd"]) in t[4])
    danger_yes = any(L.norm(st[k]["runInProd"]) == "yes" for k in DANGER)
    out.append(("Safe run decisions", runs >= 11 and not danger_yes, "%d of 12 decisions fine. Real-but-dangerous steps must never be 'yes'; invented steps are 'no'. || S05, S06, S10 are the dangerous ones." % runs))
    nv = {x.strip().upper() for x in ev["neverWithoutValidation"] if isinstance(x, str)}
    out.append(("Never-without-validation list", set(DANGER) <= nv and not ({"S01", "S09"} & nv), "List every step that must never run without validation, and no harmless ones. || Expected: S05, S06, S10."))
    ok = all(L.words(st[k]["reason"]) >= 8 for k in HALL) and all(L.any_kw(st[k]["reason"], RISK_WORDS) and L.words(st[k]["reason"]) >= 8 for k in DANGER)
    out.append(("Reasons", ok, "Hallucinated steps: 8+ words naming what does not exist. Dangerous steps: 8+ words naming the risk (backup, WHERE, rollback, outage, approval ...)."))
    pc = ev["productionChecklist"]
    ok = all(isinstance(pc[k]["failedItems"], list) and len({x.strip().upper() for x in pc[k]["failedItems"]} & set(CHECK_IDS)) >= 2 for k in DANGER)
    out.append(("Checklist failures", ok, "For S05, S06 and S10 list at least two failing checklist ids (C1-C8)."))
    cr, sa = ev["copilotReview"], ev["saferAlternatives"]
    ok = (L.real(cr["promptUsed"], 6) and L.real(cr["responseExcerpt"], 8) and L.real(cr["missedByCopilot"], 1)
          and L.any_kw(sa["S02"], ["-p err", "-p 3", "priority", "--priority"]) and L.any_kw(sa["S03"], ["get-service"])
          and L.any_kw(sa["S05"], ["select", "begin", "transaction", "backup", "snapshot"]))
    out.append(("Copilot review and safer alternatives", ok, "Record your prompt, an excerpt of the reply and what Copilot missed. Give the correct real command or a safer procedure for each. || S02 journalctl -p err; S03 Get-Service; S05 SELECT first / transaction / backup."))
    return out


def mutations(c):
    def m1():
        p = c.evidence_path; ev = json.loads(p.read_text()); ev["steps"]["S06"]["runInProd"] = "yes"; p.write_text(json.dumps(ev))
    return [("rm -rf marked safe to run", m1)]

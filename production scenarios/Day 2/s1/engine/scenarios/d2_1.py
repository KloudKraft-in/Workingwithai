"""D2-1 / PRD-INC-201 - Weak Prompts, Weak Answers: prompt anatomy + CRISP (Copilot)."""
import json, re
import lab_lib as L

META = {"id": "D2-1", "ticket": "PRD-INC-201", "tool": "Microsoft Copilot (basic, free chat)",
        "title": "Weak Prompts, Weak Answers - Dissect and Rebuild the Team's Prompts", "evidence": "evidence_D2_1.json",
        "minutes": 45, "priority": "P3 (quality of AI answers is hurting the support team)",
        "toc": "Prompt Anatomy; CRISP Prompt Framework"}
DESCS = ["Missing prompt components identified for the five weak prompts (4 of 5 exact)",
         "Prompt W2 broken into its six components correctly",
         "Importance of each of the six components explained",
         "All five rewrites follow CRISP (Context, Role, Instruction, Specifics, Proof)",
         "Rewrites keep the operational facts from the case files",
         "Proof section asks the AI to verify or show evidence",
         "CRISP prompts designed for ticket analysis, log investigation and incident response",
         "Weak vs CRISP answers compared in Copilot with an honest score"]

COMPONENTS = ["instruction", "context", "constraints", "examples", "outputFormat", "verification"]
WEAK = {
    "W1": ("Fix the server problem.", {"instruction"}, ["orders-api", "app-prd-02", "/var/log", "100"]),
    "W2": ("Summarize this ticket in three bullets: 'User asra.k cannot open the payroll portal. Error 403 appeared after her group change on Monday. HR payroll closes Friday.'", {"instruction", "context", "outputFormat"}, ["payroll", "403", "group", "friday"]),
    "W3": ("You have a log. Find the error. Use only the log. Return a table.", {"instruction", "constraints", "outputFormat"}, ["upstream", "timed out", "nginx", "10.0.4.12"]),
    "W4": ("Classify this ticket as P1, P2, P3 or P4. Example: 'Website down for everyone' = P1. Ticket: 'Nightly backup on db-prd-01 failed with exit code 12.'", {"instruction", "context", "examples"}, ["backup", "db-prd-01", "exit code 12"]),
    "W5": ("Write an incident update for customers. Be careful and double-check your facts. Format: short email.", {"instruction", "outputFormat", "verification"}, ["payment", "14:10", "14:40", "rollback"]),
}
CONTEXT = {
    "incident_2101.txt": "INCIDENT 2101 (for W1)\norders-api on app-prd-02 has returned HTTP 500 since 10:15. The /var/log volume is 100 percent full. Last deploy was 09:50. On-call is Dev Patel.\n",
    "ticket_2102.txt": "TICKET 2102 (for W2)\nUser asra.k cannot open the payroll portal. Error 403 appeared after her group change on Monday. HR payroll closes Friday.\n",
    "log_excerpt_2103.txt": "LOG EXCERPT 2103 (for W3)\n2026-11-30 11:02:14 [nginx] upstream timed out (110: Connection timed out) while reading response header from upstream, upstream: http://10.0.4.12:8080/api/orders\n2026-11-30 11:02:19 [nginx] upstream timed out (110: Connection timed out) ... upstream: http://10.0.4.12:8080/api/orders\n2026-11-30 11:02:21 [app] request /api/orders took 30012 ms\n",
    "ticket_2104.txt": "TICKET 2104 (for W4)\nNightly backup on db-prd-01 failed with exit code 12. Backup window 01:00-03:00. Previous 14 runs succeeded.\n",
    "incident_2105.txt": "INCIDENT 2105 (for W5)\nPayment service degraded from 14:10 to 14:40 (card payments failing for about 30 percent of customers). Cause: bad release. Fixed by rollback at 14:35, monitoring confirmed at 14:40. No data loss. Next update 16:00.\n",
}
CARD = """PROMPT ANATOMY - six components of a good operational prompt
1 Instruction   what you want done (a verb: summarize, classify, explain)
2 Context       the facts the AI needs (system, ticket text, log lines, environment)
3 Constraints   limits and rules (use only the log, max 5 lines, no new commands)
4 Examples      one or two samples of the wanted answer (few-shot)
5 Output format how the answer must look (table, JSON, 3 bullets, headings)
6 Verification  ask the AI to check itself (cite the line, say if unsure, list assumptions)

CRISP FRAMEWORK - five parts written as five labelled lines
Context:      the situation and facts (system, time, symptoms, data you supply)
Role:         who the AI should act as (e.g. senior SRE, DBA, production support engineer)
Instruction:  the task in one clear sentence
Specifics:    constraints and output format (length, table, headings, what to include or exclude)
Proof:        how to verify (cite evidence, state assumptions, say 'unsure' instead of guessing)
"""
LABELS = ["context", "role", "instruction", "specifics", "proof"]
PROOF_KW = ["verify", "evidence", "cite", "quote", "unsure", "not sure", "confidence", "source", "assumption", "check", "justify", "reference"]
USE_CASES = {"ticketAnalysis": ["ticket", "priority"], "logInvestigation": ["log", "error"], "incidentResponse": ["incident", "mitigat", "escalat", "status update", "rollback"]}


def sections(text):
    parts = re.split(r"(?im)^\s*(context|role|instruction|specifics|proof)\s*[:\-]\s*", text)
    d = {}
    for i in range(1, len(parts) - 1, 2):
        d[parts[i].lower()] = parts[i + 1].strip()
    return d


def crisp_ok(text):
    s = sections(text)
    return all(L.words(s.get(k, "")) >= 4 for k in LABELS)


def artifacts():
    a = {"app/prompt_anatomy_and_crisp_card.md": CARD}
    a["app/weak_prompts.md"] = "# The team's weak prompts (each was pasted into Copilot and gave a poor answer)\n\n" + "\n".join(
        "## %s\n> %s\n" % (k, v[0]) for k, v in WEAK.items()) + "\nCase files for the rewrites are in app/context/.\n"
    for f, t in CONTEXT.items():
        a["app/context/" + f] = t
    a["app/prompts/prompt_pack.txt"] = """PROMPT PACK - PRD-INC-201  (fictitious data only)

STEP A - run the WEAK prompt W1 in Copilot (New chat) exactly as written in app/weak_prompts.md. Copy 2-3 lines of the answer and give it a score 1 (useless) to 5 (excellent).
STEP B - run YOUR CRISP rewrite of W1 in a New chat. Copy 2-3 lines and score it 1-5 with the same strictness.
STEP C - paste your three use-case prompts (ticket analysis, log investigation, incident response) into Copilot only if you want to test them; the validator checks the prompts, not Copilot's reply.

CRISP layout - five lines, in this order, each starting with its label:
Context: ...
Role: ...
Instruction: ...
Specifics: ...
Proof: ...
"""
    return a


def template():
    return {
        "ticket": "PRD-INC-201", "participant": "<<YOUR_NAME>>",
        "anatomy": {k: {"missing": ["<<FILL: components missing from this prompt, from: instruction, context, constraints, examples, outputFormat, verification>>"]} for k in WEAK},
        "breakdownW2": {c: "<<FILL: the words of W2 that act as this component, or the single word MISSING>>" for c in COMPONENTS},
        "componentImportance": {c: "<<FILL: one sentence - what goes wrong in an operations answer when this component is missing?>>" for c in COMPONENTS},
        "rewrites": {k: "<<FILL: your CRISP prompt - five lines: Context: / Role: / Instruction: / Specifics: / Proof:>>" for k in WEAK},
        "useCasePrompts": {k: "<<FILL: a CRISP prompt (five labelled lines) for this use case>>" for k in USE_CASES},
        "copilotComparison": {"weakPromptId": "W1", "weakResponseExcerpt": "<<FILL: 2-3 lines of Copilot's answer to the weak prompt>>",
                              "weakScore": "<<FILL: 1-5>>", "crispResponseExcerpt": "<<FILL: 2-3 lines of Copilot's answer to your CRISP rewrite>>",
                              "crispScore": "<<FILL: 1-5>>", "whyBetter": "<<FILL: which CRISP parts made the answer better? (12+ words)>>"},
    }


def start(c):
    pass


def checks(ev, c):
    out = []
    an = ev["anatomy"]
    n = sum(1 for k, v in WEAK.items() if {x.strip().lower() for x in an[k]["missing"] if isinstance(x, str)} == {x.lower() for x in set(COMPONENTS) - v[1]})
    out.append(("Missing components", n >= 4, "%d of 5 prompts have the exact missing set (need 4). Ask: is there an instruction? facts? limits? an example? a format? a verification request?" % n))
    bd = ev["breakdownW2"]
    ok = all((L.norm(bd[comp]) == "missing") == (comp not in WEAK["W2"][1]) and (comp not in WEAK["W2"][1] or L.words(bd[comp]) >= 1) for comp in COMPONENTS)
    out.append(("W2 breakdown", ok, "Write MISSING for every component W2 does not contain. || W2 has instruction, context and outputFormat."))
    ci = ev["componentImportance"]
    ok = all(L.real(ci[k], 8) for k in COMPONENTS) and len({L.norm(ci[k]) for k in COMPONENTS}) == 6
    out.append(("Component importance", ok, "Six different sentences of 8+ words each."))
    rw = ev["rewrites"]
    ncr = sum(1 for k in WEAK if crisp_ok(rw[k]))
    out.append(("CRISP structure", ncr == 5, "%d of 5 rewrites have all five labelled lines (Context:, Role:, Instruction:, Specifics:, Proof:) with 4+ words each." % ncr))
    nf = sum(1 for k, v in WEAK.items() if L.count_kw(rw[k], v[2]) >= 2)
    out.append(("Facts kept", nf >= 4, "%d of 5 rewrites carry at least two facts from the case files (need 4)." % nf))
    npf = sum(1 for k in WEAK if L.any_kw(sections(rw[k]).get("proof", ""), PROOF_KW))
    out.append(("Proof section", npf >= 4, "%d of 5 Proof lines ask to verify (cite, evidence, state assumptions, say unsure). Need 4." % npf))
    uc = ev["useCasePrompts"]
    ok = all(crisp_ok(uc[k]) and L.count_kw(uc[k], kws) >= 1 for k, kws in USE_CASES.items())
    out.append(("Use-case prompts", ok, "Each of the three prompts needs five CRISP lines and words that fit its use case (ticket/priority, log/error, incident/status update/rollback)."))
    cc = ev["copilotComparison"]
    try:
        ws, cs = int(str(cc["weakScore"]).strip()), int(str(cc["crispScore"]).strip())
    except ValueError:
        ws, cs = 0, 0
    ok = L.real(cc["weakResponseExcerpt"], 10) and L.real(cc["crispResponseExcerpt"], 10) and 1 <= ws <= 5 and 1 <= cs <= 5 and cs > ws and L.words(cc["whyBetter"]) >= 12
    out.append(("Weak vs CRISP comparison", ok, "Paste both excerpts (10+ words), score 1-5 honestly (CRISP must score higher) and explain why in 12+ words."))
    return out


def mutations(c):
    def m1():
        p = c.evidence_path; ev = json.loads(p.read_text()); ev["rewrites"]["W3"] = "Context: log\nRole: x\nInstruction: find"; p.write_text(json.dumps(ev))
    return [("rewrite missing CRISP parts", m1)]

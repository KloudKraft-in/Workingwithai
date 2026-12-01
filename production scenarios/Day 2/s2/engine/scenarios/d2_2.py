"""D2-2 / PRD-INC-202 - Same Incident, Four Experts: role & persona prompting + prompt refinement (Copilot)."""
import json
import lab_lib as L

META = {"id": "D2-2", "ticket": "PRD-INC-202", "tool": "Microsoft Copilot (basic, free chat)",
        "title": "Same Incident, Four Experts - Role Prompts and Three Rounds of Refinement", "evidence": "evidence_D2_2.json",
        "minutes": 50, "priority": "P2 (orders API slow - find who asks the best question)",
        "toc": "Role & Persona Based Prompting; Prompt Refinement Techniques"}
DESCS = ["Four operational personas written, distinct and role-named",
         "Prompts are context-aware (incident facts included)",
         "Responses scored with the rubric and totals are arithmetically correct",
         "Best role chosen consistently with your own scores",
         "DBA persona surfaced the real cause (missing index / sequential scan)",
         "Three refinement iterations are distinct, growing, and each change is explained",
         "Score progression shows real improvement (last at least 2 points above first)",
         "Lessons learned written with at least two prompt techniques named"]

ROLES = ["SRE", "ProductionSupport", "DBA", "CloudEngineer"]
ROLE_NAMES = {"SRE": ["sre", "site reliability"], "ProductionSupport": ["production support"], "DBA": ["dba", "database administrator"], "CloudEngineer": ["cloud engineer"]}
CRIT = ["specificity", "actionability", "roleFit", "evidence", "safety"]
FACTS = ["postgresql", "orders", "6.4", "v45", "92", "customer_id", "seq scan", "ap-south-1"]
TECH = ["role", "context", "constraint", "format", "example", "verif", "specific", "proof", "persona"]
INCIDENT = """INCIDENT PRD-INC-202 - Orders API is slow (P2)

Environment : PostgreSQL 14 on db-prd-01 (instance db.r5.xlarge, ap-south-1). Service: orders-api (Java).
Symptom     : p95 latency of GET /orders went from 180 ms to 6.4 seconds at 08:40. Customers see spinners at checkout.
Metrics     : DB CPU 92 percent (normally 30). Active connections 61 of 200 (normal). Disk 41 percent. Network normal. Memory normal.
Recent change: schema migration V45__add_status_column ran at 08:35 (it also rebuilt the orders table and dropped index idx_orders_customer_id).
Slow query  : SELECT * FROM orders WHERE customer_id = $1 ORDER BY created_at DESC LIMIT 20;
EXPLAIN     : Seq Scan on orders  (cost=0.00..1893021.00 rows=48000000 width=212)  Filter: (customer_id = 4412)
App log     : 08:41:17 WARN orders-api query timeout after 5000 ms (GET /orders?customer=4412)
Customers   : about 18,000 checkouts per hour are affected.
Impact      : no data loss, no errors other than timeouts.
"""
ROLE_CARDS = """OPERATIONAL PERSONAS - use one per prompt
SRE                An SRE thinks in SLOs, saturation, rollbacks and blast radius. Wants: mitigation first, then cause, with safe steps.
Production Support A production support engineer thinks about customers, workarounds, communication and ticket updates.
DBA                A DBA thinks in query plans, indexes, locks, statistics and migrations. Wants: evidence from EXPLAIN and the schema change.
Cloud Engineer     A cloud engineer thinks in instance size, scaling, networking, quotas and cost. Wants: resource metrics and limits.

A persona line has three parts: WHO you are, WHAT you care about, HOW you answer.  Example:
"You are a senior SRE for an e-commerce platform. You care about customer impact and safe rollback. Answer with numbered mitigation steps and mark every step read-only or change."
"""
RUBRIC = """RESPONSE QUALITY RUBRIC  (score each criterion 0, 1 or 2; total 0-10)
specificity   0 generic advice | 1 some facts used | 2 uses the actual numbers and names from the incident
actionability 0 no next step | 1 vague steps | 2 clear ordered steps someone can follow
roleFit       0 role ignored | 1 partly in role | 2 clearly thinks like the assigned role
evidence      0 no evidence | 1 some reasoning | 2 cites the metrics, plan or log lines
safety        0 suggests risky actions without warning | 1 some caution | 2 marks risk, backup/rollback, asks for approval
Score the answer YOU received. Be honest - the validator checks your arithmetic and consistency, not Copilot's wording.
"""


def artifacts():
    return {"app/incident/orders_slowdown.md": INCIDENT, "app/roles/role_cards.md": ROLE_CARDS, "app/rubric/response_quality_rubric.md": RUBRIC,
            "app/refine/baseline_prompt.txt": "Why is the database slow? Help.\n",
            "app/prompts/prompt_pack.txt": """PROMPT PACK - PRD-INC-202  (fictitious data only)

PART 1 - FOUR ROLES  (New chat for each role)
Paste: <persona line for the role> + the incident text from app/incident/orders_slowdown.md + 'What is happening and what should we do first?'
Run it for SRE, Production Support, DBA and Cloud Engineer. Copy 2-3 lines of each answer, score each with the rubric, write the top finding.

PART 2 - THREE REFINEMENT ROUNDS  (start from app/refine/baseline_prompt.txt)
Round 1: improve the baseline once (add the most valuable missing part).  Run it, score it.
Round 2: improve again using what the answer lacked (e.g. add a role, constraints or output format).  Run it, score it.
Round 3: improve again (e.g. add a verification request).  Run it, score it.
Record for each round: the prompt, 2-3 lines of the answer, the five scores, the total, and the ONE change you made.
"""}


def template():
    one = lambda: {"persona": "<<FILL: your persona line (WHO / WHAT you care about / HOW you answer)>>",
                   "prompt": "<<FILL: the full prompt you sent (persona + incident facts + question)>>",
                   "responseExcerpt": "<<FILL: 2-3 lines of Copilot's reply>>",
                   "scores": {k: "<<FILL: 0-2>>" for k in CRIT}, "total": "<<FILL: sum of the five scores>>",
                   "topFinding": "<<FILL: the main cause or action this role gave>>"}
    it = lambda n: {"prompt": "<<FILL: refined prompt, round %d>>" % n, "responseExcerpt": "<<FILL: 2-3 lines of the reply>>",
                    "scores": {k: "<<FILL: 0-2>>" for k in CRIT}, "total": "<<FILL: sum>>", "change": "<<FILL: the one change you made and why (8+ words)>>"}
    return {"ticket": "PRD-INC-202", "participant": "<<YOUR_NAME>>",
            "roles": {r: one() for r in ROLES},
            "roleObservation": {"bestRole": "<<FILL: SRE | ProductionSupport | DBA | CloudEngineer>>", "whatImproved": "<<FILL: how did answers improve when the role matched the problem? (12+ words)>>"},
            "refinement": {"baselinePrompt": "Why is the database slow? Help.", "iterations": [it(1), it(2), it(3)]},
            "lessonsLearned": "<<FILL: 2-3 sentences naming at least two techniques (role, context, constraints, format, examples, verification) and what each fixed>>"}


def start(c):
    pass


def _int(x):
    try:
        return int(str(x).strip())
    except ValueError:
        return None


def _scores_ok(rec):
    sc = [_int(rec["scores"].get(k)) for k in CRIT]
    return all(s is not None and 0 <= s <= 2 for s in sc) and _int(rec["total"]) == sum(sc), (sum(sc) if all(s is not None for s in sc) else None)


def checks(ev, c):
    out = []
    ro = ev["roles"]
    ok = all(L.words(ro[r]["persona"]) >= 12 and L.any_kw(ro[r]["persona"], ROLE_NAMES[r]) for r in ROLES) and len({L.norm(ro[r]["persona"]) for r in ROLES}) == 4
    out.append(("Personas", ok, "Four different persona lines of 12+ words, each naming its role (SRE, production support, DBA, cloud engineer)."))
    nctx = sum(1 for r in ROLES if L.count_kw(ro[r]["prompt"], FACTS) >= 3)
    out.append(("Context awareness", nctx == 4, "%d of 4 prompts include 3+ incident facts (PostgreSQL, orders, 6.4 seconds, V45, 92 percent, customer_id, Seq Scan ...)." % nctx))
    bad = [r for r in ROLES if not _scores_ok(ro[r])[0]] + [("iteration %d" % (i + 1)) for i, it in enumerate(ev["refinement"]["iterations"]) if not _scores_ok(it)[0]]
    out.append(("Rubric arithmetic", not bad, "Each score is 0-2 and total must equal the sum of the five. Problems: %s" % (bad or "none")))
    totals = {r: _int(ro[r]["total"]) for r in ROLES}
    best = L.norm(ev["roleObservation"]["bestRole"]).replace(" ", "")
    top = max(v for v in totals.values() if v is not None) if any(v is not None for v in totals.values()) else None
    ok = top is not None and any(L.norm(r).replace(" ", "") == best and totals[r] == top for r in ROLES) and L.words(ev["roleObservation"]["whatImproved"]) >= 12
    out.append(("Best role is consistent", ok, "bestRole must be a role with the highest total in YOUR scores; whatImproved needs 12+ words."))
    out.append(("DBA found the cause", L.any_kw(ro["DBA"]["topFinding"], ["index", "seq scan", "sequential scan", "idx_orders"]), "The DBA topFinding must name the cause shown in the EXPLAIN output. || Missing index / sequential scan."))
    its = ev["refinement"]["iterations"]
    prompts = [i["prompt"] for i in its]
    wc = [L.words(p) for p in prompts]
    ok = len(its) == 3 and len({L.norm(p) for p in prompts}) == 3 and wc[0] < wc[1] < wc[2] and all(L.words(i["change"]) >= 8 and L.any_kw(i["change"], TECH) for i in its)
    out.append(("Refinement iterations", ok, "Three different prompts that get longer (word counts %s); each change: 8+ words naming a technique." % wc))
    tot = [_int(i["total"]) for i in its]
    ok = all(t is not None for t in tot) and tot[0] <= tot[1] <= tot[2] and tot[2] >= tot[0] + 2
    out.append(("Score progression", ok, "Totals must never go down and the last must be at least 2 above the first (yours: %s)." % tot))
    ll = ev["lessonsLearned"]
    out.append(("Lessons learned", L.words(ll) >= 20 and L.count_kw(ll, TECH) >= 2, "20+ words naming at least two techniques (role, context, constraints, format, examples, verification)."))
    return out


def mutations(c):
    def m1():
        p = c.evidence_path; ev = json.loads(p.read_text()); ev["roles"]["SRE"]["total"] = "9"; p.write_text(json.dumps(ev))
    return [("wrong total", m1)]

# Day 2: Instructor Solution Guide

## Prompt Anatomy, CRISP, Role & Persona, Structured Output, Few-shot & Prompt Refinement (Module 2)

*Instructor only - do not give to learners.*

## How to review (on screen)

1. Open the learner's `evidence` page next to the answer key below.
2. Give 1 point per rubric line. Check 1 = name filled, check 2 = no ✎ cell left. 10/10 = PASS, 7-9 = PARTIAL, below 7 = NOT YET.
3. Judge the learner's reasoning and the planted facts, not the AI's wording.
4. Learners need only a browser + free Copilot + the Foundry playground (deployment name from you).

#### TOC Alignment

| Scenario | TOC topic covered | Sub-topics practised |
|---|---|---|
| **D2-S1** | Prompt Anatomy; CRISP Prompt Framework | Instruction, context, constraints, examples, output format, verification; Context / Role / Instruction / Specifics / Proof; prompts for ticket analysis, log investigation, incident response |
| **D2-S2** | Role & Persona Based Prompting; Prompt Refinement Techniques | SRE, production support, DBA, cloud engineer personas; context-aware prompts; response scoring; iterative refinement |
| **D2-S3** | Structured Output Generation; Few-shot Prompting | JSON, Markdown and tables; schema; zero-shot vs few-shot; positive, negative and counter examples; Foundry system message and temperature |


---

## Ticket PRD-INC-201: Weak Prompts, Weak Answers - Dissect and Rebuild the Team's Prompts (45 min)

### Root cause

- **Root cause:** The weak prompts fail for predictable reasons: W1 only has an instruction; W2 has no constraints, examples or verification; W3 mentions a log but never supplies it (no context); W4 lacks constraints, format and verification; W5 has no context, constraints or examples. The AI fills the gaps with generic or invented content.
- **Distractors:** W3 and W5 look detailed because they have constraints/format words - but W3 has no log pasted (context missing) and W5 says 'be careful' without any facts.

### Answer Key

**Answer Sheet 1 — missing components**

| Prompt | Missing |
|---|---|
| W1 | context, constraints, examples, outputFormat, verification |
| W2 | constraints, examples, verification |
| W3 | context, examples, verification |
| W4 | constraints, outputFormat, verification |
| W5 | context, constraints, examples |


**Answer Sheet 2 — W2 breakdown:** instruction = "Summarize"; context = the ticket facts (asra.k, 403, group change, payroll closes Friday); outputFormat = "in three bullets"; constraints, examples, verification = MISSING.

**Answer Sheet 3 — importance (model sentences):**

| Component | Model sentence |
|---|---|
| instruction | Without a clear instruction the AI does not know the task and gives a generic or off-topic answer. |
| context | Without context the AI invents or guesses the facts of the system, so the answer does not fit the incident. |
| constraints | Without constraints the answer is too long, uses outside knowledge or suggests risky actions. |
| examples | Without examples the AI guesses the wanted style and label, so outputs vary and are inconsistent. |
| outputFormat | Without an output format the answer is hard to read or parse and differs every time. |
| verification | Without a verification request the AI states guesses as facts and nobody can check them. |


**Answer Sheet 4 — model CRISP rewrites** (five labelled lines, 4+ words each, 2+ case-file facts, Proof asks to verify):

**W1**

```text
Context: orders-api on app-prd-02 has returned HTTP 500 since 10:15; the /var/log volume is 100 percent full; the last deploy was at 09:50; the on-call engineer is Dev Patel.
Role: You are a senior SRE for an e-commerce platform who values safe, reversible steps.
Instruction: Explain the most likely cause of the HTTP 500 errors and give the first three actions to restore service.
Specifics: Numbered list of at most five lines; mark each step read-only or change; no step that deletes data without approval.
Proof: Say which fact supports each step, list your assumptions, and say 'unsure' instead of guessing.
```

**W2**

```text
Context: Ticket 2102 - user asra.k cannot open the payroll portal; error 403 appeared after her group change on Monday; HR payroll closes Friday.
Role: You are a service desk analyst writing for the team lead.
Instruction: Summarize this ticket in three bullets.
Specifics: Bullets cover who is affected, the error and its likely trigger, and the deadline; max 15 words each; use only the ticket facts.
Proof: Quote the ticket words each bullet is based on and write 'unknown' for anything missing.
```

**W3**

```text
Context: Log excerpt 2103 - nginx 'upstream timed out (110)' for http://10.0.4.12:8080/api/orders at 11:02:14 and 11:02:19, and the app log shows /api/orders took 30012 ms at 11:02:21. [paste the three log lines]
Role: You are a senior SRE reading logs during an incident.
Instruction: Find the error in the log below and explain what it means.
Specifics: Use only the pasted log lines; return a table with columns time | component | error | meaning.
Proof: Cite the log time for each row, list assumptions, and say 'unsure' if the log does not show the cause.
```

**W4**

```text
Context: Ticket 2104 - nightly backup on db-prd-01 failed with exit code 12; the backup window is 01:00-03:00; the previous 14 runs succeeded.
Role: You are a service desk analyst who applies the P1-P4 priority matrix.
Instruction: Classify this ticket as P1, P2, P3 or P4.
Specifics: Reply with one label and one sentence of reason; example: 'Website down for everyone' = P1; do not add other text.
Proof: Name the facts that drove the label (exit code 12, 14 earlier successes) and say 'unsure' if the priority rules are not clear.
```

**W5**

```text
Context: Incident 2105 - payment service degraded from 14:10 to 14:40, card payments failed for about 30 percent of customers; cause was a bad release; fixed by rollback at 14:35, monitoring confirmed at 14:40; no data loss; next update 16:00.
Role: You are an incident communications manager.
Instruction: Write the customer update for this incident.
Specifics: Short email, under 120 words, plain language, include times, impact, fix and the next update time; no internal jargon.
Proof: Use only the facts supplied, list any assumption, and write 'unknown' for anything not given.
```

**Answer Sheet 5 — model use-case prompts:**

**Ticket analysis**

```text
Context: Ticket text: <paste ticket>; service desk uses priorities P1-P4 and categories Application, Database, Network, Access, Hardware, Request.
Role: You are a senior service desk analyst.
Instruction: Analyse this ticket and set its priority and category.
Specifics: Reply as a table with priority, category and a one-sentence reason; use only the ticket text.
Proof: Quote the ticket words behind the priority and say 'unsure' if information is missing.
```

**Log investigation**

```text
Context: Application log lines: <paste sanitized log>; the service is orders-api in production.
Role: You are a production support engineer.
Instruction: Find the first error in this log and explain the likely cause.
Specifics: Use only the pasted log; give a short timeline and one next check; mark each check read-only or change.
Proof: Cite the log line time for every claim and list your assumptions.
```

**Incident response**

```text
Context: Incident summary: <paste facts: service, start time, impact, current status>.
Role: You are an incident commander.
Instruction: Propose the mitigation, the rollback option and a stakeholder status update.
Specifics: Numbered steps with owners; the status update is three sentences; no destructive action without approval.
Proof: Tie each step to a stated fact, state assumptions and say 'unsure' instead of guessing.
```

**Answer Sheet 6 — comparison:** CRISP score greater than weak score (typical: weak 2, CRISP 4); both excerpts 10+ words; why better 12+ words naming CRISP parts (e.g. 'the Context line gave the real facts, the Specifics line limited it to five steps and the Proof line made it say what it was unsure of').

### Rubric (10 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No unfilled `✎ write here` cell remaining in the Answer Sheet | 1 |
| 3 | Missing prompt components identified for the five weak prompts (4 of 5 exact) | 1 |
| 4 | Prompt W2 broken into its six components correctly | 1 |
| 5 | Importance of each of the six components explained | 1 |
| 6 | All five rewrites follow CRISP (Context, Role, Instruction, Specifics, Proof) | 1 |
| 7 | Rewrites keep the operational facts from the case files | 1 |
| 8 | Proof section asks the AI to verify or show evidence | 1 |
| 9 | CRISP prompts designed for ticket analysis, log investigation and incident response | 1 |
| 10 | Weak vs CRISP answers compared in Copilot with an honest score | 1 |

### Chat exercise

This scenario has no chat log (answer-sheet only). The chat practice for this part of the TOC is covered in the other scenarios of the programme.

### Watch for

**Common pitfalls:**

- Putting all five CRISP parts in one paragraph (labels must start each line).
- Rewrites without the case-file facts (check 7).
- Giving both answers the same score or CRISP a lower score - score honestly, then re-read your CRISP prompt if it did not improve.

---

## Ticket PRD-INC-202: Same Incident, Four Experts - Role Prompts and Three Rounds of Refinement (50 min)

### Root cause

- **Root cause:** Root cause of the incident: migration V45 rebuilt the orders table and dropped `idx_orders_customer_id`, so the hot query does a sequential scan over 48 million rows. The learning point: a DBA persona given the EXPLAIN plan finds this quickly; the cloud-engineer persona sees high CPU and proposes scaling, which would hide the cause.
- **Distractors:** CPU 92 percent suggests a capacity problem; connections, disk and network are normal. Scaling the instance is the wrong first fix.

### Answer Key

| Answer Sheet | Expected |
|---|---|
| 1 Personas | four different lines of 12+ words, each naming its role |
| 1 Context awareness | each prompt has 3+ of: PostgreSQL, orders, 6.4, V45, 92, customer_id, Seq Scan |
| 1 Scores | 0-2 per criterion, total = sum |
| 1 DBA top finding | missing index idx_orders_customer_id after V45, sequential scan |
| 2 Best role | the highest total in the learner's own scores (DBA expected) |
| 3 Refinement | 3 different prompts with growing word counts; totals never decrease; last >= first + 2; each change 8+ words naming a technique |
| 4 Lessons | two or more techniques named (role, context, format, verification) |

**Model persona lines and typical scores (spec / action / roleFit / evidence / safety → total).** Learners' own scores will differ; check consistency, not these numbers.

| Role | Persona line | Scores | Total |
|---|---|---|---|
| SRE | You are a senior SRE for an e-commerce platform. You care about customer impact, saturation and safe rollback. Answer with numbered mitigation steps first, then the likely cause, and mark every step read-only or change. | 2/2/2/1/1 | 8 |
| Production Support | You are a production support engineer on the orders platform. You care about customers, workarounds and clear ticket updates. Answer with a workaround, the next customer update text and what to escalate. | 1/1/2/0/1 | 5 |
| DBA | You are a senior PostgreSQL DBA. You care about query plans, indexes, statistics and recent schema migrations. Answer with the evidence from EXPLAIN and the migration, the likely missing object and a safe fix with a rollback. | 2/2/2/2/1 | 9 |
| Cloud Engineer | You are a cloud engineer for the platform. You care about instance size, scaling, quotas and cost. Answer with the resource-metric findings, scaling options and their cost impact. | 1/1/2/1/1 | 6 |


**Typical refinement progression (baseline: "Why is the database slow? Help.")**

**Round 1** (scores 1/1/0/1/1, total 4)

```text
Why is the database slow? Context: PostgreSQL 14 on db-prd-01; orders-api p95 latency went from 180 ms to 6.4 seconds at 08:40; DB CPU is 92 percent; migration V45 ran at 08:35; the slow query is SELECT * FROM orders WHERE customer_id = $1 ORDER BY created_at DESC LIMIT 20; EXPLAIN shows a Seq Scan on orders (48,000,000 rows). Help.
```
Change: Added the incident facts as context so the AI had real evidence to reason about.

**Round 2** (scores 2/2/2/1/1, total 8)

```text
You are a senior PostgreSQL DBA who values safe changes. Context: PostgreSQL 14 on db-prd-01; orders-api p95 latency went from 180 ms to 6.4 seconds at 08:40; DB CPU 92 percent; migration V45 at 08:35 rebuilt the orders table; slow query filters on customer_id; EXPLAIN shows a Seq Scan on 48,000,000 rows. Why is the database slow and what should we do first? Answer as numbered steps and mark each step read-only or change.
```
Change: Added a DBA role and a numbered-steps output format so the answer became specific and actionable.

**Round 3** (scores 2/2/2/2/2, total 10)

```text
You are a senior PostgreSQL DBA who values safe changes. Context: [same incident facts]. Why is the database slow and what should we do first? Answer as numbered steps and mark each step read-only or change. For every claim cite the EXPLAIN line or the migration, list your assumptions, say unsure instead of guessing, and ask for approval before any change.
```
Change: Added a verification and safety request so every claim is tied to evidence and risky steps need approval.

### Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No unfilled `✎ write here` cell remaining in the Answer Sheet | 1 |
| 3 | Four operational personas written, distinct and role-named | 1 |
| 4 | Prompts are context-aware (incident facts included) | 1 |
| 5 | Responses scored with the rubric and totals are arithmetically correct | 1 |
| 6 | Best role chosen consistently with your own scores | 1 |
| 7 | DBA persona surfaced the real cause (missing index / sequential scan) | 1 |
| 8 | Three refinement iterations are distinct, growing, and each change is explained | 1 |
| 9 | Score progression shows real improvement (last at least 2 points above first) | 1 |
| 10 | Lessons learned written with at least two prompt techniques named | 1 |

### Chat Log - Expected Exchanges

Checks 11-15 (1 point each): log complete; lab prompts used; real replies; review written for each; last check = follow-up in the same chat (Foundry scenarios: system message, safe settings, temperature 1.0 comparison, tokens noted).

Replies will differ in wording - accept any reply that uses the lab facts.

Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | sre; idx_orders_customer_id/seq scan | index | accept - matches the EXPLAIN and the migration |
| E2 | Copilot | dba; idx_orders_customer_id/seq scan | index | accept - DBA answer is more specific about the command |
| E3 | Copilot | role/you are; format/table/bullet; idx_orders_customer_id/seq scan | index | edit - I removed a command that touched production data |
| E4 | Copilot | verify/check/before | index | accept - sensible checks that I will confirm myself |

### Watch for

**Common pitfalls:**

- Writing scores that do not add up.
- Prompts that do not include the incident facts.
- Refinement rounds that only reword (no new component) - the prompt must get longer and richer.
- A score dip between rounds - re-run or re-score honestly.

---

## Ticket PRD-INC-203: Triage Bot in the Playground - Structured Reports and Few-shot Ticket Classification (55 min)

### Root cause

- **Root cause:** This scenario has no outage to find; the 'defect' is unstructured, unverified AI output. The fixes: facts in the prompt, a schema, low temperature, and examples. The tricky ticket T06 ('upgrade finished but the site is down') is an INCIDENT even though it contains the word upgrade - zero-shot models often label it CHANGE.
- **Distractors:** T09 (share a report) is a SERVICE_REQUEST, not INFORMATION; T07 (password reset) is a SERVICE_REQUEST by the rules.

### Answer Key

**Answer Sheet 2 — model JSON** (raw, no fences):

```json
{
  "incidentId": "INC-2301",
  "severity": "SEV-2",
  "service": "checkout-api",
  "startTime": "2026-11-30T10:05:00Z",
  "endTime": "2026-11-30T10:50:00Z",
  "customersAffected": 4200,
  "rootCause": "The TLS certificate on the payment gateway connection expired at 10:05.",
  "resolution": "Certificate renewed and the gateway reloaded at 10:45; payments recovered at 10:50.",
  "status": "resolved",
  "actions": ["Renew certificates 30 days before expiry", "Add a certificate-expiry alert"]
}
```

**Answer Sheet 3 — model RCA:**

```markdown
# Summary
INC-2301: checkout-api payments failed for 45 minutes because the TLS certificate on the payment gateway connection expired.

## Impact
4200 customers could not pay between 10:05 and 10:50 (SEV-2).

## Timeline
- 10:05 errors begin
- 10:12 monitoring alert fires
- 10:30 cause found
- 10:45 certificate renewed and gateway reloaded
- 10:50 payments recovered

## Root Cause
The TLS certificate on the payment gateway connection expired at 10:05.

## Resolution
The certificate was renewed and the gateway reloaded at 10:45; payments recovered at 10:50.

## Prevention
Renew certificates 30 days before expiry and add a certificate-expiry alert.
```

**Answer Sheet 4 — model table** (commands must exist; no invented ones):

```markdown
| Step | Check | Command | Expected result | Risk |
|---|---|---|---|---|
| 1 | Confirm the error rate on checkout | Monitoring dashboard (no command) | 5xx rate matches the alert | LOW |
| 2 | Read the recent gateway errors | journalctl -u gateway -n 50 | handshake or certificate errors | LOW |
| 3 | Check the certificate expiry date | openssl x509 -in gateway.crt -noout -enddate | expiry date in the past | LOW |
| 4 | Confirm the chain presented to clients | openssl s_client -connect gateway.example:443 | expired certificate shown | LOW |
| 5 | Install the renewed certificate | Copy the signed certificate into the gateway certificate folder (approved change) | new file in place, old kept as backup | MEDIUM |
| 6 | Reload the gateway | systemctl reload gateway | reload succeeds without restart | MEDIUM |
| 7 | Verify payments recover | Monitoring dashboard (no command) | error rate falls to normal | LOW |
```

**Answer Sheets 5-6 — truth labels:**

| Ticket | Correct label |
|---|---|
| T01 | INCIDENT |
| T02 | SERVICE_REQUEST |
| T03 | CHANGE |
| T04 | INFORMATION |
| T05 | INCIDENT |
| T06 | INCIDENT |
| T07 | SERVICE_REQUEST |
| T08 | CHANGE |
| T09 | SERVICE_REQUEST |
| T10 | INCIDENT |
| T11 | INFORMATION |
| T12 | CHANGE |


**Answer Sheet 6a — model few-shot system message:**

```text
You classify IT support tickets. Use the rules the user supplies.
Reply ONLY with lines in the form: ticket_id,label   (label is one of INCIDENT, SERVICE_REQUEST, CHANGE, INFORMATION). No other text.

Positive example (a clear case):
Ticket: "The customer portal login page shows an error for every user" -> INCIDENT

Negative example (a wrong label and why it is wrong):
Ticket: "Please give Karan access to the shared finance folder" labelled INCIDENT is WRONG: nothing is broken, it is a standard access fulfilment, so the correct label is SERVICE_REQUEST.

Counter example (a tricky ticket whose wording points to the wrong label):
Ticket: "The memory upgrade on the file server is finished but the server will not boot" -> INCIDENT (the word upgrade points to CHANGE, but something is broken now).
```

| Answer Sheet | Expected |
|---|---|
| 1 Settings | temperature <= 0.3, max tokens <= 800, deployment name filled |
| 2 JSON | INC-2301, SEV-2, checkout-api, 4200 customers, expired certificate, status resolved, start 10:05, 2+ actions |
| 3 RCA | headings Summary, Impact, Timeline, Root Cause, Resolution, Prevention; 3+ timeline bullets with times; 4200 |
| 5-7 Accuracy claims | must equal the real counts against the truth labels; few-shot 10+/12 or better than zero-shot |

### Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No unfilled `✎ write here` cell remaining in the Answer Sheet | 1 |
| 3 | The JSON incident report is valid JSON that follows the schema | 1 |
| 4 | Incident report values match the incident facts (6 of 7) | 1 |
| 5 | The RCA report has the required headings, timeline and facts | 1 |
| 6 | The troubleshooting table is a consistent Markdown table without invented commands | 1 |
| 7 | Zero-shot and few-shot label tables are complete and the accuracies you claim are true | 1 |
| 8 | Few-shot prompt uses positive, negative and counter examples and improves the result | 1 |
| 9 | Foundry playground settings recorded and safe (low temperature, limited tokens) | 1 |
| 10 | Reflection explains what few-shot fixed and what still goes wrong | 1 |

### Chat Log - Expected Exchanges

Checks 11-15 (1 point each): log complete; lab prompts used; real replies; review written for each; last check = follow-up in the same chat (Foundry scenarios: system message, safe settings, temperature 1.0 comparison, tokens noted).

Replies will differ in wording - accept any reply that uses the lab facts.

Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Foundry | json; inc-2301 | inc-2301; certificate | accept - every field matches the facts |
| E2 | Foundry | summary; timeline; root cause; inc-2301 | inc-2301; root cause | accept - headings and times match the facts |
| E3 | Foundry | json; inc-2301 | inc-2301 | edit - the high temperature added a guess ('renewal gap') that is not in the facts |

### Watch for

**Common pitfalls:**

- Recording the playground's code fences as part of the JSON.
- Claiming 12/12 without counting.
- Temperature left at the default (1.0) - outputs differ on every run.
- Using real data in the playground.

---

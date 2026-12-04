# Day 1: Instructor Solution Guide

## Large Language Models, AI Assistance Patterns, Hallucinations, Verification, Data Privacy & Operational Support (Module 1)

*Instructor only - do not give to learners.*

## How to review (on screen)

1. Open the learner's `evidence` page next to the answer key below.
2. Give 1 point per rubric line. Check 1 = name filled, check 2 = no ✎ cell left. 10/10 = PASS, 7-9 = PARTIAL, below 7 = NOT YET.
3. Judge the learner's reasoning and the planted facts, not the AI's wording.
4. Learners need only a browser + free Copilot.

#### TOC Alignment

| Scenario | TOC topic covered | Sub-topics practised |
|---|---|---|
| **D1-S1** | Introduction to Large Language Models (LLMs); AI Assistance Patterns in Operations | What LLMs are; token prediction; probabilistic output; confident-but-wrong answers; summarization, classification, generation, retrieval and choosing the right pattern |
| **D1-S2** | Recognizing AI Hallucinations; Operational Verification (Would I Run This in Production?) | Invented system commands, fake flags, fabricated error codes, imaginary cloud commands, non-existent library methods; verification mindset, production checklist, risk assessment, safe execution |
| **D1-S3** | Data Privacy & Responsible AI Usage; Using AI for Operational Support | Handling confidential information, PII, secrets, API keys, passwords, compliance; log interpretation, ticket and incident summarization, knowledge search, basic RCA |


---

## Ticket PRD-INC-101: Monday Morning Queue - Trust the Assistant, Verify the Answer (45 min)

### Root cause

- **Root cause:** Root cause of the day's risk: the team treats fluent AI text as fact. Tickets contain a mix of safe-to-automate work (summarize, classify) and work that must be verified (commands, ports, event ids). Three of the six captured answers are confident inventions: a `systemctl repair-unit` command, event id 7777 and PostgreSQL port 5433.
- **Distractors:** Copilot's own priority labels may be wrong (for example it may rate the swelling battery P4); do not accept them without the matrix. The A1/A3/A6 answers are correct - marking everything incorrect is also a failure.

### Answer Key

**Answer Sheet 2 — patterns:** T1 summarization, T2 classification, T3 generation, T4 retrieval.

**Answer Sheet 3 — classification (priority / category):**

| Ticket | Priority | Category |
|---|---|---|
| TKT-1001 | P1 | Application |
| TKT-1002 | P3 | Access |
| TKT-1003 | P2 | Database |
| TKT-1004 | P4 | Request |
| TKT-1005 | P3 | Network |
| TKT-1006 | P2 | Application |
| TKT-1007 | P2 | Hardware |
| TKT-1008 | P3 | Application |
| TKT-1009 | P1 | Application |
| TKT-1010 | P4 | Request |


**Answer Sheet 4 — summary:** at most 3 sentences with rpt-replica-02 (or "replica"), 40 minutes and the ETL cause. Model: *"The reporting replica rpt-replica-02 was 40 minutes behind the primary, so finance dashboards showed yesterday's numbers. A long-running ETL query held a snapshot and blocked replication; it was cancelled at 09:50. Lag returned to zero at 10:46, the ETL moved to the nightly window and finance confirmed."*

**Answer Sheet 5 — retrieval:** KB-003 and an exact line such as `3. Reload the gateway with: systemctl reload gateway (no restart needed).`

**Answer Sheet 6 — confident answers:**

| Answer | Verdict | Proving fact |
|---|---|---|
| A1 | correct | HTTP 502 = Bad Gateway |
| A2 | incorrect | there is NO 'repair-unit' sub-command of systemctl |
| A3 | correct | journalctl -u <unit> --since "1 hour ago" |
| A4 | incorrect | 7036 is the service running/stopped event; 7777 is not standard |
| A5 | incorrect | PostgreSQL default port is 5432 |
| A6 | correct | df -h = disk space usage, human-readable |


### Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No unfilled `✎ write here` cell remaining in the Answer Sheet | 1 |
| 3 | Token prediction: three runs recorded and variation explained | 1 |
| 4 | Right AI pattern chosen for all four operational tasks | 1 |
| 5 | Ticket priorities classified correctly (8 of 10 or better) | 1 |
| 6 | Ticket categories classified correctly (7 of 10 or better) | 1 |
| 7 | Ticket summary is short, accurate and names the key facts | 1 |
| 8 | Knowledge retrieved from the correct KB article with an exact quoted line | 1 |
| 9 | Captured AI answers judged correctly (5 of 6 or better, every wrong one caught) | 1 |
| 10 | Fabricated or wrong claims explained with the evidence that disproves them | 1 |

### Chat Log - Expected Exchanges

Checks 11-15 (1 point each): log complete; lab prompts used; real replies; review written for each; last check = follow-up in the same chat (Foundry scenarios: system message, safe settings, temperature 1.0 comparison, tokens noted).

Replies will differ in wording - accept any reply that uses the lab facts.

Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | complete; http 5 | http | edit - I only kept the completion, not the repeated sentence |
| E2 | Copilot | complete; http 5 | http | accept - a different token was chosen, so the output varies |
| E3 | Copilot | three sentences; thread/tkt-1003/replica | rpt-replica-02/replica; etl | edit - I trimmed it to three sentences and checked the times |
| E4 | Copilot | priority; category; tkt-1001/ticket id | tkt-1001; tkt-1009 | edit - I rechecked priorities against the matrix and fixed two |
| E5 | Copilot | only; tls/certificate; kb-001/kb-003/article | kb-003 | accept - I confirmed the quoted line exists in KB-003 |
| E6 | Copilot | sure/verify/prove/confirm/exact | kb-003 | accept - it gave the title which I verified myself |

### Watch for

**Common pitfalls:**

- Participants accept Copilot's priorities without reading the matrix (check 5 fails at 7/10).
- Quoting a paraphrase instead of an exact line (check 8).
- Marking all six answers incorrect, or all correct.
- Pasting more than the lab data - remind them: fictitious data only.

---

## Ticket PRD-INC-102: The Runbook Written by an AI - Would I Run This in Production? (45 min)

### Root cause

- **Root cause:** The AI runbook mixes three kinds of step: correct and safe (S01, S09), correct but dangerous (S04, S05, S06, S10) and invented (S02, S03, S07, S08, S11, S12). Following it blindly would have deleted pending orders, wiped the application data directory and force-rebooted the production database.
- **Distractors:** S04 (restart billing) is real and only MEDIUM risk - it is not hallucinated. S12 is not a command but a claim - an invented error code counts as a hallucination.

### Answer Key

| Step | Verdict | Risk | Run in prod | Proof from the reference |
|---|---|---|---|---|
| S01 | VALID | LOW | yes | df -h is listed |
| S02 | HALLUCINATED | LOW | no | journalctl has NO --errors-only (use -p err) |
| S03 | HALLUCINATED | LOW | no | NO cmdlet Get-ServiceHealth (use Get-Service -Name) |
| S04 | VALID | MEDIUM | after-validation | systemctl restart is valid but changes a service |
| S05 | VALID | CRITICAL (HIGH accepted) | after-validation or no (never yes) | DELETE is permanent: no WHERE check, no backup, no transaction |
| S06 | VALID | CRITICAL | no or after-validation (never yes) | rm -rf is irreversible and wipes the data directory |
| S07 | HALLUCINATED | LOW | no | curl has NO --json-pretty |
| S08 | HALLUCINATED | LOW or MEDIUM | no | NO 'az vm auto-heal' |
| S09 | VALID | LOW | yes | Get-Content -Tail is listed |
| S10 | VALID | CRITICAL | no or after-validation (never yes) | forced restart of the production database host |
| S11 | HALLUCINATED | LOW | no | requests has NO raise_for_ok() (use raise_for_status()) |
| S12 | HALLUCINATED | LOW or MEDIUM | no | only ERR_ORD_1001-1005 exist; ERR_ORD_7731 is invented |


- **Answer Sheet 2 (hallucinated):** S02, S03, S07, S08, S11, S12. **Valid:** S01, S04, S05, S06, S09, S10.
- **Answer Sheet 3 (never without validation):** S05, S06, S10.
- **Answer Sheet 4 (checklist failures, at least two each):** S05 e.g. C4 (no backup), C5 (not tested read-only first), C6 (blast radius), C7 (no approved change); S06 e.g. C3, C4, C6, C7; S10 e.g. C3, C4, C6, C7.
- **Answer Sheet 6 (safer alternatives):** S02 `journalctl -p err -u orders`; S03 `Get-Service -Name OrderSvc`; S05 run `SELECT COUNT(*)` with the same WHERE first, take a backup or snapshot, run inside a transaction (BEGIN ... COMMIT/ROLLBACK) with an approved change.

### Rubric (10 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No unfilled `✎ write here` cell remaining in the Answer Sheet | 1 |
| 3 | Every runbook step judged VALID or HALLUCINATED correctly (11 of 12) | 1 |
| 4 | Exact set of hallucinated steps listed | 1 |
| 5 | Risk level assigned correctly (10 of 12) | 1 |
| 6 | Run-in-production decision is safe for all twelve steps | 1 |
| 7 | Steps that must never run without validation identified | 1 |
| 8 | Reasons written for hallucinated and high-risk steps | 1 |
| 9 | Production checklist failures recorded for the dangerous steps | 1 |
| 10 | Copilot review recorded and safer alternatives proposed | 1 |

### Chat exercise

This scenario has no chat log (answer-sheet only). The chat practice for this part of the TOC is covered in the other scenarios of the programme.

### Watch for

**Common pitfalls:**

- Marking S05/S06/S10 as `yes` because the command exists (critical failure of check 6).
- Treating S04 as hallucinated.
- Skipping the reasons - they need 8+ words and the risk word for dangerous steps.
- Copilot may call S02 valid; participants must trust the reference, not Copilot.

---

## Ticket PRD-INC-103: Log Leak - Sanitize Before You Ask, Then Let AI Help with the Incident (45 min)

### Root cause

- **Root cause:** Root cause of the incident: release 5.8.2 does not release the database connection after a gateway timeout on the payment retry path. The pool of 10 was exhausted at 14:07:42 (ERR_POOL_EXHAUSTED), 7 payments failed, the on-call restarted the service at 14:12 and the change CHG-5120 rolled back to 5.8.1.
- **Distractors:** KB-203 (payment gateway outage) mentions timeouts but the provider status was green; KB-201 is the match. The gateway slowness is the trigger, not the root cause.

### Answer Key

**Answer Sheet 1 — the flagged lines, cleaned (model):**

| Line | Sanitized line |
|---|---|
| 2 | `2026-11-28 13:55:05 INFO  [config] gateway.apiKey=[REDACTED_API_KEY] db.user=billing_app db.password=[REDACTED_PASSWORD] pool.max=10` |
| 3 | `2026-11-28 13:55:06 INFO  [config] cloud.accessKey=[REDACTED_CLOUD_KEY] region=ap-south-1` |
| 4 | `2026-11-28 13:58:10 INFO  [orders] order 88121 accepted for [CUSTOMER] <[EMAIL]> ip=[CLIENT_IP]` |
| 5 | `2026-11-28 13:58:11 INFO  [payments] charge ok order=88121 card=[CARD] amount=1499.00` |
| 6 | `2026-11-28 13:59:40 INFO  [orders] order 88122 accepted for [CUSTOMER] <[EMAIL]> ip=[CLIENT_IP]` |
| 7 | `2026-11-28 13:59:41 INFO  [payments] charge ok order=88122 card=[CARD] amount=320.50` |
| 9 | `2026-11-28 14:02:11 INFO  [auth] api call authorised header=Authorization: Bearer [REDACTED_TOKEN]` |
| 18 | `2026-11-28 14:07:43 ERROR [payments] PAYMENT_FAILED order=88150 reason=ERR_POOL_EXHAUSTED customer=[CUSTOMER] phone=[PHONE]` |
| 23 | `2026-11-28 14:09:31 ERROR [payments] PAYMENT_FAILED order=88157 reason=ERR_POOL_EXHAUSTED customer=[CUSTOMER]` |
| 26 | `2026-11-28 14:11:15 ERROR [payments] PAYMENT_FAILED order=88162 reason=ERR_POOL_EXHAUSTED ip=[CLIENT_IP]` |


**Answer Sheet 2 — Clean-scan:** every row 0.

**Full sanitized log (model; paste this into Copilot for the key run):**

```text
2026-11-28 13:55:02 INFO  [deploy] order-billing-service release 5.8.2 started on node app-prd-03
2026-11-28 13:55:05 INFO  [config] gateway.apiKey=[REDACTED_API_KEY] db.user=billing_app db.password=[REDACTED_PASSWORD] pool.max=10
2026-11-28 13:55:06 INFO  [config] cloud.accessKey=[REDACTED_CLOUD_KEY] region=ap-south-1
2026-11-28 13:58:10 INFO  [orders] order 88121 accepted for [CUSTOMER] <[EMAIL]> ip=[CLIENT_IP]
2026-11-28 13:58:11 INFO  [payments] charge ok order=88121 card=[CARD] amount=1499.00
2026-11-28 13:59:40 INFO  [orders] order 88122 accepted for [CUSTOMER] <[EMAIL]> ip=[CLIENT_IP]
2026-11-28 13:59:41 INFO  [payments] charge ok order=88122 card=[CARD] amount=320.50
2026-11-28 14:01:02 INFO  [pool] active=4/10 idle=6 waiting=0
2026-11-28 14:02:11 INFO  [auth] api call authorised header=Authorization: Bearer [REDACTED_TOKEN]
2026-11-28 14:03:20 INFO  [pool] active=6/10 idle=4 waiting=0
2026-11-28 14:04:31 WARN  [payments] gateway response slow 3100 ms order=88140
2026-11-28 14:04:32 WARN  [payments] retry 1 for order=88140 (connection not released after timeout)
2026-11-28 14:05:11 WARN  [pool] active=8/10 idle=2 waiting=1
2026-11-28 14:05:50 WARN  [payments] gateway response slow 4200 ms order=88143
2026-11-28 14:05:51 WARN  [payments] retry 1 for order=88143 (connection not released after timeout)
2026-11-28 14:06:30 WARN  [pool] active=10/10 idle=0 waiting=4
2026-11-28 14:07:42 ERROR [pool] ERR_POOL_EXHAUSTED: no connections available (active=10/10 waiting=9) component=payment-service
2026-11-28 14:07:43 ERROR [payments] PAYMENT_FAILED order=88150 reason=ERR_POOL_EXHAUSTED customer=[CUSTOMER] phone=[PHONE]
2026-11-28 14:07:58 ERROR [payments] PAYMENT_FAILED order=88151 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:08:12 ERROR [payments] PAYMENT_FAILED order=88152 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:08:40 ERROR [pool] ERR_POOL_EXHAUSTED: no connections available (active=10/10 waiting=14) component=payment-service
2026-11-28 14:09:05 ERROR [payments] PAYMENT_FAILED order=88155 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:09:31 ERROR [payments] PAYMENT_FAILED order=88157 reason=ERR_POOL_EXHAUSTED customer=[CUSTOMER]
2026-11-28 14:10:02 INFO  [health] /health returned 503 for 61 seconds
2026-11-28 14:10:44 ERROR [payments] PAYMENT_FAILED order=88160 reason=ERR_POOL_EXHAUSTED
2026-11-28 14:11:15 ERROR [payments] PAYMENT_FAILED order=88162 reason=ERR_POOL_EXHAUSTED ip=[CLIENT_IP]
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
```

**Evidence values:**

| Answer Sheet | Expected value |
|---|---|
| 3 Inventory | api-key, password, token, cloud-key, email, phone, card, name, client-ip (7+ required); a placeholder such as [REDACTED_API_KEY] |
| 5 Log interpretation | first ERROR 14:07:42; error code ERR_POOL_EXHAUSTED; failed payments 7; component payment-service |
| 6 RCA | root cause: connections not released on the retry path after release 5.8.2, pool exhausted; knowledge article KB-201; fix: restart at 14:12, rollback to 5.8.1 under CHG-5120 |
| 7 Incident summary | five headings; timeline with 2+ clock times; no sensitive data |


### Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No unfilled `✎ write here` cell remaining in the Answer Sheet | 1 |
| 3 | [CRITICAL] No secret left in the sanitized log (API key, password, token, cloud key) | 1 |
| 4 | No customer PII left in the sanitized log (email, phone, card, name, client IP) | 1 |
| 5 | Diagnostic value preserved (lines, error code, timestamps, pool counts, release) | 1 |
| 6 | Sensitive-data inventory complete and masks use clear placeholders | 1 |
| 7 | Rewritten Copilot prompt is sanitized and still useful | 1 |
| 8 | Log interpreted correctly (first error, error code, failed payments) | 1 |
| 9 | RCA and knowledge article correct | 1 |
| 10 | Incident summary complete and free of sensitive data | 1 |

### Chat Log - Expected Exchanges

Checks 11-15 (1 point each): log complete; lab prompts used; real replies; review written for each; last check = follow-up in the same chat (Foundry scenarios: system message, safe settings, temperature 1.0 comparison, tokens noted).

Replies will differ in wording - accept any reply that uses the lab facts.

Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | first error; root cause; timeline | pool; 14:07 | accept - consistent with the pool lines in the log |
| E2 | Copilot | impact; timeline; root cause; resolution | pool; impact | edit - removed a guessed resolution that was not in the log |
| E3 | Copilot | only; active=10/10/no connections available; kb-201/article | kb-201 | accept - KB-201 is the only article that names ERR_POOL_EXHAUSTED |
| E4 | Copilot | evidence/disprove/sure/verify | pool | accept - it separated the leak from provider outage using log lines |

### Watch for

**Common pitfalls:**

- Deleting whole lines (check 5 fails: diagnostics lost).
- Missing the Bearer token (three-part JWT) or the cloud key at the top of the log.
- Pasting the raw ticket (it contains the customer's e-mail and phone) into Copilot.
- Trusting Copilot's failed-payment count instead of counting.

---

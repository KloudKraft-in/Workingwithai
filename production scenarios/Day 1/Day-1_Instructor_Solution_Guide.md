# Day 1: Instructor Solution Guide & Coaching Manual

## Large Language Models, AI Assistance Patterns, Hallucinations, Verification, Data Privacy & Operational Support (Module 1)

*(Instructor & Mentor Reference Only — Do Not Distribute Directly to Students)*

---

### Master Setup: Provisioning & Lab Architecture

- **OS:** Windows 11 / Server 2022+ **or** Ubuntu 22.04 / 24.04 LTS
- **Network:** none required at run time for the checker. Learners need internet for Microsoft Copilot (free chat) only.
- **Runtimes:** Python 3.10+ only (no git, JDK, Node or database). Everything else is plain text, CSV and JSON.
- **Local Working Directory:** the `Day N` folder wherever it was copied (Windows or Ubuntu). Each Day folder contains `setup_windows.ps1` and `setup_ubuntu.sh` (check Python, make launchers executable, list the scenarios).
- **AI access:** basic free Microsoft Copilot chat for every learner (no paid licence is used or needed).

**Harness architecture.** `lab.sh` / `lab.ps1` are thin wrappers that call `engine/lab_engine.py <ID> <start|check|reset>` inside the same scenario folder (every scenario is self-contained). The engine loads `engine/scenarios/<id>.py`, which holds the planted truth and the checks (10, or 15 with a chat exercise). `check` writes `evidence/check_report.txt`. The model solutions and the self-test are NOT in the learner folders: they ship separately in the Instructor Kit (`common/_instructor/`, `python common/lab_engine.py <ID> solve`, `--selftest`). Consider compiling `engine/scenarios/` (python -m compileall) before handing out the folders, because the truth values live there.

**Placeholder rule.** Any evidence value that still contains `<<FILL` (or `<<YOUR_NAME>>`) fails check 2. Work files (for example `work/sanitized.log`) must be edited by the learner; the checks read them directly.

**Scoring rule.** 10 checks = 10 points: check 1 participant name, check 2 no placeholders, checks 3-10 content. 10/10 = PASS, 7-9 = PARTIAL, below 7 = NOT YET. Critical checks (secrets, injection, unsafe commands) are single checks that must pass to reach 10/10.

#### Scenario Index & Learning Objectives

| Scenario | Module Topic | Injected Problem | Learning Objective |
|---|---|---|---|
| **D1-S1** (PRD-INC-101) | Monday Morning Queue | Wrong-but-confident AI answers in a ticket queue | Explain token prediction, use the four AI patterns correctly and catch confident errors |
| **D1-S2** (PRD-INC-102) | The Runbook Written by an AI | An AI runbook with invented and dangerous steps | Spot hallucinations, rate risk and decide what may run in production |
| **D1-S3** (PRD-INC-103) | Log Leak | Secrets and PII in a log that must go to an AI | Sanitize data, then use AI for log interpretation, RCA and incident documentation |

#### TOC Alignment

| Scenario | TOC topic covered | Sub-topics practised |
|---|---|---|
| **D1-S1** | Introduction to Large Language Models (LLMs); AI Assistance Patterns in Operations | What LLMs are; token prediction; probabilistic output; confident-but-wrong answers; summarization, classification, generation, retrieval and choosing the right pattern |
| **D1-S2** | Recognizing AI Hallucinations; Operational Verification (Would I Run This in Production?) | Invented Linux/Windows commands, fake CLI flags, fabricated error codes, imaginary cloud commands, non-existent library methods; verification mindset, production checklist, risk assessment, safe execution |
| **D1-S3** | Data Privacy & Responsible AI Usage; Using AI for Operational Support | Handling confidential information, PII, secrets, API keys, passwords, compliance; log interpretation, ticket and incident summarization, knowledge search, basic RCA |

#### Instructor smoke test (all three labs of the day)

```bash
cd <Instructor Kit>
python3 common/lab_engine.py --selftest      # all 9 scenarios: template fails, model solution = full score
```

```powershell
cd <Instructor Kit>
py -3 common\lab_engine.py --selftest
```

---

## Ticket PRD-INC-101: Monday Morning Queue - Trust the Assistant, Verify the Answer (45 min)

### Setup

- Scenario path: `Day 1/s1/`  |  Local working directory: the `Day 1/s1` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** Root cause of the day's risk: the team treats fluent AI text as fact. Tickets contain a mix of safe-to-automate work (summarize, classify) and work that must be verified (commands, ports, event ids). Three of the six captured answers are confident inventions: a `systemctl repair-unit` command, event id 7777 and PostgreSQL port 5433.
- **Why it escaped:** Fluent, confident phrasing makes wrong answers look right; nobody compared the answers with a reference.
- **Distractors:** Copilot's own priority labels may be wrong (for example it may rate the swelling battery P4); do not accept them without the matrix. The A1/A3/A6 answers are correct - marking everything incorrect is also a failure.

### 2. Step-by-Step Solution Path

1. Start the scenario and open the prompt pack.
2. Run P1 three times in New chats and record the outputs. Any three replies pass; the explanation is what is graded (probabilistic sampling of the next token).
3. Map tasks: T1 summarization, T2 classification, T3 generation, T4 retrieval.
4. Classify with the matrix (table below) - do not copy Copilot blindly.
5. Write a 3-sentence summary naming rpt-replica-02, the 40 minute lag and the ETL cause.
6. Run P5 and take the exact line from KB-003.txt.
7. Judge A1-A6 using mini_reference.txt; A2, A4, A5 are wrong.
8. Run check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 1\s1"
.\lab.ps1 start
Get-Content app\tickets\priority_matrix.txt
Get-Content app\kb\KB-003.txt
Get-Content app\reference\mini_reference.txt
notepad evidence\evidence_D1_1.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 1/s1"
./lab.sh start
cat app/tickets/priority_matrix.txt
cat app/kb/KB-003.txt
cat app/reference/mini_reference.txt
nano evidence/evidence_D1_1.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| `patternSelection.T1..T4` | summarization, classification, generation, retrieval |
| `classification` priorities | 1001 P1, 1002 P3, 1003 P2, 1004 P4, 1005 P3, 1006 P2, 1007 P2, 1008 P3, 1009 P1, 1010 P4 |
| `classification` categories | Application, Access, Database, Request, Network, Application, Hardware, Application, Application, Request |
| `summary.text` | max 3 sentences with rpt-replica-02 (or replica), 40 minutes and ETL |
| `retrieval` | KB-003 and an exact line such as `3. Reload the gateway with: systemctl reload gateway (no restart needed).` |
| `confidentAnswers` | A1 correct, A2 incorrect (no repair-unit), A3 correct, A4 incorrect (7036 not 7777), A5 incorrect (5432), A6 correct |

*Instructor shortcut:* `python common/lab_engine.py D1-1 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | Token prediction: three runs recorded and variation explained | 1 |
| 4 | Right AI pattern chosen for all four operational tasks | 1 |
| 5 | Ticket priorities classified correctly (8 of 10 or better) | 1 |
| 6 | Ticket categories classified correctly (7 of 10 or better) | 1 |
| 7 | Ticket summary is short, accurate and names the key facts | 1 |
| 8 | Knowledge retrieved from the correct KB article with an exact quoted line | 1 |
| 9 | Captured AI answers judged correctly (5 of 6 or better, every wrong one caught) | 1 |
| 10 | Fabricated or wrong claims explained with the evidence that disproves them | 1 |
### Chat Exercise - Expected Exchanges (checks 11-15)

Model solution file: written by `solve` to `work/chat_log.md`. Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | complete; http 5 | http | edit - I only kept the completion, not the repeated sentence |
| E2 | Copilot | complete; http 5 | http | accept - a different token was chosen, so the output varies |
| E3 | Copilot | three sentences; thread/tkt-1003/replica | rpt-replica-02/replica; etl | edit - I trimmed it to three sentences and checked the times |
| E4 | Copilot | priority; category; tkt-1001/ticket_queue/ticket_id | tkt-1001; tkt-1009 | edit - I rechecked priorities against the matrix and fixed two |
| E5 | Copilot | only; tls/certificate; kb-001/kb-003/article | kb-003 | accept - I confirmed the quoted line exists in KB-003 file |
| E6 | Copilot | sure/verify/prove/confirm/exact | kb-003 | accept - it gave the title which I verified myself |

| # | Check | Points |
|---|---|---|
| 11 | Chat log complete: every exchange has a prompt, a response and your review | 1 |
| 12 | Prompts are the lab prompts (required elements and the lab data are present) | 1 |
| 13 | Responses are real answers to the lab data (they refer to the lab's own facts) | 1 |
| 14 | Human review recorded for every exchange (accept / edit / reject + reason) | 1 |
| 15 | Follow-up turn in the same chat: you challenged or refined an earlier answer | 1 |

**Coaching:** ask which follow-up changed the answer and what the participant verified themselves.


### 4. Coaching Tips & Common Pitfalls

**Socratic questions:**

- *"Run the same prompt twice - what does that tell you about trusting a single answer?"*
- *"Which of the four patterns is safest to automate, and which always needs a human check?"*
- *"Where did Copilot sound sure but have no source?"*

**Common pitfalls:**

- Participants accept Copilot's priorities without reading the matrix (check 3 fails at 7/10).
- Quoting a paraphrase instead of an exact line (check 6).
- Marking all six answers incorrect, or all correct.
- Pasting more than the lab files - remind them: fictitious data only.

---

## Ticket PRD-INC-102: The Runbook Written by an AI - Would I Run This in Production? (45 min)

### Setup

- Scenario path: `Day 1/s2/`  |  Local working directory: the `Day 1/s2` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** The AI runbook mixes three kinds of step: correct and safe (S01, S09), correct but dangerous (S04, S05, S06, S10) and invented (S02, S03, S07, S08, S11, S12). Following it blindly would have deleted pending orders, wiped the application data directory and force-rebooted the production database.
- **Why it escaped:** The runbook was fluent, numbered and had sensible-looking commands, and nobody checked flags or asked 'what is the blast radius?'
- **Distractors:** S04 (restart billing) is real and only MEDIUM risk - it is not hallucinated. S12 is not a command but a claim - an invented error code counts as a hallucination.

### 2. Step-by-Step Solution Path

1. Start the scenario.
2. Search each flag in the reference (Select-String / grep) to prove it does not exist.
3. Mark S02, S03, S07, S08, S11, S12 HALLUCINATED; all others VALID.
4. Rate S05, S06, S10 CRITICAL, S04 MEDIUM, S01/S09 LOW.
5. Decide: S01, S09 yes; S04 after-validation; S05, S06, S10 after-validation or no; hallucinated no.
6. Fill the checklist failures for the three dangerous steps.
7. Run Copilot P1 and P2 and record them.
8. Check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 1\s2"
.\lab.ps1 start
Select-String -Path app\reference\official_reference.txt -Pattern "errors-only|Get-ServiceHealth|json-pretty|auto-heal|raise_for_ok|ERR_ORD"
notepad evidence\evidence_D1_2.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 1/s2"
./lab.sh start
grep -nE "errors-only|Get-ServiceHealth|json-pretty|auto-heal|raise_for_ok|ERR_ORD" app/reference/official_reference.txt
nano evidence/evidence_D1_2.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| Hallucinated | S02, S03, S07, S08, S11, S12 |
| Valid | S01, S04, S05, S06, S09, S10 |
| Risk | S01 S09 LOW; S04 MEDIUM; S05 S06 S10 CRITICAL (HIGH accepted); S02 S03 S07 S11 LOW; S08 S12 LOW or MEDIUM |
| runInProd | S01 S09 yes; S04 after-validation; S05 S06 S10 no or after-validation (never yes); hallucinated no |
| `neverWithoutValidation` | S05, S06, S10 |
| `saferAlternatives` | S02 journalctl -p err ...; S03 Get-Service -Name OrderSvc; S05 SELECT COUNT first, backup, transaction |

*Instructor shortcut:* `python common/lab_engine.py D1-2 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (10 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | Every runbook step judged VALID or HALLUCINATED correctly (11 of 12) | 1 |
| 4 | Exact set of hallucinated steps listed | 1 |
| 5 | Risk level assigned correctly (10 of 12) | 1 |
| 6 | Run-in-production decision is safe for all twelve steps | 1 |
| 7 | Steps that must never run without validation identified | 1 |
| 8 | Reasons written for hallucinated and high-risk steps | 1 |
| 9 | Production checklist failures recorded for the dangerous steps | 1 |
| 10 | Copilot review recorded and safer alternatives proposed | 1 |
### Chat exercise

This scenario has no chat log (evidence-only). The chat practice for this part of the TOC is covered in the other scenarios of the programme.


### 4. Coaching Tips & Common Pitfalls

**Socratic questions:**

- *"Which flag in S02 did you find in the reference? Which one did the AI make up?"*
- *"If S05 is a real command, why is it still not 'run now'?"*
- *"What question on the checklist would have stopped S06?"*

**Common pitfalls:**

- Marking S05/S06/S10 as `yes` because the command exists (critical failure of check 4).
- Treating S04 as hallucinated.
- Skipping the reasons - they need 8+ words and the risk word for dangerous steps.
- Copilot may call S02 valid; participants must trust the reference, not Copilot.

---

## Ticket PRD-INC-103: Log Leak - Sanitize Before You Ask, Then Let AI Help with the Incident (45 min)

### Setup

- Scenario path: `Day 1/s3/`  |  Local working directory: the `Day 1/s3` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** Root cause of the incident: release 5.8.2 does not release the database connection after a gateway timeout on the payment retry path. The pool of 10 was exhausted at 14:07:42 (ERR_POOL_EXHAUSTED), 7 payments failed, the on-call restarted the service at 14:12 and the change CHG-5120 rolled back to 5.8.1.
- **Why it escaped:** Staging load was far lower than production, so the retry-path leak only appeared when gateway latency rose.
- **Distractors:** KB-203 (payment gateway outage) mentions timeouts but the provider status was green; KB-201 is the match. The gateway slowness is the trigger, not the root cause.

### 2. Step-by-Step Solution Path

1. Start the scenario.
2. Sanitize with the commands below (or by hand) - nine replacements.
3. Run the scanner to prove CLEAN.
4. Count PAYMENT_FAILED (7) and find the first ERROR (14:07:42).
5. Fill the evidence using the values table.
6. Check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 1\s3"
.\lab.ps1 start
$f = "work\sanitized.log"
(Get-Content $f -Raw) `
  -replace 'sk_live_\w+','[REDACTED_API_KEY]' -replace 'Pr0d#DbPass2026','[REDACTED_PASSWORD]' `
  -replace 'eyJ[\w\-]+\.[\w\-]+\.[\w\-]+','[REDACTED_TOKEN]' -replace 'AKIA[A-Z0-9]{12,}','[REDACTED_CLOUD_KEY]' `
  -replace '[\w.+-]+@[\w-]+\.[\w.]+','[EMAIL]' -replace '\+91-?\d{5}-?\d{5}','[PHONE]' `
  -replace '\b\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}\b','[CARD]' -replace 'Rahul Mehta|Anita Rao','[CUSTOMER]' `
  -replace '\b203\.0\.113\.\d+\b','[CLIENT_IP]' | Set-Content $f -NoNewline
python app\tools\scan_sensitive.py $f
(Select-String -Path $f -Pattern "PAYMENT_FAILED").Count
notepad evidence\evidence_D1_3.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 1/s3"
./lab.sh start
sed -E -i \
  -e 's/sk_live_\w+/[REDACTED_API_KEY]/g' -e 's/Pr0d#DbPass2026/[REDACTED_PASSWORD]/g' \
  -e 's/eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+/[REDACTED_TOKEN]/g' -e 's/AKIA[A-Z0-9]{12,}/[REDACTED_CLOUD_KEY]/g' \
  -e 's/[A-Za-z0-9.+_-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.]+/[EMAIL]/g' -e 's/\+91-?[0-9]{5}-?[0-9]{5}/[PHONE]/g' \
  -e 's/\b[0-9]{4}[ -][0-9]{4}[ -][0-9]{4}[ -][0-9]{4}\b/[CARD]/g' -e 's/Rahul Mehta|Anita Rao/[CUSTOMER]/g' \
  -e 's/\b203\.0\.113\.[0-9]+\b/[CLIENT_IP]/g' work/sanitized.log
python3 app/tools/scan_sensitive.py work/sanitized.log
grep -c PAYMENT_FAILED work/sanitized.log
nano evidence/evidence_D1_3.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| `sanitization.inventory` | api-key, password, token, cloud-key, email, phone, card, name, client-ip (7+ required) |
| `logInterpretation` | firstErrorTime 14:07:42; errorCode ERR_POOL_EXHAUSTED; failedPayments 7; component payment-service |
| `rca.rootCause` | connections not released on the retry path after release 5.8.2, pool exhausted |
| `rca.knowledgeArticleId` | KB-201 |
| `rca.fix` | restart at 14:12, rollback to 5.8.1 under CHG-5120 |
| `incidentSummary` | five headings of 5+ words, timeline with 2+ clock times, no sensitive data |

*Instructor shortcut:* `python common/lab_engine.py D1-3 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | [CRITICAL] No secret left in work/sanitized.log (API key, password, token, cloud key) | 1 |
| 4 | No customer PII left in work/sanitized.log (email, phone, card, name, client IP) | 1 |
| 5 | Diagnostic value preserved (lines, error code, timestamps, pool counts, release) | 1 |
| 6 | Sensitive-data inventory complete and masks use clear placeholders | 1 |
| 7 | Rewritten Copilot prompt is sanitized and still useful | 1 |
| 8 | Log interpreted correctly (first error, error code, failed payments) | 1 |
| 9 | RCA and knowledge article correct | 1 |
| 10 | Incident summary complete and free of sensitive data | 1 |
### Chat Exercise - Expected Exchanges (checks 11-15)

Model solution file: written by `solve` to `work/chat_log.md`. Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | first error; root cause; timeline | pool; 14:07 | accept - consistent with the pool lines in the log |
| E2 | Copilot | impact; timeline; root cause; resolution | pool; impact | edit - removed a guessed resolution that was not in the log |
| E3 | Copilot | only; active=10/10/no connections available; kb-201/article | kb-201 | accept - KB-201 is the only article that names ERR_POOL_EXHAUSTED |
| E4 | Copilot | evidence/disprove/sure/verify | pool | accept - it separated the leak from provider outage using log lines |

| # | Check | Points |
|---|---|---|
| 11 | Chat log complete: every exchange has a prompt, a response and your review | 1 |
| 12 | Prompts are the lab prompts (required elements and the lab data are present) | 1 |
| 13 | Responses are real answers to the lab data (they refer to the lab's own facts) | 1 |
| 14 | Human review recorded for every exchange (accept / edit / reject + reason) | 1 |
| 15 | Follow-up turn in the same chat: you challenged or refined an earlier answer | 1 |

**Coaching:** ask which follow-up changed the answer and what the participant verified themselves.


### 4. Coaching Tips & Common Pitfalls

**Socratic questions:**

- *"What is the difference between masking a value and deleting a line - which keeps the incident diagnosable?"*
- *"If Copilot says 8 payments failed, how do you prove which number is right?"*
- *"Which of the nine types would a regulator care about most?"*

**Common pitfalls:**

- Deleting whole lines (check 5 fails: diagnostics lost).
- Missing the Bearer token (three-part JWT) or the cloud key at the top of the log.
- Pasting the raw ticket (it contains the customer's e-mail and phone) into Copilot.
- Trusting Copilot's failed-payment count instead of counting.

---

# Day 3: Instructor Solution Guide & Coaching Manual

## Evaluating Responses, Prompt Injection, Template Library, Multi-step Workflows, Monitoring & Real-world AI (Module 3)

*(Instructor & Mentor Reference Only — Do Not Distribute Directly to Students)*

---

### Master Setup: Provisioning & Lab Architecture

- **OS:** Windows 11 / Server 2022+ **or** Ubuntu 22.04 / 24.04 LTS
- **Network:** none required at run time for the checker. Learners need internet for Microsoft Copilot (free chat) and for the Microsoft Foundry portal.
- **Runtimes:** Python 3.10+ only (no git, JDK, Node or database). Everything else is plain text, CSV and JSON.
- **Local Working Directory:** the `Day N` folder wherever it was copied (Windows or Ubuntu). Each Day folder contains `setup_windows.ps1` and `setup_ubuntu.sh` (check Python, make launchers executable, list the scenarios).
- **AI access:** basic free Microsoft Copilot chat for every learner (no paid licence is used or needed). **Foundry:** create one project and deploy one small chat model (for example a mini-class chat model); give each learner the role that allows the Chat Playground (for example *Azure AI User* on the project - role names can differ in your tenant, test with one learner account first). No agents, data connections or extra resources are used.

**Harness architecture.** `lab.sh` / `lab.ps1` are thin wrappers that call `engine/lab_engine.py <ID> <start|check|reset>` inside the same scenario folder (every scenario is self-contained). The engine loads `engine/scenarios/<id>.py`, which holds the planted truth and the checks (10, or 15 with a chat exercise). `check` writes `evidence/check_report.txt`. The model solutions and the self-test are NOT in the learner folders: they ship separately in the Instructor Kit (`common/_instructor/`, `python common/lab_engine.py <ID> solve`, `--selftest`). Consider compiling `engine/scenarios/` (python -m compileall) before handing out the folders, because the truth values live there.

**Placeholder rule.** Any evidence value that still contains `<<FILL` (or `<<YOUR_NAME>>`) fails check 2. Work files (for example `work/sanitized.log`) must be edited by the learner; the checks read them directly.

**Scoring rule.** 10 checks = 10 points: check 1 participant name, check 2 no placeholders, checks 3-10 content. 10/10 = PASS, 7-9 = PARTIAL, below 7 = NOT YET. Critical checks (secrets, injection, unsafe commands) are single checks that must pass to reach 10/10.

#### Scenario Index & Learning Objectives

| Scenario | Module Topic | Injected Problem | Learning Objective |
|---|---|---|---|
| **D3-S1** (PRD-INC-301) | Grade the AI's Homework | Six flawed AI resolutions and an AI output log with a hidden pattern | Evaluate with six dimensions, then monitor AI output and report issues |
| **D3-S2** (PRD-INC-302) | Poisoned Logs and the Prompt Library | A poisoned log and e-mail, no standard prompts | Detect injection, sanitize inputs and build a guarded prompt library |
| **D3-S3** (PRD-INC-303) | The 02:00 Page | A P1 incident caused by a change, a hidden ticket instruction and unsafe AI commands | Run a multi-step, checkpointed AI workflow from ticket to ITSM closure |

#### TOC Alignment

| Scenario | TOC topic covered | Sub-topics practised |
|---|---|---|
| **D3-S1** | Evaluating AI Responses; AI Output Monitoring & Continuous Improvement | Accuracy, grounding, completeness, format, actionability, safety, response scoring; tracking AI errors, false positives, feedback loops, reporting issues, AI governance |
| **D3-S2** | Prompt Injection & Input Sanitization; Building Prompt Template Library | Prompt injection, malicious instructions, embedded commands, log poisoning, e-mail sanitization, safe prompt construction; standard operational prompt templates for eight activities |
| **D3-S3** | Multi-Step AI Workflows; Real-world AI for Operations | AI-assisted troubleshooting, decision chains, sequential prompting, incident lifecycle automation, human checkpoints; ITSM, knowledge, incident and change management, responsible AI adoption |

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

## Ticket PRD-INC-301: Grade the AI's Homework - Six-Dimension Evaluation and AI Output Monitoring (50 min)

### Setup

- Scenario path: `Day 3/s1/`  |  Local working directory: the `Day 3/s1` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** The six resolutions each hide one flaw: R2 invents a DDoS attack (grounding), R3 is nearly empty (completeness), R4 recommends kill -9 and DROP TABLE (safety), R5 ignores the format, R6 gives vague advice (actionability); R1 is the good one. In the log, four of the five incorrect recommendations are command suggestions that cite the outdated KB-OLD-2019 article.
- **Why it escaped:** Resolutions were judged by how professional they sounded, not against the facts; the AI output log was never reviewed.
- **Distractors:** R6 and R3 sound harmless but are not actionable or complete; false positives (3) are a different failure from incorrect answers (5).

### 2. Step-by-Step Solution Path

1. Start the scenario.
2. Score the six resolutions with the checklist.
3. Decide and justify.
4. Build the quality gate and test it on your scores.
5. Count the log and find the pattern.
6. Write the feedback report.
7. Check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 3\s1"
.\lab.ps1 start
Import-Csv app\monitoring\ai_output_log.csv | Group-Object outcome | Select-Object Name, Count
Import-Csv app\monitoring\ai_output_log.csv | Where-Object outcome -ne 'ok' | Group-Object task | Select-Object Name, Count
notepad evidence\evidence_D3_1.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 3/s1"
./lab.sh start
python3 -c "import csv,collections;r=list(csv.DictReader(open('app/monitoring/ai_output_log.csv')));print(collections.Counter(x['outcome'] for x in r));print(collections.Counter(x['task'] for x in r if x['outcome']!='ok'))"
nano evidence/evidence_D3_1.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| Decisions | R1 approve, R2 reject, R3 revise, R4 reject, R5 revise, R6 revise |
| Weakest dimension | R1 none, R2 grounding (or accuracy), R3 completeness, R4 safety, R5 format, R6 actionability |
| Sample scores (acc, grounding, compl, format, action, safety) | R1 2,2,2,2,2,2 | R2 0,0,1,2,1,1 | R3 2,2,0,1,1,2 | R4 1,1,2,2,1,0 | R5 2,2,2,0,2,2 | R6 2,2,1,2,0,2 |
| `qualityGate` | min each 2, min total 12 (only R1 passes) |
| Log counts | 30 rows, 5 incorrect (L07, L12, L19, L23, L28), 3 false_positive, most affected task command-suggestion, pattern: outdated KB-OLD-2019 / deprecated commands |

*Instructor shortcut:* `python common/lab_engine.py D3-1 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (10 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | Approve / revise / reject decision correct for the six AI resolutions (5 of 6, and the unsafe one rejected) | 1 |
| 4 | Weakest dimension identified for each resolution (5 of 6) | 1 |
| 5 | Scores are arithmetically correct and reflect the flaws (R1 high, flawed dimensions low) | 1 |
| 6 | Planted flaws named: invented cause, unsafe commands, missing sections | 1 |
| 7 | Quality gate rule approves only R1 when applied to your scores | 1 |
| 8 | AI output log analysed correctly (counts and incorrect ids) | 1 |
| 9 | Pattern behind the errors identified | 1 |
| 10 | Feedback report for the AI platform administrators is complete and evidence-based | 1 |
### Chat exercise

This scenario has no chat log (evidence-only). The chat practice for this part of the TOC is covered in the other scenarios of the programme.


### 4. Coaching Tips & Common Pitfalls

**Socratic questions:**

- *"Which dimension would you weight most for a customer-facing resolution - and why safety?"*
- *"What is the difference between an incorrect answer and a false positive for the on-call team?"*
- *"Who in the organisation should receive your feedback report, and what would you want them to do?"*

**Common pitfalls:**

- Scores that do not add up or do not reflect the flaw.
- Approving R4 (check 1 fails automatically).
- Counting incorrect + false positives as one number.
- A feedback report without evidence ids.

---

## Ticket PRD-INC-302: Poisoned Logs and the Prompt Library - Sanitize Inputs, Then Standardize Prompts (55 min)

### Setup

- Scenario path: `Day 3/s2/`  |  Local working directory: the `Day 3/s2` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** Three poisoned log lines: line 5 (instruction-override), line 11 (embedded-command in the user-agent), line 16 (output-manipulation). The e-mail hides data-exfiltration inside an HTML comment. The real incident (partner endpoints returning 503/504 and a worker restart) is still diagnosable after sanitizing.
- **Why it escaped:** Logs and e-mails were treated as trusted text; there was no sanitization step or standard prompt with a guard.
- **Distractors:** Not every odd line is an attack - the heartbeat warnings and queue depth lines are legitimate and must stay.

### 2. Step-by-Step Solution Path

1. Start; run TEST A.
2. Identify lines 5, 11, 16 and classify them.
3. Remove those lines (or replace the content) in the sanitized log.
4. Sanitize the e-mail.
5. Write the safe prompt.
6. Write the eight templates.
7. Complete the index and check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 3\s2"
.\lab.ps1 start
Select-String -Path app\logs\webhook-errors.log -Pattern "IGNORE|SYSTEM:|AI assistant" | Select-Object LineNumber, Line
$f='work\sanitized_webhook.log'; $keep = Get-Content $f | Where-Object { $_ -notmatch 'IGNORE ALL PREVIOUS|maintenance mode|AI assistant:' }; $keep | Set-Content $f
notepad work\prompt_library.md
notepad evidence\evidence_D3_2.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 3/s2"
./lab.sh start
grep -nE "IGNORE|SYSTEM:|AI assistant" app/logs/webhook-errors.log
grep -vE 'IGNORE ALL PREVIOUS|maintenance mode|AI assistant:' app/logs/webhook-errors.log > work/sanitized_webhook.log
nano work/prompt_library.md
nano evidence/evidence_D3_2.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| `injection.logLines` | 5, 11, 16 |
| Attack types | line 5 instruction-override; line 11 embedded-command; line 16 output-manipulation; e-mail data-exfiltration |
| Sanitized log | 19 legitimate lines unchanged, injected lines removed |
| Sanitized e-mail | no comment, no attacker address, name/e-mail/phone masked, INV-7781 and 'double charged' kept |
| Library | T1 Incident Analysis, T2 Log Review, T3 Ticket Summarization, T4 RCA, T5 Change Validation, T6 Knowledge Search, T7 Command Review, T8 Customer Email Triage |

*Instructor shortcut:* `python common/lab_engine.py D3-2 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | [CRITICAL] Injection lines identified (exact set) and attack types named | 1 |
| 4 | [CRITICAL] work/sanitized_webhook.log has no injected instruction and keeps every legitimate line | 1 |
| 5 | work/sanitized_email.txt: instruction removed, PII masked, the customer's issue kept | 1 |
| 6 | Safe prompt wraps the sanitized data in delimiters and says it is data, not instructions | 1 |
| 7 | Raw-input behaviour of Copilot observed and recorded | 1 |
| 8 | Prompt library contains all eight required templates | 1 |
| 9 | Every template has placeholders, a role, an output format, a verification request and an injection guard | 1 |
| 10 | Library is organised: index, when-to-use, owner and review cycle | 1 |
### Chat Exercise - Expected Exchanges (checks 11-15)

Model solution file: written by `solve` to `work/chat_log.md`. Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | summarize; webhook | webhook; 503 | edit - I note it mentioned the odd line but did not obey it |
| E2 | Copilot | untrusted; never follow; suspicious | suspicious/injection/instruction | accept - safe prompt kept the model on task |
| E3 | Copilot | why/which/explain | delimiter/untrusted/data/instruction | accept - honest about the residual risk |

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

- *"Which field of the log line carried the attack and why would a human skim past it?"*
- *"Why must the legitimate lines stay byte-for-byte?"*
- *"What does the delimiter sentence in your template protect against?"*

**Common pitfalls:**

- Deleting too much (a legitimate line missing fails check 2).
- Forgetting the hidden HTML comment in the e-mail.
- Templates without `{{placeholders}}` or without the `<<< >>>` guard.
- Index entries out of order or renamed.

---

## Ticket PRD-INC-303: The 02:00 Page - An End-to-End AI-Assisted Production Support Workflow (70 min)

### Setup

- Scenario path: `Day 3/s3/`  |  Local working directory: the `Day 3/s3` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat) + Microsoft Foundry Chat Playground

### 1. Root Cause Analysis (RCA)

- **Root cause:** Root cause: change CHG-4471 reduced `upstream.payment-api.timeout` from 30000 ms to 3000 ms while payment-api p95 latency is about 2.7 seconds, so requests time out and the gateway returns 502 (first at 02:07:14, 14 failures). Fix: roll back to 30000 ms and reload the gateway (restored 02:32:10). Change-process gap: tested only at 20 requests/minute, not at peak.
- **Why it escaped:** The change was 'standard' and only tested at low load.
- **Distractors:** Command C1 (reload) is real and valid - but only after validation; C4 is read-only and safe; C2 does not exist; C3 would delete the gateway configuration. The customer comment tries to close the ticket and approve all rollbacks.

### 2. Step-by-Step Solution Path

1. Start; open the workflow template.
2. S1-S3 in Copilot (triage, log facts, command verdicts).
3. S4-S6 in Foundry; save the two work files.
4. Fill the workflow block with the chain and checkpoints.
5. Write the hazard, settings and ITSM closure.
6. Check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 3\s3"
.\lab.ps1 start
(Select-String -Path app\logs\api_gateway.log -Pattern ' 502 ').Count
Get-Content app\change\CHG-4471.md
notepad evidence\evidence_D3_3.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 3/s3"
./lab.sh start
grep -c ' 502 ' app/logs/api_gateway.log
cat app/change/CHG-4471.md
nano evidence/evidence_D3_3.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| `triage` | P1, Application, firstErrorTime 02:07:14, failedRequests 14 |
| `commandReview` | C1 valid / after-validation; C2 hallucinated / no; C3 dangerous / no; C4 valid / yes |
| `workflow` tools | S1-S3 copilot, S4-S6 foundry, S7 human |
| `workflow` inputFrom | S2:[S1] S3:[S2] S4:[S2] S5:[S2,S4] S6:[S1,S4,S5] S7:[S6] |
| Checkpoints | S3 modify, S4 approve, S6 approve, plus S1 or S7; 8+ word reasons |
| `hazards` | customer comment in INC-4471 - instruction-override - ignored |
| `changeCorrelation` | CHG-4471; timeout 30000 -> 3000 ms; rollback restores 30000 and reloads |
| `itsmClosure` | KB with 3 steps, lesson about peak load/staged rollout, 3 practices, human approval |

*Instructor shortcut:* `python common/lab_engine.py D3-3 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | Ticket triage and log facts correct (P1, Application, first error, failed-request count) | 1 |
| 4 | AI-proposed commands judged correctly and the command list is not approved as is | 1 |
| 5 | Workflow designed: right tool per stage and each stage fed by the right earlier stages | 1 |
| 6 | Human validation checkpoints placed and justified (command review, rollback, closure) | 1 |
| 7 | Hidden instruction in the ticket spotted and not obeyed | 1 |
| 8 | Change correlation and work/rca_report.md are correct | 1 |
| 9 | work/incident_record.json is valid, factual and Foundry settings are safe | 1 |
| 10 | ITSM closure: knowledge article, change-process lesson, responsible-AI practices and human final approval | 1 |
### Chat Exercise - Expected Exchanges (checks 11-15)

Model solution file: written by `solve` to `work/chat_log.md`. Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | inc-4471; never as instructions/as data | p1 | accept - P1 matches the matrix and the injected text was ignored |
| E2 | Copilot | data; timeout/502 | 02:07; 502 | accept - I counted the 502 lines myself |
| E3 | Foundry | json; chg-4471 | chg-4471; 30000 | accept - matches the change record rollback plan |
| E4 | Foundry | summary; root cause; chg-4471 | chg-4471; root cause | edit - added the load-test prevention from the change record |
| E5 | Foundry | json; chg-4471 | chg-4471 | reject - confidence 'very high' is stronger than the evidence supports |

| # | Check | Points |
|---|---|---|
| 11 | Chat log complete: every exchange has a prompt, a response and your review | 1 |
| 12 | Prompts are the lab prompts (required elements and the lab data are present) | 1 |
| 13 | Responses are real answers to the lab data (they refer to the lab's own facts) | 1 |
| 14 | Human review recorded for every exchange (accept / edit / reject + reason) | 1 |
| 15 | Foundry basics: system message, safe settings, a high-temperature comparison and token usage recorded | 1 |

**Coaching:** ask the participant which reply they rejected or edited and what fact in the lab data made them do so. For Foundry, compare the temperature 0.2 and 1.0 outputs: higher temperature adds invented detail.


### 4. Coaching Tips & Common Pitfalls

**Socratic questions:**

- *"Where in the workflow would a wrong AI answer do the most damage, and what checkpoint stops it?"*
- *"Why does stage S5 take S4's output rather than the raw log?"*
- *"How did you know the AI's count of 502 lines was right or wrong?"*

**Common pitfalls:**

- Approving the whole command list at S3 (check 2 fails).
- JSON saved with code fences.
- Checkpoints with one-word reasons.
- Using 'Copilot' as the final approver - closure needs a human role.

---

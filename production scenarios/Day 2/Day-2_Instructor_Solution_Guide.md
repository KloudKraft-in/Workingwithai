# Day 2: Instructor Solution Guide & Coaching Manual

## Prompt Anatomy, CRISP, Role & Persona, Structured Output, Few-shot & Prompt Refinement (Module 2)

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
| **D2-S1** (PRD-INC-201) | Weak Prompts, Weak Answers | Five vague team prompts | Break prompts into components and rebuild them with CRISP |
| **D2-S2** (PRD-INC-202) | Same Incident, Four Experts | One incident, four personas, a weak baseline prompt | Use roles and context, score with a rubric and refine a prompt in three rounds |
| **D2-S3** (PRD-INC-203) | Triage Bot in the Playground | Unstructured AI output and unreliable classification | Generate JSON/Markdown/table output in Foundry and improve classification with few-shot examples |

#### TOC Alignment

| Scenario | TOC topic covered | Sub-topics practised |
|---|---|---|
| **D2-S1** | Prompt Anatomy; CRISP Prompt Framework | Instruction, context, constraints, examples, output format, verification; Context-Role-Instruction-Specifics-Proof; designing prompts for tickets, logs and incidents |
| **D2-S2** | Role & Persona Based Prompting; Prompt Refinement Techniques | Role assignment, persona engineering, context awareness, operational personas (SRE, Production Support, DBA, Cloud Engineer); iterative improvement, feedback loop, prompt optimization |
| **D2-S3** | Structured Output Generation; Few-shot Prompting | JSON, Markdown and tabular outputs, consistent machine-readable formatting; positive, negative and counter examples, pattern learning, prompt consistency |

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

## Ticket PRD-INC-201: Weak Prompts, Weak Answers - Dissect and Rebuild the Team's Prompts (45 min)

### Setup

- Scenario path: `Day 2/s1/`  |  Local working directory: the `Day 2/s1` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** The weak prompts fail for predictable reasons: W1 only has an instruction; W2 has no constraints, examples or verification; W3 mentions a log but never supplies it (no context); W4 lacks constraints, format and verification; W5 has no context, constraints or examples. The AI fills the gaps with generic or invented content.
- **Why it escaped:** Prompts were never reviewed; the team assumed the AI would 'know' the situation.
- **Distractors:** W3 and W5 look detailed because they have constraints/format words - but W3 has no log pasted (context missing) and W5 says 'be careful' without any facts.

### 2. Step-by-Step Solution Path

1. Start the scenario.
2. Fill the missing-component table (answers below).
3. Break W2 into components.
4. Write the five CRISP rewrites with the case-file facts.
5. Write the three use-case prompts.
6. Run the Copilot before/after test.
7. Check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 2\s1"
.\lab.ps1 start
Get-Content app\weak_prompts.md
Get-ChildItem app\context
notepad evidence\evidence_D2_1.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 2/s1"
./lab.sh start
cat app/weak_prompts.md
ls app/context
nano evidence/evidence_D2_1.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| Missing components | W1: context, constraints, examples, outputFormat, verification | W2: constraints, examples, verification | W3: context, examples, verification | W4: constraints, outputFormat, verification | W5: context, constraints, examples |
| `breakdownW2` | instruction = Summarize; context = the ticket facts; outputFormat = in three bullets; constraints/examples/verification = MISSING |
| `rewrites` | five lines each: Context / Role / Instruction / Specifics / Proof, each 4+ words, 2+ case-file facts, Proof asks to verify |
| `useCasePrompts` | ticketAnalysis (ticket, priority), logInvestigation (log, error), incidentResponse (incident, mitigation/status update/rollback) |
| `copilotComparison` | crispScore > weakScore, both excerpts 10+ words, whyBetter 12+ words |

*Instructor shortcut:* `python common/lab_engine.py D2-1 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (10 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | Missing prompt components identified for the five weak prompts (4 of 5 exact) | 1 |
| 4 | Prompt W2 broken into its six components correctly | 1 |
| 5 | Importance of each of the six components explained | 1 |
| 6 | All five rewrites follow CRISP (Context, Role, Instruction, Specifics, Proof) | 1 |
| 7 | Rewrites keep the operational facts from the case files | 1 |
| 8 | Proof section asks the AI to verify or show evidence | 1 |
| 9 | CRISP prompts designed for ticket analysis, log investigation and incident response | 1 |
| 10 | Weak vs CRISP answers compared in Copilot with an honest score | 1 |
### Chat exercise

This scenario has no chat log (evidence-only). The chat practice for this part of the TOC is covered in the other scenarios of the programme.


### 4. Coaching Tips & Common Pitfalls

**Socratic questions:**

- *"Which single component would have improved W1 the most?"*
- *"Why does 'Proof' belong in an operations prompt?"*
- *"What fact from the case file did your Specifics line use?"*

**Common pitfalls:**

- Putting all five CRISP parts in one paragraph (labels must start each line).
- Rewrites without the case-file facts (check 5).
- Giving both answers the same score or CRISP a lower score - score honestly, then re-read your CRISP prompt if it did not improve.

---

## Ticket PRD-INC-202: Same Incident, Four Experts - Role Prompts and Three Rounds of Refinement (50 min)

### Setup

- Scenario path: `Day 2/s2/`  |  Local working directory: the `Day 2/s2` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Copilot (basic, free chat)

### 1. Root Cause Analysis (RCA)

- **Root cause:** Root cause of the incident: migration V45 rebuilt the orders table and dropped `idx_orders_customer_id`, so the hot query does a sequential scan over 48 million rows. The learning point: a DBA persona given the EXPLAIN plan finds this quickly; the cloud-engineer persona sees high CPU and proposes scaling, which would hide the cause.
- **Why it escaped:** Generic prompts ('why is the database slow?') produce generic answers; role and facts focus the answer.
- **Distractors:** CPU 92 percent suggests a capacity problem; connections, disk and network are normal. Scaling the instance is the wrong first fix.

### 2. Step-by-Step Solution Path

1. Start the scenario.
2. Create four persona prompts using the template line.
3. Run and score each; the DBA should name the missing index.
4. Run refinement rounds 1-3 with increasing prompt richness.
5. Fill the lessons and check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 2\s2"
.\lab.ps1 start
Get-Content app\incident\orders_slowdown.md
Get-Content app\rubric\response_quality_rubric.md
notepad evidence\evidence_D2_2.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 2/s2"
./lab.sh start
cat app/incident/orders_slowdown.md
cat app/rubric/response_quality_rubric.md
nano evidence/evidence_D2_2.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| Personas | four different lines of 12+ words, each naming its role |
| Context awareness | each prompt has 3+ of: PostgreSQL, orders, 6.4, V45, 92, customer_id, Seq Scan |
| Scores | 0-2 per criterion, total = sum; bestRole = highest total (DBA expected) |
| `roles.DBA.topFinding` | missing index idx_orders_customer_id after V45, sequential scan |
| `refinement.iterations` | 3 different prompts with growing word counts; totals never decrease; last >= first + 2; each change 8+ words naming a technique |

*Instructor shortcut:* `python common/lab_engine.py D2-2 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | Four operational personas written, distinct and role-named | 1 |
| 4 | Prompts are context-aware (incident facts included) | 1 |
| 5 | Responses scored with the rubric and totals are arithmetically correct | 1 |
| 6 | Best role chosen consistently with your own scores | 1 |
| 7 | DBA persona surfaced the real cause (missing index / sequential scan) | 1 |
| 8 | Three refinement iterations are distinct, growing, and each change is explained | 1 |
| 9 | Score progression shows real improvement (last at least 2 points above first) | 1 |
| 10 | Lessons learned written with at least two prompt techniques named | 1 |
### Chat Exercise - Expected Exchanges (checks 11-15)

Model solution file: written by `solve` to `work/chat_log.md`. Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Copilot | sre; idx_orders_customer_id/seq scan | index | accept - matches the EXPLAIN and the migration |
| E2 | Copilot | dba; idx_orders_customer_id/seq scan | index | accept - DBA answer is more specific about the command |
| E3 | Copilot | role/you are; format/table/bullet; idx_orders_customer_id/seq scan | index | edit - I removed a command that touched production data |
| E4 | Copilot | verify/check/before | index | accept - sensible checks that I will confirm myself |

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

- *"What did the DBA see that the cloud engineer missed?"*
- *"Which single added component gave the biggest score jump?"*
- *"Would you trust the top-scoring answer without checking EXPLAIN yourself?"*

**Common pitfalls:**

- Writing scores that do not add up.
- Prompts that do not include the incident facts.
- Refinement rounds that only reword (no new component) - the prompt must get longer and richer.
- A score dip between rounds - re-run or re-score honestly.

---

## Ticket PRD-INC-203: Triage Bot in the Playground - Structured Reports and Few-shot Ticket Classification (55 min)

### Setup

- Scenario path: `Day 2/s3/`  |  Local working directory: the `Day 2/s3` folder wherever it was copied (Ubuntu or Windows)  |  Tool: Microsoft Foundry - Chat Playground (instructor deployment)

### 1. Root Cause Analysis (RCA)

- **Root cause:** This scenario has no outage to find; the 'defect' is unstructured, unverified AI output. The fixes: facts in the prompt, a schema, low temperature, and examples. The tricky ticket T06 ('upgrade finished but the site is down') is an INCIDENT even though it contains the word upgrade - zero-shot models often label it CHANGE.
- **Why it escaped:** Free-text answers cannot be parsed by tools; without examples, wording beats meaning.
- **Distractors:** T09 (share a report) is a SERVICE_REQUEST, not INFORMATION; T07 (password reset) is a SERVICE_REQUEST by the rules.

### 2. Step-by-Step Solution Path

1. Start; configure the playground.
2. Generate and save the JSON, Markdown and table.
3. Run zero-shot and few-shot classification.
4. Count correct labels using the expected table.
5. Write the reflection and check.

#### Windows PowerShell Commands:

```powershell
cd "<path to>\Day 2\s3"
.\lab.ps1 start
Get-Content app\tickets\classification_rules.md
Get-Content work\classification_fewshot.csv
notepad evidence\evidence_D2_3.json
.\lab.ps1 check
```

#### Ubuntu / Bash Commands:

```bash
cd "<path to>/Day 2/s3"
./lab.sh start
cat app/tickets/classification_rules.md
cat work/classification_fewshot.csv
nano evidence/evidence_D2_3.json
./lab.sh check
```

#### Evidence values to enter:

| Evidence field | Expected value |
|---|---|
| `incident_report.json` | INC-2301, SEV-2, checkout-api, 4200 customers, expired certificate, status resolved, start 10:05, 2+ actions |
| `rca_report.md` | headings Summary, Impact, Timeline, Root Cause, Resolution, Prevention; 3+ timeline bullets with times; 4200 |
| Truth labels | T01 INCIDENT, T02 SERVICE_REQUEST, T03 CHANGE, T04 INFORMATION, T05 INCIDENT, T06 INCIDENT, T07 SERVICE_REQUEST, T08 CHANGE, T09 SERVICE_REQUEST, T10 INCIDENT, T11 INFORMATION, T12 CHANGE |
| Accuracy claims | must equal the real counts; few-shot 10+/12 or better than zero-shot |
| Settings | temperature <= 0.3, maxTokens <= 800, deployment name filled |

*Instructor shortcut:* `python common/lab_engine.py D2-3 solve` (Instructor Kit) writes the complete model solution (evidence and work files) and `check` then shows the full score.

### 3. Grading Rubric (15 Points)

| # | Check | Points |
|---|---|---|
| 1 | Participant identity provided | 1 |
| 2 | No placeholder <<FILL remaining in evidence | 1 |
| 3 | work/incident_report.json is valid JSON that follows the schema | 1 |
| 4 | Incident report values match the incident facts (6 of 7) | 1 |
| 5 | work/rca_report.md has the required headings, timeline and facts | 1 |
| 6 | work/troubleshooting_table.md is a consistent Markdown table without invented commands | 1 |
| 7 | Zero-shot and few-shot CSVs are complete and the accuracies you claim are true | 1 |
| 8 | Few-shot prompt uses positive, negative and counter examples and improves the result | 1 |
| 9 | Foundry playground settings recorded and safe (low temperature, limited tokens) | 1 |
| 10 | Reflection explains what few-shot fixed and what still goes wrong | 1 |
### Chat Exercise - Expected Exchanges (checks 11-15)

Model solution file: written by `solve` to `work/chat_log.md`. Participants' real replies will differ in wording; accept any reply that uses the lab facts.

| Exchange | Tool | Prompt must contain | Reply must mention | Model review |
|---|---|---|---|---|
| E1 | Foundry | json; inc-2301 | inc-2301; certificate | accept - every field matches the facts |
| E2 | Foundry | summary; timeline; root cause; inc-2301 | inc-2301; root cause | accept - headings and times match the facts |
| E3 | Foundry | json; inc-2301 | inc-2301 | edit - the high temperature added a guess ('renewal gap') that is not in the facts |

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

- *"Which ticket changed between zero-shot and few-shot, and which example caused it?"*
- *"Why is a negative example useful?"*
- *"What would break if a parser received the model's JSON inside code fences?"*

**Common pitfalls:**

- Pasting the playground's code fences into the JSON file.
- Claiming 12/12 without counting.
- Temperature left at the default (1.0) - outputs differ on every run.
- Using real data in the playground.

---

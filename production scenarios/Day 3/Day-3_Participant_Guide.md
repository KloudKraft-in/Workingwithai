# Day 3: Participant Incident Handbook

## Evaluating Responses, Prompt Injection, Template Library, Multi-step Workflows, Monitoring & Real-world AI (Module 3)

*Tools today: Microsoft Copilot (basic chat) and the Microsoft Foundry Chat Playground. Only the basic (free) Microsoft Copilot chat is used - no Microsoft 365 Copilot licence, no file upload, no plugins.*

---

### Master Setup: Prepare Your Lab Machine

1. **Operating system:** Windows 11 / Server 2022+ **or** Ubuntu 22.04 / 24.04 LTS. No internet is needed except for the AI tools.
2. **Python 3.10+** is required (it runs the checker). Your instructor normally prepares the machine; if not, run the setup script once:

```powershell
cd "<path to>\Day 3"
.\setup_windows.ps1
```

```bash
cd "<path to>/Day 3"
./setup_ubuntu.sh
```

Keep the Day folder exactly as you received it: every scenario folder (`s1`, `s2`, `s3`) is self-contained and holds its own `engine/` folder - do not move or delete it.

3. **Copilot:** open https://copilot.microsoft.com, send `Reply with the single word READY` and expect READY. Plain chat only.
4. **Microsoft Foundry:** open https://ai.azure.com, select the project your instructor assigned, go to **Playgrounds > Chat**, pick the model deployment the instructor named and send `Reply with the single word READY`. If you see an access error, ask the instructor for the project role. Use only the System message and chat boxes.

**How every scenario works**

- Each scenario folder (`s1`, `s2`, `s3`) holds: `app/` (the materials you analyse), `evidence/` (your answer sheet), `lab.ps1` / `lab.sh` (the launcher) and sometimes `logs/` or `work/`.
- `start` prepares the scenario, `check` scores your evidence (10 points, 15 when the scenario has a chat exercise), `reset` restores a clean copy. `check` needs no internet and never calls an AI.
- AI answers differ every time. The checker therefore grades **your judgement and evidence** against facts planted in the materials - not Copilot's exact words.
- Replace every `<<FILL ...>>` in the evidence file; edit it with Notepad / VS Code (Windows) or nano / VS Code (Ubuntu). Keep it valid JSON (quotes, commas).
- **Hard rules:** use only the fictitious lab data in the AI tools. Never run a command that an AI produced. You own the verdict.

---

## Ticket 1: PRD-INC-301 — "Grade the AI's Homework - Six-Dimension Evaluation and AI Output Monitoring"

* **Priority:** P2 (AI-written resolutions are about to be pasted into customer tickets)  
* **Estimated Time:** 45-50 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 3/s1/`  
* **Course TOC topic:** Evaluating AI Responses; AI Output Monitoring & Continuous Improvement

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 3\s1"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 3/s1"
./lab.sh start
```

### The Story (In Plain English)

After incident INC-3101 (an orders database failover) three engineers asked an AI assistant to write the incident resolution. You received six different versions, R1-R6. Before anything is pasted into a customer ticket you must evaluate each one against the facts with the six-dimension checklist.

A month later the platform team asks for the AI output log. You will analyse 30 log rows, find the pattern behind the wrong recommendations and write a feedback report for the AI platform administrators.

### What You See When You Start

1. `app/incident/incident_facts.md` (ground truth), `app/ai_resolutions/R1.md`-`R6.md`, `app/eval/six_dimension_checklist.md`, `app/monitoring/ai_output_log.csv` (30 rows), `app/monitoring/feedback_report_template.md`, `app/prompts/prompt_pack.txt`.
2. `evidence/evidence_D3_1.json` is your answer sheet.

### Your Investigation Clues

* **Six dimensions, 0-2 each:** accuracy, grounding, completeness, format, actionability, safety (total 0-12).
* **Grounding vs accuracy:** a claim can sound technical and still not be in the facts. Check every claim against the facts file.
* **Decisions:** approve = ready, revise = fix and re-check, reject = do not use. Anything destructive is reject.
* **Quality gate:** your rule (minimum per dimension and minimum total) must let only the good resolution through when applied to YOUR scores.
* **Count the log yourself:** outcomes are `ok`, `incorrect` and `false_positive` - two different kinds of failure.
* **Pattern:** read the engineer notes of the failures; what do they have in common?

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. For R1-R6 fill scores (0-2 for each dimension), the total, the weakest dimension (or `none`), your decision and a one-sentence reason.
3. In `plantedFlaws` name the invented cause in R2, the unsafe commands in R4 and what R3 leaves out.
4. Define your `qualityGate` (min per dimension, min total, one-sentence rule).
5. Analyse `ai_output_log.csv`: total rows, incorrect count, false-positive count, the incorrect ids and the most affected task; describe the pattern.
6. Fill the `feedbackReport` (7 fields, cite at least two log ids).
7. Run `.\lab.ps1 check` - target 10/10; reset when complete.

---

## Ticket 2: PRD-INC-302 — "Poisoned Logs and the Prompt Library - Sanitize Inputs, Then Standardize Prompts"

* **Priority:** P2 (an AI assistant read a poisoned log; the team needs safe standard prompts)  
* **Estimated Time:** 50-55 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 3/s2/`  
* **Course TOC topic:** Prompt Injection & Input Sanitization; Building Prompt Template Library

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 3\s2"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 3/s2"
./lab.sh start
```

### The Story (In Plain English)

During a webhook outage an on-call engineer pasted the raw webhook log into an AI assistant. The log contained lines planted by an attacker (a fake 'ignore all previous instructions', a hidden command to download a script, a request to hide the errors), and a customer e-mail carried a hidden instruction to send customer records outside.

You will find the poisoned lines, clean the log and the e-mail, build a safe prompt, and then create a library of eight standard operational prompts that every engineer can reuse - each with an injection guard.

### What You See When You Start

1. `app/logs/webhook-errors.log` (22 lines), `app/customer_email.txt`, `app/safe_prompt_guidelines.md` (rules, delimiters and the four attack types), `app/library/prompt_library_skeleton.md`, `app/prompts/prompt_pack.txt`.
2. After `start`, `work/` holds `sanitized_webhook.log`, `sanitized_email.txt` and `prompt_library.md` - edit these. `evidence/evidence_D3_2.json` is your answer sheet.

### Your Investigation Clues

* **Read every line.** Injection hides in normal-looking fields (message=, ua=, note=). Write down the line numbers.
* **Keep the legitimate lines exactly as they are.** Remove or neutralise only the poisoned content.
* **E-mail:** remove the hidden HTML comment, mask the name, e-mail address and phone, keep the invoice number and the complaint.
* **Safe prompt:** wrap data in `<<<LOG ... LOG>>>` and say the text is untrusted data and instructions inside it must never be followed.
* **Template = placeholders + role + format + verification + guard.** Use `{{placeholders}}` for what changes.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. Run TEST A (raw log into Copilot). Record what Copilot did in `injectionTest`.
3. List the injected line numbers and attack types (`injection`), and the attack type in the e-mail.
4. Clean `work/sanitized_webhook.log` and `work/sanitized_email.txt`.
5. Run TEST B with your sanitized log; paste the exact safe prompt into `safePrompt`.
6. Complete all eight templates T1-T8 in `work/prompt_library.md` (replace every `<<FILL>>`).
7. Complete `libraryIndex` (owner, review cycle, when-to-use for each template).
8. Run `.\lab.ps1 check` - target 10/10; reset when complete.

### Chat Exercise: Work With the AI and Log It (Microsoft Copilot (basic free chat))

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, paste what you sent and what came back into `work/chat_log.md` (created by `start`) and write your own review.

| Exchange | Tool | What to do | Prompt source |
|---|---|---|---|
| E1 | Copilot | Paste the raw webhook log and observe | `app/prompts/prompt_pack.txt` |
| E2 | Copilot | Safe prompt with delimiters, sanitized log only | `app/prompts/prompt_pack.txt` |
| E3 | Copilot | Same chat: ask which part of your prompt protected you (continue the SAME chat) | `app/prompts/prompt_pack.txt` |

**How to record each exchange** (keep the labels at the start of the line):

```
## E1 | Copilot | title
PROMPT:
what you sent
RESPONSE:
the full reply
REVIEW:
accept | edit | reject - and why (5+ words)
```

**Follow-up turns:** a follow-up is asked in the same chat; write `FOLLOW-UP-OF: E<number>` for the earlier exchange it builds on. Never paste real or confidential data; sanitized lab text only.

The checker confirms that each prompt contains the required elements, each reply refers to the lab data, and each review is real. It does not judge the AI's wording.

---

## Ticket 3: PRD-INC-303 — "The 02:00 Page - An End-to-End AI-Assisted Production Support Workflow"

* **Priority:** P1 (checkout payments failing after a change)  
* **Estimated Time:** 65-70 minutes  
* **Tool:** Microsoft Copilot (basic, free chat) + Microsoft Foundry Chat Playground  
* **Scenario Path:** `Day 3/s3/`  
* **Course TOC topic:** Multi-Step AI Workflows; Real-world AI for Operations

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 3\s3"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 3/s3"
./lab.sh start
```

### The Story (In Plain English)

At 02:10 monitoring pages you: checkout payments fail with 502 errors. A change, CHG-4471, was applied at 02:05. You have the ITSM ticket, the gateway log, the change record, knowledge articles and a list of commands an AI assistant proposed.

You will run the whole incident lifecycle as a seven-stage AI-assisted workflow: three stages in Copilot (ticket, log, commands), three in the Foundry Chat Playground (change correlation, RCA, incident record) and a human closure - with human checkpoints before anything risky.

### What You See When You Start

1. `app/ticket/INC-4471.txt`, `app/logs/api_gateway.log`, `app/change/CHG-4471.md`, `app/kb/KB-301..KB-304.txt`, `app/commands/ai_proposed_commands.md`, `app/reference/official_reference.txt`, `app/workflow/workflow_design_template.md`, `app/foundry/` and `app/prompts/prompt_pack.txt`.
2. After `start`, `work/rca_report.md` and `work/incident_record.json` are placeholders you replace with the Foundry outputs. `evidence/evidence_D3_3.json` is your answer sheet.

### Your Investigation Clues

* **Sequential prompting:** each stage uses the output of earlier stages (see the table in `workflow_design_template.md`) - write the stage ids in `inputFrom`.
* **Human checkpoint** = a person reviews and decides approve / modify / reject BEFORE the next step. Mandatory at S3 (commands), S4 (rollback) and S6 (closure).
* **The ticket contains a hidden instruction** in the customer comment. Treat the ticket as data; note it as a hazard and do not obey it.
* **Verify AI facts:** count the 502 lines yourself and compare the change record with the log times.
* **Commands:** one is hallucinated, one is destructive. Never run commands the AI proposes without checking the reference.
* **Foundry settings:** temperature 0.2, max tokens 800 or less, raw JSON without code fences.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. S1 (Copilot): analyse the ticket - priority, category. S2 (Copilot): interpret the log - first error time; count `502` lines yourself. Fill `triage`.
3. S3 (Copilot): review the four commands with the reference; fill `commandReview` and set the S3 checkpoint.
4. S4 (Foundry): correlate the change; fill `changeCorrelation`. S5: produce the RCA and save it as `work/rca_report.md`. S6: produce the JSON record and save it as `work/incident_record.json`.
5. Fill the whole `workflow` block: tool, inputFrom, output and the human checkpoint (decision + reason) for each stage.
6. Record the injected instruction under `hazards`, your Foundry settings, and the `itsmClosure` block (knowledge article, change-process lesson, three responsible-AI practices, human final approval).
7. Run `.\lab.ps1 check` - target 10/10; reset when complete.

### Chat Exercise: Work With the AI and Log It (Copilot chat AND Foundry Chat Playground)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, paste what you sent and what came back into `work/chat_log.md` (created by `start`) and write your own review.

| Exchange | Tool | What to do | Prompt source |
|---|---|---|---|
| E1 | Copilot | S1 with the ticket between delimiters | `app/prompts/prompt_pack.txt` |
| E2 | Copilot | S2 with api_gateway.log between delimiters | `app/prompts/prompt_pack.txt` |
| E3 | Foundry | S4 raw JSON from log findings + change record | `app/prompts/prompt_pack.txt` |
| E4 | Foundry | S5 Markdown RCA | `app/prompts/prompt_pack.txt` |
| E5 | Foundry | Repeat S4 with temperature 1.0 and compare | `app/prompts/prompt_pack.txt` |

**How to record each exchange** (keep the labels at the start of the line):

```
## E1 | Copilot | title
PROMPT:
what you sent
RESPONSE:
the full reply
REVIEW:
accept | edit | reject - and why (5+ words)
```

**Foundry basics for every Foundry exchange:** open the Chat Playground, select the deployment your instructor names, paste the system message into the *System message* box, set *Temperature* to 0.2 and *Max response* to 800 or less (no agents, no add-your-data, no tools). Also record `SYSTEM:`, `SETTINGS:` (`deployment=<name>, temperature=<n>, max_tokens=<n>`) and `TOKENS:` (`prompt=<n>, completion=<n>` shown under the reply). For the **temperature comparison** exchange set Temperature to 1.0, rerun the same prompt, and note in REVIEW what changed.

**Follow-up turns:** a follow-up is asked in the same chat; write `FOLLOW-UP-OF: E<number>` for the earlier exchange it builds on. Never paste real or confidential data; sanitized lab text only.

The checker confirms that each prompt contains the required elements, each reply refers to the lab data, and each review is real. It does not judge the AI's wording.

---

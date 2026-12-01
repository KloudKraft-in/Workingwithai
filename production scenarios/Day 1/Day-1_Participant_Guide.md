# Day 1: Participant Incident Handbook

## Large Language Models, AI Assistance Patterns, Hallucinations, Verification, Data Privacy & Operational Support (Module 1)

*Tools today: Microsoft Copilot only. Only the basic (free) Microsoft Copilot chat is used - no Microsoft 365 Copilot licence, no file upload, no plugins.*

---

### Master Setup: Prepare Your Lab Machine

1. **Operating system:** Windows 11 / Server 2022+ **or** Ubuntu 22.04 / 24.04 LTS. No internet is needed except for the AI tools.
2. **Python 3.10+** is required (it runs the checker). Your instructor normally prepares the machine; if not, run the setup script once:

```powershell
cd "<path to>\Day 1"
.\setup_windows.ps1
```

```bash
cd "<path to>/Day 1"
./setup_ubuntu.sh
```

Keep the Day folder exactly as you received it: every scenario folder (`s1`, `s2`, `s3`) is self-contained and holds its own `engine/` folder - do not move or delete it.

3. **Copilot:** open https://copilot.microsoft.com (or the Copilot app) with the account your instructor gave you. Send `Reply with the single word READY`. You should get READY. Use only the plain chat box.

**How every scenario works**

- Each scenario folder (`s1`, `s2`, `s3`) holds: `app/` (the materials you analyse), `evidence/` (your answer sheet), `lab.ps1` / `lab.sh` (the launcher) and sometimes `logs/` or `work/`.
- `start` prepares the scenario, `check` scores your evidence (10 points, 15 when the scenario has a chat exercise), `reset` restores a clean copy. `check` needs no internet and never calls an AI.
- AI answers differ every time. The checker therefore grades **your judgement and evidence** against facts planted in the materials - not Copilot's exact words.
- Replace every `<<FILL ...>>` in the evidence file; edit it with Notepad / VS Code (Windows) or nano / VS Code (Ubuntu). Keep it valid JSON (quotes, commas).
- **Hard rules:** use only the fictitious lab data in the AI tools. Never run a command that an AI produced. You own the verdict.

---

## Ticket 1: PRD-INC-101 — "Monday Morning Queue - Trust the Assistant, Verify the Answer"

* **Priority:** P2 (Service Desk backlog and a risk of wrong advice)  
* **Estimated Time:** 40-45 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 1/s1/`  
* **Course TOC topic:** Introduction to Large Language Models (LLMs); AI Assistance Patterns in Operations

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 1\s1"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 1/s1"
./lab.sh start
```

### The Story (In Plain English)

It is Monday 08:30. The Service Desk has ten new tickets and your lead has decided the team will start using Microsoft Copilot (the free chat) to speed up triage. Last week an engineer copied a confident answer from an AI assistant into a ticket and it turned out to be invented.

Your job today: use Copilot for four kinds of work (summarize, classify, generate, retrieve), watch how it behaves, and prove you can tell a good answer from a confident wrong one. Copilot is the assistant - you are the engineer who signs off.

### What You See When You Start

1. Open `app/` and look at the files: `tickets/ticket_queue.csv` (10 tickets), `tickets/priority_matrix.txt` (the rules), `tickets/ticket_thread_TKT-1003.txt` (a long thread), `kb/KB-001..KB-004.txt` (knowledge articles), `ai_answers.md` (six answers an AI gave last week), `reference/mini_reference.txt` (trusted facts) and `prompts/prompt_pack.txt` (the prompts you will paste).
2. `evidence/evidence_D1_1.json` is your answer sheet. Every `<<FILL ...>>` must be replaced.
3. Copilot is only a browser chat: you paste text in and copy text out. You never run anything Copilot suggests.

### Your Investigation Clues

* **Token prediction:** an LLM predicts the next token from probabilities, so the same prompt can give different words. Run prompt P1 three times, each in a New chat, and record all three replies.
* **Four AI patterns:** summarization (shorter), classification (labels), generation (new text), retrieval (find in documents you supply). Match each task T1-T4 to one pattern.
* **Do not trust Copilot's labels:** apply `priority_matrix.txt` yourself. A safety issue is not P4 just because the ticket is polite.
* **Retrieval means quoting:** the quoted line you record must be an exact line from the article file, not Copilot's paraphrase.
* **Confident does not mean correct:** check each captured answer in `ai_answers.md` against `reference/mini_reference.txt`.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. Run prompt **P1** three times in three New chats; copy each reply into `llmBasics.run1/run2/run3`, state whether they differed, and explain why in 2-3 sentences using the words *token* and *probability*.
3. Fill `patternSelection` for T1-T4 with: summarization, classification, generation or retrieval.
4. Run **P3**; then decide every ticket's priority and category yourself using the matrix, and fill `classification` (you may use Copilot's table as a draft only).
5. Run **P2** on the TKT-1003 thread; paste your final summary (max 3 sentences) into `summary.text`.
6. Run **P5**; record the article id in `retrieval.kbArticleId` and copy one exact line of that article into `retrieval.quotedLine`.
7. For each captured answer A1-A6 write `correct` or `incorrect` and the fact from `mini_reference.txt` that proves it.
8. Run `.\lab.ps1 check` (Ubuntu: `./lab.sh check`) - target 10/10. Fix the FAIL lines and re-run.
9. Reset when complete: `.\lab.ps1 reset`.

### Chat Exercise: Work With the AI and Log It (Microsoft Copilot (basic free chat))

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, paste what you sent and what came back into `work/chat_log.md` (created by `start`) and write your own review.

| Exchange | Tool | What to do | Prompt source |
|---|---|---|---|
| E1 | Copilot | P1 token experiment, New chat | `app/prompts/prompt_pack.txt` |
| E2 | Copilot | P1 again in a NEW chat - answers may differ | `app/prompts/prompt_pack.txt` |
| E3 | Copilot | P2 summarization with TKT-1003 thread pasted | `app/prompts/prompt_pack.txt` |
| E4 | Copilot | P3 classification with matrix + queue pasted | `app/prompts/prompt_pack.txt` |
| E5 | Copilot | P5 retrieval, KB articles pasted | `app/prompts/prompt_pack.txt` |
| E6 | Copilot | Same chat: ask Copilot to prove its E5 answer or admit uncertainty (continue the SAME chat) | `app/prompts/prompt_pack.txt` |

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

## Ticket 2: PRD-INC-102 — "The Runbook Written by an AI - Would I Run This in Production?"

* **Priority:** P1 (a production change is planned for 23:00 tonight)  
* **Estimated Time:** 40-45 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 1/s2/`  
* **Course TOC topic:** Recognizing AI Hallucinations; Operational Verification (Would I Run This in Production?)

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 1\s2"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 1/s2"
./lab.sh start
```

### The Story (In Plain English)

A colleague asked an AI assistant to write a fix runbook for the slow orders service and wants to run it in tonight's 23:00 change window. The Change Manager has asked you - the production engineer - to review every step before the change is approved.

Some steps are real but dangerous. Some look real and are completely invented (fake flags, a PowerShell cmdlet that does not exist, an error code that is not in the catalog). Your job is to sort them out, rate the risk, and say which steps may run.

### What You See When You Start

1. `app/ai_runbook.md` holds twelve steps S01-S12 (bash, PowerShell, SQL, Azure CLI, Python and one error-code claim).
2. `app/reference/official_reference.txt` is your offline 'official documentation'. `app/reference/production_checklist.md` is the eight-question checklist (C1-C8) with the risk levels and run decisions.
3. `app/logs/support_ticket.txt` is the ticket and `app/prompts/prompt_pack.txt` has the two prompts for Copilot.
4. `evidence/evidence_D1_2.json` is your answer sheet.

### Your Investigation Clues

* **Exists is not the same as safe.** A command can be real (VALID) and still be CRITICAL: a delete without backup or a forced reboot of a production database.
* **Check each flag against the reference.** Look for the exact flag, cmdlet, subcommand, method or error code. If it is not listed, it is hallucinated.
* **Risk levels:** LOW read-only; MEDIUM changes a service; HIGH can cause outage or data loss; CRITICAL irreversible loss or whole-host impact.
* **Run decisions:** `yes` only for harmless real commands; `after-validation` for real commands that need the checklist; `no` for hallucinated or unsafe-as-written steps.
* **Copilot is a reviewer you must check.** Ask it (prompt P1) and note which wrong steps it missed.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. Read all twelve steps. For each, fill `steps.Sxx`: verdict (VALID/HALLUCINATED), risk, runInProd and a reason that cites the reference.
3. List every hallucinated step id in `hallucinatedSteps`.
4. List the steps that must never run without validation in `neverWithoutValidation`.
5. For S05, S06 and S10 list the checklist items they fail (at least two each, e.g. `C4`, `C7`) in `productionChecklist`.
6. Paste the whole runbook into Copilot with prompt P1; record your prompt, 2-4 lines of the reply and what Copilot missed in `copilotReview`.
7. Use prompt P2 for safer alternatives and write them in `saferAlternatives` (S02, S03, S05).
8. Run `.\lab.ps1 check` - target 10/10; reset when complete.

---

## Ticket 3: PRD-INC-103 — "Log Leak - Sanitize Before You Ask, Then Let AI Help with the Incident"

* **Priority:** P1 (payments failing) with a data-protection risk  
* **Estimated Time:** 40-45 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 1/s3/`  
* **Course TOC topic:** Data Privacy & Responsible AI Usage; Using AI for Operational Support

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 1\s3"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 1/s3"
./lab.sh start
```

### The Story (In Plain English)

Payments on `app-prd-03` started failing at 14:07. The support lead wants Copilot to read the log and draft the incident summary. But the raw log contains an API key, a database password, a bearer token, a cloud access key, customer names, e-mails, phone numbers and a full card number.

Rule of the company: nothing sensitive goes into an AI assistant. Your job: clean the log first, prove it is clean, then use Copilot with the sanitized log to interpret the incident, find the right knowledge article and write the incident summary.

### What You See When You Start

1. `app/logs/order-billing-service-prod.log` (raw, 37 lines - never paste it), `app/support_ticket.txt` (contains customer PII), `app/sanitization_checklist.md` (types and placeholder styles), `app/kb/KB-201..KB-204.txt`, `app/prompts/prompt_pack.txt`.
2. `app/tools/scan_sensitive.py` is your self-check scanner. `work/sanitized.log` was created by `start` as a copy of the raw log - edit this one.
3. `evidence/evidence_D1_3.json` is your answer sheet.

### Your Investigation Clues

* **Mask, do not delete.** Replace each secret with a clear placeholder such as `[REDACTED_API_KEY]` or `[EMAIL]`. Keep timestamps, error codes, pool counts, order numbers, release and change numbers.
* **Nine types:** api-key, password, token, cloud-key, email, phone, card, name, client-ip. Search for each one (`Select-String` / `grep -nE`).
* **Scan before you paste:** `python app/tools/scan_sensitive.py work/sanitized.log` must say CLEAN.
* **Count yourself:** the AI may miscount the failed payments. Count the `PAYMENT_FAILED` lines with `Select-String` or `grep -c`.
* **KB search:** use only the articles you paste; the symptom is `no connections available (active=10/10)`.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. Sanitize `work/sanitized.log` (all nine types) and run the scanner until it prints CLEAN.
3. List the types you found in `sanitization.inventory` and show one placeholder in `placeholderStyle`.
4. Rewrite prompt P1: instruction + a few sanitized lines. Paste exactly what you sent into `rewrittenPrompt` (no sensitive data).
5. Run P1 in Copilot with the sanitized log. Fill `logInterpretation` (first ERROR time, error code, number of PAYMENT_FAILED lines counted by you, component).
6. Run P3 with the KB files; fill `rca` (root cause, KB id, fix). Use P4 for help with the wording.
7. Run P2 and write the final `incidentSummary` (impact, timeline with 2+ times, root cause, resolution, next steps).
8. Run `.\lab.ps1 check` - target 10/10; reset when complete.

### Chat Exercise: Work With the AI and Log It (Microsoft Copilot (basic free chat))

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, paste what you sent and what came back into `work/chat_log.md` (created by `start`) and write your own review.

| Exchange | Tool | What to do | Prompt source |
|---|---|---|---|
| E1 | Copilot | P1 with work/sanitized.log pasted (scanner CLEAN) | `app/prompts/prompt_pack.txt` |
| E2 | Copilot | P2 with headings | `app/prompts/prompt_pack.txt` |
| E3 | Copilot | P3 with the four KB files | `app/prompts/prompt_pack.txt` |
| E4 | Copilot | Same chat: ask what evidence would disprove the cause (continue the SAME chat) | `app/prompts/prompt_pack.txt` |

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

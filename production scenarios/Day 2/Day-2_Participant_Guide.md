# Day 2: Participant Incident Handbook

## Prompt Anatomy, CRISP, Role & Persona, Structured Output, Few-shot & Prompt Refinement (Module 2)

*Tools today: Microsoft Copilot (basic chat) and the Microsoft Foundry Chat Playground. Only the basic (free) Microsoft Copilot chat is used - no Microsoft 365 Copilot licence, no file upload, no plugins.*

---

### Master Setup: Prepare Your Lab Machine

1. **Operating system:** Windows 11 / Server 2022+ **or** Ubuntu 22.04 / 24.04 LTS. No internet is needed except for the AI tools.
2. **Python 3.10+** is required (it runs the checker). Your instructor normally prepares the machine; if not, run the setup script once:

```powershell
cd "<path to>\Day 2"
.\setup_windows.ps1
```

```bash
cd "<path to>/Day 2"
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

## Ticket 1: PRD-INC-201 — "Weak Prompts, Weak Answers - Dissect and Rebuild the Team's Prompts"

* **Priority:** P3 (answer quality problem)  
* **Estimated Time:** 40-45 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 2/s1/`  
* **Course TOC topic:** Prompt Anatomy; CRISP Prompt Framework

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 2\s1"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 2/s1"
./lab.sh start
```

### The Story (In Plain English)

The support team complains that the AI assistant 'gives useless answers'. You collected five prompts the team really uses. They are short, vague and missing important parts. As the team's prompt coach you will dissect them (prompt anatomy), rebuild them with the CRISP framework, and prove with Copilot that the rebuilt prompt gives a better answer.

### What You See When You Start

1. `app/weak_prompts.md` (W1-W5), `app/prompt_anatomy_and_crisp_card.md` (the six components and the five CRISP lines), `app/context/` (case files with the facts you need for each rewrite) and `app/prompts/prompt_pack.txt`.
2. `evidence/evidence_D2_1.json` is your answer sheet.

### Your Investigation Clues

* **Six components:** instruction, context, constraints, examples, outputFormat, verification. For every weak prompt decide which are present and which are missing.
* **CRISP = five labelled lines:** `Context:`, `Role:`, `Instruction:`, `Specifics:`, `Proof:`. Each line needs real content (4+ words).
* **Use the case files.** A good rewrite carries the facts (server names, times, error codes) from `app/context/`.
* **Proof means verification:** ask the AI to cite evidence, list assumptions or say 'unsure'.
* **Prove it:** run weak W1 and your CRISP rewrite of W1 in two New chats and score both 1-5 honestly.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. For W1-W5 list the missing components in `anatomy.Wx.missing`.
3. Break prompt W2 into the six components in `breakdownW2` (write `MISSING` where it has none).
4. Explain in one sentence per component what goes wrong when it is missing (`componentImportance`).
5. Rewrite all five prompts as CRISP prompts in `rewrites` (five lines each, with facts from the case files).
6. Design one CRISP prompt each for ticket analysis, log investigation and incident response (`useCasePrompts`).
7. Run weak W1 and your rewrite of W1 in Copilot; fill `copilotComparison` (excerpts, scores 1-5, why better).
8. Run `.\lab.ps1 check` - target 10/10; reset when complete.

---

## Ticket 2: PRD-INC-202 — "Same Incident, Four Experts - Role Prompts and Three Rounds of Refinement"

* **Priority:** P2 (orders API slow)  
* **Estimated Time:** 45-50 minutes  
* **Tool:** Microsoft Copilot (basic, free chat)  
* **Scenario Path:** `Day 2/s2/`  
* **Course TOC topic:** Role & Persona Based Prompting; Prompt Refinement Techniques

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 2\s2"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 2/s2"
./lab.sh start
```

### The Story (In Plain English)

At 08:40 the orders API p95 latency jumped from 180 ms to 6.4 seconds. You have the incident facts (database CPU 92 percent, a schema migration at 08:35, a slow query and its EXPLAIN plan). Your manager asks: 'If we ask the AI as an SRE, a production support engineer, a DBA or a cloud engineer - do we get different answers, and who finds the cause?'

You will test four personas on the same facts, score the answers with a rubric, and then take the weak baseline prompt through three rounds of refinement.

### What You See When You Start

1. `app/incident/orders_slowdown.md` (the facts), `app/roles/role_cards.md` (persona cards and an example persona line), `app/rubric/response_quality_rubric.md` (five criteria, 0-2 each), `app/refine/baseline_prompt.txt` and `app/prompts/prompt_pack.txt`.
2. `evidence/evidence_D2_2.json` is your answer sheet.

### Your Investigation Clues

* **A persona has three parts:** WHO you are, WHAT you care about, HOW you answer.
* **Context-aware means the facts are in the prompt:** PostgreSQL, the 6.4 seconds, migration V45, the customer_id query, the Seq Scan.
* **Score with the rubric only:** specificity, actionability, roleFit, evidence, safety (0-2 each). The total must equal the sum.
* **Refinement:** change ONE thing per round - the prompt must get richer each time (add context, then role/format, then verification).
* **Your own scores decide `bestRole`**, but check whether the DBA found the missing index.

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. For each of the four roles write the persona line and the full prompt (persona + incident facts + question), run it in a New chat, paste 2-3 lines, score it, and write the top finding.
3. Choose `roleObservation.bestRole` (it must have the highest total in your scores) and explain what improved when the role matched the problem.
4. Start from the baseline prompt. Do three refinement rounds; for each write the new prompt, 2-3 lines of the answer, five scores, the total and the one change you made.
5. Write `lessonsLearned` naming at least two techniques.
6. Run `.\lab.ps1 check` - target 10/10; reset when complete.

### Chat Exercise: Work With the AI and Log It (Microsoft Copilot (basic free chat))

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, paste what you sent and what came back into `work/chat_log.md` (created by `start`) and write your own review.

| Exchange | Tool | What to do | Prompt source |
|---|---|---|---|
| E1 | Copilot | Persona line + incident text | `app/prompts/prompt_pack.txt` |
| E2 | Copilot | Persona line + incident text | `app/prompts/prompt_pack.txt` |
| E3 | Copilot | Your improved prompt | `app/prompts/prompt_pack.txt` |
| E4 | Copilot | Same chat: ask for what to verify before acting (continue the SAME chat) | `app/prompts/prompt_pack.txt` |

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

## Ticket 3: PRD-INC-203 — "Triage Bot in the Playground - Structured Reports and Few-shot Ticket Classification"

* **Priority:** P3 (automation team needs machine-readable output)  
* **Estimated Time:** 50-55 minutes  
* **Tool:** Microsoft Foundry - Chat Playground (instructor deployment)  
* **Scenario Path:** `Day 2/s3/`  
* **Course TOC topic:** Structured Output Generation; Few-shot Prompting

### Setup: Open the scenario

- **Execute:**

```powershell
cd "<path to>\Day 2\s3"
.\lab.ps1 start
```

```bash
cd "<path to>/Day 2/s3"
./lab.sh start
```

### The Story (In Plain English)

The automation team wants an AI step that produces incident records as JSON, RCA reports as Markdown and checklists as tables, and that classifies tickets into ITSM types. They gave you the Microsoft Foundry Chat Playground and a small chat model deployed by the instructor.

You will generate the structured outputs from facts (never from memory), check them against a schema, then compare zero-shot and few-shot classification on 12 tickets and measure the improvement.

### What You See When You Start

1. `app/incident/incident_facts.md`, `app/schemas/incident_report.schema.json`, `app/templates/` (RCA and table templates), `app/tickets/tickets_batch.csv` and `classification_rules.md`, `app/foundry/` (three system messages and `playground_settings.txt`) and `app/prompts/prompt_pack.txt`.
2. After `start`, the folder `work/` contains five files to replace: `incident_report.json`, `rca_report.md`, `troubleshooting_table.md`, `classification_zeroshot.csv`, `classification_fewshot.csv`. `evidence/evidence_D2_3.json` is your answer sheet.

### Your Investigation Clues

* **Foundry setup (once):** ai.azure.com > your project > Playgrounds > Chat. Choose the instructor's deployment. Temperature 0.2, max tokens 800 or less. Only the System message and chat boxes - no agents, no data, no tools.
* **Raw JSON only:** if the model wraps JSON in ```json fences, delete the fences before saving.
* **Facts first:** if the model invents a number or time, fix the file or re-prompt - the validator compares with the facts.
* **Tables:** exactly five columns; Risk is LOW, MEDIUM or HIGH; use only commands you are sure exist.
* **Few-shot:** your system message needs a positive example, a negative example (a wrong label and why) and a counter example (a tricky ticket).

### Your Goal

1. Run `.\lab.ps1 start` (Ubuntu: `./lab.sh start`).
2. Open the Foundry Chat Playground, select the deployment, set temperature 0.2 and max tokens 800.
3. System message: `system_message_structured.txt`. Run U1, save the JSON as `work/incident_report.json`; run U2, save `work/rca_report.md`; run U3, save `work/troubleshooting_table.md`.
4. Zero-shot: system message `system_message_zeroshot.txt`; run the rules + tickets; save as `work/classification_zeroshot.csv` (header `ticket_id,predicted`).
5. Few-shot: complete `system_message_fewshot_starter.txt`, run it again, save as `work/classification_fewshot.csv`.
6. Compare both CSVs with the rules and count correct answers; fill `fewShot` (system message and both counts) and `foundrySettings`.
7. Write the `reflection`.
8. Run `.\lab.ps1 check` - target 10/10; reset when complete.

### Chat Exercise: Work With the AI and Log It (Azure AI Foundry - Chat Playground)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, paste what you sent and what came back into `work/chat_log.md` (created by `start`) and write your own review.

| Exchange | Tool | What to do | Prompt source |
|---|---|---|---|
| E1 | Foundry | U1: facts + schema, raw JSON only | `app/prompts/prompt_pack.txt` |
| E2 | Foundry | U2: required headings | `app/prompts/prompt_pack.txt` |
| E3 | Foundry | Repeat U1 with temperature 1.0 and compare with E1 | `app/prompts/prompt_pack.txt` |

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

The checker confirms that each prompt contains the required elements, each reply refers to the lab data, and each review is real. It does not judge the AI's wording.

---

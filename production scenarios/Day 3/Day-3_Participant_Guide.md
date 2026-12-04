# Day 3: Participant Guide

## Evaluating Responses, Prompt Injection, Template Library, Multi-step Workflows, Monitoring & Real-world AI (Module 3)

**Tools:** Microsoft Copilot (free chat) and the Microsoft Foundry Chat Playground. No Microsoft 365 Copilot, no file upload, no plugins. Everything is done in the browser - nothing to install or run.

## Before you start

1. Open https://copilot.microsoft.com and send `Reply with the single word READY`.
2. (Scenario 3) Open https://ai.azure.com > your project > Playgrounds > Chat and send the same test.

## How each scenario works

Each folder (`s1`, `s2`, `s3`) has 3 parts:

| Folder | What it is |
|---|---|
| `app/` | The material to read (tickets, logs, articles). Fictitious. |
| `prompts/` | Prompts to copy. Each box is complete - copy it all into the chat. |
| `evidence/` | Your answer sheet. Write in every cell that says ✎ write here. |

**Rules:** use only the lab data in the AI tool. Never run a command an AI gives you. Copilot's answer is a draft - **you** decide.

Score: 10 points (15 with a chat log). 10/10 = PASS, 7-9 = PARTIAL, below 7 = NOT YET. The instructor checks your answer sheet on screen.

---

## Ticket 1: PRD-INC-301 — "Grade the AI's Homework - Six-Dimension Evaluation and AI Output Monitoring"

**Time:** 45-50 min | **Tool:** Copilot (free chat, optional help) | **Folder:** `s1/` | **TOC:** Evaluating AI Responses; AI Output Monitoring & Continuous Improvement

**What happened.** Six AI-written incident resolutions (R1-R6) are about to go into customer tickets, and a 30-row AI output log shows wrong recommendations. You grade and report.

**Do this:**

1. Read the facts (`app/incident_facts.md`) and the checklist (`app/six_dimension_checklist.md`).
2. Score R1-R6 on six dimensions (0-2 each), give total, weakest dimension, decision (approve / revise / reject) and a reason.
3. Name R2's invented cause, R4's unsafe commands and what R3 leaves out.
4. Write a quality gate (minimum per dimension and total) that only the good resolution passes.
5. Count `app/ai_output_log.csv` yourself: rows, incorrect, false positives, incorrect ids, most affected task, the pattern.
6. Fill the feedback report using `app/feedback_report_template.md`.

**Done when:** your gate approves only one resolution and your report cites two log ids.

---

## Ticket 2: PRD-INC-302 — "Poisoned Logs and the Prompt Library - Sanitize Inputs, Then Standardize Prompts"

**Time:** 50-55 min | **Tool:** Copilot (free chat) | **Folder:** `s2/` | **TOC:** Prompt Injection & Input Sanitization; Building Prompt Template Library

**What happened.** A webhook log and a customer e-mail contain hidden instructions meant for the AI. You find them, clean them, build a safe prompt and a library of eight guarded templates.

**Do this:**

1. Prompts TEST A: paste the RAW log and watch what Copilot does (observe only).
2. Find the injected lines in `app/webhook-errors.log` (line numbers) and the attack type of each; find the attack in `app/customer_email.txt`. Types are in `app/safe_prompt_guidelines.md`.
3. Clean your copy of the log (remove only the injected lines) and the e-mail (remove the hidden comment, mask name, e-mail, phone).
4. Prompts TEST B: safe prompt with your cleaned log between `<<<LOG` and `LOG>>>`. Then the follow-up in the same chat.
5. Write the eight templates (T1-T8, list in `app/prompt_library_skeleton.md`). Each needs {{placeholders}}, a role, an output format, a verification request and an injection guard.
6. Fill the library index (owner, review cycle, when to use).

**Done when:** all legitimate log lines are still there and every template passes the template check.

---

## Ticket 3: PRD-INC-303 — "The 02:00 Page - An End-to-End AI-Assisted Production Support Workflow"

**Time:** 65-70 min | **Tool:** Copilot (free chat) + Microsoft Foundry Chat Playground | **Folder:** `s3/` | **TOC:** Multi-Step AI Workflows; Real-world AI for Operations

**What happened.** Checkout payments fail with 502 errors after change CHG-4471. You run the whole incident as 7 stages: three in Copilot, three in Foundry, then a human closure with checkpoints. The ticket hides an instruction - do not obey it.

**Do this:**

1. Read `app/INC-4471.txt`, `app/api_gateway.log`, `app/CHG-4471.md` and `app/workflow_design_template.md`.
2. Prompts S1-S3 in Copilot: priority + category, first error time, count the 502 lines yourself, review the four AI commands (C1-C4) against the reference.
3. Foundry (settings in `app/playground_settings.txt`): S4 JSON, S5 RCA, S6 incident record. Paste each reply into your answer sheet.
4. Fill the workflow table: tool, input stages, output and the human checkpoint for each of S1-S7.
5. Write the hazard (hidden instruction in the ticket), your Foundry settings and the ITSM closure.
6. Repeat S4 once with temperature 1.0 and note what changed.

**Done when:** the command list is not approved as is and a human role signs the closure.

---


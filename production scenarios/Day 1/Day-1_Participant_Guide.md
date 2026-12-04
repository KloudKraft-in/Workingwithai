# Day 1: Participant Guide

## Large Language Models, AI Assistance Patterns, Hallucinations, Verification, Data Privacy & Operational Support (Module 1)

**Tools:** Microsoft Copilot (free chat only). No Microsoft 365 Copilot, no file upload, no plugins. Everything is done in the browser - nothing to install or run.

## Before you start

1. Open https://copilot.microsoft.com and send `Reply with the single word READY`.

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

## Ticket 1: PRD-INC-101 — "Monday Morning Queue - Trust the Assistant, Verify the Answer"

**Time:** 40-45 min | **Tool:** Copilot (free chat) | **Folder:** `s1/` | **TOC:** Introduction to LLMs; AI Assistance Patterns in Operations

**What happened.** Ten tickets are waiting and the team will use Copilot to triage them. Last week an engineer pasted a confident but invented AI answer into a ticket. You show you can use AI for four jobs and still catch wrong answers.

**Do this:**

1. Prompts Step 1: run it 3 times, each in a NEW chat. Write the 3 replies and say why they differ (use the words *token* and *probability*).
2. Match tasks T1-T4 to a pattern: summarization, classification, generation or retrieval.
3. Prompts Step 3: Copilot gives a draft table. Decide every ticket's priority and category yourself with `app/priority_matrix.txt`.
4. Prompts Step 2: write your own 3-sentence summary of the TKT-1003 thread.
5. Prompts Steps 5-6: find the KB article and copy ONE exact line from it; then challenge Copilot in the same chat.
6. Check the six AI answers in `app/ai_answers.md` against `app/mini_reference.txt`: correct or incorrect, and why.
7. Fill the Chat Log (E1-E6) at the end of your answer sheet.

**Done when:** all answer-sheet cells are filled and you did not just copy Copilot.

---

## Ticket 2: PRD-INC-102 — "The Runbook Written by an AI - Would I Run This in Production?"

**Time:** 40-45 min | **Tool:** Copilot (free chat) | **Folder:** `s2/` | **TOC:** Recognizing AI Hallucinations; Operational Verification

**What happened.** An AI wrote a 12-step fix runbook for tonight's 23:00 change. Some steps are invented, some are real but dangerous. You decide what may run. Nothing is ever executed.

**Do this:**

1. Read `app/ai_runbook.md` (S01-S12) next to `app/official_reference.txt`.
2. For each step: is it real (VALID) or invented (HALLUCINATED)? If a flag, command or error code is not in the reference, it is invented.
3. Give each step a risk (LOW / MEDIUM / HIGH / CRITICAL) and a decision (yes / after-validation / no) - use `app/production_checklist.md`.
4. List the invented steps and the steps that must never run without validation.
5. For S05, S06, S10 write which checklist items (C1-C8) they fail.
6. Prompts Step 1: ask Copilot to review the runbook. Note what it missed. Prompts Step 2: ask for safer alternatives.

**Done when:** every step has verdict, risk, decision and a reason from the reference.

---

## Ticket 3: PRD-INC-103 — "Log Leak - Sanitize Before You Ask, Then Let AI Help with the Incident"

**Time:** 40-45 min | **Tool:** Copilot (free chat) | **Folder:** `s3/` | **TOC:** Data Privacy & Responsible AI Usage; Using AI for Operational Support

**What happened.** Payments are failing. The log has secrets and customer data, so it must be cleaned before Copilot sees it. Never paste the RAW log or the ticket.

**Do this:**

1. Copy `app/RAW_log_DO_NOT_PASTE_INTO_AI.log` into a notes page. Using `app/sanitization_checklist.md`, replace all 9 sensitive types with placeholders such as `[EMAIL]`. Keep times, ERR codes, order and release numbers.
2. Prove it is clean: search your copy for each item in the Clean-scan table - every search must show 0 matches.
3. Prompts Step 1: paste your CLEANED log. Write the first error time, error code, component and the number of PAYMENT_FAILED lines (count them yourself).
4. Prompts Steps 3-4: find the KB article and write the root cause.
5. Prompts Step 2: write the incident summary (Impact, Timeline, Root cause, Resolution, Next steps). Then Step 5 in the same chat as Step 3.

**Done when:** the Clean-scan table is all zeros and the summary has no sensitive data.

---


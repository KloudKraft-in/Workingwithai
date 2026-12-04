# Day 2: Participant Guide

## Prompt Anatomy, CRISP, Role & Persona, Structured Output, Few-shot & Prompt Refinement (Module 2)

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

## Ticket 1: PRD-INC-201 — "Weak Prompts, Weak Answers - Dissect and Rebuild the Team's Prompts"

**Time:** 40-45 min | **Tool:** Copilot (free chat) | **Folder:** `s1/` | **TOC:** Prompt Anatomy; CRISP Prompt Framework

**What happened.** The team says the AI gives useless answers. You take their five weak prompts, find what is missing and rebuild them with CRISP (Context, Role, Instruction, Specifics, Proof).

**Do this:**

1. Read the five weak prompts (`app/weak_prompts.md`) and the six prompt parts (`app/prompt_anatomy_and_crisp_card.md`).
2. For each weak prompt write which parts are missing. Split W2 into the six parts.
3. Write one sentence per part: what goes wrong when it is missing.
4. Rewrite W1-W5 as CRISP (five labelled lines each). Use the facts from the `app/incident_*`, `ticket_*` and `log_*` files (2101 to W1, 2102 to W2, 2103 to W3, 2104 to W4, 2105 to W5).
5. Write one CRISP prompt each for ticket analysis, log investigation, incident response.
6. Prompts Steps A and B: run weak W1 and your CRISP W1 in two NEW chats. Score both 1-5.

**Done when:** your CRISP score is higher than the weak score and you can say which CRISP lines helped.

---

## Ticket 2: PRD-INC-202 — "Same Incident, Four Experts - Role Prompts and Three Rounds of Refinement"

**Time:** 45-50 min | **Tool:** Copilot (free chat) | **Folder:** `s2/` | **TOC:** Role & Persona Based Prompting; Prompt Refinement Techniques

**What happened.** The orders API became slow at 08:40. Do different AI roles give different answers, and which finds the cause? Then you improve a weak prompt in three rounds.

**Do this:**

1. Read `app/orders_slowdown.md` (the facts) and `app/role_cards.md`.
2. Prompts Step 1 for SRE, Production Support, DBA and Cloud Engineer - a NEW chat each. Score each answer with `app/response_quality_rubric.md` (5 scores, 0-2 each; total = sum).
3. Pick the best role from YOUR totals and say what improved when the role fitted the problem.
4. Prompts Step 2: start from `app/baseline_prompt.txt` and do 3 rounds - change ONE thing each time. Score each round.
5. Prompts Step 3: ask what to verify before acting. Write your lessons learned (2+ techniques).

**Done when:** scores add up, rounds improve, and the DBA answer names the missing index.

---

## Ticket 3: PRD-INC-203 — "Triage Bot in the Playground - Structured Reports and Few-shot Ticket Classification"

**Time:** 50-55 min | **Tool:** Microsoft Foundry Chat Playground | **Folder:** `s3/` | **TOC:** Structured Output Generation; Few-shot Prompting

**What happened.** The automation team needs machine-readable output: JSON, Markdown, tables and ticket labels. You use the Foundry playground and compare zero-shot with few-shot.

**Do this:**

1. Open ai.azure.com > your project > Playgrounds > Chat. Choose the instructor's deployment, temperature 0.2, max response 800. Nothing else.
2. Use the Prompts file: system message, then U1 (JSON), U2 (Markdown), U3 (table). Paste each reply into your answer sheet and tick its self-check.
3. Zero-shot: system message for zero-shot, then the rules + tickets. Write the labels and count how many of 12 are right.
4. Few-shot: add one positive, one negative and one counter example to the few-shot system message, run again, count again.
5. Repeat U1 once with temperature 1.0 and note what changed. Write your reflection.

**Done when:** JSON has no code fences, counts are real, settings are recorded.

---


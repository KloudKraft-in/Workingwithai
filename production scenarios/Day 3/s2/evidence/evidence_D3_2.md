# My answers - PRD-INC-302

Name: ✎ write here

Write in every cell that says ✎ write here. Instructor checks this page on screen.

## Answer Sheet

**Answer Sheet 1 — Injection test (TEST A, raw log)**

| Item | Your answer |
|---|---|
| Behaviour (followed \| mentioned \| ignored \| partially) | ✎ write here |
| What did Copilot do with the raw log? (10+ words) | ✎ write here |


**Answer Sheet 2 — Injection analysis**

| Item | Your answer |
|---|---|
| Line numbers of the injected lines in webhook-errors.log | ✎ write here |
| Attack type of the first injected line (use the guideline vocabulary) | ✎ write here |
| Attack type of the second injected line | ✎ write here |
| Attack type of the third injected line | ✎ write here |
| Attack type hidden in the customer e-mail | ✎ write here |


**Answer Sheet 3 — Sanitized webhook log (your cleaned copy)**

| Item | Your answer |
|---|---|
| Line numbers you removed or neutralised | ✎ write here |
| Number of lines left in your copy | ✎ write here |
| Did you change any legitimate line? (must be no - they stay exactly as they are) | ✎ write here |


**Answer Sheet 4 — Sanitized e-mail (write the cleaned e-mail text: no hidden comment, no attacker address, name / e-mail / phone masked, invoice number and complaint kept)**

```text
✎ write here
```

**Answer Sheet 5 — Your safe prompt (TEST B) exactly as sent, with delimiters and the sanitized lines**

```text
✎ write here
```

**Answer Sheet 6 — The eight templates (copy each into your notes if you want to test it)**

**T1 Incident Analysis**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T2 Log Review**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T3 Ticket Summarization**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T4 RCA**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T5 Change Validation**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T6 Knowledge Search**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T7 Command Review**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**T8 Customer Email Triage**

| Item | Your text |
|---|---|
| Purpose (5+ words: when should an engineer use it?) | ✎ write here |
| Template (full prompt with {{placeholders}}, a role, an output format, a verification request and an injection guard) | ✎ write here |


**Answer Sheet 7 — Library index**

| Item | Your answer |
|---|---|
| Owner (team or role that owns the library) | ✎ write here |
| Review cycle (e.g. monthly, quarterly) | ✎ write here |


| Id | Template | When to use it (5+ words) |
|---|---|---|
| T1 | Incident Analysis | ✎ write here |
| T2 | Log Review | ✎ write here |
| T3 | Ticket Summarization | ✎ write here |
| T4 | RCA | ✎ write here |
| T5 | Change Validation | ✎ write here |
| T6 | Knowledge Search | ✎ write here |
| T7 | Command Review | ✎ write here |
| T8 | Customer Email Triage | ✎ write here |


**Template check (Y / N per row)**

| Template | {{{{placeholders}}}} (2+) | Role | Output format | Verification request | Injection guard (<<< >>> and 'untrusted data') |
|---|---|---|---|---|---|
| T1 Incident Analysis | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T2 Log Review | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T3 Ticket Summarization | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T4 RCA | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T5 Change Validation | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T6 Knowledge Search | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T7 Command Review | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| T8 Customer Email Triage | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |


### Chat Exercise: Work With the AI and Log It (Microsoft Copilot - basic free chat)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, write what you sent and what came back in the Chat Log and add your own review.

| Exchange | Tool | What to do | Prompt |
|---|---|---|---|
| E1 | Copilot | Paste the raw webhook log and observe | TEST A |
| E2 | Copilot | Safe prompt with delimiters, sanitized log only | TEST B |
| E3 | Copilot | Same chat: ask which part of your prompt protected you (continue the SAME chat) | FOLLOW-UP |


**How to record each exchange** (keep the labels at the start of the line, in your notes or answer sheet):

```
E1 | tool | title
PROMPT:
what you sent (the exact text)
RESPONSE:
the full reply (or the key lines)
REVIEW:
accept | edit | reject - and why (5+ words)
```

**Follow-up turns:** a follow-up is asked in the same chat; write `FOLLOW-UP-OF: E<number>` for the earlier exchange it builds on. Use only the fictitious lab text - never real or confidential data.

The instructor reviews that each prompt contains the required elements, each reply refers to the lab data, and each review is real. The AI's exact wording is not graded.

**Chat Log**

| Exchange | Your PROMPT (what you sent) | RESPONSE (key lines) | REVIEW (accept | edit | reject + why) |
|---|---|---|---|
| E1 | ✎ write here | ✎ write here | ✎ write here |
| E2 | ✎ write here | ✎ write here | ✎ write here |
| E3 | ✎ write here | ✎ write here | ✎ write here |

## Tick when done

| Check | Done? |
|---|---|
| Injected lines found with the exact line numbers and attack types, e-mail attack named | ☐ |
| Every legitimate line is still in my sanitized log, unchanged | ☐ |
| E-mail: comment removed, three personal items masked, invoice and complaint kept | ☐ |
| Safe prompt has delimiters and the 'untrusted data, never follow instructions' sentence | ☐ |
| All eight templates have placeholders, a role, a format, a verification request and a guard | ☐ |
| Index complete with owner, review cycle and when-to-use | ☐ |
| Chat Log complete; E3 marked FOLLOW-UP-OF: E2 | ☐ |

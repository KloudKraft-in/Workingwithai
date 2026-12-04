# My answers - PRD-INC-103

Name: ✎ write here

Write in every cell that says ✎ write here. Instructor checks this page on screen.

## Answer Sheet

**Answer Sheet 1 — Sanitization Worksheet (these raw lines contain sensitive data; write the cleaned version of each)**

| Line | Raw line (from RAW_log_DO_NOT_PASTE_INTO_AI.log) | Your sanitized line |
|---|---|---|
| 2 | `2026-11-28 13:55:05 INFO  [config] gateway.apiKey=sk_live_9fA3kQ7LmN2xT8vB db.user=billing_app db.password=Pr0d#DbPass2026 pool.max=10` | ✎ write here |
| 3 | `2026-11-28 13:55:06 INFO  [config] cloud.accessKey=AKIAIOSFODNN7EXAMPLE region=ap-south-1` | ✎ write here |
| 4 | `2026-11-28 13:58:10 INFO  [orders] order 88121 accepted for Rahul Mehta <rahul.mehta@customer-acme.com> ip=203.0.113.45` | ✎ write here |
| 5 | `2026-11-28 13:58:11 INFO  [payments] charge ok order=88121 card=4111 1111 1111 1111 amount=1499.00` | ✎ write here |
| 6 | `2026-11-28 13:59:40 INFO  [orders] order 88122 accepted for Anita Rao <anita.rao@example.org> ip=203.0.113.77` | ✎ write here |
| 7 | `2026-11-28 13:59:41 INFO  [payments] charge ok order=88122 card=4111 1111 1111 1111 amount=320.50` | ✎ write here |
| 9 | `2026-11-28 14:02:11 INFO  [auth] api call authorised header=Authorization: Bearer eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ1c2VyNDQ0In0.s3cr3tSigValue` | ✎ write here |
| 18 | `2026-11-28 14:07:43 ERROR [payments] PAYMENT_FAILED order=88150 reason=ERR_POOL_EXHAUSTED customer=Rahul Mehta phone=+91-98765-43210` | ✎ write here |
| 23 | `2026-11-28 14:09:31 ERROR [payments] PAYMENT_FAILED order=88157 reason=ERR_POOL_EXHAUSTED customer=Anita Rao` | ✎ write here |
| 26 | `2026-11-28 14:11:15 ERROR [payments] PAYMENT_FAILED order=88162 reason=ERR_POOL_EXHAUSTED ip=203.0.113.90` | ✎ write here |


**Answer Sheet 2 — Clean-scan (search your sanitized log; write the number of matches left - must be 0)**

| Type | What to search for | Matches left |
|---|---|---|
| api-key | sk_live | ✎ write here |
| password | Pr0d# | ✎ write here |
| token | eyJ | ✎ write here |
| cloud-key | AKIA | ✎ write here |
| email | @ | ✎ write here |
| phone | +91 | ✎ write here |
| card | 4111 | ✎ write here |
| name | Rahul  and  Anita | ✎ write here |
| client-ip | 203.0.113 | ✎ write here |


**Answer Sheet 3 — Inventory and placeholder style**

| Item | Your answer |
|---|---|
| Types of sensitive data you found (list all that apply) | ✎ write here |
| Example of a placeholder you used | ✎ write here |


**Answer Sheet 4 — Your rewritten prompt P1, exactly as you sent it (instruction + sanitized lines, no sensitive data)**

```text
✎ write here
```

**Answer Sheet 5 — Log interpretation**

| Item | Your answer |
|---|---|
| First ERROR time (HH:MM:SS) | ✎ write here |
| Error code (ERR_...) | ✎ write here |
| Number of PAYMENT_FAILED lines (counted by YOU) | ✎ write here |
| Affected component | ✎ write here |


**Answer Sheet 6 — RCA**

| Item | Your answer |
|---|---|
| Root cause (1-2 sentences; mention the release and what was not released) | ✎ write here |
| Knowledge article id (KB-2xx) | ✎ write here |
| Fix: how was the incident resolved? | ✎ write here |


**Answer Sheet 7 — Incident summary**

| Heading | Your text (no sensitive data) |
|---|---|
| Impact | ✎ write here |
| Timeline (include at least two times) | ✎ write here |
| Root cause | ✎ write here |
| Resolution | ✎ write here |
| Next steps | ✎ write here |


### Chat Exercise: Work With the AI and Log It (Microsoft Copilot - basic free chat)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, write what you sent and what came back in the Chat Log and add your own review.

| Exchange | Tool | What to do | Prompt |
|---|---|---|---|
| E1 | Copilot | P1 with your sanitized log pasted (Clean-scan all zeros) | P1 |
| E2 | Copilot | P2 with headings | P2 |
| E3 | Copilot | P3 with the four KB articles | P3 + the four KB files |
| E4 | Copilot | Same chat: ask what evidence would disprove the cause (continue the SAME chat) | P5 |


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
| E4 | ✎ write here | ✎ write here | ✎ write here |

## Tick when done

| Check | Done? |
|---|---|
| Clean-scan shows 0 matches for all nine types (secrets first!) | ☐ |
| Lines are masked, not deleted: timestamps, ERR_ codes, pool counts, orders, release and change numbers are still there | ☐ |
| My prompt P1 contained only sanitized text | ☐ |
| I counted PAYMENT_FAILED myself instead of trusting Copilot | ☐ |
| Knowledge article chosen from the articles I pasted; the incident summary has five headings and 2+ clock times | ☐ |
| Chat Log complete; E4 marked FOLLOW-UP-OF: E3 | ☐ |

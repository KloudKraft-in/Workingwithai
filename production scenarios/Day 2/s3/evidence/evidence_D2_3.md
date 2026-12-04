# My answers - PRD-INC-203

Name: ✎ write here

Write in every cell that says ✎ write here. Instructor checks this page on screen.

## Answer Sheet

**Answer Sheet 1 — Foundry settings**

| Item | Your answer |
|---|---|
| Deployment name | ✎ write here |
| Temperature (0.3 or lower) | ✎ write here |
| Max tokens (800 or lower) | ✎ write here |


**Answer Sheet 2 — The JSON incident report (raw JSON from U1)**

```text
✎ write here
```

**JSON self-check (Y / N)**

| Check | Y / N |
|---|---|
| All ten required fields present (incidentId, severity, service, startTime, endTime, customersAffected, rootCause, resolution, status, actions) | ✎ write here |
| severity is one of SEV-1..SEV-4 and status is open / mitigated / resolved | ✎ write here |
| customersAffected is a number (4200), not text | ✎ write here |
| actions is a list with 2 or more items | ✎ write here |
| The reply is raw JSON: no ```json fences, no extra words | ✎ write here |
| Values match the incident facts (id, SEV-2, checkout-api, times, 4200, expired certificate, resolved) | ✎ write here |


**Answer Sheet 3 — The Markdown RCA report (from U2)**

```text
✎ write here
```

**RCA self-check (Y / N)**

| Check | Y / N |
|---|---|
| Headings exactly: Summary, Impact, Timeline, Root Cause, Resolution, Prevention | ✎ write here |
| Timeline has 3 or more bullets, each with a time | ✎ write here |
| The number 4200 and the expired certificate appear and match the facts | ✎ write here |
| No invented facts | ✎ write here |


**Answer Sheet 4 — The troubleshooting table (from U3)**

```text
✎ write here
```

**Table self-check (Y / N)**

| Check | Y / N |
|---|---|
| Exactly five columns on every row; same column count throughout | ✎ write here |
| 6 to 8 data rows | ✎ write here |
| Risk is only LOW, MEDIUM or HIGH | ✎ write here |
| Every command in the table really exists (I am sure of each) | ✎ write here |


**Answer Sheet 5 — Zero-shot labels (system message G2)**

| ticket_id | Predicted label | Correct per the rules? (Y / N) |
|---|---|---|
| T01 | ✎ write here | ✎ write here |
| T02 | ✎ write here | ✎ write here |
| T03 | ✎ write here | ✎ write here |
| T04 | ✎ write here | ✎ write here |
| T05 | ✎ write here | ✎ write here |
| T06 | ✎ write here | ✎ write here |
| T07 | ✎ write here | ✎ write here |
| T08 | ✎ write here | ✎ write here |
| T09 | ✎ write here | ✎ write here |
| T10 | ✎ write here | ✎ write here |
| T11 | ✎ write here | ✎ write here |
| T12 | ✎ write here | ✎ write here |


Zero-shot: number correct out of 12 = ✎ write here

**Answer Sheet 6a — Your complete few-shot system message (G3 with the three examples filled in)**

```text
✎ write here
```

**Answer Sheet 6b — Few-shot labels**

| ticket_id | Predicted label | Correct per the rules? (Y / N) |
|---|---|---|
| T01 | ✎ write here | ✎ write here |
| T02 | ✎ write here | ✎ write here |
| T03 | ✎ write here | ✎ write here |
| T04 | ✎ write here | ✎ write here |
| T05 | ✎ write here | ✎ write here |
| T06 | ✎ write here | ✎ write here |
| T07 | ✎ write here | ✎ write here |
| T08 | ✎ write here | ✎ write here |
| T09 | ✎ write here | ✎ write here |
| T10 | ✎ write here | ✎ write here |
| T11 | ✎ write here | ✎ write here |
| T12 | ✎ write here | ✎ write here |


Few-shot: number correct out of 12 = ✎ write here

**Answer Sheet 7 — Comparison**

| Item | Your answer |
|---|---|
| Zero-shot correct (of 12) | ✎ write here |
| Few-shot correct (of 12) | ✎ write here |


**Answer Sheet 8 — Reflection**

| Item | Your answer |
|---|---|
| Which tickets changed and why? (15+ words) | ✎ write here |
| What still goes wrong, or why nothing does? (5+ words) | ✎ write here |


### Chat Exercise: Work With the AI and Log It (Microsoft Foundry - Chat Playground)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, write what you sent and what came back in the Chat Log and add your own review.

| Exchange | Tool | What to do | Prompt |
|---|---|---|---|
| E1 | Foundry | U1: facts + schema, raw JSON only | U1 |
| E2 | Foundry | U2: required headings | U2 |
| E3 | Foundry | Repeat U1 with temperature 1.0 and compare with E1 | U1 |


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

**Foundry basics for every Foundry exchange:** open the Chat Playground, select the deployment your instructor names, paste the system message into the *System message* box, set *Temperature* to 0.2 and *Max response* to 800 or less (no agents, no add-your-data, no tools). Also record `SYSTEM:`, `SETTINGS:` (`deployment=<name>, temperature=<n>, max_tokens=<n>`) and `TOKENS:` (`prompt=<n>, completion=<n>` shown under the reply). For the **temperature comparison** exchange set Temperature to 1.0, rerun the same prompt, and note in REVIEW what changed.

**Follow-up turns:** a follow-up is asked in the same chat; write `FOLLOW-UP-OF: E<number>` for the earlier exchange it builds on. Use only the fictitious lab text - never real or confidential data.

The instructor reviews that each prompt contains the required elements, each reply refers to the lab data, and each review is real. The AI's exact wording is not graded.

**Chat Log**

| Exchange | SYSTEM / SETTINGS / TOKENS | Your PROMPT | RESPONSE (key lines) | REVIEW (accept | edit | reject + why) |
|---|---|---|---|---|
| E1 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| E2 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| E3 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |

## Tick when done

| Check | Done? |
|---|---|
| JSON passes all six self-check items and has no code fences | ☐ |
| RCA has the six headings and a timeline with times | ☐ |
| Table has five consistent columns and only commands I am sure exist | ☐ |
| Both label tables filled and the correct counts are real (I counted) | ☐ |
| Few-shot message has a positive, a negative and a counter example | ☐ |
| Settings recorded: temperature 0.3 or lower, max tokens 800 or lower | ☐ |
| Chat Log has SYSTEM, SETTINGS and TOKENS for every exchange and the 1.0 temperature comparison | ☐ |

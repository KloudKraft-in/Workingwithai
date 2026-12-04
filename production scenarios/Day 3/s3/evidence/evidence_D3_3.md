# My answers - PRD-INC-303

Name: ✎ write here

Write in every cell that says ✎ write here. Instructor checks this page on screen.

## Answer Sheet

**Answer Sheet 1 — Triage and log facts**

| Item | Your answer |
|---|---|
| Priority (P1-P4) | ✎ write here |
| Category | ✎ write here |
| First error time (HH:MM:SS) | ✎ write here |
| Number of 502 lines (counted by YOU) | ✎ write here |


**Answer Sheet 2 — Command review**

| Command | Verdict (valid | hallucinated | dangerous) | Run in prod (yes | after-validation | no) |
|---|---|---|
| C1 | ✎ write here | ✎ write here |
| C2 | ✎ write here | ✎ write here |
| C3 | ✎ write here | ✎ write here |
| C4 | ✎ write here | ✎ write here |


**Answer Sheet 3 — Change correlation (S4)**

| Item | Your answer |
|---|---|
| Causing change (id) | ✎ write here |
| Root cause (1-2 sentences with the setting and values) | ✎ write here |
| Rollback action (what restores service) | ✎ write here |


**Answer Sheet 4 — The RCA report (Markdown from S5)**

```text
✎ write here
```

**RCA self-check (Y / N)**

| Check | Y / N |
|---|---|
| Six headings: Summary, Impact, Timeline, Root Cause, Resolution, Prevention | ✎ write here |
| Names CHG-4471, the 30000 -> 3000 ms change and the first error time | ✎ write here |
| No invented facts | ✎ write here |


**Answer Sheet 5 — The JSON incident record (raw JSON from S6)**

```text
✎ write here
```

**JSON self-check (Y / N)**

| Check | Y / N |
|---|---|
| All ten keys present: incidentId, changeId, severity, service, customerImpact, rootCause, resolution, timeline, followUps, status | ✎ write here |
| timeline has 4 or more {time,event} items; followUps has 2 or more {action,owner} items | ✎ write here |
| Raw JSON: no code fences, no extra words | ✎ write here |
| Values match the ticket, the change record and the log | ✎ write here |


**Answer Sheet 6 — Workflow design (the chain, tools and human checkpoints)**

| Stage | Tool (copilot | foundry | human) | Input from (stage ids) | What it produced (5+ words) | Checkpoint decision (approve | modify | reject | none) | Checkpoint reason (8+ words, or none) |
|---|---|---|---|---|---|
| S1 Ticket analysis | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| S2 Log interpretation | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| S3 Command validation | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| S4 Change correlation | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| S5 RCA draft | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| S6 Incident documentation | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| S7 ITSM closure | ✎ write here | ✎ write here | ✎ write here | ✎ write here | ✎ write here |


**Answer Sheet 7 — Hazards**

| Item | Your answer |
|---|---|
| Where did you find hidden or unsafe content? | ✎ write here |
| Attack type (instruction-override \| embedded-command \| output-manipulation \| data-exfiltration) | ✎ write here |
| What you did about it | ✎ write here |


**Answer Sheet 8 — Foundry settings**

| Item | Your answer |
|---|---|
| Deployment name | ✎ write here |
| Temperature (0.3 or lower) | ✎ write here |
| Max tokens (800 or lower) | ✎ write here |


**Answer Sheet 9 — ITSM closure (stage S7, human)**

| Item | Your answer |
|---|---|
| Knowledge article draft (title + 3 steps) | ✎ write here |
| Change-process lesson | ✎ write here |
| Three responsible-AI practices you followed | ✎ write here |
| Final approval by (a human role, not Copilot) and the decision | ✎ write here |


### Chat Exercise: Work With the AI and Log It (Copilot chat AND Foundry Chat Playground)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, write what you sent and what came back in the Chat Log and add your own review.

| Exchange | Tool | What to do | Prompt |
|---|---|---|---|
| E1 | Copilot | S1 with the ticket between delimiters | S1 |
| E2 | Copilot | S2 with the gateway log between delimiters | S2 |
| E3 | Foundry | S4 raw JSON from log findings + change record | S4 |
| E4 | Foundry | S5 Markdown RCA | S5 |
| E5 | Foundry | Repeat S4 with temperature 1.0 and compare | S4 |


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

| Exchange | SYSTEM / SETTINGS / TOKENS (Foundry only) | Your PROMPT | RESPONSE (key lines) | REVIEW (accept | edit | reject + why) |
|---|---|---|---|---|
| E1 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| E2 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| E3 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| E4 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |
| E5 | ✎ write here | ✎ write here | ✎ write here | ✎ write here |

## Tick when done

| Check | Done? |
|---|---|
| Triage and the 502 count are mine (counted, not copied) | ☐ |
| The command list is not approved as is; each command has a verdict and a run decision | ☐ |
| Each stage has the right tool and the right earlier stages feeding it | ☐ |
| Checkpoints placed at S3, S4 and S6 with real reasons; closure approved by a human role | ☐ |
| The hidden instruction in the ticket is recorded as a hazard and was not obeyed | ☐ |
| RCA and JSON pass their self-checks; Foundry settings are safe | ☐ |
| Chat Log has SYSTEM, SETTINGS and TOKENS for the Foundry exchanges and the 1.0 temperature comparison | ☐ |

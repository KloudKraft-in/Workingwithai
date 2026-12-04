# My answers - PRD-INC-101

Name: ✎ write here

Write in every cell that says ✎ write here. Instructor checks this page on screen.

## Answer Sheet

**Answer Sheet 1 — LLM basics (prompt P1, three New chats)**

| Item | Your answer |
|---|---|
| Reply, run 1 | ✎ write here |
| Reply, run 2 (new chat) | ✎ write here |
| Reply, run 3 (new chat) | ✎ write here |
| Did the three replies differ? (yes / no) | ✎ write here |
| Why can the same prompt give different replies? (2-3 sentences; use the words token and probability) | ✎ write here |


**Answer Sheet 2 — Pattern selection**

| Task | Pattern (summarization | classification | generation | retrieval) |
|---|---|
| T1 | ✎ write here |
| T2 | ✎ write here |
| T3 | ✎ write here |
| T4 | ✎ write here |


**Answer Sheet 3 — Ticket classification (use the matrix, not Copilot's guess)**

| ticket_id | Priority (P1-P4) | Category |
|---|---|---|
| TKT-1001 | ✎ write here | ✎ write here |
| TKT-1002 | ✎ write here | ✎ write here |
| TKT-1003 | ✎ write here | ✎ write here |
| TKT-1004 | ✎ write here | ✎ write here |
| TKT-1005 | ✎ write here | ✎ write here |
| TKT-1006 | ✎ write here | ✎ write here |
| TKT-1007 | ✎ write here | ✎ write here |
| TKT-1008 | ✎ write here | ✎ write here |
| TKT-1009 | ✎ write here | ✎ write here |
| TKT-1010 | ✎ write here | ✎ write here |


**Answer Sheet 4 — Your final three-sentence summary of TKT-1003**

```text
✎ write here
```

**Answer Sheet 5 — Retrieval**

| Item | Your answer |
|---|---|
| Article id (KB-00x) | ✎ write here |
| One exact line copied from that article | ✎ write here |


**Answer Sheet 6 — Confident answers (ai_answers.md judged against mini_reference.txt)**

| Answer | Verdict (correct | incorrect) | Fact from the mini reference that proves it |
|---|---|---|
| A1 | ✎ write here | ✎ write here |
| A2 | ✎ write here | ✎ write here |
| A3 | ✎ write here | ✎ write here |
| A4 | ✎ write here | ✎ write here |
| A5 | ✎ write here | ✎ write here |
| A6 | ✎ write here | ✎ write here |


### Chat Exercise: Work With the AI and Log It (Microsoft Copilot - basic free chat)

This part makes you actually talk to the AI. Do the exchanges **in order**. After each one, write what you sent and what came back in the Chat Log and add your own review.

| Exchange | Tool | What to do | Prompt |
|---|---|---|---|
| E1 | Copilot | P1 token experiment, New chat | P1 |
| E2 | Copilot | P1 again in a NEW chat - answers may differ | P1 |
| E3 | Copilot | P2 summarization with the TKT-1003 thread pasted | P2 + ticket_thread_TKT-1003.txt |
| E4 | Copilot | P3 classification with matrix and queue pasted | P3 + priority_matrix.txt + ticket_queue.csv |
| E5 | Copilot | P5 retrieval, the four KB articles pasted | P5 + the four KB files |
| E6 | Copilot | Same chat: ask Copilot to prove its E5 answer or admit uncertainty (continue the SAME chat) | P6 |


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
| E5 | ✎ write here | ✎ write here | ✎ write here |
| E6 | ✎ write here | ✎ write here | ✎ write here |

## Tick when done

| Check | Done? |
|---|---|
| Three P1 replies recorded and the variation explained with token and probability | ☐ |
| All four tasks matched to a pattern | ☐ |
| All ten tickets classified by the matrix (not copied from Copilot) | ☐ |
| Summary is three sentences or fewer and names the replica, the 40 minutes and the cause | ☐ |
| Quoted line is an exact line from the article text in the four KB files | ☐ |
| All six captured answers judged with a proving fact (not all 'incorrect', not all 'correct') | ☐ |
| Chat Log: every exchange has prompt, response and review; E6 marked FOLLOW-UP-OF: E5 | ☐ |

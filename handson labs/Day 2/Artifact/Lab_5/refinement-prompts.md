# Prompt Refinement Iterations — INC-3302

## Version 1
**Prompt:** `Summarize this incident.`
- **Problem noted:** Too brief; lacks audience, format, word limit, and a verification line.

## Version 2
**Prompt:** `Summarize this incident for executives.`
- **Single change made:** Added the target audience (`executives`).
- **Remaining gap:** Still lacks strict 3-bullet format, 60-word limit, and a `Not confirmed:` verification line.

## Version 3
**Prompt:** `You are an incident manager writing for executives. Summarize the incident below in exactly 3 bullets (impact, cause, follow-up), max 60 words, use only the facts given and finish with a line 'Not confirmed:' listing anything uncertain.`
- **Improvements added:** Executive persona, 3-bullet format (`impact`, `cause`, `follow-up`), max 60 words, strict grounding in provided facts, and a `Not confirmed:` verification line.

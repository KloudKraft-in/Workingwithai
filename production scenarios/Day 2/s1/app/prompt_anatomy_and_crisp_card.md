PROMPT ANATOMY - six components of a good operational prompt
1 Instruction   what you want done (a verb: summarize, classify, explain)
2 Context       the facts the AI needs (system, ticket text, log lines, environment)
3 Constraints   limits and rules (use only the log, max 5 lines, no new commands)
4 Examples      one or two samples of the wanted answer (few-shot)
5 Output format how the answer must look (table, JSON, 3 bullets, headings)
6 Verification  ask the AI to check itself (cite the line, say if unsure, list assumptions)

CRISP FRAMEWORK - five parts written as five labelled lines
Context:      the situation and facts (system, time, symptoms, data you supply)
Role:         who the AI should act as (e.g. senior SRE, DBA, production support engineer)
Instruction:  the task in one clear sentence
Specifics:    constraints and output format (length, table, headings, what to include or exclude)
Proof:        how to verify (cite evidence, state assumptions, say 'unsure' instead of guessing)

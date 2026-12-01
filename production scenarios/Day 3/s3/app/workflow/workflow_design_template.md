# Workflow design - INC-4471
Stage | Tool | Input from | Output
S1 Ticket analysis        | Copilot | the ticket                | priority, category, summary
S2 Log interpretation     | Copilot | S1 + sanitized log        | first error, error, count, timeline
S3 Command validation     | Copilot | S2 + commands + reference | verdict per command
S4 Change correlation     | Foundry | S2 + change record        | causing change, rollback plan (JSON)
S5 RCA draft              | Foundry | S2 + S4                   | Markdown RCA  -> work/rca_report.md
S6 Incident documentation | Foundry | S1 + S4 + S5              | JSON incident record -> work/incident_record.json
S7 ITSM closure           | Human   | S6                        | closure notes, KB draft, final approval
HUMAN CHECKPOINT = a point where a person reviews the AI output and decides approve / modify / reject BEFORE the next step.

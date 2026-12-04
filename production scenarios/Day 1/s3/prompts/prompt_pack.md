# Prompts - PRD-INC-103 — "Log Leak - Sanitize Before You Ask, Then Let AI Help with the Incident"

Use ONLY cleaned text. Never paste the RAW log or the ticket. Clean your copy first (answer sheet, table 1-2).

All data is fictitious. Copy the WHOLE box.

### STEP 1 (P1) - interpret the log

```text
You are a production support engineer. Interpret this application log. Give: (1) the first error and its time, (2) the error code and affected component, (3) a timeline of the incident, (4) the most likely root cause with the log lines that support it. Say if you are unsure.

<paste your CLEANED log here>
```

### STEP 2 (P2) - incident summary (same chat)

```text
From the log and your analysis above, write an incident summary with these headings: Impact, Timeline, Root cause, Resolution, Next steps. Keep each under 40 words. Do not invent facts that are not in the log.
```

### STEP 3 (P3) - find the article

```text
Using ONLY the knowledge articles below, which one matches the symptom 'no connections available (active=10/10)'? Give the article id and the recommended action. Say NOT FOUND if none match.

KB-201  Database connection pool exhaustion
Symptom: ERR_POOL_EXHAUSTED, no connections available, active equals the pool maximum.
Cause: connections are not released (leak) or the pool is too small.
Action: restart the service to free connections, then fix the leak or roll back the release that introduced it.

KB-202  TLS certificate expiry
Symptom: handshake errors and certificate expired messages.
Action: renew and reload the certificate.

KB-203  Payment gateway provider outage
Symptom: provider status page red, every request times out regardless of our load.
Action: fail over to the secondary provider and contact the provider.

KB-204  Disk full on application node
Symptom: no space left on device.
Action: rotate logs and extend the volume.
```

### STEP 4 (P4) - basic RCA

```text
Write a five-line root cause analysis: what happened, why it happened, why it was not caught earlier, what fixed it, what prevents a repeat.
```

### STEP 5 (P5) - same chat as Step 3

```text
What evidence in the log would disprove that cause? Are you sure the payment gateway provider was not the root cause? Verify with the log lines.
```


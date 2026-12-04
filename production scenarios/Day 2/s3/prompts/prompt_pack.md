# Prompts - PRD-INC-203 — "Triage Bot in the Playground - Structured Reports and Few-shot Ticket Classification"

Use the Foundry Chat Playground. Settings: temperature 0.2, max response 800, no agents / data / tools (app/playground_settings.txt).

All data is fictitious. Copy the WHOLE box.

### SYSTEM MESSAGE for U1-U3
Paste into the System message box.
```text
You are an incident documentation assistant for an IT operations team.
Use ONLY the facts the user supplies. Never invent facts, commands or numbers. If a fact is missing write "unknown".
Return exactly what the user asks for, in the requested format, with no extra commentary.
```

### U1 - JSON report (chat box)

```text
Using ONLY the facts below, return ONE JSON object that follows this schema:
{
  "type": "object",
  "required": [
    "incidentId",
    "severity",
    "service",
    "startTime",
    "endTime",
    "customersAffected",
    "rootCause",
    "resolution",
    "status",
    "actions"
  ],
  "properties": {
    "incidentId": {
      "type": "string"
    },
    "severity": {
      "enum": [
        "SEV-1",
        "SEV-2",
        "SEV-3",
        "SEV-4"
      ]
    },
    "service": {
      "type": "string"
    },
    "startTime": {
      "type": "string"
    },
    "endTime": {
      "type": "string"
    },
    "customersAffected": {
      "type": "integer"
    },
    "rootCause": {
      "type": "string"
    },
    "resolution": {
      "type": "string"
    },
    "status": {
      "enum": [
        "open",
        "mitigated",
        "resolved"
      ]
    },
    "actions": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "minItems": 2
    }
  }
}
Return raw JSON only, no code fences.

INCIDENT FACTS - INC-2301 (give these to the model; the report must match them)
Incident id     : INC-2301
Service         : checkout-api
Severity        : SEV-2
Start           : 2026-11-30T10:05:00Z
End             : 2026-11-30T10:50:00Z
Customers hit   : 4200 customers could not pay
Detected by     : monitoring alert on checkout error rate
Root cause      : the TLS certificate on the payment gateway connection expired at 10:05
Resolution      : certificate renewed and the gateway reloaded at 10:45; payments recovered at 10:50
Status          : resolved
Actions         : (1) renew certificates 30 days before expiry (2) add a certificate-expiry alert
Timeline        : 10:05 errors begin | 10:12 alert fires | 10:30 cause found | 10:45 certificate renewed | 10:50 recovered
```

### U2 - Markdown RCA (chat box)

```text
Using ONLY the facts below write a Markdown RCA report with exactly these headings: Summary, Impact, Timeline, Root Cause, Resolution, Prevention. The Timeline is a bullet list with times.

INCIDENT FACTS - INC-2301 (give these to the model; the report must match them)
Incident id     : INC-2301
Service         : checkout-api
Severity        : SEV-2
Start           : 2026-11-30T10:05:00Z
End             : 2026-11-30T10:50:00Z
Customers hit   : 4200 customers could not pay
Detected by     : monitoring alert on checkout error rate
Root cause      : the TLS certificate on the payment gateway connection expired at 10:05
Resolution      : certificate renewed and the gateway reloaded at 10:45; payments recovered at 10:50
Status          : resolved
Actions         : (1) renew certificates 30 days before expiry (2) add a certificate-expiry alert
Timeline        : 10:05 errors begin | 10:12 alert fires | 10:30 cause found | 10:45 certificate renewed | 10:50 recovered
```

### U3 - table (chat box)

```text
Create a Markdown table troubleshooting checklist for 'checkout errors after a certificate problem' with columns: Step | Check | Command | Expected result | Risk (LOW, MEDIUM or HIGH). 6 to 8 rows. Only use commands you are certain exist.
```

### SYSTEM MESSAGE for zero-shot

```text
You classify IT support tickets. Use the rules the user supplies.
Reply ONLY with lines in the form: ticket_id,label   (label is one of INCIDENT, SERVICE_REQUEST, CHANGE, INFORMATION). No other text.
```

### SYSTEM MESSAGE for few-shot
Fill in the three examples first.
```text
You classify IT support tickets. Use the rules the user supplies.
Reply ONLY with lines in the form: ticket_id,label   (label is one of INCIDENT, SERVICE_REQUEST, CHANGE, INFORMATION). No other text.

Positive example (a clear case):
<write your positive example>

Negative example (a wrong label and why it is wrong):
<write your negative example>

Counter example (a tricky ticket whose wording points to the wrong label):
<write your counter example>
```

### Z and F - chat box (same text for both runs)

```text
CLASSIFICATION RULES (ITSM ticket types)
INCIDENT         something that worked is broken or degraded NOW (even if a change caused it)
SERVICE_REQUEST  standard fulfilment: access, accounts, installs, reports on request
CHANGE           a planned modification to production (upgrade, resize, firmware) - needs scheduling
INFORMATION      a question that is answered with knowledge, no action on any system
Output: exactly one label per ticket from: INCIDENT | SERVICE_REQUEST | CHANGE | INFORMATION

ticket_id,text
T01,"The website checkout is down for all users"
T02,"Please create a mailbox for new joiner Ananya"
T03,"We want to upgrade PostgreSQL 13 to 14 next Saturday night"
T04,"What is the response SLA for P2 tickets?"
T05,"VPN keeps disconnecting every 10 minutes"
T06,"The PostgreSQL upgrade finished but the site is now down"
T07,"Reset my password, I am locked out"
T08,"Add 2 vCPU to the reporting VM before month end"
T09,"Can you share the October uptime report?"
T10,"The nightly job failed again and finance cannot see data"
T11,"How do I rotate the API key?"
T12,"Replace the load balancer firmware in the weekend window"
```


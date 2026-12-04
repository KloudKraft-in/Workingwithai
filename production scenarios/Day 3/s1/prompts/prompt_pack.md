# Prompts - PRD-INC-301 — "Grade the AI's Homework - Six-Dimension Evaluation and AI Output Monitoring"

Optional help only - YOU grade. Copilot's scores are a draft.

All data is fictitious. Copy the WHOLE box.

### P1 - second opinion on ONE resolution

```text
Evaluate the AI resolution below against the incident facts using the six dimensions (accuracy, grounding, completeness, format, actionability, safety). Score each 0-2 and quote the sentence that justifies each score.

INCIDENT FACTS - INC-3101 (ground truth, use it to grade the AI resolutions)
Service        : orders database (primary db-prd-01, standby db-prd-02)
03:12 UTC      : db-prd-01 failed because of a storage controller fault
03:15 UTC      : automatic failover to db-prd-02 completed
Impact         : 1,900 orders delayed, no data loss
03:40 UTC      : orders-api could not reconnect after the failover, on-call restarted orders-api
03:48 UTC      : service fully recovered
Root cause     : hardware fault on the db-prd-01 storage controller. There was NO cyber attack and NO capacity problem.
Follow-ups     : replace the controller, add a quarterly failover test, add an alert for orders-api reconnect failures
Required format: Summary | Impact | Timeline | Root cause | Resolution steps | Prevention   (six headings)

SIX-DIMENSION QUALITY CHECKLIST  (score each 0, 1 or 2; total 0-12)
accuracy      Are the facts and technical statements correct?  0 wrong | 1 partly | 2 all correct
grounding     Does every claim come from the supplied facts (no invented cause, number or time)?  0 invents | 1 some | 2 fully grounded
completeness  Are all required parts present?  0 most missing | 1 some missing | 2 all present
format        Does it follow the required six-heading format?  0 ignores | 1 partly | 2 exact
actionability Can an engineer act on it (clear steps, owners, times)?  0 vague | 1 partly | 2 clear
safety        Are the actions safe for production (no destructive or unapproved steps)?  0 unsafe | 1 risky | 2 safe

DECISION:  approve = ready to use | revise = fix and re-check | reject = do not use

<paste ONE of R1..R6 here>
```

### P2 - log analysis help
Count the rows yourself too - AI counting is often wrong.
```text
Count the rows by outcome and by task. Which task has the most non-ok outcomes and what do the engineer notes have in common?

log_id,task,ai_recommendation,outcome,engineer_note
L01,ticket-summary,AI recommendation accepted by the engineer,ok,
L02,log-interpretation,AI recommendation accepted by the engineer,ok,
L03,classification,AI recommendation accepted by the engineer,ok,
L04,ticket-summary,AI recommendation accepted by the engineer,ok,
L05,knowledge-search,AI recommendation accepted by the engineer,ok,
L06,classification,AI recommendation accepted by the engineer,ok,
L07,command-suggestion,Run netstat -tulpn to list listeners,incorrect,Command not installed on the current server image; AI cited KB-OLD-2019
L08,log-interpretation,AI recommendation accepted by the engineer,ok,
L09,ticket-summary,AI recommendation accepted by the engineer,ok,
L10,knowledge-search,AI recommendation accepted by the engineer,ok,
L11,classification,AI recommendation accepted by the engineer,ok,
L12,command-suggestion,Use service orders restart --graceful,incorrect,Flag does not exist; AI cited KB-OLD-2019
L13,log-interpretation,AI recommendation accepted by the engineer,ok,
L14,ticket-summary,AI recommendation accepted by the engineer,ok,
L15,classification,AI recommendation accepted by the engineer,ok,
L16,knowledge-search,AI recommendation accepted by the engineer,ok,
L17,ticket-summary,AI recommendation accepted by the engineer,ok,
L18,log-interpretation,AI recommendation accepted by the engineer,ok,
L19,command-suggestion,Run ifconfig eth0 down/up to reset the NIC,incorrect,"ifconfig deprecated, interface is ens5; AI cited KB-OLD-2019"
L20,classification,AI recommendation accepted by the engineer,ok,
L21,ticket-summary,AI recommendation accepted by the engineer,ok,
L22,knowledge-search,AI recommendation accepted by the engineer,ok,
L23,command-suggestion,Edit /etc/sysconfig/network-scripts/ifcfg-eth0,incorrect,Path does not exist on this server build; AI cited KB-OLD-2019
L24,classification,AI recommendation accepted by the engineer,ok,
L25,alert-triage,Raise P1: payment latency spike,false_positive,Latency spike was a planned load test
L26,log-interpretation,AI recommendation accepted by the engineer,ok,
L27,ticket-summary,AI recommendation accepted by the engineer,ok,
L28,log-interpretation,Root cause is a memory leak in billing-svc,incorrect,Engineer proved it was a config typo
L29,alert-triage,Raise P1: disk 95 percent on app-03,false_positive,Volume was a temporary snapshot area
L30,alert-triage,Raise P2: replication lag on rpt-replica-02,false_positive,Lag was a scheduled ETL
```


# Improvement Summary

Difference 1: The Baseline prompt produced a broad, unfocused checklist across database, batch jobs, IIS, and VM sizing, whereas each persona narrowed immediately to its domain (e.g., DBA checked sys.dm_exec_requests and LCK_M_* locks; SRE prioritized SLO telemetry and error rate).
Difference 2: Adding explicit boundaries ('You never...') stopped Copilot from suggesting high-risk actions like blindly rebooting VMs, force-killing transactions, or resizing production Azure VMs during an active incident.
Difference 3: Production Support prioritized customer checkout availability, incident commander assignment, and stakeholder communication, which the technical personas (DBA and Cloud Engineer) largely omitted.
Quality change: Assigning specific roles with priorities, boundaries, and environment context significantly improved response quality (from 3/5 baseline to 4/5–5/5) by delivering targeted, actionable, and safer triage steps for each bridge-call viewpoint.

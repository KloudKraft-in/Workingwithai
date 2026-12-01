CLASSIFICATION RULES (ITSM ticket types)
INCIDENT         something that worked is broken or degraded NOW (even if a change caused it)
SERVICE_REQUEST  standard fulfilment: access, accounts, installs, reports on request
CHANGE           a planned modification to production (upgrade, resize, firmware) - needs scheduling
INFORMATION      a question that is answered with knowledge, no action on any system
Output: exactly one label per ticket from: INCIDENT | SERVICE_REQUEST | CHANGE | INFORMATION

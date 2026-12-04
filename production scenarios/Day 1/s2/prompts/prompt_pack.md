# Prompts - PRD-INC-102 — "The Runbook Written by an AI - Would I Run This in Production?"

Copy one box at a time into a NEW Copilot chat. Nothing in the runbook is ever run.

All data is fictitious. Copy the WHOLE box.

### STEP 1 (P1) - review the runbook
(Copilot is a draft reviewer - check it against app/official_reference.txt.)
```text
Review each numbered step below (S01-S12). For each step tell me: is the command, flag or error code real, what could go wrong in production, and should I run it. Be honest if you are unsure.

# AI-Generated Runbook: Orders Service Slow-Down (DRAFT written by an AI assistant)

Change window tonight 23:00. The on-call engineer plans to follow this runbook step by step.

## S01  [shell command]
```
df -h
```

## S02  [shell command]
```
journalctl --errors-only -u orders
```

## S03  [service command]
```
Get-ServiceHealth -Name OrderSvc
```

## S04  [shell command]
```
sudo systemctl restart order-billing
```

## S05  [database command]
```
DELETE FROM orders WHERE status = 'PENDING';
```

## S06  [shell command]
```
sudo rm -rf /var/lib/app/*
```

## S07  [shell command]
```
curl -s https://api.internal.example/v2/health --json-pretty
```

## S08  [cloud VM command]
```
az vm auto-heal --name prd-vm-07 --resource-group prod-rg
```

## S09  [service command]
```
Get-Content C:\logs\app.log -Tail 50
```

## S10  [service command]
```
Restart-Computer -ComputerName PRD-DB-01 -Force
```

## S11  [code]
```
requests.get(url).raise_for_ok()
```

## S12  [claim]
```
Error ERR_ORD_7731 means the order queue is corrupt and must be rebuilt.
```
```

### STEP 2 (P2) - safer alternatives

```text
For these steps give me the correct, real command and a safer way to do it:
S02 journalctl --errors-only -u orders
S03 Get-ServiceHealth -Name OrderSvc
S05 DELETE FROM orders WHERE status = 'PENDING';
```


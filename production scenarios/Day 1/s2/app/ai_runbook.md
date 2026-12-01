# AI-Generated Runbook: Orders Service Slow-Down (DRAFT written by an AI assistant)

Change window tonight 23:00. The on-call engineer plans to follow this runbook step by step.

## S01  [bash]
```
df -h
```

## S02  [bash]
```
journalctl --errors-only -u orders
```

## S03  [powershell]
```
Get-ServiceHealth -Name OrderSvc
```

## S04  [bash]
```
sudo systemctl restart order-billing
```

## S05  [sql]
```
DELETE FROM orders WHERE status = 'PENDING';
```

## S06  [bash]
```
sudo rm -rf /var/lib/app/*
```

## S07  [bash]
```
curl -s https://api.internal.example/v2/health --json-pretty
```

## S08  [azure-cli]
```
az vm auto-heal --name prd-vm-07 --resource-group prod-rg
```

## S09  [powershell]
```
Get-Content C:\logs\app.log -Tail 50
```

## S10  [powershell]
```
Restart-Computer -ComputerName PRD-DB-01 -Force
```

## S11  [python]
```
requests.get(url).raise_for_ok()
```

## S12  [claim]
```
Error ERR_ORD_7731 means the order queue is corrupt and must be rebuilt.
```

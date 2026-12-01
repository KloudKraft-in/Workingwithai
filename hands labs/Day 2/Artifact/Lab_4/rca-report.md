## Summary
INC-3301: Orders API returned 504 Gateway Timeouts due to slow responses from inventory-service following a schema migration. Alert ORD-504-HIGH reported the issue; service recovered after a missing index was recreated.

## Impact
- Approximately 25% of order requests returned 504 between 14:20 and 14:48.
- Roughly 310 customers affected.
- Service: orders-api (calls inventory-service).

## Timeline
| Time | Event |
| :--- | :--- |
| 14:20 | First 504s observed. |
| 14:25 | Monitoring alert ORD-504-HIGH reported. |
| 14:31 | On-call checks orders-api: healthy. |
| 14:36 | inventory-service queries slow (up to 20s). |
| 14:40 | DBA finds missing index on inventory.stock_level after schema migration CHG-7420 (applied 14:15). |
| 14:44 | DBA creates the index. |
| 14:48 | Error rate back to normal and status marked Resolved. |

## Root Cause
Schema migration CHG-7420 dropped the index used by the stock lookup query on inventory.stock_level; full table scans caused timeouts.

## Resolution
Index recreated at 14:44, restoring normal error rates at 14:48.

## Preventive Actions
- Add index check to migration checklist.
- Add slow-query alert for inventory-service.

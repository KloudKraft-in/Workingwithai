# Prompts - PRD-INC-202 — "Same Incident, Four Experts - Role Prompts and Three Rounds of Refinement"

NEW Copilot chat for every role and every round.

All data is fictitious. Copy the WHOLE box.

### STEP 1 - one role (run for SRE, Production Support, DBA, Cloud Engineer)
Persona example is in app/role_cards.md.
```text
<your persona line for the role>

INCIDENT PRD-INC-202 - Orders API is slow (P2)

Environment : PostgreSQL 14 on db-prd-01 (instance db.r5.xlarge, ap-south-1). Service: orders-api (Java).
Symptom     : p95 latency of GET /orders went from 180 ms to 6.4 seconds at 08:40. Customers see spinners at checkout.
Metrics     : DB CPU 92 percent (normally 30). Active connections 61 of 200 (normal). Disk 41 percent. Network normal. Memory normal.
Recent change: schema migration V45__add_status_column ran at 08:35 (it also rebuilt the orders table and dropped index idx_orders_customer_id).
Slow query  : SELECT * FROM orders WHERE customer_id = $1 ORDER BY created_at DESC LIMIT 20;
EXPLAIN     : Seq Scan on orders  (cost=0.00..1893021.00 rows=48000000 width=212)  Filter: (customer_id = 4412)
App log     : 08:41:17 WARN orders-api query timeout after 5000 ms (GET /orders?customer=4412)
Customers   : about 18,000 checkouts per hour are affected.
Impact      : no data loss, no errors other than timeouts.

What is happening and what should we do first?
```

### STEP 2 - refinement rounds 1, 2, 3

```text
Start from: Why is the database slow? Help.
Round 1: add the most valuable missing part. Round 2: add a role, constraints or output format. Round 3: add a verification request. Change only ONE thing per round.
```

### STEP 3 - same chat as round 3

```text
Before I act on this: what should I verify first, and which of your steps change the production system?
```


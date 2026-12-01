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

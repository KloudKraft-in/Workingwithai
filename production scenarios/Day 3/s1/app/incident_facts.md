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

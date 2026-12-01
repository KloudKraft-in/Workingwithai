# Context Effect

Without context: Without the environment line, the DBA persona assumed a generic SQL Server deployment and gave broad DMV triage advice without knowing the SQL Server version, web tier connection pooling behavior, or concurrent user load.
With context: After adding 'Windows Server 2022 + IIS web tier, SQL Server 2019 on Azure VMs, about 200 concurrent users', the DBA named SQL Server 2019 specific checks including Query Store execution plan regressions, sys.dm_exec_requests, sys.dm_tran_locks, and IIS connection pool sizing for 200 concurrent users.
Difference: Adding the explicit environment stack (SQL Server 2019, Windows Server 2022 + IIS, Azure VMs, 200 users) replaced generic database assumptions with version-specific SQL Server 2019 diagnostics and concurrency-aware IIS pool checks.

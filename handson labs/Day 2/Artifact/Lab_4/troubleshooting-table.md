| Step | Command | Expected result | Risk | Owner |
| :--- | :--- | :--- | :--- | :--- |
| 1 | N/A — Request incident notes and relevant logs from reporter | Incident notes, recent schema change details, DB and API logs provided | Delay in troubleshooting while awaiting information | Requester |
| 2 | N/A — Confirm affected endpoints, timestamps, and whether rollback attempted | Clear list of impacted APIs and timeline | Missing context may cause misdiagnosis | Requester |
| 3 | N/A — Obtain DB migration scripts and version control commit for schema change | Migration scripts and commit hash provided | Incomplete scripts hinder root-cause analysis | Requester |
| 4 | N/A — Collect recent monitoring/metrics (API latency, DB connections, error rates) around incident | Time-series metrics covering incident window available | Insufficient metrics reduce ability to correlate events | Requester |
| 5 | N/A — Gather application and DB configuration (connection pools, timeouts, retry settings) | Configuration snapshots provided | Incorrect config assumptions may lead to unsafe actions | Requester |
| 6 | N/A — Verify access and permission to run diagnostic commands or perform rollback if authorized | Access controls and approval documented | Unauthorized changes risk compliance/security issues | Requester |

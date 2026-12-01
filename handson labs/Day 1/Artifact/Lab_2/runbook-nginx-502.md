# Runbook: nginx 502 Bad Gateway

Symptoms: users see HTTP 502 from the web tier.

1. Check the upstream service: systemctl status app-backend
2. Review /var/log/nginx/error.log for "connect() failed" or "upstream timed out".
3. If app-backend is down, restart it: sudo systemctl restart app-backend
4. Validate: curl -I http://localhost/health  (expect HTTP 200)

Escalation: if not recovered within 15 minutes, page the Platform on-call team.
Do not: restart nginx before checking the upstream service.

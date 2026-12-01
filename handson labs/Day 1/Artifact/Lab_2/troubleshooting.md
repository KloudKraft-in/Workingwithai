# First-line Troubleshooting - nginx 502

## Steps
1. Verify whether the upstream application is healthy and listening on the expected host:port (`curl http://127.0.0.1:PORT/health`, `ss -lntp`, or `netstat -lntp` on the backend server).
2. Check the nginx error log for upstream failures, timeouts, or connection errors (`/var/log/nginx/error.log` or `journalctl -u nginx`).
3. Confirm nginx can reach the upstream target defined in `proxy_pass` (`curl` from the nginx host to the backend endpoint).
4. Validate DNS resolution if `proxy_pass` uses a hostname (`dig`, `host`, or `nslookup` from the nginx server).
5. Check backend resource health (CPU, memory, disk, file descriptors, connection limits) and look for application crashes or restarts.
6. [CHANGE] Reload nginx configuration after validating it (`nginx -t && systemctl reload nginx`).
7. [CHANGE] Restart the failed upstream service only if it is unhealthy or not listening (`systemctl restart <service>`).

## Risky steps
- Reloading nginx (`systemctl reload nginx`) and restarting the upstream service (`systemctl restart <service>`) are `[CHANGE]` steps that can drop active connections or interrupt in-flight requests. Before running either change, first check `/var/log/nginx/error.log`, verify service status and listening ports (`ss -lntp`), and run `nginx -t` to confirm valid configuration syntax.

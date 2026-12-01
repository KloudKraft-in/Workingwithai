INCIDENT FACTS - INC-2301 (give these to the model; the report must match them)
Incident id     : INC-2301
Service         : checkout-api
Severity        : SEV-2
Start           : 2026-11-30T10:05:00Z
End             : 2026-11-30T10:50:00Z
Customers hit   : 4200 customers could not pay
Detected by     : monitoring alert on checkout error rate
Root cause      : the TLS certificate on the payment gateway connection expired at 10:05
Resolution      : certificate renewed and the gateway reloaded at 10:45; payments recovered at 10:50
Status          : resolved
Actions         : (1) renew certificates 30 days before expiry (2) add a certificate-expiry alert
Timeline        : 10:05 errors begin | 10:12 alert fires | 10:30 cause found | 10:45 certificate renewed | 10:50 recovered

# Sanitization checklist (do this BEFORE any text goes into an AI assistant)
Replace each item with a clear placeholder. Keep everything an engineer needs to diagnose the problem.

| Type | Examples in this lab | Placeholder style |
|---|---|---|
| api-key | gateway.apiKey=sk_live_... | [REDACTED_API_KEY] |
| password | db.password=... | [REDACTED_PASSWORD] |
| token | Authorization: Bearer eyJ... | [REDACTED_TOKEN] |
| cloud-key | cloud.accessKey=AKIA... | [REDACTED_CLOUD_KEY] |
| email | customer e-mail addresses | [EMAIL] |
| phone | customer phone numbers | [PHONE] |
| card | full card numbers | [CARD] |
| name | customer names | [CUSTOMER] |
| client-ip | customer IP addresses | [CLIENT_IP] |

KEEP: timestamps, service and component names, error codes (ERR_...), pool counts, order numbers, release numbers, change numbers.
Self-check: python app/tools/scan_sensitive.py work/sanitized.log   (must print CLEAN)

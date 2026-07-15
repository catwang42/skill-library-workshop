# Partner API Error Catalog (demo excerpt)

| Code | Meaning | Integrator action |
|---|---|---|
| SIGNATURE_MISMATCH | HMAC over raw body failed | Verify raw bytes, check key env |
| WEBHOOK_TIMEOUT | No 2xx within 5s | Ack first, process async |
| DUPLICATE_SIDE_EFFECT | Same Idempotency-Key produced two effects | Dedupe, 24h window |
| STALE_EVENT_ORDER | Handler assumed in-order delivery | Order by event.sequence |
| KEY_EXPIRED | Sandbox key older than 30 days | Regenerate credentials |

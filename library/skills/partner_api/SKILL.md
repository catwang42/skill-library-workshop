---
name: partner-api-onboarding
description: >-
  Guides integration with the company's Partner API: generates sandbox
  credentials, scaffolds a webhook receiver, runs the certification test
  suite, and diagnoses common integration failures (signature mismatches,
  idempotency errors, webhook timeouts). Use when a partner or internal team
  is integrating with the Partner API, debugging webhook delivery, or
  preparing for certification. Don't use for consumer app API questions or
  for modifying the Partner API itself.
---

# Partner API Onboarding

Take an integrator from zero to a passing certification run.

## Workflow overview

1. Generate sandbox credentials
2. Scaffold the webhook receiver
3. Verify signature validation locally
4. Run the certification suite
5. Diagnose failures using the table below

## 1 — Sandbox credentials

```bash
papi credentials create --env=sandbox --partner={partner_id}
```

Sandbox keys expire after 30 days. If an integrator reports sudden 401s after
weeks of working calls, check key age before anything else — expired sandbox
keys are the #1 cause of "it stopped working" reports.

## 2 — Scaffold the webhook receiver

Run the bundled scaffolder instead of writing a receiver from scratch — it
bakes in the three requirements integrators most often miss (raw-body
signature verification, 2xx-within-5s, idempotency keys):

```bash
python scripts/scaffold_receiver.py --lang={python|node|go} --out={dir}
```

## 3 — Signature validation

Signatures are HMAC-SHA256 over the **raw request body**. Frameworks that
parse JSON before your handler runs (Express with `body-parser`, Flask with
`get_json`) re-serialize with different whitespace, so verifying against the
parsed-then-reserialized body fails intermittently — only on payloads where
key order or unicode escaping differs. Always verify against the raw bytes.

## 4 — Certification

```bash
papi certify run --partner={partner_id} --env=sandbox
```

The suite is idempotent and safe to re-run. A partial pass persists — fix the
failing checks and re-run; passed checks are cached for 24 hours.

## 5 — Failure diagnosis

| Certification failure | Likely cause | Fix |
|---|---|---|
| `SIGNATURE_MISMATCH` | Verifying parsed body, not raw bytes | See §3 |
| `WEBHOOK_TIMEOUT` | Doing work before responding | Respond 200 first, process async |
| `DUPLICATE_SIDE_EFFECT` | Ignoring `Idempotency-Key` header | Dedupe on the key, 24h window |
| `STALE_EVENT_ORDER` | Assuming in-order delivery | Order by `event.sequence`, not arrival |

Full error catalog: [references/error_catalog.md](references/error_catalog.md)

---
name: incident-triage
description: >-
  Triages production incidents: pulls recent alerts, correlates deployments and
  error spikes, identifies the likely owning service, and drafts an incident
  summary with severity and next steps. Use when investigating an outage, a
  latency spike, a surge in errors, a failing health check, or when asked
  "what's broken" / "why are bookings failing". Don't use for postmortem
  writing (use the postmortem skill) or for filing routine bugs.
---

# Incident Triage

Triage a production incident end-to-end: identify blast radius, find the likely
cause, and produce a structured incident summary.

## Workflow overview

1. Establish the symptom window (when did it start, is it ongoing)
2. Pull alerts and error metrics for the window
3. Correlate with recent deployments and config changes
4. Identify the likely owning service and severity
5. Draft the incident summary using the template in `references/summary_template.md`

## Step 1 — Establish the window

Ask the monitoring API for firing alerts first, not dashboards — dashboards
require a service name you don't have yet, while the alert feed is global:

```bash
moncli alerts list --state=firing --since=2h --format=json
```

If the user gave a symptom time ("bookings started failing ~14:00"), widen the
window by 30 minutes on each side — alert timestamps lag symptom onset because
most alerts require 5–10 minutes of sustained breach before firing.

## Step 2 — Pull error metrics

```bash
moncli metrics query 'sum by (service) (rate(http_5xx_total[5m]))' \
  --since={window_start} --until={window_end}
```

Use `rate(...[5m])`, not raw counters — raw counters reset on pod restarts and
produce misleading negative deltas during exactly the restarts you're
investigating.

## Step 3 — Correlate deployments

```bash
deploycli list --env=prod --since={window_start_minus_1h}
```

Look back one extra hour: a bad deploy often takes 20–40 minutes to surface as
errors because traffic ramps gradually through the rollout stages.

If a deployment lands within 60 minutes before symptom onset **and** touches a
service in the error list, treat it as the primary suspect. Check its diff
before recommending rollback — config-only changes roll back safely; schema
migrations do not.

## Step 4 — Severity

| Severity | Criteria |
|----------|----------|
| SEV-1 | Customer-facing feature fully down, or payment/safety impact |
| SEV-2 | Degraded customer experience (elevated errors/latency), workaround exists |
| SEV-3 | Internal-only impact, or single non-critical dependency degraded |

When in doubt between two levels, pick the higher one — de-escalating a SEV is
cheap, escalating late is not.

## Step 5 — Draft the summary

Fill the template in [references/summary_template.md](references/summary_template.md).
Every summary needs: symptom, start time, blast radius, suspected cause,
severity, current status, and a named next action. Never leave "cause" as
"unknown" without listing what was ruled out — the ruled-out list is what saves
the next responder from repeating your work.

## Gotchas

- `moncli` timestamps are UTC; deployment timestamps are local to the deploy
  region. Convert before correlating, or you'll match the wrong deploy.
- A spike in 5xx on the API gateway usually reflects a downstream failure —
  check the gateway's *upstream* error breakdown before blaming the gateway.
- Don't page an owner from this workflow. Produce the summary and recommend the
  page; the human decides.

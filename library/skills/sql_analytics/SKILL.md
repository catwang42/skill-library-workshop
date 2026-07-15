---
name: sql-analytics
description: >-
  Answers business questions from the company data warehouse: writes and runs
  SQL against curated marts for bookings, payments, and merchant metrics, and
  returns validated numbers with the query used. Use when asked for counts,
  trends, conversion rates, GMV, or "how many X last week" style questions.
  Don't use for building dashboards (use the dashboard skill) or for raw
  production database access.
---

# SQL Analytics

Answer business-metric questions with warehouse SQL, and always show your work.

## Which tables to use

Query the curated marts, never the raw event tables — raw events are
append-only with duplicates and late arrivals, so naive counts overstate by
3–8%. The marts are deduplicated and late-data-corrected daily.

| Question domain | Mart | Grain |
|---|---|---|
| Bookings, rides, cancellations | `mart.bookings_daily` | booking |
| Payments, GMV, refunds | `mart.payments_daily` | transaction |
| Merchant activity, onboarding | `mart.merchants` | merchant |

Full column reference: [references/mart_schemas.md](references/mart_schemas.md)

## Running queries

```bash
dwh query --format=csv --max-rows=1000 "{sql}"
```

Use `--max-rows` on every exploratory query — an unbounded `SELECT` against a
mart scans the full partition history and can take 20+ minutes.

## Rules that prevent wrong numbers

- **Filter on the partition column** (`date_key`) in every query. Without it,
  the engine full-scans and costs explode; with it, queries return in seconds.
- **Completed vs. created:** "bookings last week" is ambiguous. Default to
  `status = 'COMPLETED'` and state the assumption in your answer; ask only if
  the difference would change the decision.
- **Timezone:** `date_key` is in local market time, not UTC. For multi-market
  aggregates, group by `market` first — summing across markets on the same
  `date_key` mixes different UTC windows and is usually what the user wants
  anyway.
- **Money:** amounts are stored in minor units (cents). Divide by 100 and label
  the currency; never sum across currencies without converting.

## Answer format

Every answer includes: the number(s), the exact SQL used (in a code block),
and one line of caveats (assumption on status, date window, currency). The SQL
is what lets the analyst verify and reuse your work — omitting it turns a
reusable answer into a black box.

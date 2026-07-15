# Phase 1 Pre-PR Sanitization Audit — Skill Library Field Workshop

**Date:** 2026-07-15
**Auditor:** sanitization-auditor (judgment-level pass over mechanical scan)
**Repo:** skill-library-workshop @ `phase-1-modules`

## Scope

Published content under `docs/` intended for the public MkDocs site:

- `docs/index.md`
- `docs/setup.md`
- `docs/modules/01-why-skills.md`
- `docs/modules/02-anatomy.md`
- `docs/modules/03-writing-skills.md`
- `docs/modules/04-library-design.md`
- `docs/modules/05-evals-and-ablation.md`
- `docs/modules/06-governance-lifecycle.md`

Out of scope (not audited here): `library/` companion files, `reference/`
templates, exercise pages (not yet written), CI workflows.

## Mechanical scan result

`bash .claude/hooks/sanitize.sh` → **`sanitize: CLEAN`** (exit 0).

Supplementary greps also run against the internal URL/path patterns enumerated
in `reference/banned-terms.txt` (employer host / codebase / path prefixes,
`file:///`, machine-local paths) — **no hits**. Username-in-path scan — only the
public GitHub handle `catwang42` and the fictional `users/dewi/` config path
(both expected; see clean-notes).

> Note: to keep this report itself sanitize-clean, the specific banned tokens it
> found are referred to by description rather than reproduced verbatim.

The mechanical layer is clean. All findings below come from the manual/judgment
layer.

## Findings

### Blockers

None. Nothing in the audited files is a hard IP leak (no internal tool name,
codename, employer name, internal URL/path, or real username).

### Needs-review

**NR-1 — `--xid` / "experiment 12345" example (module 03).**
The overfit-vs-generalized example used `--xid` as the flag for passing an
experiment ID. That `x`-prefixed "experiment ID" convention belongs to a
specific internal ML experiment-management tool whose codename is already listed
in `reference/banned-terms.txt`. The flag name is not itself banned and reads as
plausibly generic, but to a reviewer at the employer it is recognizable adjacent
terminology. The example's teaching point (encode the rule, not the instance)
does not depend on this specific flag.
*Recommended fix:* rename to an unambiguously generic flag such as `--run-id`.
Consider adding the `x`-prefixed experiment-ID token to
`reference/banned-terms.txt` to prevent recurrence (see Resolution — escalated).

**NR-2 — "Online quality signals" rubric and score formula (module 06).**
Current framing is defensible: introduced "as a pattern," dimensions hedged
("dimensions **like** ..."), formula prefaced with "**for example**," no
attribution to any employer or named system, and the "tuner-bot" name does not
appear. Not a blocker. Residual concern: the specific combination — three judge
dimensions, a `SUCCESS`/`PARTIAL`/`FAILURE` scale, and the exact weighting
`100 × (SUCCESS + 0.5×PARTIAL) / total` — is concrete enough that a reviewer who
knows an internal system could read it as that system's rubric transcribed, and
it carries no public citation.
*Recommended fix (pick one):* (a) anchor it to a public source on
LLM-as-judge / trajectory evaluation and present the formula as one illustrative
scheme among many; or (b) generalize further — keep the pattern and explicitly
label the formula as an illustrative construction.

### Clean-notes (reviewed, judged acceptable)

- **"the whole company's context window" / "thousands of people" (module 04) and
  "hits every agent in the company" (module 06).** Generic large-org framing of
  a hypothetical, not attributed to any employer. Acceptable. Optional: soften
  "the company" → "an organization".
- **`catwang42` GitHub handle in the clone URL (setup.md).** The author's
  *public* GitHub handle, distinct from the banned corp-username pattern in
  `banned-terms.txt`. Intended; not a leak.
- **`users/dewi/skills/...` config path (module 04).** `dewi` is one of the
  workshop's invented persona names; a fictional example path.
- **"tracked Phase 5 task" (modules 01/05, setup.md).** Refers to the workshop's
  own `PLAN.md` roadmap, not the employer's systems.
- **Illustrative names verified fictional/public:** `moncli` (invented
  monitoring CLI), `sre-platform`/`alice`/`budi`/`dewi` (invented team/persons),
  `incident_triage`/`sql_analytics`/`partner_api` (workshop skill names).
  `JIRA` is a public third-party product used generically; `SRE-SKILLS` is an
  invented project key. `deploycli`, `dwh`, `papi`, `farid`, `grace` do not
  appear in the audited `docs/` files.
- **Public technologies referenced:** gRPC, Protocol Buffers, Express
  body-parser, Flask `get_json`, HMAC-SHA256, MkDocs, Python, SEV-2 — all
  public. The webhook raw-body/HMAC gotcha is a genuinely public, citable
  failure mode.

## Per-file pass/flag table

| File | Verdict | Notes |
|---|---|---|
| `docs/index.md` | PASS | Clean. Public standard link, own project positioning only. |
| `docs/setup.md` | PASS | Public GitHub handle only; no internal infra. |
| `docs/modules/01-why-skills.md` | PASS | `moncli` fictional; demo-output caveat present. |
| `docs/modules/02-anatomy.md` | PASS | Correctly warns against `file://`/machine paths. |
| `docs/modules/03-writing-skills.md` | FLAG (NR-1) | `--xid`/"experiment 12345" — adjacent to a banned experiment-manager codename. |
| `docs/modules/04-library-design.md` | PASS | "the whole company"/"thousands" = generic scale. |
| `docs/modules/05-evals-and-ablation.md` | PASS | `moncli` fictional; demo caveat present. |
| `docs/modules/06-governance-lifecycle.md` | FLAG (NR-2) | Quality-signals rubric/formula — pattern-framed but uncited. |

## Overall verdict (at audit time)

**CHANGES REQUIRED (minor).** No blockers; mechanical gate green. Two
needs-review items to resolve before the PR, or carry into the PR description
under `⚠ needs-review` per CLAUDE.md.

## Residual risk (optics)

Even after NR-1/NR-2, a cautious employer reviewer might pause on: (1) module
06's lifecycle framing reading as informed by real internal operating process —
legitimate generalized practitioner knowledge, no proprietary facts, purely
optics; and (2) the recurring large-org "context tax on thousands of agents"
scale language. Both are within the guardrails (generic patterns, no
attribution, no internal names). Softening org-scale phrasing to "an
organization" would fully neutralize them.

---

## Resolution (applied after the audit, same session)

- **NR-1 — RESOLVED in content.** Renamed `--xid` / "experiment 12345" →
  `--run-id` / "run 12345" in `docs/modules/03-writing-skills.md`. Confirmed
  `grep -rn "xid" docs/` returns nothing. Teaching point unchanged.
- **NR-2 — RESOLVED in content.** Generalized the module 06 "online quality
  signals" paragraph: anchored the technique to LLM-as-judge (a public method),
  added the explicit line "the exact rubric is a design choice, not a standard;
  any monotonic scheme works," and reframed the dimensions + formula (+ the
  8/2/0 → 90 worked example) as "one illustrative construction." No longer
  reads as a specific system's rubric.
- **ESCALATED (not actioned) — adding `\bxid\b` to `reference/banned-terms.txt`.**
  `banned-terms.txt` is a contract file, and adding a term is a designated STOP
  condition in AUTORUN.md. `xid` is also genuinely ambiguous (PostgreSQL uses
  `xid` for transaction IDs), so a broad ban risks false positives. Left for the
  human to decide. With NR-1 resolved, there is no `xid` occurrence in the repo
  content today, so nothing is currently at risk.
- **NOT actioned (optional) — softening "the company" → "an organization".**
  Rated PASS/clean-note by the auditor; left as-is to avoid churn on approved
  modules. Flagged for the human's call.

**Post-resolution state:** `sanitize.sh` CLEAN, `mkdocs build --strict` passes,
all six modules content-reviewer APPROVE. No blockers outstanding; one escalated
judgment call (banned-terms addition) awaiting the human.

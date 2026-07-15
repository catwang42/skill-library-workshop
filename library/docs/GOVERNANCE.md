# Skill Library Governance

## The three-tier hierarchy

| Tier | Location | Review | Indexed in marketplace | Who uses it |
|---|---|---|---|---|
| **Personal** | `users/{username}/skills/` | None | No | Just you |
| **Team** | `teams/{team}/skills/` | Team review | Yes | Your team (via team config), discoverable by all |
| **Shared / global** | `skills/` | Platform review + eval gate | Yes | Loaded by default for everyone |

The tiers form a promotion path: prototype in personal, harden in team,
promote to shared only when the skill is broadly useful. Team-specific skills
do **not** belong in the shared directory — the shared tier is strictly for
broad, cross-functional capabilities, because every entry there costs context
in *every* employee's agent.

## Ownership

Every team and shared skill has an `OWNERS` file naming an accountable **team**
(not an individual), an issue-tracker component, and a support SLO. Owners are
accountable for:

- The skill's quality score and eval health
- Responding to user-reported issues within the SLO
- Keeping SKILL.md in sync when the underlying tool changes
- Reviewing and folding back improvements from forks

## Review policy for the shared tier

- **Root ownership is restricted** to the platform team. A regression in a
  global skill affects every agent in the company, so global approval rights
  stay narrow.
- **Granular directory ownership:** contributors maintaining a specific skill
  are added to that skill's own `OWNERS`, not the root.
- **Reviewer trial run:** contributors who want global reviewer rights first
  complete supervised trial reviews of incoming skill changes.
- **Automated review:** a review agent runs on every shared-tier change,
  checking the criteria in the checklist below; humans review its findings
  plus judgment calls.

## Change requirements (all team + shared skills)

Every change to `SKILL.md` or `references/` **is a behavioral change** — these
files are executable instructions, not documentation — and must include:

1. Structural validation passing (`tools/validate_skill.py`)
2. An ablation report link (`tools/skilleval.py ... --with-vs-without-skill`)
   in the change description: `EVAL_REPORT=<url>`
3. For modifications: a baseline comparison against the current version to
   prove no regression

`SKIP_EVAL=<reason>` is allowed only for non-instruction changes (OWNERS edits,
build-config refactors).

## Review checklist

| # | Criterion |
|---|---|
| 1 | Addresses a real, recurring use case |
| 2 | The agent genuinely fails without it (ablation proves lift) |
| 3 | No bundled library code (CLIs live in the tools repo) |
| 4 | Description: capability statement + "Use when" + "Don't use for", < 1024 chars |
| 5 | Concise body; deep content in `references/` |
| 6 | No README/CHANGELOG/etc. inside the skill |
| 7 | Key rules explain *why*, not just caps-lock directives |
| 8 | Eval prompts sound like real users, not tool invocations |
| 9 | No TODOs or placeholders |
| 10 | OWNERS present (team + shared tiers) |
| 11 | EVAL.yaml present with outcome-based assertions |

**Red flags to escalate:** duplicates an existing skill; overly broad ("and"
between unrelated capabilities); description too vague to trigger; team-scoped
skill placed in the shared directory.

## Official skills

"Official" is a marketplace badge for skills endorsed and supported by the team
that owns the underlying tool or process. Criteria:

1. **Domain expertise** — published by the owning team (the payments team
   publishes the payments skill, not someone else's fork).
2. **Support commitment** — an issue-tracker component, support SLOs, and team
   (not individual) ownership.
3. **Demonstrated quality** — ablation evidence of net-positive effect;
   eval cases covering real-world usage with non-trivial assertions; positive
   online quality signals from production trajectories.
4. **Best practices** — follows the writing guide and updates as it evolves.

Official status is a long-term commitment: skills are the agent equivalent of
code libraries and need continuous maintenance. A poorly performing skill has a
very high operating cost at scale.

## Consolidation

Fewer, higher-quality skills beat many overlapping ones — forks fragment users
and everyone gets a worse experience. When merging a fork back:

1. Understand what the fork offered that the canonical skill didn't
2. Add eval cases proving the canonical skill now covers those capabilities
3. Coordinate OWNERS and directory changes with the fork's author

Not every fork capability is worth absorbing — prioritize gaps affecting many
users over niche customizations.
